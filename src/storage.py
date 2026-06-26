from pathlib import Path


def load_documents(folder_path):
    documents = {}

    folder = Path(folder_path)

    for file in folder.glob("*.txt"):
        with open(file, "r", encoding="utf-8") as f:
            documents[file.name] = f.read()

    return documents