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