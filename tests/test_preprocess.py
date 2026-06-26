from src.preprocess import preprocess


def test_preprocess():
    text = "The Cat is running in the Garden"

    expected = [
        "cat",
        "running",
        "garden"
    ]

    assert preprocess(text) == expected