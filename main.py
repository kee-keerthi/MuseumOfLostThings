from fastapi import FastAPI, HTTPException, Header
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
from datetime import date
from pymongo import MongoClient
from neo4j import GraphDatabase

MONGO_URI = "mongodb+srv://keerthimahanagaraj_db_user:cscSixZ3Rcsqfmpk@museumoflostthings.vmrk8tp.mongodb.net/"
NEO4J_URI = "neo4j+ssc://833ea48f.databases.neo4j.io"
NEO4J_USER = "833ea48f"
NEO4J_PASSWORD = "HNb6X5oTI_Bs-BrgxnF6Bn5RQLv_v6rSYbihgfjafeA"

# Admin passcode so only you (the curator/admin) or the original uploader can delete an exhibit
ADMIN_PASSCODE = "museum2026"

app = FastAPI(title="The Museum of Lost Things API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

mongo_client = MongoClient(MONGO_URI)
db = mongo_client["museum_db"]
exhibits_col = db["exhibits"]

neo_driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))


class ExhibitCreate(BaseModel):
    id: str
    title: str
    category: str
    era: str
    year: int
    description: str
    created_by: Optional[str] = "Curator"
    price: Optional[str] = None
    where_to_buy: Optional[str] = None
    image_url: Optional[str] = None
    specs: Dict[str, Any] = {}
    related_to: Optional[str] = None
    relationship_type: Optional[str] = None  # INSPIRED_BY, SAME_ERA, REPLACED_BY


class MemoryCreate(BaseModel):
    user: str
    text: str


class ContributionCreate(BaseModel):
    contributor: str
    additional_description: Optional[str] = None
    photo_url: Optional[str] = None
    memory_text: Optional[str] = None


@app.on_event("shutdown")
def shutdown_event():
    neo_driver.close()
    mongo_client.close()


@app.get("/app")
def serve_frontend():
    return FileResponse("index.html")


@app.get("/")
def root():
    return {"message": "The Museum of Lost Things backend is running!"}


@app.get("/exhibits")
def get_exhibits(category: Optional[str] = None, era: Optional[str] = None, q: Optional[str] = None):
    query: Dict[str, Any] = {}
    if category and category != "All":
        query["category"] = category
    if era and era != "All":
        query["era"] = era
    if q:
        query["$or"] = [
            {"title": {"$regex": q, "$options": "i"}},
            {"description": {"$regex": q, "$options": "i"}},
        ]

    docs = list(exhibits_col.find(query))
    for doc in docs:
        doc["id"] = doc.pop("_id")
    return docs


@app.get("/exhibits/{exhibit_id}")
def get_exhibit_detail(exhibit_id: str):
    doc = exhibits_col.find_one({"_id": exhibit_id})
    if not doc:
        raise HTTPException(status_code=404, detail="Exhibit not found")
    doc["id"] = doc.pop("_id")

    connections: List[Dict[str, str]] = []
    with neo_driver.session() as session:
        result = session.run(
            """
            MATCH (a:Exhibit {id: $id})-[r]-(b:Exhibit)
            RETURN type(r) AS rel, b.id AS target_id, b.title AS target_title,
                   b.category AS target_category, b.era AS target_era,
                   startNode(r).id = $id AS outgoing
            """,
            id=exhibit_id,
        )
        for record in result:
            connections.append(
                {
                    "rel": record["rel"],
                    "target_id": record["target_id"],
                    "target_title": record["target_title"],
                    "target_category": record["target_category"],
                    "target_era": record["target_era"],
                    "direction": "outgoing" if record["outgoing"] else "incoming",
                }
            )

    doc["connections"] = connections
    return doc


@app.post("/exhibits")
def create_exhibit(item: ExhibitCreate):
    if exhibits_col.find_one({"_id": item.id}):
        raise HTTPException(status_code=400, detail="Exhibit ID already exists")

    clean_image_url = item.image_url.strip() if item.image_url and item.image_url.strip() else None
    clean_price = item.price.strip() if item.price and item.price.strip() else None
    clean_where = item.where_to_buy.strip() if item.where_to_buy and item.where_to_buy.strip() else None
    clean_owner = item.created_by.strip() if item.created_by and item.created_by.strip() else "Curator"

    mongo_doc = {
        "_id": item.id,
        "title": item.title,
        "category": item.category,
        "era": item.era,
        "year": item.year,
        "created_by": clean_owner,
        "price": clean_price,
        "where_to_buy": clean_where,
        "image_url": clean_image_url,
        "contributed_photos": [],
        "description_notes": [],
        "specs": item.specs,
        "description": item.description,
        "memories": [],
        "versions": [{"edited_at": str(date.today()), "change": f"Created exhibit by {clean_owner}"}],
    }
    exhibits_col.insert_one(mongo_doc)

    def create_node_and_rel(tx):
        tx.run(
            "CREATE (:Exhibit {id: $id, title: $title, category: $cat, era: $era})",
            id=item.id,
            title=item.title,
            cat=item.category,
            era=item.era,
        )
        valid_rels = {"INSPIRED_BY", "SAME_ERA", "REPLACED_BY"}
        if item.related_to and item.relationship_type in valid_rels:
            tx.run(
                f"""
                MATCH (a:Exhibit {{id: $src}}), (b:Exhibit {{id: $dst}})
                CREATE (a)-[:{item.relationship_type}]->(b)
                """,
                src=item.id,
                dst=item.related_to,
            )

    with neo_driver.session() as session:
        session.execute_write(create_node_and_rel)

    return {"status": "created", "id": item.id}


@app.post("/exhibits/{exhibit_id}/memories")
def add_memory(exhibit_id: str, memory: MemoryCreate):
    new_memory = {
        "user": memory.user,
        "text": memory.text,
        "date": str(date.today()),
    }
    res = exhibits_col.update_one(
        {"_id": exhibit_id},
        {
            "$push": {
                "memories": new_memory,
                "versions": {"edited_at": str(date.today()), "change": f"Added memory by {memory.user}"},
            }
        },
    )
    if res.matched_count == 0:
        raise HTTPException(status_code=404, detail="Exhibit not found")
    return {"status": "memory added", "memory": new_memory}


@app.post("/exhibits/{exhibit_id}/contribute")
def contribute_to_exhibit(exhibit_id: str, contrib: ContributionCreate):
    doc = exhibits_col.find_one({"_id": exhibit_id})
    if not doc:
        raise HTTPException(status_code=404, detail="Exhibit not found")

    today_str = str(date.today())
    push_ops: Dict[str, Any] = {}
    set_ops: Dict[str, Any] = {}
    changes: List[str] = []

    if contrib.additional_description and contrib.additional_description.strip():
        note_obj = {
            "contributor": contrib.contributor.strip(),
            "text": contrib.additional_description.strip(),
            "date": today_str,
        }
        push_ops["description_notes"] = note_obj
        changes.append(f"Added description note by {contrib.contributor.strip()}")

    if contrib.photo_url and contrib.photo_url.strip():
        clean_photo = contrib.photo_url.strip()
        photo_obj = {
            "contributor": contrib.contributor.strip(),
            "url": clean_photo,
            "date": today_str,
        }
        push_ops["contributed_photos"] = photo_obj
        if not doc.get("image_url"):
            set_ops["image_url"] = clean_photo
        changes.append(f"Contributed photo by {contrib.contributor.strip()}")

    if contrib.memory_text and contrib.memory_text.strip():
        mem_obj = {
            "user": contrib.contributor.strip(),
            "text": contrib.memory_text.strip(),
            "date": today_str,
        }
        push_ops["memories"] = mem_obj
        changes.append(f"Added memory by {contrib.contributor.strip()}")

    if not changes:
        raise HTTPException(status_code=400, detail="Please provide a description note, photo, or memory")

    push_ops["versions"] = {
        "edited_at": today_str,
        "change": "; ".join(changes),
    }

    update_doc: Dict[str, Any] = {"$push": push_ops}
    if set_ops:
        update_doc["$set"] = set_ops

    exhibits_col.update_one({"_id": exhibit_id}, update_doc)
    return {"status": "contributed", "changes": changes}


@app.delete("/exhibits/{exhibit_id}")
def delete_exhibit(
    exhibit_id: str,
    x_actor: Optional[str] = Header(default=None),
    x_admin_code: Optional[str] = Header(default=None),
):
    doc = exhibits_col.find_one({"_id": exhibit_id})
    if not doc:
        raise HTTPException(status_code=404, detail="Exhibit not found")

    owner = (doc.get("created_by") or "Curator").strip().lower()
    actor = (x_actor or "").strip().lower()
    is_admin = (x_admin_code or "").strip() == ADMIN_PASSCODE
    is_owner = bool(actor) and actor == owner

    if not (is_admin or is_owner):
        raise HTTPException(
            status_code=403,
            detail="Only the original uploader or the museum admin can delete this artifact.",
        )

    exhibits_col.delete_one({"_id": exhibit_id})

    def delete_node(tx):
        tx.run(
            "MATCH (n:Exhibit {id: $id}) DETACH DELETE n",
            id=exhibit_id,
        )

    with neo_driver.session() as session:
        session.execute_write(delete_node)

    return {"status": "deleted", "id": exhibit_id}


@app.get("/graph")
def get_graph():
    nodes = []
    edges = []
    with neo_driver.session() as session:
        for record in session.run("MATCH (n:Exhibit) RETURN n.id AS id, n.title AS label, n.category AS category, n.era AS era"):
            nodes.append(
                {
                    "id": record["id"],
                    "label": record["label"],
                    "group": record["category"],
                    "era": record["era"],
                }
            )
        for idx, record in enumerate(session.run("MATCH (a:Exhibit)-[r]->(b:Exhibit) RETURN a.id AS source, b.id AS target, type(r) AS label")):
            edges.append(
                {
                    "id": f"e{idx}",
                    "from": record["source"],
                    "to": record["target"],
                    "label": record["label"],
                    "arrows": "to",
                }
            )
    return {"nodes": nodes, "edges": edges}
