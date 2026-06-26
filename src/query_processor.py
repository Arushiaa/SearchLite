def search_term(term, index):

    postings = index.get(term.lower(), {})

    return set(postings.keys())


def boolean_search(query, index):

    tokens = query.split()

    if len(tokens) != 3:
        return None

    term1 = tokens[0].lower()
    operator = tokens[1].upper()
    term2 = tokens[2].lower()

    docs1 = set(index.get(term1, {}).keys())
    docs2 = set(index.get(term2, {}).keys())

    if operator == "AND":
        return docs1 & docs2

    if operator == "OR":
        return docs1 | docs2

    if operator == "NOT":
        return docs1 - docs2

    return None

def phrase_search(phrase, positional_index):

    terms = phrase.lower().split()

    if len(terms) != 2:
        return set()

    term1, term2 = terms

    if (
        term1 not in positional_index
        or term2 not in positional_index
    ):
        return set()

    result = set()

    docs1 = positional_index[term1]
    docs2 = positional_index[term2]

    common_docs = (
        set(docs1.keys())
        & set(docs2.keys())
    )

    for doc in common_docs:

        positions1 = docs1[doc]
        positions2 = docs2[doc]

        for pos in positions1:

            if pos + 1 in positions2:
                result.add(doc)
                break

    return result