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