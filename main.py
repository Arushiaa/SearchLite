from src.storage import load_documents
from src.indexer import build_index
from src.query_processor import (
    search_term,
    boolean_search
)

docs = load_documents("data/documents")
index = build_index(docs)

print("SearchLite")
print("Type 'exit' to quit.\n")

while True:

    query = input("SearchLite > ")

    if query.lower() == "exit":
        break

    if " " in query:
        results = boolean_search(query, index)
    else:
        results = search_term(query, index)

    if results:
        for doc in sorted(results):
            print(doc)
    else:
        print("No documents found.")

    print()