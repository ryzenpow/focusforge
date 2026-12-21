## Calculator v1
## A simple calculator. It asks for two numbers and an operation,
## shows the result, then asks if you want another calculation.


## ----- Calculator functions -----
## Each function takes two numbers (a and b) and gives back an answer.

## add: returns a plus b
def add(a, b):
    return a + b
## sub: returns a minus b
def sub(a, b):
    return a - b
## mul: returns a times b
def mul(a, b):
    return a * b
## div: returns a divided by b.
## You can't divide by zero, so we return a message instead of a number.
def div(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b

## again: asks "Another calculation?" and returns the answer ("y" or "n").
## If the user types anything else, it asks again until they type y or n.
def again():
    answer = input("Another calculation? (y or n): ")
    while answer != "y" and answer != "n":
        print("Invalid input. Choose (y or n): ")
        answer = input("Another calculation? (y or n): ")
    return answer

## ----- Main function / loop -----
## main: runs the whole calculator program.
def main():
    ## "another" keeps track of whether we should keep going. It starts as "y".
    another = "y"
    ## The outer loop repeats the whole calculation until the user types "n".
    while True:
        ## Ask for the first number. Keep asking until the input is a valid number.
        while another == "y":
            try:
                ## float() turns the typed text into a number (so "3.5" works too).
                a = float(input("First number: "))
                break
            except ValueError:
                ## ValueError happens when float() can't read the text as a number.
                print("Invalid input. Please input a number.")
        ## Ask for the second number the same way.
        while True:
            try:
                b = float(input("Second number: "))
                break
            except ValueError:
                print("Invalid input. Please input a number.")
        ## Ask for the operation. Keep asking until it is +, -, * or /.
        op = input("Operation (+, -, *, /): ")
        while op not in ("+", "-", "*", "/"):
            print("Please input either (+, -, *, /) only.")
            op = input("Operation (+, -, *, /): ")

        ## Pick the right function for the operation and store its answer in result.
        if op == "+":
            result = add(a, b)
        elif op == "-":
            result = sub(a, b)
        elif op == "*":
            result = mul(a, b)
        else:
            result = div(a, b)

        print(f"Result: {result}")
        ## FIX: was "another = again" (no brackets). That stored the function itself,
        ## so the program never asked the question. "again()" with brackets runs
        ## the function and stores the "y" or "n" it returns.
        another = again()
        ## If the user typed "n", stop the outer loop. That ends the program.
        if another == "n":
            break
    print("See you next time!")

## Start the program by running main().
main()
