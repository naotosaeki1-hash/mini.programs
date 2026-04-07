def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a number")

operator_options = ["+", "-", "*", "/"]

def get_operator():
    while True:
        operator = input("Enter an operator: ")
        if operator in operator_options:
            return operator
        else:
            print("Please enter an operator")

def calculate(num1, num2, operator):
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    elif operator == "/":
        return num1 / num2

def main():
    num1 = get_number("Enter number1: ")
    operator = get_operator()
    while True:
        num2 = get_number("Enter number2: ")
        if num2 == 0 and operator == "/":
            print("You cannot divide by zero")
        else:
            break
    print(calculate(num1, num2, operator))

main()