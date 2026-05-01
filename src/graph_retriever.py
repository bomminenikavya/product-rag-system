from neo4j import GraphDatabase
from src.config import NEO4J_URI,NEO4J_USER,NEO4J_PASSWORD
class GraphRetriever:
    def __init__(self):
        self.driver=GraphDatabase.driver(NEO4J_URI,auth=(NEO4J_USER,NEO4J_PASSWORD))
    def query_graph(self,q):
        with self.driver.session() as s:
            res=s.run("MATCH (p:Product)-[r]->(x) WHERE toLower(p.name) CONTAINS toLower($q) RETURN p.name,type(r),x.name LIMIT 5",q=q)
            return [f"{r['p.name']} {r['type(r)']} {r['x.name']}" for r in res]
