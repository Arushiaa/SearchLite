from collections import defaultdict
from src.preprocess import preprocess


def build_index(documents):

    inverted_index = defaultdict(dict)

    for doc_id, text in documents.items():

        tokens = preprocess(text)

        for token in tokens:

            if doc_id not in inverted_index[token]:
                inverted_index[token][doc_id] = 0

            inverted_index[token][doc_id] += 1

    return dict(inverted_index)

def build_positional_index(documents):

    positional_index = defaultdict(
        lambda: defaultdict(list)
    )

    for doc_id, text in documents.items():

        tokens = preprocess(text)

        for position, token in enumerate(tokens):

            positional_index[token][doc_id].append(
                position
            )

    return {
        term: dict(postings)
        for term, postings in positional_index.items()
    }