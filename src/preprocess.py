import re

STOPWORDS = {
    "a", "an", "the",
    "is", "are", "was", "were",
    "in", "on", "at",
    "of", "to", "for",
    "and", "or", "but",
    "with", "by"
}


def tokenize(text):
    """
    Convert text into lowercase word tokens.
    """
    text = text.lower()
    return re.findall(r"\b[a-z]+\b", text)


def remove_stopwords(tokens):
    """
    Remove common words that add little meaning.
    """
    return [
        token
        for token in tokens
        if token not in STOPWORDS
    ]


def preprocess(text):
    """
    Complete preprocessing pipeline.
    """
    tokens = tokenize(text)
    tokens = remove_stopwords(tokens)
    return tokens