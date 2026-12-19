# Program: Modular Scientific Calculator

import math

# Custom Exception
class NegativeSqrtError(Exception):
    pass


# In-memory calculation history
history = []


# Arithmetic Operations
def arithmetic(a, b, operator):

    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b
    else:
        raise ValueError("Invalid arithmetic operator")


# Power Operation
def power(a, b):
    return math.pow(a, b)


# Square Root Operation
def square_root(a):

    if a < 0:
        raise NegativeSqrtError(
            "Square root of a negative number is not allowed"
        )

    return math.sqrt(a)


# Logarithm Operation
def logarithm(a):

    if a <= 0:
        raise ValueError(
            "Logarithm is defined only for positive numbers"
        )

    return math.log(a)


# Trigonometric Operations
def trigonometry(angle, operation):

    radians = math.radians(angle)

    if operation == "sin":
        return math.sin(radians)
    elif operation == "cos":
        return math.cos(radians)
    elif operation == "tan":
        if math.isclose(math.cos(radians), 0, abs_tol=1e-12):
            raise ValueError("Tangent is undefined at this angle")
        return math.tan(radians)
    else:
        raise ValueError("Invalid trigonometric operation")


# Display History
def show_history():

    print("\n------ CALCULATION HISTORY ------")

    if len(history) == 0:
        print("No calculations available.")
    else:
        for item in history:
            print(item)


# Main Calculator Menu
while True:

    print("\n========== SCIENTIFIC CALCULATOR ==========")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Trigonometry (Sin, Cos, Tan)")
    print("9. View History")
    print("10. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "9":
        show_history()
        continue

    if choice == "10":
        print("Exiting Calculator...")
        break

    result = None
    expression = ""

    try:

        if choice in ["1", "2", "3", "4", "5"]:

            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == "1":
                result = arithmetic(a, b, "+")
                expression = f"{a} + {b}"

            elif choice == "2":
                result = arithmetic(a, b, "-")
                expression = f"{a} - {b}"

            elif choice == "3":
                result = arithmetic(a, b, "*")
                expression = f"{a} * {b}"

            elif choice == "4":
                result = arithmetic(a, b, "/")
                expression = f"{a} / {b}"

            elif choice == "5":
                result = power(a, b)
                expression = f"{a} ** {b}"

        elif choice == "6":

            a = float(input("Enter number: "))
            result = square_root(a)
            expression = f"sqrt({a})"

        elif choice == "7":

            a = float(input("Enter number: "))
            result = logarithm(a)
            expression = f"log({a})"

        elif choice == "8":

            operation = input("Enter sin, cos or tan: ").lower()
            angle = float(input("Enter angle in degrees: "))

            result = trigonometry(angle, operation)
            expression = f"{operation}({angle})"

        else:
            raise ValueError("Invalid menu choice")

    except ValueError as e:

        print("Value Error:", e)

    except ZeroDivisionError as e:

        print("Division Error:", e)

    except OverflowError as e:

        print("Overflow Error: Result is too large.")

    except NegativeSqrtError as e:

        print("Custom Exception:", e)

    else:

        print("Result:", result)

        # Store only valid calculations
        history.append({
            "Expression": expression,
            "Result": result
        })

        print("Calculation saved successfully.")

    finally:

        print("\n------ AUDIT STATUS ------")

        if result is not None:
            print("Status: Calculation completed.")
        else:
            print("Status: Calculation not completed.")

        print("Total Valid Calculations:", len(history))
        print("Audit completed.")