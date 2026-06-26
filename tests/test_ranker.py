# tests/test_ranker.py

from src.ranker import rank_documents


def test_rank_documents():

    index = {
        "machine": {
            "doc1": 1,
            "doc2": 3
        }
    }

    results = rank_documents(
        ["machine"],
        index,
        3
    )

    assert results[0][0] == "doc2"