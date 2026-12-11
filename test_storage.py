import json
import pytest
import storage
from models import Book, AudioBook
def test_save_and_load(tmp_path):
    path = str(tmp_path / "books.json")
    storage.save([Book("А", "Б", 1234, "В", True)], path)
    loaded = storage.load(path)
    assert loaded[0].title == "А" and loaded[0].read is True
def test_save_load_audio(tmp_path):
    path = str(tmp_path / "books.json")
    storage.save([AudioBook("А", "Б", 2000, "В", False, minutes=90)], path)
    loaded = storage.load(path)
    assert loaded[0].minutes == 90
def test_load_no_file(tmp_path):
    assert storage.load(str(tmp_path / "x.json")) == []
@pytest.mark.parametrize("data", [
    [],
    [Book("А", "Б", 1, "В", False)],
])
def test_save_load_param(tmp_path, data):
    path = str(tmp_path / "books.json")
    storage.save(data, path)
    loaded = storage.load(path)
    assert [b.title for b in loaded] == [b.title for b in data]
    assert [b.year for b in loaded] == [b.year for b in data]
@pytest.mark.parametrize("bad", ["{abc", "[1,", "текст"])
def test_load_invalid_json(tmp_path, bad):
    path = tmp_path / "bad.json"
    path.write_text(bad, encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        storage.load(str(path))
