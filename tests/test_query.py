from src.query_processor import (
    search_term,
    boolean_search
)


def test_search_term():

    index = {
    "machine": {
        "doc1": 1,
        "doc2": 1
    },
    "graphics": {
        "doc3": 1
    }
}
    assert search_term("machine", index) == {"doc1", "doc2"}


def test_boolean_and():

    index = {
    "machine": {
        "doc1": 1,
        "doc2": 1
    },
    "learning": {
        "doc2": 1
    }
}

    assert boolean_search(
        "machine AND learning",
        index
    ) == {"doc2"}


def test_boolean_or():

    index = {
    "machine": {
        "doc1": 1,
        "doc2": 1
    },
    "graphics": {
        "doc3": 1
    }
}

    assert boolean_search(
        "machine OR graphics",
        index
    ) == {"doc1", "doc2", "doc3"}

def test_boolean_not():

    index = {
    "machine": {
        "doc1": 1,
        "doc2": 1
    },
    "graphics": {
        "doc3": 1
    }
}

    assert boolean_search(
        "machine NOT graphics",
        index
    ) == {"doc1", "doc2"}