"""Relate-backed synthetic educational anatomy graph."""
from pathlib import Path
import relate

STORE = Path(__file__).resolve().parent / 'data' / 'medgraph.rl'

def connect(path=STORE):
    return relate.connect(str(path))

def seed(db):
    # Case labels and associations are fictional teaching examples, not clinical decision rules.
    statements = [
      ("MERGE (a:Anatomy {name:$name}) SET a.system=$system", [
        {'name':'Brain','system':'Nervous'}, {'name':'Lung','system':'Respiratory'},
        {'name':'Liver','system':'Digestive'}, {'name':'Kidney','system':'Urinary'},
        {'name':'Heart','system':'Cardiovascular'}]),
      ("MERGE (f:Finding {name:$name}) SET f.description=$description", [
        {'name':'Focal lesion','description':'Localized imaging observation'},
        {'name':'Diffuse signal change','description':'Widespread imaging signal observation'},
        {'name':'Fluid accumulation','description':'Fluid-related imaging observation'},
        {'name':'Structural asymmetry','description':'Difference in paired or nearby structures'}]),
      ("MERGE (c:Case {id:$id}) SET c.title=$title, c.summary=$summary", [
        {'id':'DEMO-101','title':'Brain MRI learning case','summary':'Synthetic case featuring a localized observation.'},
        {'id':'DEMO-102','title':'Lung CT learning case','summary':'Synthetic case featuring fluid-related observation.'},
        {'id':'DEMO-103','title':'Kidney imaging learning case','summary':'Synthetic case featuring asymmetry.'},
        {'id':'DEMO-104','title':'Liver MRI learning case','summary':'Synthetic case featuring widespread signal change.'}]),
      ("MERGE (s:Source {id:$id}) SET s.title=$title", [
        {'id':'SYNTHETIC-EDU','title':'Original fictional educational demonstration data'}]),
    ]
    for query, records in statements:
        for record in records: db.execute(query, record)
    edges = [
      ('DEMO-101','Brain','Focal lesion'),('DEMO-102','Lung','Fluid accumulation'),
      ('DEMO-103','Kidney','Structural asymmetry'),('DEMO-104','Liver','Diffuse signal change'),
    ]
    for case, anatomy, finding in edges:
        db.execute("MATCH (c:Case {id:$case}), (a:Anatomy {name:$anatomy}) MERGE (c)-[:EXAMINES]->(a)", {'case':case,'anatomy':anatomy})
        db.execute("MATCH (c:Case {id:$case}), (f:Finding {name:$finding}) MERGE (c)-[:REPORTS]->(f)", {'case':case,'finding':finding})
        db.execute("MATCH (a:Anatomy {name:$anatomy}), (f:Finding {name:$finding}) MERGE (a)-[:HAS_EDUCATIONAL_EXAMPLE]->(f)", {'anatomy':anatomy,'finding':finding})
        db.execute("MATCH (c:Case {id:$case}), (s:Source {id:'SYNTHETIC-EDU'}) MERGE (c)-[:DERIVED_FROM]->(s)", {'case':case})

def cases(db):
    return list(db.execute("MATCH (c:Case)-[:EXAMINES]->(a:Anatomy) MATCH (c)-[:REPORTS]->(f:Finding) RETURN c.id AS id, c.title AS title, a.name AS anatomy, f.name AS finding ORDER BY id"))

def explain(db, case_id):
    return list(db.execute("MATCH (c:Case {id:$id})-[:EXAMINES]->(a:Anatomy) MATCH (c)-[:REPORTS]->(f:Finding) MATCH (c)-[:DERIVED_FROM]->(s:Source) RETURN c.id AS case_id, c.summary AS summary, a.name AS anatomy, a.system AS system, f.name AS finding, f.description AS description, s.title AS provenance", {'id':case_id}))

def related(db, case_id):
    return list(db.execute("MATCH (target:Case {id:$id})-[:EXAMINES]->(a:Anatomy)-[:HAS_EDUCATIONAL_EXAMPLE]->(f:Finding)<-[:REPORTS]-(other:Case) WHERE other.id <> target.id RETURN DISTINCT other.id AS id, other.title AS title, a.name AS shared_anatomy, f.name AS shared_finding LIMIT 10", {'id':case_id}))

if __name__ == '__main__':
    db = connect(); seed(db)
    for row in cases(db): print(row)
