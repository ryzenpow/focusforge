# This script keeps a to-do list in a file called todos.json.
# Each time it runs, it loads the old list, adds one new to-do, saves, and prints the list.

# "import" brings in a toolbox that comes with Python.
# json is the toolbox for reading and writing JSON files (a text format for lists and dictionaries).
import json


# A "function" is a named block of code you can run by its name.
# save_todos takes the list you give it and writes it to todos.json.
def save_todos(todos):
    # "with open(...) as f" opens the file so we can write to it.
    # "w" means write mode: this replaces whatever was in the file before.
    # The file is closed automatically at the end of the "with" block.
    with open("todos.json", "w") as f:
        # json.dump turns the Python list into JSON text and writes it into f.
        # indent=2 adds spacing so the file is easy to read.
        json.dump(todos, f, indent=2)


# load_todos reads todos.json and gives back the list stored in it.
def load_todos():
    # "r" means read mode: we only look at the file, we do not change it.
    with open("todos.json", "r") as f:
        # json.load reads the JSON text and turns it back into a Python list.
        # "return" sends that list back to whoever called this function.
        return json.load(f)


# add_todo puts one new to-do into the list you give it.
# todos is the list, title is the text of the new to-do (for example "cook dinner").
def add_todo(todos, title):
    # A to-do is a dictionary: pairs of "key": value.
    # "title" holds the text, and "done" starts as False because it is not finished yet.
    new_todo = {"title": title, "done": False}
    # append adds the new dictionary to the end of the list.
    # The list changes in place, so we do not need to "return" anything.
    todos.append(new_todo)


# main is the part of the script that runs the steps in order.
def main():
    # Step 1: load the list from the file.
    # This is why the list grows between runs: we start from what was saved last time.
    todos = load_todos()

    # Step 2: ask the user for the text of a new to-do.
    # input() shows the message "New to-do: " and waits for the user to type and press Enter.
    # The typed text is stored in the variable title.
    title = input("New to-do: ")
    # Put the new to-do into the list.
    add_todo(todos, title)

    # Step 3: save the list back to todos.json, so the next run can load it.
    save_todos(todos)

    # Step 4: print every to-do on its own line.
    # "for todo in todos" goes through the list one item at a time.
    # Each item is a dictionary, and todo["title"] gets the text out of it.
    for todo in todos:
        # Pick the mark: [x] means done, [ ] means not done.
        # todo["done"] is True or False, so "if" checks it.
        if todo["done"]:
            mark = "[x]"
        else:
            mark = "[ ]"
        # print shows the mark, a space, then the title, for example: [ ] buy milk
        print(mark, todo["title"])


# Call main() to start the script.
# This line is at the bottom of the file, so the functions above are defined before it runs.
main()
