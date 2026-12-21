import json


def load_todos():
    with open("drill_todos.json", "r") as f:
        return json.load(f)

def save_todos(todos):
    with open("drill_todos.json", "w") as f:
        json.dump(todos, f)

def add_todo(todos, title):
    todos.append({"title": title, "done": False})

todos = load_todos()
print("loaded:", todos)

todos = []
add_todo(todos, "")
save_todos(todos)
print(todos)