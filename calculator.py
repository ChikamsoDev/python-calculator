import math

def add(a, b):
    """Return the sum of two numbers."""
    return a + b

def subtract(a, b):
    """Return the difference of two numbers."""
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b


def divide(a, b):
    """Return the quotient of two numbers."""
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def power(a, b):
    """Raise a to the power of b."""
    return a ** b


def squareroot(a):
    """Return the square root of a number."""
    if a < 0:
        raise ValueError("Cannot calculate the square root of a negative number.")
    return math.sqrt(a)


def modulus(a, b):
    """Return the remainder after division."""
    return a % b


def floordivide(a, b):
    """Return the floor division of two numbers."""
    return a // b


history = []

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
    "**": power,
    "sqrt": squareroot,
    "%": modulus,
    "//": floordivide,

}

if __name__ == "__main__":
    continue_loop = True
    while continue_loop:
        print("===== Python Calculator =====")
        print("Available Operations")
        print("+    Addition\n -    Subtraction\n *    Multiplication\n /    Division\n **   Power\n sqrt Square Root\n %    Modulus\n //   Floor Division")
        try:
            choice = input("Choose an operation: +, -, *, /, **, sqrt, %, //").strip().lower()
            print("Please note if you choose sqrt you only input 1 number")
            
            if choice not in operations:
                print("Invalid operation.")
                continue
            
            if choice == "sqrt":
                num1 = float(input("Input first number").strip().lower())
                num2 = None
            else:
                num1 = float(input("Input first number").strip().lower())
                num2 = float(input("Input second number").strip().lower())
        except ValueError:
            print("it must be a number")
            
        else:
            if choice == "sqrt":
                result = operations[choice](num1)
                print(result)
            else:
                result = operations[choice](num1, num2)
                print(result)
            
            history.append([num1, choice, num2, result])
            continue_loop = input("Continue? (y/n): ").lower() == "y"
            
    view_history = input("Do you want to view your history").strip().lower()
    if view_history == "yes":
        for first_num, operation, second_num, answer in history:
            if operation == "sqrt":
                print(f"√{first_num} = {answer}")
            else:
                print(f"{first_num} {operation} {second_num} = {answer}")
