from pymongo import MongoClient
from neo4j import GraphDatabase

MONGO_URI = "mongodb+srv://keerthimahanagaraj_db_user:cscSixZ3Rcsqfmpk@museumoflostthings.vmrk8tp.mongodb.net/"
NEO4J_URI = "neo4j+ssc://833ea48f.databases.neo4j.io"
NEO4J_USER = "833ea48f"
NEO4J_PASSWORD = "HNb6X5oTI_Bs-BrgxnF6Bn5RQLv_v6rSYbihgfjafeA"

mongo_client = MongoClient(MONGO_URI)
db = mongo_client["museum_db"]
exhibits_col = db["exhibits"]

neo_driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))

sample_exhibits = [
    {
        "_id": "ex101",
        "title": "Nokia 3310",
        "category": "Phones",
        "era": "2000s",
        "year": 2000,
        "specs": {"battery": "900mAh", "game": "Snake II", "durability": "Indestructible"},
        "description": "The legendary brick phone that survived drops from balconies.",
        "memories": [{"user": "Anu", "text": "Played Snake for hours on my mom's phone.", "date": "2026-03-01"}],
        "versions": [{"edited_at": "2026-01-10", "change": "Added specs"}]
    },
    {
        "_id": "ex102",
        "title": "Sony Walkman WM-2",
        "category": "Audio",
        "era": "1980s",
        "year": 1981,
        "specs": {"media": "Cassette Tape", "power": "2x AA Batteries", "headphones": "Foam orange"},
        "description": "Portable cassette player that made personal mixtapes a lifestyle.",
        "memories": [{"user": "Rahul", "text": "Used a pencil to rewind tangled tapes!", "date": "2026-03-05"}],
        "versions": [{"edited_at": "2026-01-12", "change": "Initial entry"}]
    },
    {
        "_id": "ex103",
        "title": "Apple iPod Classic",
        "category": "Audio",
        "era": "2000s",
        "year": 2001,
        "specs": {"storage": "5GB (1,000 songs)", "control": "Mechanical Scroll Wheel"},
        "description": "Put 1,000 songs in your pocket and replaced portable CD/cassette players.",
        "memories": [{"user": "Sneha", "text": "The click wheel sound was so satisfying.", "date": "2026-03-10"}],
        "versions": [{"edited_at": "2026-01-15", "change": "Added storage specs"}]
    },
    {
        "_id": "ex104",
        "title": "Floppy Disk (3.5-inch)",
        "category": "Storage",
        "era": "1990s",
        "year": 1987,
        "specs": {"capacity": "1.44 MB", "write_protect": "Sliding plastic tab"},
        "description": "The real-life object behind the 'Save' icon.",
        "memories": [{"user": "Karthik", "text": "Carried my school project on two floppies.", "date": "2026-03-12"}],
        "versions": [{"edited_at": "2026-01-18", "change": "Initial entry"}]
    },
    {
        "_id": "ex105",
        "title": "Orkut",
        "category": "Internet",
        "era": "2000s",
        "year": 2004,
        "specs": {"features": "Testimonials, Scraps, Communities", "owner": "Google"},
        "description": "Before Instagram and Facebook, writing testimonials was peak friendship.",
        "memories": [{"user": "Divya", "text": "Checking who visited my profile every day!", "date": "2026-03-15"}],
        "versions": [{"edited_at": "2026-01-20", "change": "Initial entry"}]
    },
    {
        "_id": "ex106",
        "title": "Game Boy Color",
        "category": "Gaming",
        "era": "1990s",
        "year": 1998,
        "specs": {"screen": "TFT Color LCD (No backlight)", "cartridge": "Pokemon Gold/Silver"},
        "description": "Required sitting directly under a lamp or streetlight to see the screen at night.",
        "memories": [{"user": "Arjun", "text": "Playing Pokemon under a blanket with a torch.", "date": "2026-03-18"}],
        "versions": [{"edited_at": "2026-01-22", "change": "Initial entry"}]
    }
]

# 1. Seed MongoDB
exhibits_col.delete_many({})
exhibits_col.insert_many(sample_exhibits)
print("MongoDB seeded successfully!")

# 2. Seed Neo4j Graph
def seed_graph(tx):
    tx.run("MATCH (n) DETACH DELETE n")
    for ex in sample_exhibits:
        tx.run(
            "CREATE (:Exhibit {id: $id, title: $title, category: $cat, era: $era})",
            id=ex["_id"],
            title=ex["title"],
            cat=ex["category"],
            era=ex["era"],
        )

    relationships = [
        ("ex102", "ex103", "REPLACED_BY"),
        ("ex103", "ex102", "INSPIRED_BY"),
        ("ex101", "ex105", "SAME_ERA"),
        ("ex101", "ex103", "SAME_ERA"),
        ("ex104", "ex106", "SAME_ERA"),
        ("ex106", "ex101", "INSPIRED_BY"),
    ]
    for src, dst, rel in relationships:
        tx.run(
            f"""
            MATCH (a:Exhibit {{id: $src}}), (b:Exhibit {{id: $dst}})
            CREATE (a)-[:{rel}]->(b)
            """,
            src=src,
            dst=dst,
        )

with neo_driver.session() as session:
    session.execute_write(seed_graph)
print("Neo4j seeded successfully!")

neo_driver.close()
mongo_client.close()