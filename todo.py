"""Simple command-line to-do list. Tasks are saved in tasks.json."""
import json
import sys
from pathlib import Path

DB = Path("tasks.json")


def load():
    return json.loads(DB.read_text()) if DB.exists() else []


def save(tasks):
    DB.write_text(json.dumps(tasks, indent=2))


def main():
    args = sys.argv[1:]
    tasks = load()
    if not args or args[0] == "list":
        for i, t in enumerate(tasks, 1):
            print(f"{i}. [{'x' if t['done'] else ' '}] {t['title']}")
        if not tasks:
            print("No tasks yet. Add one: python todo.py add \"Learn Git\"")
    elif args[0] == "add" and len(args) > 1:
        tasks.append({"title": " ".join(args[1:]), "done": False})
        save(tasks)
        print("Added.")
    elif args[0] == "done" and len(args) > 1 and args[1].isdigit():
        i = int(args[1]) - 1
        if 0 <= i < len(tasks):
            tasks[i]["done"] = True
            save(tasks)
            print("Marked done.")
        else:
            print("No such task number.")
    else:
        print("Usage: python todo.py [list | add <task> | done <number>]")


if __name__ == "__main__":
    main()
