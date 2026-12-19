# Program: Theory & Pattern Suite

while True:
    print("\n========== THEORY & PATTERN SUITE ==========")
    print("1. Prime Check and Prime Factors")
    print("2. Armstrong and Palindrome Check")
    print("3. GCD and LCM Calculation")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    # Input validation
    if not choice.isdigit():
        print("Invalid input! Please enter a number.")
        continue

    choice = int(choice)  # Type casting

    if choice == 1:
        num = int(input("Enter a positive integer: "))

        if num <= 0:
            print("Please enter a positive number.")
            continue

        # Prime check
        if num == 1:
            print("1 is neither prime nor composite.")
        else:
            is_prime = True

            for i in range(2, num):
                if num % i == 0:
                    is_prime = False
                    break

            if is_prime:
                print(num, "is a Prime Number.")
            else:
                print(num, "is not a Prime Number.")

        # Prime factors
        n = num
        print("Prime Factors:", end=" ")

        for i in range(2, n + 1):
            while n % i == 0:
                print(i, end=" ")
                n = n // i

        print()

    elif choice == 2:
        num = int(input("Enter a positive integer: "))

        if num < 0:
            print("Please enter a non-negative number.")
            continue

        # Armstrong check
        temp = num
        digits = len(str(num))
        total = 0

        while temp > 0:
            digit = temp % 10
            total = total + digit ** digits
            temp = temp // 10

        if total == num:
            print(num, "is an Armstrong Number.")
        else:
            print(num, "is not an Armstrong Number.")

        # Palindrome check
        original = num
        reverse = 0

        while num > 0:
            digit = num % 10
            reverse = reverse * 10 + digit
            num = num // 10

        if original == reverse:
            print(original, "is a Palindrome.")
        else:
            print(original, "is not a Palindrome.")

    elif choice == 3:
        a = int(input("Enter first positive number: "))
        b = int(input("Enter second positive number: "))

        if a <= 0 or b <= 0:
            print("Enter positive integers only.")
            continue

        # GCD calculation
        x = a
        y = b

        while y != 0:
            remainder = x % y
            x = y
            y = remainder

        gcd = x

        # LCM calculation
        lcm = (a * b) // gcd

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif choice == 4:
        rows = int(input("Enter number of rows: "))

        if rows <= 0:
            print("Enter a positive number of rows.")
            continue

        # Numeric Pyramid
        for i in range(1, rows + 1):
            for j in range(1, rows - i + 1):
                print(" ", end="")

            for k in range(1, i + 1):
                print(k, end=" ")

            print()

    elif choice == 5:
        print("Future option will be added soon.")
        pass

    elif choice == 6:
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice! Please try again.")
        continue