# MedGraph AI — Explainable Anatomy Knowledge Graph

**A local-first, graph-powered educational medical-imaging case explorer using Relate by Neo4j.**

> Synthetic demonstration only. Not a medical device or a diagnostic tool. No patient data is included.

## Use case

Medical-image learning resources can be fragmented. MedGraph AI makes educational example cases navigable through explicit relationships between **Case**, **Anatomy**, **Finding**, and **Source** nodes. It lets a reviewer see exactly why a case links to an anatomical structure and imaging observation instead of receiving an unsupported AI answer.

## How it uses Relate — and why

- **Mode:** single-file persistent graph, `data/medgraph.rl` (created locally after running the seed script).
- **Why:** the same graph can be opened by Python/Relate without a database server, and the `.rl` store can be copied and inspected.
- **Graph model:** `(Case)-[:EXAMINES]->(Anatomy)`, `(Case)-[:REPORTS]->(Finding)`, `(Anatomy)-[:HAS_EDUCATIONAL_EXAMPLE]->(Finding)`, `(Case)-[:DERIVED_FROM]->(Source)`.
- **Actual integration:** the app imports `relate`, creates a store with `relate.connect()`, writes graph nodes and edges with parameterized Cypher and reads the same graph using Cypher. No mock graph or substitute SQLite engine.
- **Design:** everything works without an LLM key or remote Neo4j instance.

## Setup and run

Requires Python and a platform supported by the `relate-db` Python wheel. From the repository root:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python graph.py
streamlit run app.py
```

Open the URL shown by Streamlit (normally http://localhost:8501). Select a case, inspect its explanation chain, and view the Cypher-backed table.

## First result (without the UI)

```bash
python graph.py
```

Each line printed is one row from a Relate Cypher query.

## Where the data lives

**`data/medgraph.rl`** — persistent Relate single-file graph, created by `python graph.py`.

If the `.rl` file is not committed, run `python graph.py` to regenerate it from the versioned synthetic dataset in `graph.py`. **For the final hackathon submission, commit a generated `.rl` store** so judges can inspect it immediately.

## Inspect with the Relate CLI

After installing the official CLI, run:

```bash
relate -d ./data/medgraph.rl "MATCH (c:Case)-[:EXAMINES]->(a:Anatomy) RETURN c.id AS id, a.name AS anatomy ORDER BY id"
```

## Project scope and limitations

Data are fictional, authored specifically for this project. Clinical labels are generic examples, not evidence of disease or a validated model. No DICOM, detection model, medical record, embeddings, or LLM is used by this MVP. No personal health information is collected. Future work may add an image-import pipeline and attributable reference documents.

## AI-assisted development disclosure

Initial project scaffold, documentation, and example queries were prepared with ChatGPT. Authors should review, test, and disclose significant AI assistance in their Devpost entry.

## Hackathon submission

- [ ] Install dependencies and verify CLI / Streamlit output on a supported computer
- [ ] Commit the generated `data/medgraph.rl` file
- [ ] Add a public GitHub repo, with topics `relate` and `relate-neo4j-hackathon`
- [ ] Record a 1–2 minute accessible demo video
- [ ] Submit public GitHub URL, description, and video on Devpost before the deadline

Built with [Relate](https://relatedb.ai/) · [Relate GitHub](https://github.com/relatedb/relate)
