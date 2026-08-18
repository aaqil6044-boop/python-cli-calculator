def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def calculator():
    while True:
        print("\n===== Python CLI Calculator =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "5":
            print("Thank you for using the calculator!")
            break

        if choice not in {"1", "2", "3", "4"}:
            print("Invalid choice. Please select 1-5.")
            continue

        first_number = get_number("Enter first number: ")
        second_number = get_number("Enter second number: ")

        try:
            if choice == "1":
                result = add(first_number, second_number)
                operation = "+"

            elif choice == "2":
                result = subtract(first_number, second_number)
                operation = "-"

            elif choice == "3":
                result = multiply(first_number, second_number)
                operation = "*"

            else:
                result = divide(first_number, second_number)
                operation = "/"

            print(
                f"Result: {first_number:g} {operation} "
                f"{second_number:g} = {result:g}"
            )

        except ZeroDivisionError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    calculator()