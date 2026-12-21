## S05 ---- Error and Exceptions

# numbers = [10, 20, 30]
# try:
#     print(numbers[5])           ## crashes here
#     print("after crash")        ## does this line run?
# except IndexError:
#     print("no such spot")       ## runs only if IndexError happens

# print("done")

# text = "abc"
# try:
#     age = int(text)            ## ❶ crashes: "abc" is not a number
#     print("age is", age)       ## skipped when it crashes
# except IndexError:             ## ❷ matches the crash type
#     print("not a number")
# print("end")

# try:
with open("missing.json", "r") as f:        ## ❶ crashes: no such file
    data = f.read()
    print("loaded")                         ## skipped on crash
# except FileNotFoundError:                       ## catches the crash
#     print("no file, start empty")
#     data = ""                                   ## safe fallback value
print("data is:", data)