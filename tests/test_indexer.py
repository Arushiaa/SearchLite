from src.indexer import build_index


def test_build_index():

    docs = {
        "doc1": "Machine learning is fun",
        "doc2": "Deep learning uses neural networks",
        "doc3": "Machine vision and graphics"
    }

    index = build_index(docs)

    assert index["machine"] == {"doc1", "doc3"}
    assert index["learning"] == {"doc1", "doc2"}
    assert index["deep"] == {"doc2"}