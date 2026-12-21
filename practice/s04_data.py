tasks = ["buy milk", "study python"]    ## this is a list
## list holds "item" counted from 0 (leftmost) to 1 and so on
print(tasks)
print(tasks[0])        # first item. Counting starts at 0
tasks.append("go gym") # add to the end
print(len(tasks))      # how many items

for task in tasks:
    print("-", task)

task = {"title": "buy milk", "done": False}

print(task["title"])        ## look up by key
task["done"] = True         ## change a value
task["priority"] = 1        ## add a new key
print(task)
print(task.get("deadline"))             ## None, no crash
print(task.get("deadline", "no date"))  ## your own fallback

todos = [
    {"title": "buy milk", "done": False},
    {"title": "study python", "done": True},
]

for todo in todos:
    mark = "x" if todo["done"] else " "
    print(f"[{mark}] {todo['title']}")

##with open("notes.txt", "w") as f:
##    f.write("hello from python\n")
##    f.write("second line\n")

##with open("notes.txt", "r") as f:
##    text = f.read()

##print(text)

##with open("notes.txt", "a") as f:
##    f.write("added line\n")

##with open("notes.txt", "r") as f:
##    print(f.read())

import json

with open("todos.json", "w") as f:
    json.dump(todos, f, indent=2)

print("saved")

with open("todos.json", "r") as f:
    loaded = json.load(f)

print(loaded)
print(loaded[1]["title"])

print(loaded)
print(loaded[1])
print(loaded[1]["title"])