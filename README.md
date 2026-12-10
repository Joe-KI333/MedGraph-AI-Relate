# MedGraph AI

A small medical knowledge graph explorer I built for the **Neo4j Relate Hackathon**.

Medical imaging information makes more sense when you can follow the connections. MedGraph AI links fictional imaging cases to anatomy, findings, and their source, so you can see *why* a case is connected to a particular observation.

## How Relate fits in

The app uses [Relate](https://relatedb.ai/) as an embedded graph database—no Neo4j server or AI API key needed. Python writes and queries the graph with Cypher.

- **Storage:** a persistent, single-file graph at `data/medgraph.rl`
- **Why single-file:** easy to run locally and inspect or share
- **Relationships:** `Case → EXAMINES → Anatomy`, `Case → REPORTS → Finding`, `Anatomy → HAS_EDUCATIONAL_EXAMPLE → Finding`, and `Case → DERIVED_FROM → Source`

## Run locally

Requires Python with a supported `relate-db` wheel.

```bash
python -m venv .venv
# Activate: Windows .venv\Scripts\activate | macOS/Linux source .venv/bin/activate
python -m pip install -r requirements.txt
python graph.py
streamlit run app.py
```

Open the local URL Streamlit prints. Pick a case to view its explanation and related records. You can also inspect the stored graph with the Relate CLI:

```bash
relate -d ./data/medgraph.rl "MATCH (c:Case)-[:EXAMINES]->(a:Anatomy) RETURN c.id, a.name"
```

The repository includes `data/medgraph.rl`. Running `python graph.py` also seeds the fictional example cases.

**Note:** This is an educational prototype using synthetic data, not a diagnostic tool. The initial code and documentation were developed with assistance from ChatGPT.
