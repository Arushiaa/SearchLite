def search_term(term, index):
    """
    Return all documents containing a term.
    """

    return index.get(term.lower(), set())