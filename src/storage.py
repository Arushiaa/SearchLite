from pathlib import Path
import pickle

def save_index(index, filepath):
    with open(filepath, "wb") as f:
        pickle.dump(index, f)

def load_index(filepath):
    with open(filepath, "rb") as f:
        return pickle.load(f)

def load_documents(folder_path):
    documents = {}

    folder = Path(folder_path)

    for file in folder.glob("*.txt"):
        with open(file, "r", encoding="utf-8") as f:
            documents[file.name] = f.read()

    return documents