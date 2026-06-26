from src.indexer import build_index


def test_build_index():

    docs = {
        "doc1": "Machine learning is fun",
        "doc2": "Deep learning uses neural networks",
        "doc3": "Machine vision and graphics"
    }

    index = build_index(docs)
    assert index["machine"] == {
        "doc1": 1,
        "doc3": 1
    }

    assert index["learning"] == {
        "doc1": 1,
        "doc2": 1
    }

    assert index["deep"] == {
        "doc2": 1
    }