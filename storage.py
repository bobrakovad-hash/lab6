import json
from models import book_from_dict
FILE = "books.json"
def load(path=FILE):
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return []
    return [book_from_dict(d) for d in data]
def save(books, path=FILE):
    with open(path, "w", encoding="utf-8") as f:
        json.dump([b.to_dict() for b in books], f, ensure_ascii=False, indent=2)
