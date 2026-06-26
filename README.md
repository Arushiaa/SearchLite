# SearchLite

SearchLite is a lightweight document retrieval engine built in Python that supports keyword search, Boolean retrieval, phrase matching, and TF-IDF based ranking over collections of text documents.

The project demonstrates the core concepts behind modern search systems, including inverted indexing, positional indexing, information retrieval, and relevance ranking.

---
## Demo

![SearchLite Demo](assets/demo.png)

## Features

* Inverted Index Construction for efficient document retrieval
* Positional Indexing for phrase queries
* Text Preprocessing

  * Tokenization
  * Case Normalization
  * Stopword Removal
* Keyword Search
* Boolean Search

  * AND
  * OR
  * NOT
* Phrase Search
* TF-IDF Based Document Ranking
* Command Line Interface (CLI)
* Unit Testing with Pytest

---

## Project Structure

```text
SearchLite/
│
├── data/
│   └── documents/
│
├── saved_index/
│
├── src/
│   ├── preprocess.py
│   ├── indexer.py
│   ├── query_processor.py
│   ├── ranker.py
│   └── storage.py
│
├── tests/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## How It Works

### 1. Document Preprocessing

Documents are processed through a preprocessing pipeline:

* Convert text to lowercase
* Tokenize into words
* Remove stopwords

Example:

Input:

```text
The Machine Learning System is Running
```

Output:

```text
machine learning system running
```

---

### 2. Inverted Index

SearchLite builds an inverted index mapping terms to the documents that contain them.

Example:

```python
{
    "machine": {
        "doc1.txt": 2,
        "doc2.txt": 1
    },

    "learning": {
        "doc1.txt": 1,
        "doc2.txt": 3
    }
}
```

---

### 3. Positional Index

For phrase matching, SearchLite stores word positions.

Example:

```python
{
    "machine": {
        "doc1.txt": [0, 5]
    },

    "learning": {
        "doc1.txt": [1, 6]
    }
}
```

This allows efficient evaluation of phrase queries such as:

```text
"machine learning"
```

---

### 4. TF-IDF Ranking

Multi-term queries are ranked using TF-IDF scoring.

Documents containing more relevant and informative terms receive higher scores and are returned first.

---

## Usage

Run:

```bash
python main.py
```

---

### Keyword Search

```text
SearchLite > machine
```

Example Output:

```text
doc1.txt (1.2834)
doc2.txt (0.9812)
```

---

### Boolean Search

```text
SearchLite > machine AND learning
```

```text
SearchLite > machine OR graphics
```

```text
SearchLite > machine NOT graphics
```

---

### Phrase Search

```text
SearchLite > "machine learning"
```

Example Output:

```text
doc1.txt
```

---

## Testing

Run all tests:

```bash
python -m pytest
```

---

## Future Improvements

* Persistent index storage using serialization
* Query performance benchmarking
* Corpus statistics and analytics
* Support for arbitrary-length phrase queries
* BM25 ranking
* Web-based search interface

---

## Concepts Demonstrated

* Information Retrieval
* Inverted Indexes
* Positional Indexes
* TF-IDF Ranking
* Hash Maps and Dictionaries
* Search Engine Architecture
* Unit Testing
* Software Project Structure

---

## Author

Arushia H

Mechanical Engineering, IIT Kanpur
