from src.query_processor import search_term


def test_search_term():

    index = {
        "machine": {"doc1", "doc2"},
        "graphics": {"doc3"}
    }

    assert search_term("machine", index) == {"doc1", "doc2"}
    assert search_term("graphics", index) == {"doc3"}
    assert search_term("banana", index) == set()