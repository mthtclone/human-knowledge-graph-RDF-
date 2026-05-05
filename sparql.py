from rdflib import Graph

g = Graph()
g.parse("human.ttl", format="turtle")

def run_query(q: str):
    results = g.query(q)
    for row in results:
        print(*row)

query_abilities = """
SELECT ?p ?o WHERE {
  ex:Human ?p ?o .
}
"""

print("Human")
run_query(query_abilities)