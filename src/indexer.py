from collections import defaultdict
from src.preprocess import preprocess


def build_index(documents):
    """
    Build an inverted index:
    term -> set(doc_ids)
    """

    inverted_index = defaultdict(set)

    for doc_id, text in documents.items():

        tokens = preprocess(text)

        for token in tokens:
            inverted_index[token].add(doc_id)

    return dict(inverted_index)