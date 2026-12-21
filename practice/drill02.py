## todos is the LIST
todos = [
    {"title": "Buy milk", "done": False},       ## todos[0] | item 1
    {"title": "Call mom", "done": True},        ## todos[1] | item 2
    {"title": "Study Python", "done": False},   ## todos[2] | item 3
]

print(todos[0])
print(todos[1])

item = todos[1]

print(item)                                     ## 
print(item["title"])                            ## the text
print(todos[1]["title"], todos[1]["done"])      ##
#print(todos[3]["title"])                        ## prints IndexError, no index up to todos[3] yet
#print(todos[1]["deadline"])                     ## prints KeyError, no key named "deadline"

done = True

for item in todos:
    if item["done"]:
        mark = "[x]"
    else:
        mark = "[ ]"
    print(mark, item["title"])
