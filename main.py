<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>The Museum of Lost Things</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,400&display=swap" rel="stylesheet" />
  <script src="https://unpkg.com/vis-network/standalone/umd/vis-network.min.js"></script>
  <style>
    :root {
      --bg-canvas: #fdf8f0;
      --bg-warm: #f6efe2;
      --bg-panel: #ffffff;
      --bg-card: #fffdf9;
      --bg-card-hover: #fff7e6;
      --bg-input: #faf5eb;
      --border-soft: rgba(180, 130, 58, 0.22);
      --border-accent: rgba(196, 132, 45, 0.55);
      --amber: #c88428;
      --amber-deep: #9e6112;
      --amber-soft: rgba(200, 132, 40, 0.14);
      --sage-soft: rgba(79, 143, 123, 0.14);
      --sage-border: rgba(79, 143, 123, 0.38);
      --sage-text: #2f6b58;
      --text-ink: #241d16;
      --text-muted: #685d50;
      --text-soft: #8d8070;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      background-color: var(--bg-canvas);
      background-image:
        radial-gradient(circle at 12% 8%, rgba(244, 194, 114, 0.25) 0%, transparent 40%),
        radial-gradient(circle at 88% 18%, rgba(217, 123, 102, 0.12) 0%, transparent 38%),
        radial-gradient(circle at 80% 85%, rgba(79, 143, 123, 0.13) 0%, transparent 42%);
      color: var(--text-ink);
      min-height: 100vh;
      line-height: 1.55;
    }

    header {
      border-bottom: 1px solid var(--border-soft);
      background: rgba(255, 252, 246, 0.92);
      backdrop-filter: blur(12px);
      position: sticky;
      top: 0;
      z-index: 50;
      padding: 1rem 2rem;
    }

    .header-inner {
      max-width: 1380px;
      margin: 0 auto;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 1rem;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 0.9rem;
    }

    .brand-emblem {
      width: 42px;
      height: 42px;
      border: 1.5px solid var(--amber);
      border-radius: 50%;
      display: grid;
      place-items: center;
      color: var(--amber-deep);
      font-family: 'Playfair Display', serif;
      font-size: 1.25rem;
      font-weight: 700;
      background: linear-gradient(135deg, #fff4dc, #fde2b0);
      box-shadow: 0 4px 14px rgba(200, 132, 40, 0.18);
    }

    .brand-text h1 {
      font-family: 'Playfair Display', serif;
      font-size: 1.48rem;
      font-weight: 700;
      color: var(--text-ink);
    }

    .brand-text p {
      font-size: 0.8rem;
      color: var(--text-muted);
    }

    .api-bar {
      display: flex;
      align-items: center;
      gap: 0.55rem;
      background: var(--bg-warm);
      padding: 0.35rem 0.5rem 0.35rem 0.85rem;
      border-radius: 999px;
      border: 1px solid var(--border-soft);
    }

    .status-dot {
      width: 9px;
      height: 9px;
      border-radius: 50%;
      background: #22c55e;
      box-shadow: 0 0 8px rgba(34, 197, 94, 0.65);
    }

    .api-bar label {
      font-size: 0.72rem;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--text-muted);
      font-weight: 600;
    }

    .api-bar input {
      background: transparent;
      border: none;
      color: var(--text-ink);
      font-size: 0.82rem;
      width: 245px;
      outline: none;
      font-family: monospace;
    }

    .btn-sunny {
      background: linear-gradient(135deg, #e39b34, #c97d1c);
      color: #ffffff;
      border: none;
      padding: 0.5rem 1.1rem;
      border-radius: 999px;
      font-weight: 600;
      font-size: 0.82rem;
      cursor: pointer;
      letter-spacing: 0.02em;
      box-shadow: 0 4px 12px rgba(200, 132, 40, 0.25);
      transition: transform 0.15s ease, box-shadow 0.2s ease;
    }

    .btn-sunny:hover {
      transform: translateY(-1px);
      box-shadow: 0 6px 18px rgba(200, 132, 40, 0.35);
    }

    .btn-delete {
      background: #fee2e2;
      color: #b91c1c;
      border: 1px solid #fca5a5;
      padding: 0.25rem 0.7rem;
      border-radius: 999px;
      font-size: 0.72rem;
      font-weight: 700;
      cursor: pointer;
      transition: background 0.15s ease;
    }

    .btn-delete:hover {
      background: #fecaca;
    }

    .btn-pill-soft {
      background: #fff4dc;
      color: var(--amber-deep);
      border: 1px solid rgba(200, 132, 40, 0.38);
      padding: 0.3rem 0.75rem;
      border-radius: 999px;
      font-size: 0.72rem;
      font-weight: 700;
      cursor: pointer;
      transition: all 0.15s ease;
    }

    .btn-pill-soft:hover,
    .btn-pill-soft.active {
      background: #e39b34;
      color: #ffffff;
      border-color: #c97d1c;
    }

    .hero-banner {
      max-width: 1380px;
      margin: 1.6rem auto 0;
      padding: 0 2rem;
    }

    .hero-card {
      background: linear-gradient(125deg, #fffdf9 0%, #fff3dc 55%, #fde8e1 100%);
      border: 1px solid var(--border-soft);
      border-radius: 16px;
      padding: 1.35rem 1.8rem;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 1rem;
      box-shadow: 0 10px 28px rgba(168, 122, 58, 0.1);
    }

    .hero-quote {
      font-family: 'Playfair Display', serif;
      font-style: italic;
      font-size: 1.12rem;
      color: var(--amber-deep);
      font-weight: 600;
    }

    .hero-sub {
      font-size: 0.84rem;
      color: var(--text-muted);
      margin-top: 0.2rem;
    }

    .db-badges {
      display: flex;
      gap: 0.6rem;
      flex-wrap: wrap;
    }

    .db-pill {
      font-size: 0.72rem;
      letter-spacing: 0.06em;
      text-transform: uppercase;
      padding: 0.38rem 0.78rem;
      border-radius: 8px;
      background: rgba(255, 255, 255, 0.82);
      border: 1px solid var(--border-soft);
      color: var(--text-muted);
    }

    .db-pill span {
      color: var(--amber-deep);
      font-weight: 700;
    }

    main {
      max-width: 1380px;
      margin: 1.5rem auto 3rem;
      padding: 0 2rem;
      display: grid;
      grid-template-columns: 1.15fr 0.85fr;
      gap: 1.6rem;
      align-items: start;
    }

    @media (max-width: 980px) {
      main {
        grid-template-columns: 1fr;
      }
    }

    .stack {
      display: flex;
      flex-direction: column;
      gap: 1.6rem;
    }

    .panel {
      background: var(--bg-panel);
      border: 1px solid var(--border-soft);
      border-radius: 18px;
      padding: 1.5rem;
      box-shadow: 0 12px 30px rgba(154, 114, 56, 0.08);
    }

    .panel-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 0.75rem;
      flex-wrap: wrap;
      margin-bottom: 1.1rem;
      padding-bottom: 0.75rem;
      border-bottom: 1px solid var(--bg-warm);
    }

    .panel-title {
      font-family: 'Playfair Display', serif;
      font-size: 1.25rem;
      font-weight: 700;
      color: var(--text-ink);
    }

    .panel-tag {
      font-size: 0.72rem;
      text-transform: uppercase;
      letter-spacing: 0.09em;
      color: var(--amber-deep);
      font-weight: 600;
    }

    .graph-controls {
      display: flex;
      align-items: center;
      gap: 0.45rem;
      flex-wrap: wrap;
    }

    .filters {
      display: grid;
      grid-template-columns: 1.4fr 1fr 1fr;
      gap: 0.7rem;
      margin-bottom: 1.2rem;
    }

    @media (max-width: 600px) {
      .filters {
        grid-template-columns: 1fr;
      }
    }

    input[type="text"],
    input[type="number"],
    select,
    textarea {
      width: 100%;
      background: var(--bg-input);
      border: 1px solid var(--border-soft);
      color: var(--text-ink);
      padding: 0.64rem 0.85rem;
      border-radius: 10px;
      font-size: 0.86rem;
      font-family: 'Inter', sans-serif;
      transition: border-color 0.2s ease, box-shadow 0.2s ease;
    }

    input:focus,
    select:focus,
    textarea:focus {
      outline: none;
      background: #ffffff;
      border-color: var(--amber);
      box-shadow: 0 0 0 3px var(--amber-soft);
    }

    .checkbox-row {
      display: flex;
      align-items: center;
      gap: 0.5rem;
      font-size: 0.84rem;
      color: var(--text-ink);
      font-weight: 500;
      padding: 0.2rem 0.1rem;
    }

    .checkbox-row input[type="checkbox"] {
      width: 16px;
      height: 16px;
      accent-color: var(--amber);
      cursor: pointer;
    }

    .exhibits-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(245px, 1fr));
      gap: 1rem;
    }

    .exhibit-card {
      background: var(--bg-card);
      border: 1px solid var(--border-soft);
      border-radius: 14px;
      overflow: hidden;
      cursor: pointer;
      transition: all 0.22s ease;
      display: flex;
      flex-direction: column;
      box-shadow: 0 4px 14px rgba(154, 114, 56, 0.06);
    }

    .exhibit-card:hover {
      background: var(--bg-card-hover);
      border-color: var(--border-accent);
      transform: translateY(-3px);
      box-shadow: 0 10px 22px rgba(200, 132, 40, 0.14);
    }

    .exhibit-card.active {
      border-color: var(--amber);
      background: #fff6e5;
      box-shadow: 0 0 0 2px rgba(200, 132, 40, 0.28), 0 10px 24px rgba(200, 132, 40, 0.18);
    }

    .card-thumb {
      width: 100%;
      height: 150px;
      object-fit: cover;
      background: var(--bg-warm);
      border-bottom: 1px solid var(--border-soft);
      display: block;
    }

    .card-body {
      padding: 1rem 1.1rem;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      flex: 1;
    }

    .exhibit-id {
      font-family: monospace;
      font-size: 0.72rem;
      color: var(--amber-deep);
      font-weight: 700;
      letter-spacing: 0.06em;
      text-transform: uppercase;
      margin-bottom: 0.25rem;
    }

    .exhibit-title {
      font-family: 'Playfair Display', serif;
      font-size: 1.08rem;
      font-weight: 700;
      color: var(--text-ink);
      margin-bottom: 0.55rem;
    }

    .exhibit-meta {
      display: flex;
      align-items: center;
      gap: 0.45rem;
      flex-wrap: wrap;
      font-size: 0.76rem;
      color: var(--text-muted);
    }

    .card-price {
      margin-top: 0.55rem;
      font-size: 0.78rem;
      font-weight: 600;
      color: var(--sage-text);
    }

    .badge {
      background: #fff0d4;
      color: var(--amber-deep);
      padding: 0.2rem 0.6rem;
      border-radius: 999px;
      font-size: 0.72rem;
      font-weight: 600;
      border: 1px solid rgba(200, 132, 40, 0.3);
    }

    .badge-sale {
      background: var(--sage-soft);
      color: var(--sage-text);
      border-color: var(--sage-border);
    }

    .detail-box {
      background: var(--bg-card);
      border: 1px solid var(--border-soft);
      border-radius: 14px;
      padding: 1.3rem;
    }

    .detail-placeholder {
      color: var(--text-muted);
      font-style: italic;
      font-size: 0.92rem;
      text-align: center;
      padding: 1.6rem 0.5rem;
    }

    .detail-photo {
      width: 100%;
      max-height: 280px;
      object-fit: cover;
      border-radius: 12px;
      border: 1px solid var(--border-soft);
      margin-bottom: 1rem;
      background: var(--bg-warm);
      display: block;
    }

    .detail-header {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 1rem;
      margin-bottom: 0.75rem;
    }

    .detail-header h3 {
      font-family: 'Playfair Display', serif;
      font-size: 1.48rem;
      color: var(--text-ink);
    }

    .detail-actions {
      display: flex;
      align-items: center;
      gap: 0.45rem;
      flex-wrap: wrap;
    }

    .detail-desc {
      color: var(--text-muted);
      font-size: 0.93rem;
      margin-bottom: 0.95rem;
    }

    .market-box {
      background: #fff9ee;
      border: 1px solid var(--border-soft);
      border-radius: 12px;
      padding: 0.85rem 1rem;
      margin-bottom: 1.1rem;
      font-size: 0.86rem;
      color: var(--text-ink);
    }

    .market-line {
      margin-top: 0.25rem;
      color: var(--text-muted);
    }

    .market-line strong {
      color: var(--text-ink);
    }

    .sub-heading {
      font-size: 0.74rem;
      text-transform: uppercase;
      letter-spacing: 0.1em;
      color: var(--amber-deep);
      margin-bottom: 0.55rem;
      font-weight: 700;
    }

    .connections-list {
      display: flex;
      flex-wrap: wrap;
      gap: 0.5rem;
      margin-bottom: 1.2rem;
    }

    .conn-chip {
      background: var(--sage-soft);
      border: 1px solid var(--sage-border);
      color: var(--sage-text);
      font-weight: 600;
      padding: 0.32rem 0.72rem;
      border-radius: 8px;
      font-size: 0.78rem;
    }

    .memory-item {
      background: #fff9ee;
      border-left: 3px solid var(--amber);
      padding: 0.7rem 0.95rem;
      border-radius: 0 10px 10px 0;
      margin-bottom: 0.65rem;
      font-size: 0.87rem;
      color: var(--text-ink);
    }

    .memory-author {
      font-size: 0.76rem;
      color: var(--amber-deep);
      font-weight: 700;
      margin-bottom: 0.15rem;
    }

    .memory-form {
      margin-top: 1rem;
      padding-top: 1rem;
      border-top: 1px solid var(--bg-warm);
      display: grid;
      gap: 0.6rem;
    }

    #graph-container {
      width: 100%;
      height: 360px;
      background: radial-gradient(circle at center, #fffdf9 0%, #f6ede0 100%);
      border-radius: 14px;
      border: 1px solid var(--border-soft);
    }

    .graph-caption {
      margin-top: 0.65rem;
      font-size: 0.78rem;
      color: var(--text-muted);
    }

    .form-grid {
      display: grid;
      gap: 0.75rem;
    }

    .form-row-2 {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 0.75rem;
    }

    .btn-submit {
      width: 100%;
      padding: 0.75rem;
      border-radius: 10px;
      font-size: 0.9rem;
      margin-top: 0.25rem;
    }

    .toast {
      margin-top: 0.65rem;
      font-size: 0.83rem;
      color: var(--amber-deep);
      font-weight: 600;
      min-height: 1.2rem;
    }
  </style>
</head>
<body>

  <header>
    <div class="header-inner">
      <div class="brand">
        <div class="brand-emblem">M</div>
        <div class="brand-text">
          <h1>The Museum of Lost Things</h1>
          <p>Curated Digital Archive of Everyday Artifacts &amp; Human Memory</p>
        </div>
      </div>

      <div class="api-bar">
        <span class="status-dot" id="status-dot"></span>
        <label for="api-url">Archive API</label>
        <input type="text" id="api-url" value="https://museumoflostthings.onrender.com" />
        <button class="btn-sunny" type="button" onclick="connectAndLoad()">Connect</button>
      </div>
    </div>
  </header>

  <section class="hero-banner">
    <div class="hero-card">
      <div>
        <div class="hero-quote">“Every forgotten object once held someone’s entire world.”</div>
        <div class="hero-sub">Explore sunlit archival cards, photographs, shared memories, and Neo4j connections across eras.</div>
      </div>
      <div class="db-badges">
        <div class="db-pill">Catalog: <span>MongoDB Atlas</span></div>
        <div class="db-pill">Lineage: <span>Neo4j AuraDB</span></div>
      </div>
    </div>
  </section>

  <main>
    <div class="stack">
      <section class="panel">
        <div class="panel-header">
          <h2 class="panel-title">Gallery Collection</h2>
          <span class="panel-tag" id="exhibit-count">Loading archive...</span>
        </div>

        <div class="filters">
          <input type="text" id="search-input" placeholder="Search artifact title or story..." oninput="renderExhibits()" />
          <select id="category-filter" onchange="renderExhibits()">
            <option value="">All Categories</option>
          </select>
          <select id="era-filter" onchange="renderExhibits()">
            <option value="">All Eras</option>
          </select>
        </div>

        <div class="exhibits-grid" id="exhibits-grid"></div>
      </section>

      <section class="panel">
        <div class="panel-header">
          <h2 class="panel-title">Artifact Plaque &amp; Visitor Memories</h2>
          <span class="panel-tag">Archival Record</span>
        </div>

        <div class="detail-box" id="detail-box">
          <div class="detail-placeholder">
            Select any exhibit from the gallery above to inspect its photograph, story, Neo4j connections, and visitor memories.
          </div>
        </div>
      </section>
    </div>

    <div class="stack">
      <section class="panel">
        <div class="panel-header">
          <h2 class="panel-title">Constellation of Connections</h2>
          <div class="graph-controls">
            <button type="button" id="btn-mode-focused" class="btn-pill-soft active" onclick="setGraphMode('focused')">Focused View</button>
            <button type="button" id="btn-mode-all" class="btn-pill-soft" onclick="setGraphMode('all')">Full Graph</button>
          </div>
        </div>
        <div id="graph-container"></div>
        <div class="graph-caption" id="graph-caption">
          Select an exhibit to spotlight its direct Neo4j links, or switch to Full Graph to view every node.
        </div>
      </section>

      <section class="panel">
        <div class="panel-header">
          <h2 class="panel-title">Donate an Artifact</h2>
          <span class="panel-tag">MongoDB + Neo4j Sync</span>
        </div>

        <form class="form-grid" onsubmit="createExhibit(event)">
          <div class="form-row-2">
            <input type="text" id="new-id" placeholder="Artifact ID (e.g., ex108)" required />
            <input type="number" id="new-year" placeholder="Year (e.g., 1995)" required />
          </div>
          <input type="text" id="new-title" placeholder="Artifact Title (e.g., Polaroid 600 Camera)" required />
          <div class="form-row-2">
            <input type="text" id="new-category" placeholder="Category (e.g., Photography)" required />
            <input type="text" id="new-era" placeholder="Era (e.g., 1990s)" required />
          </div>
          <input type="text" id="new-image-url" placeholder="Photo URL (optional, e.g., https://.../photo.jpg)" />
          <div class="form-row-2">
            <input type="text" id="new-price" placeholder="Price (optional, e.g., ₹1,500)" />
            <input type="text" id="new-where-to-buy" placeholder="Shop / Where to buy (optional)" />
          </div>
          <label class="checkbox-row">
            <input type="checkbox" id="new-for-sale" />
            <span>Listed / Available to buy</span>
          </label>
          <textarea id="new-desc" rows="2" placeholder="Curator description of the object..." required></textarea>
          <div class="form-row-2">
            <input type="text" id="new-connect-id" placeholder="Link to ID (e.g., ex101)" />
            <select id="new-rel-type">
              <option value="SAME_ERA">SAME_ERA</option>
              <option value="INSPIRED_BY">INSPIRED_BY</option>
              <option value="REPLACED_BY">REPLACED_BY</option>
            </select>
          </div>
          <button type="submit" class="btn-sunny btn-submit">Catalog Artifact in Museum</button>
        </form>
        <div class="toast" id="create-status"></div>
      </section>
    </div>
  </main>

  <script>
    let allExhibits = [];
    let selectedExhibitId = null;
    let rawGraphData = { nodes: [], edges: [] };
    let graphMode = "focused";
    let network = null;

    function escapeXml(str) {
      return String(str || "")
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;");
    }

    function escapeAttr(str) {
      return String(str || "")
        .replace(/&/g, "&amp;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#39;");
    }

    function objectArtSvg(ex) {
      const title = escapeXml(ex.title || "Lost Artifact");
      const lower = (ex.title || "").toLowerCase();
      const category = (ex.category || "").toLowerCase();
      const era = escapeXml(ex.era || "");

      let propDrawing = `
        <rect x="195" y="38" width="90" height="112" rx="14" fill="#fffdf9" stroke="#c88428" stroke-width="3"/>
        <circle cx="240" cy="94" r="22" fill="#fde4c8" stroke="#c88428" stroke-width="2.5"/>
        <text x="240" y="102" text-anchor="middle" font-family="Georgia, serif" font-size="20" fill="#9e6112">✦</text>
      `;

      if (lower.includes("nokia") || lower.includes("3310") || category.includes("phone")) {
        propDrawing = `
          <rect x="206" y="32" width="68" height="124" rx="18" fill="#5b7fa6" stroke="#2c435c" stroke-width="3"/>
          <rect x="216" y="44" width="48" height="36" rx="4" fill="#c8dfb0" stroke="#2c435c" stroke-width="2"/>
          <circle cx="240" cy="93" r="6" fill="#e6ecf2"/>
          <circle cx="222" cy="111" r="4.5" fill="#e6ecf2"/>
          <circle cx="240" cy="111" r="4.5" fill="#e6ecf2"/>
          <circle cx="258" cy="111" r="4.5" fill="#e6ecf2"/>
          <circle cx="222" cy="127" r="4.5" fill="#e6ecf2"/>
          <circle cx="240" cy="127" r="4.5" fill="#e6ecf2"/>
          <circle cx="258" cy="127" r="4.5" fill="#e6ecf2"/>
        `;
      } else if (lower.includes("walkman") || lower.includes("ipod") || category.includes("audio")) {
        propDrawing = `
          <rect x="198" y="34" width="84" height="120" rx="12" fill="#f7efe2" stroke="#c88428" stroke-width="3"/>
          <rect x="210" y="46" width="60" height="40" rx="5" fill="#d9eef3" stroke="#7b9ea8" stroke-width="2"/>
          <circle cx="240" cy="118" r="22" fill="#ffffff" stroke="#c88428" stroke-width="2.5"/>
          <circle cx="240" cy="118" r="8" fill="#fff0d4" stroke="#c88428" stroke-width="2"/>
        `;
      } else if (lower.includes("floppy") || lower.includes("disk") || category.includes("storage")) {
        propDrawing = `
          <polygon points="196,36 268,36 284,52 284,154 196,154" fill="#4f6d8a" stroke="#2b3f52" stroke-width="3"/>
          <rect x="212" y="36" width="44" height="32" fill="#dce4ec" stroke="#2b3f52" stroke-width="2"/>
          <rect x="208" y="90" width="64" height="52" rx="4" fill="#fffdf9" stroke="#2b3f52" stroke-width="2"/>
          <line x1="216" y1="105" x2="264" y2="105" stroke="#c88428" stroke-width="2"/>
          <line x1="216" y1="120" x2="256" y2="120" stroke="#c88428" stroke-width="2"/>
        `;
      } else if (lower.includes("game boy") || category.includes("gaming")) {
        propDrawing = `
          <rect x="196" y="32" width="88" height="124" rx="12" fill="#9c78c9" stroke="#573d7a" stroke-width="3"/>
          <rect x="208" y="44" width="64" height="48" rx="4" fill="#c7d89e" stroke="#573d7a" stroke-width="2"/>
          <rect x="212" y="112" width="22" height="8" rx="2" fill="#3a2d4d"/>
          <rect x="219" y="105" width="8" height="22" rx="2" fill="#3a2d4d"/>
          <circle cx="256" cy="112" r="6" fill="#d95b66"/>
          <circle cx="270" cy="122" r="6" fill="#d95b66"/>
        `;
      } else if (lower.includes("tamagotchi") || category.includes("pet")) {
        propDrawing = `
          <ellipse cx="240" cy="94" rx="42" ry="54" fill="#f7b267" stroke="#b86b1b" stroke-width="3"/>
          <rect x="214" y="62" width="52" height="40" rx="8" fill="#e8f5e9" stroke="#b86b1b" stroke-width="2"/>
          <circle cx="231" cy="82" r="3" fill="#241d16"/>
          <circle cx="249" cy="82" r="3" fill="#241d16"/>
          <path d="M234 90 Q240 95 246 90" stroke="#241d16" stroke-width="2" fill="none"/>
          <circle cx="218" cy="132" r="5" fill="#fff4dc" stroke="#b86b1b" stroke-width="2"/>
          <circle cx="240" cy="136" r="5" fill="#fff4dc" stroke="#b86b1b" stroke-width="2"/>
          <circle cx="262" cy="132" r="5" fill="#fff4dc" stroke="#b86b1b" stroke-width="2"/>
        `;
      } else if (lower.includes("orkut") || category.includes("internet")) {
        propDrawing = `
          <circle cx="240" cy="92" r="46" fill="#f472b6" stroke="#9d174d" stroke-width="3"/>
          <circle cx="240" cy="92" r="24" fill="#fffdf9" stroke="#9d174d" stroke-width="2.5"/>
          <text x="240" y="100" text-anchor="middle" font-family="Georgia, serif" font-size="22" font-weight="bold" fill="#db2777">o</text>
        `;
      }

      const svg = `
        <svg xmlns="http://www.w3.org/2000/svg" width="480" height="240" viewBox="0 0 480 240">
          <defs>
            <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="#fff8e8"/>
              <stop offset="60%" stop-color="#fde8cf"/>
              <stop offset="100%" stop-color="#e5f4ed"/>
            </linearGradient>
          </defs>
          <rect width="480" height="240" fill="url(#bg)"/>
          ${propDrawing}
          <text x="240" y="186" text-anchor="middle" font-family="Georgia, serif" font-size="19" font-weight="bold" fill="#241d16">${title}</text>
          <text x="240" y="210" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#685d50">${era}</text>
        </svg>
      `.trim();

      return "data:image/svg+xml;charset=UTF-8," + encodeURIComponent(svg);
    }

    function getExhibitImage(ex) {
      if (ex && typeof ex.image_url === "string" && ex.image_url.trim()) {
        return ex.image_url.trim();
      }
      return objectArtSvg(ex || {});
    }

    function getApiBase() {
      return document.getElementById("api-url").value.trim().replace(/\/+$/, "");
    }

    async function connectAndLoad() {
      const dot = document.getElementById("status-dot");
      dot.style.background = "#f59e0b";
      dot.style.boxShadow = "0 0 8px rgba(245, 158, 11, 0.7)";
      try {
        await Promise.all([loadExhibits(), fetchAndRenderGraph()]);
        dot.style.background = "#22c55e";
        dot.style.boxShadow = "0 0 8px rgba(34, 197, 94, 0.7)";
      } catch (err) {
        dot.style.background = "#ef4444";
        dot.style.boxShadow = "0 0 8px rgba(239, 68, 68, 0.7)";
        document.getElementById("exhibit-count").textContent = "Connection error";
        console.error(err);
      }
    }

    async function loadExhibits() {
      const res = await fetch(`${getApiBase()}/exhibits`);
      if (!res.ok) throw new Error("Failed to fetch exhibits");
      allExhibits = await res.json();
      populateFilters();
      renderExhibits();
    }

    function populateFilters() {
      const catSelect = document.getElementById("category-filter");
      const eraSelect = document.getElementById("era-filter");
      const currentCat = catSelect.value;
      const currentEra = eraSelect.value;

      const categories = [...new Set(allExhibits.map(e => e.category).filter(Boolean))].sort();
      const eras = [...new Set(allExhibits.map(e => e.era).filter(Boolean))].sort();

      catSelect.innerHTML = `<option value="">All Categories</option>` +
        categories.map(c => `<option value="${escapeAttr(c)}">${escapeXml(c)}</option>`).join("");
      eraSelect.innerHTML = `<option value="">All Eras</option>` +
        eras.map(e => `<option value="${escapeAttr(e)}">${escapeXml(e)}</option>`).join("");

      catSelect.value = currentCat;
      eraSelect.value = currentEra;
    }

    function renderExhibits() {
      const q = document.getElementById("search-input").value.toLowerCase().trim();
      const cat = document.getElementById("category-filter").value;
      const era = document.getElementById("era-filter").value;

      const filtered = allExhibits.filter(ex => {
        const matchQ = !q ||
          (ex.title && ex.title.toLowerCase().includes(q)) ||
          (ex.description && ex.description.toLowerCase().includes(q)) ||
          (ex.category && ex.category.toLowerCase().includes(q)) ||
          (ex.era && ex.era.toLowerCase().includes(q)) ||
          (ex.where_to_buy && ex.where_to_buy.toLowerCase().includes(q));
        const matchCat = !cat || ex.category === cat;
        const matchEra = !era || ex.era === era;
        return matchQ && matchCat && matchEra;
      });

      document.getElementById("exhibit-count").textContent = `${filtered.length} Artifact${filtered.length === 1 ? "" : "s"}`;

      const grid = document.getElementById("exhibits-grid");
      if (!filtered.length) {
        grid.innerHTML = `<div class="detail-placeholder">No matching artifacts found.</div>`;
        return;
      }

      grid.innerHTML = filtered.map(ex => {
        const id = String(ex.id || ex.exhibit_id || "");
        const isActive = id === selectedExhibitId ? "active" : "";
        const imgSrc = escapeAttr(getExhibitImage(ex));
        const artSrc = escapeAttr(objectArtSvg(ex));
        const saleBadge = ex.is_for_sale ? `<span class="badge badge-sale">For Sale</span>` : "";
        const priceLine = ex.price
          ? `<div class="card-price">Price: ${escapeXml(ex.price)}</div>`
          : "";

        return `
          <div class="exhibit-card ${isActive}" onclick="selectExhibit('${escapeAttr(id)}')">
            <img class="card-thumb" src="${imgSrc}" alt="${escapeAttr(ex.title)}" onerror="this.onerror=null;this.src='${artSrc}';" />
            <div class="card-body">
              <div>
                <div class="exhibit-id">${escapeXml(id)} • ${escapeXml(ex.year || "")}</div>
                <div class="exhibit-title">${escapeXml(ex.title)}</div>
              </div>
              <div>
                <div class="exhibit-meta">
                  <span class="badge">${escapeXml(ex.category)}</span>
                  <span>${escapeXml(ex.era)}</span>
                  ${saleBadge}
                </div>
                ${priceLine}
              </div>
            </div>
          </div>
        `;
      }).join("");
    }

    function setGraphMode(mode) {
      graphMode = mode;
      document.getElementById("btn-mode-focused").classList.toggle("active", mode === "focused");
      document.getElementById("btn-mode-all").classList.toggle("active", mode === "all");
      renderGraph();
    }

    async function selectExhibit(id) {
      selectedExhibitId = id;
      renderExhibits();
      renderGraph();

      const box = document.getElementById("detail-box");
      box.innerHTML = `<div class="detail-placeholder">Retrieving archival plaque...</div>`;

      try {
        const res = await fetch(`${getApiBase()}/exhibits/${encodeURIComponent(id)}`);
        if (!res.ok) throw new Error("Failed to fetch exhibit detail");
        const data = await res.json();
        const ex = data.exhibit || data;
        const exhibitId = String(ex.id || id);
        const connections = ex.connections || data.connections || [];
        const memories = ex.memories || [];

        const imgSrc = escapeAttr(getExhibitImage(ex));
        const artSrc = escapeAttr(objectArtSvg(ex));

        const hasMarketInfo = Boolean(ex.is_for_sale || ex.price || ex.where_to_buy);
        const marketHtml = hasMarketInfo
          ? `
            <div class="market-box">
              <div class="sub-heading" style="margin-bottom:0.25rem;">Collector &amp; Shop Availability</div>
              <div class="market-line"><strong>Status:</strong> ${ex.is_for_sale ? "Available for Sale" : "Archive / Reference Only"}</div>
              ${ex.price ? `<div class="market-line"><strong>Price:</strong> ${escapeXml(ex.price)}</div>` : ""}
              ${ex.where_to_buy ? `<div class="market-line"><strong>Where to Buy / Shop:</strong> ${escapeXml(ex.where_to_buy)}</div>` : ""}
            </div>
          `
          : "";

        const connHtml = connections.length
          ? connections.map(c => {
              const label = `${c.rel || c.relationship || "LINKED"} → ${c.target_title || c.target_id}`;
              return `<span class="conn-chip">${escapeXml(label)}</span>`;
            }).join("")
          : `<span style="color:var(--text-soft);font-size:0.82rem;">No graph links recorded yet.</span>`;

        const memHtml = memories.length
          ? memories.map(m => {
              const author = m.user || m.visitor_name || "Anonymous Visitor";
              const text = typeof m === "string" ? m : (m.text || m.story || "");
              const dateStr = m.date ? ` • ${m.date}` : "";
              return `
                <div class="memory-item">
                  <div class="memory-author">${escapeXml(author)}${escapeXml(dateStr)}</div>
                  <div>${escapeXml(text)}</div>
                </div>
              `;
            }).join("")
          : `<div style="color:var(--text-soft);font-size:0.84rem;margin-bottom:0.5rem;">Be the first visitor to leave a memory for this artifact.</div>`;

        box.innerHTML = `
          <img class="detail-photo" src="${imgSrc}" alt="${escapeAttr(ex.title)}" onerror="this.onerror=null;this.src='${artSrc}';" />
          <div class="detail-header">
            <div>
              <div class="exhibit-id">${escapeXml(exhibitId)} • ${escapeXml(ex.era)} (${escapeXml(ex.year)})</div>
              <h3>${escapeXml(ex.title)}</h3>
            </div>
            <div class="detail-actions">
              <span class="badge">${escapeXml(ex.category)}</span>
              <button type="button" class="btn-delete" onclick="deleteExhibit('${escapeAttr(exhibitId)}')">Delete</button>
            </div>
          </div>
          <p class="detail-desc">${escapeXml(ex.description)}</p>
          ${marketHtml}

          <div class="sub-heading">Neo4j Lineage &amp; Connections</div>
          <div class="connections-list">${connHtml}</div>

          <div class="sub-heading">Visitor Memories (${memories.length})</div>
          ${memHtml}

          <form class="memory-form" onsubmit="addMemory(event, '${escapeAttr(exhibitId)}')">
            <input type="text" id="mem-author" placeholder="Your name (e.g., Keerthi)" required />
            <input type="text" id="mem-text" placeholder="Share a personal memory of this object..." required />
            <button type="submit" class="btn-sunny">Leave a Memory</button>
          </form>
        `;
      } catch (err) {
        box.innerHTML = `<div class="detail-placeholder">Could not load exhibit details.</div>`;
        console.error(err);
      }
    }

    async function deleteExhibit(id) {
      if (!confirm(`Delete artifact "${id}" permanently?`)) return;
      const res = await fetch(`${getApiBase()}/exhibits/${encodeURIComponent(id)}`, {
        method: "DELETE"
      });
      if (res.ok) {
        selectedExhibitId = null;
        document.getElementById("detail-box").innerHTML =
          `<div class="detail-placeholder">Artifact deleted. Select another exhibit from the gallery.</div>`;
        await connectAndLoad();
      } else {
        alert("Could not delete artifact.");
      }
    }

    async function addMemory(event, id) {
      event.preventDefault();
      const author = document.getElementById("mem-author").value.trim();
      const text = document.getElementById("mem-text").value.trim();
      if (!author || !text) return;

      const res = await fetch(`${getApiBase()}/exhibits/${encodeURIComponent(id)}/memories`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ user: author, text: text })
      });
      if (res.ok) {
        await selectExhibit(id);
      }
    }

    async function fetchAndRenderGraph() {
      const res = await fetch(`${getApiBase()}/graph`);
      if (!res.ok) throw new Error("Failed to fetch graph");
      rawGraphData = await res.json();
      renderGraph();
    }

    function renderGraph() {
      const allNodes = rawGraphData.nodes || [];
      const allEdges = rawGraphData.edges || [];
      const caption = document.getElementById("graph-caption");

      let visibleNodes = allNodes;
      let visibleEdges = allEdges;
      const neighborIds = new Set();

      if (selectedExhibitId) {
        neighborIds.add(selectedExhibitId);
        allEdges.forEach(e => {
          if (e.from === selectedExhibitId) neighborIds.add(e.to);
          if (e.to === selectedExhibitId) neighborIds.add(e.from);
        });
      }

      if (graphMode === "focused" && selectedExhibitId) {
        visibleNodes = allNodes.filter(n => neighborIds.has(n.id));
        visibleEdges = allEdges.filter(e => e.from === selectedExhibitId || e.to === selectedExhibitId);
        const selectedLabel = (allNodes.find(n => n.id === selectedExhibitId) || {}).label || selectedExhibitId;
        caption.textContent = `Showing ${visibleNodes.length} node(s) connected to "${selectedLabel}". Click "Full Graph" to see all exhibits.`;
      } else if (selectedExhibitId) {
        const selectedLabel = (allNodes.find(n => n.id === selectedExhibitId) || {}).label || selectedExhibitId;
        caption.textContent = `Spotlighted "${selectedLabel}" and its direct connections across the full museum graph.`;
      } else {
        caption.textContent = `Showing all ${allNodes.length} museum nodes. Click any card or node to focus its connections.`;
      }

      const nodes = new vis.DataSet(visibleNodes.map(n => {
        const isSelected = n.id === selectedExhibitId;
        const isNeighbor = neighborIds.has(n.id);
        const dimmed = selectedExhibitId && !isSelected && !isNeighbor;

        return {
          id: n.id,
          label: n.label || n.title || n.id,
          color: isSelected
            ? { background: "#e39b34", border: "#7c4908", highlight: { background: "#e39b34", border: "#7c4908" } }
            : isNeighbor && selectedExhibitId
              ? { background: "#e7f5ef", border: "#4f8f7b", highlight: { background: "#cdebe0", border: "#2f6b58" } }
              : { background: dimmed ? "#f8f4ed" : "#fff4dc", border: dimmed ? "#dfd4c3" : "#c88428", highlight: { background: "#e39b34", border: "#7c4908" } },
          font: {
            color: dimmed ? "#9e9284" : "#241d16",
            face: "Inter",
            size: isSelected ? 14 : 13,
            bold: true
          },
          shape: "box",
          margin: 10,
          borderWidth: isSelected ? 2.5 : 1.5
        };
      }));

      const edges = new vis.DataSet(visibleEdges.map(e => {
        const touchesSelected = selectedExhibitId && (e.from === selectedExhibitId || e.to === selectedExhibitId);
        return {
          from: e.from,
          to: e.to,
          label: e.label || e.type || "",
          arrows: "to",
          width: touchesSelected ? 2.4 : 1.4,
          color: touchesSelected ? { color: "#9e6112", highlight: "#7c4908" } : { color: "#d4a668", highlight: "#9e6112" },
          font: { color: touchesSelected ? "#241d16" : "#685d50", size: 10, strokeWidth: 0, align: "middle" }
        };
      }));

      const container = document.getElementById("graph-container");
      network = new vis.Network(container, { nodes, edges }, {
        physics: {
          stabilization: true,
          barnesHut: { gravitationalConstant: -2600, springLength: 135 }
        },
        interaction: { hover: true }
      });

      network.on("click", params => {
        if (params.nodes.length > 0) {
          selectExhibit(params.nodes[0]);
        }
      });
    }

    async function createExhibit(event) {
      event.preventDefault();
      const status = document.getElementById("create-status");
      status.textContent = "Cataloging in MongoDB & linking in Neo4j...";

      const idVal = document.getElementById("new-id").value.trim();
      const relTarget = document.getElementById("new-connect-id").value.trim();
      const imgUrl = document.getElementById("new-image-url").value.trim();
      const priceVal = document.getElementById("new-price").value.trim();
      const whereToBuyVal = document.getElementById("new-where-to-buy").value.trim();
      const isForSaleVal = document.getElementById("new-for-sale").checked;

      const payload = {
        id: idVal,
        title: document.getElementById("new-title").value.trim(),
        category: document.getElementById("new-category").value.trim(),
        era: document.getElementById("new-era").value.trim(),
        year: parseInt(document.getElementById("new-year").value, 10),
        description: document.getElementById("new-desc").value.trim(),
        image_url: imgUrl || null,
        is_for_sale: isForSaleVal,
        price: priceVal || null,
        where_to_buy: whereToBuyVal || null,
        related_to: relTarget || null,
        relationship_type: relTarget ? document.getElementById("new-rel-type").value : null
      };

      try {
        const res = await fetch(`${getApiBase()}/exhibits`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(payload)
        });
        if (!res.ok) throw new Error("Failed to create exhibit");
        status.textContent = `✓ "${payload.title}" added to the gallery!`;
        event.target.reset();
        document.getElementById("new-rel-type").value = "SAME_ERA";
        await connectAndLoad();
      } catch (err) {
        status.textContent = "Error adding exhibit. Check that the ID is unique and try again.";
      }
    }

    window.addEventListener("DOMContentLoaded", connectAndLoad);
  </script>
</body>
</html>
