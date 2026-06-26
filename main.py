import time
from src.storage import load_documents
from src.indexer import (build_index, build_positional_index)
from src.query_processor import (
    search_term,
    boolean_search,
    phrase_search
)
from src.ranker import rank_documents
from src.preprocess import preprocess


docs = load_documents("data/documents")

index = build_index(docs)

positional_index = build_positional_index(docs)

total_docs = len(docs)

print("SearchLite")
print("Type 'exit' to quit.\n")

print(f"Documents Indexed: {len(docs)}")
print(f"Vocabulary Size : {len(index)}")

while True:

    query = input("SearchLite > ")

    start = time.perf_counter()

    # search logic

    end = time.perf_counter()

    if query.lower() == "exit":
        break
        
    # Phrase Search
    if query.startswith('"') and query.endswith('"'):

        phrase = query[1:-1]

        results = phrase_search(
            phrase,
            positional_index
        )

        if not results:
            print("No documents found.")

        print("\nResults:")

        for doc in sorted(results):
            print(doc)

    # Boolean Search
    elif any(
        op in query.upper()
        for op in [" AND ", " OR ", " NOT "]
    ):

        results = boolean_search(
            query,
            index
        )
        
        print("\nResults:")

        if not results:
            print("No documents found.")

        for doc in sorted(results):
            print(doc)

    # TF-IDF Search
    else:

        query_terms = preprocess(query)

        ranked_results = rank_documents(
            query_terms,
            index,
            total_docs
        )

        print("\nResults:")

        if not ranked_results:
            print("No documents found.")

        for doc, score in ranked_results:
            print(f"{doc} ({score:.4f})")

    print(f"Query Time: {end - start:.6f} s")

    print()