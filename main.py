from src.storage import load_documents
from src.indexer import build_index
from src.query_processor import (
    search_term,
    boolean_search
)
from src.ranker import rank_documents
from src.preprocess import preprocess


docs = load_documents("data/documents")

index = build_index(docs)

total_docs = len(docs)

print("SearchLite")
print("Type 'exit' to quit.\n")

while True:

    query = input("SearchLite > ")

    if query.lower() == "exit":
        break

    if any(op in query.upper() for op in [" AND ", " OR ", " NOT "]):
        results = boolean_search(query, index)

        print("\nResults:")
        for doc in sorted(results):
            print(doc)

    else:

        query_terms = preprocess(query)

        ranked_results = rank_documents(
            query_terms,
            index,
            total_docs
        )

        print("\nResults:")

        for doc, score in ranked_results:
            print(f"{doc}  ({score:.4f})")

    print()