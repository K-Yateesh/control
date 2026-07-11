def compare_numbers():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    if a > b:
        print(f"{a} is larger than {b}")
    elif b > a:
        print(f"{b} is larger than {a}")
    else:
        print("Both numbers are equal")


def check_conditions():
    number = int(input("Enter a number: "))
    text = input("Enter a string: ")

    if 10 <= number <= 20:
        print(f"{number} is within the range 10–20")
    else:
        print(f"{number} is outside the range 10–20")

    if text and len(text) > 5:
        print("String is valid (not empty and length > 5)")
    else:
        print("String is invalid")


def calculator():
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    operation = input("Enter operation (+, -, *, /): ")

    if operation == "+":
        print("Result:", num1 + num2)
    elif operation == "-":
        print("Result:", num1 - num2)
    elif operation == "*":
        print("Result:", num1 * num2)
    elif operation == "/":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Error: Division by zero")
    else:
        print("Invalid operation")


def classify_age():
    age = int(input("Enter your age: "))

    if age < 13:
        print("Category: Child")
    elif age < 20:
        print("Category: Teenager")
    elif age < 60:
        print("Category: Adult")
    else:
        print("Category: Senior")


def login_system():
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == "admin" and password == "1234":
        print("Login successful!")
    else:
        print("Invalid username or password")


# Main Menu Program
while True:
    print("\n===== MENU =====")
    print("1. Compare Two Numbers")
    print("2. Check Conditions")
    print("3. Calculator")
    print("4. Age Classification")
    print("5. Login System")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        compare_numbers()
    elif choice == "2":
        check_conditions()
    elif choice == "3":
        calculator()
    elif choice == "4":
        classify_age()
    elif choice == "5":
        login_system()
    elif choice == "6":
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Please try again.")