import json

def load_todos():
    try:
        with open("todos.json", "r") as f:      ## still the broken file
            return json.load(f)
    except FileNotFoundError:                   ## 1. file missing
        return []
    except json.JSONDecodeError:                ## 2. file broken
        print("Warning: todos file is broken, starting empty.")
        return []

def save_todos(todos):
    with open("todos.json", "w") as f:       ## "w" wipes, then writes
        json.dump(todos, f)

def add_todo(todos, title):
    title = title.strip()                    ## ❶ "   " becomes ""
    if title == "":                          ## ❷ validate
        return False                         ## nothing added
    todos.append({"title": title, "done": False})   ## ❸ use your S04 key names
    return True

def show_todos(todos):
    number = 1
    for todo in todos:                      ## one dict per loop
        if todo["done"]:                    ## 1. True means finished
            print(number, "[x]", todo["title"])
        else:
            print(number, "[ ]", todo["title"])
        number += 1

def mark_done(todos, number):
    if number < 1 or number > len(todos):    ## ❶ outside 1..len? refuse
        return False
    todos[number - 1]["done"] = True
    return True                              ## ❷ True = it worked

def ask_number(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        return None

def main():
    todos = load_todos()
    while True:                                   ## ❶ repeats until break
        print()
        show_todos(todos)
        choice = input("(a)dd, (d)one, (q)uit: ").strip().lower()
        if choice == "a":
            title = input("New to-do: ")
            if add_todo(todos, title):
                save_todos(todos)
            else:
                print("Empty. Nothing added.")
        elif choice == "d":
            number = ask_number("Which number? ")
            if number is not None and mark_done(todos, number):   ## ❶ order matters
                save_todos(todos)
            else:
                print("Bad number.")                              ## ❷ None, 0 or too big            
        elif choice == "q":
            break                                 ## ❷ leaves the while loop
        else:
            print("Unknown choice.")              ## ❸ bad input, no crash
            # return False                            ## if given False, will break because it's a while True loop.

main()

def test_mark():
    todos = [{"title": "a", "done": False}, {"title": "b", "done": False}]
    print(mark_done(todos, 0))               ## guess
    print(mark_done(todos, 9))               ## guess
    print(mark_done(todos, 2))               ## guess
    show_todos(todos)                        ## guess

# test_mark()

