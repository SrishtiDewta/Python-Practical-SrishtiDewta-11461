# Program: Recursive & Functional Utility Suite

# Global variable to track operations
total_operations = 0


# Function to update operation count
def track_operation():
    global total_operations
    total_operations += 1


# A.1 Recursive Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# A.2 Recursive Factorial
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# A.3 Recursive List Sum
def recursive_sum(numbers):
    if len(numbers) == 0:
        return 0
    return numbers[0] + recursive_sum(numbers[1:])


# A.4 Recursive Binary Search
def binary_search(arr, key, low, high):

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid

    elif key < arr[mid]:
        return binary_search(arr, key, low, mid - 1)

    else:
        return binary_search(arr, key, mid + 1, high)


# B.1 Default Arguments
def greet(name="Student"):
    track_operation()
    print("Welcome,", name)


# B.2 Keyword Arguments
def student_details(name, course, year):
    track_operation()
    print("Name:", name)
    print("Course:", course)
    print("Year:", year)


# B.3 Local and Global Scope
def scope_demo():
    local_variable = 100
    print("Local Variable:", local_variable)
    print("Global Operations:", total_operations)


# C. Data Transformation Pipeline
def data_pipeline(numbers):

    track_operation()

    # Remove negative numbers
    clean_data = list(filter(lambda x: x >= 0, numbers))

    # Extract even numbers
    even_data = list(filter(lambda x: x % 2 == 0, clean_data))

    # Calculate discounted values (10% discount)
    discounted = list(map(lambda x: x * 0.90, clean_data))

    # Calculate squares
    squared = list(map(lambda x: x ** 2, even_data))

    print("\nOriginal List:", numbers)
    print("Cleaned List:", clean_data)
    print("Even Numbers:", even_data)
    print("Discounted Values (10%):", discounted)
    print("Squared Even Numbers:", squared)


# Main Menu
while True:

    print("\n========== RECURSIVE & FUNCTIONAL UTILITY ==========")
    print("1. Fibonacci Sequence")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Recursive Binary Search")
    print("5. Default Arguments")
    print("6. Keyword Arguments")
    print("7. Local and Global Scope")
    print("8. Data Transformation Pipeline")
    print("9. Total Operations")
    print("10. Exit")

    choice = input("\nEnter your choice: ")

    if not choice.isdigit():
        print("Invalid input! Enter a number.")
        continue

    choice = int(choice)

    if choice == 1:

        n = int(input("Enter number of Fibonacci terms: "))

        if n <= 0:
            print("Enter a positive number.")
            continue

        track_operation()

        print("Fibonacci Sequence:")
        for i in range(n):
            print(fibonacci(i), end=" ")
        print()

    elif choice == 2:

        n = int(input("Enter a number: "))

        if n < 0:
            print("Factorial is not defined for negative numbers.")
            continue

        track_operation()
        print("Factorial =", factorial(n))

    elif choice == 3:

        numbers = list(map(int, input(
            "Enter list elements separated by spaces: "
        ).split()))

        track_operation()
        print("Recursive Sum =", recursive_sum(numbers))

    elif choice == 4:

        arr = list(map(int, input(
            "Enter sorted numbers separated by spaces: "
        ).split()))

        if arr != sorted(arr):
            print("Please enter numbers in sorted order.")
            continue

        key = int(input("Enter number to search: "))

        track_operation()
        result = binary_search(arr, key, 0, len(arr) - 1)

        if result == -1:
            print("Element not found.")
        else:
            print("Element found at index:", result)

    elif choice == 5:

        name = input("Enter your name (or press Enter): ")

        track_operation()

        if name == "":
            greet()
        else:
            greet(name)

    elif choice == 6:

        student_details(
            year="Second Year",
            name="Srishti",
            course="BTech CSE AI & ML"
        )

    elif choice == 7:

        scope_demo()
        print("The local variable exists only inside scope_demo().")

    elif choice == 8:

        numbers = list(map(int, input(
            "Enter numbers separated by spaces: "
        ).split()))

        data_pipeline(numbers)

    elif choice == 9:

        print("Total Operations Executed:", total_operations)

    elif choice == 10:

        print("Thank you! Exiting program.")
        break

    else:

        print("Invalid choice! Please try again.")
        continue