import json
import todo


def test_save_and_load(tmp_path, monkeypatch):
    monkeypatch.setattr(todo, "DB", tmp_path / "tasks.json")
    todo.save([{"title": "Learn Git", "done": False}])
    assert todo.load() == [{"title": "Learn Git", "done": False}]
