import math


def compute_idf(term, index, total_docs):

    df = len(index.get(term, {}))

    if df == 0:
        return 0

    return math.log((total_docs + 1) / (df + 1)) + 1


def rank_documents(query_terms, index, total_docs):

    scores = {}

    for term in query_terms:

        postings = index.get(term, {})

        idf = compute_idf(
            term,
            index,
            total_docs
        )

        for doc_id, tf in postings.items():

            score = tf * idf

            scores[doc_id] = (
                scores.get(doc_id, 0)
                + score
            )

    return sorted(
        scores.items(),
        key=lambda x: x[1],
        reverse=True
    )