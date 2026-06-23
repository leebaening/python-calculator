def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return None
    return a / b


while True:
    print("\n===== CALCULATOR =====")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    try:
        choice = int(input("Choose: "))
    except ValueError:
        print("Please enter a number")
        continue

    if choice == 5:
        print("Goodbye")
        break

    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
    except ValueError:
        print("Numbers only")
        continue

    if choice == 1:
        print("Result:", add(a, b))

    elif choice == 2:
        print("Result:", subtract(a, b))

    elif choice == 3:
        print("Result:", multiply(a, b))

    elif choice == 4:
        result = divide(a, b)

        if result is None:
            print("Cannot divide by zero")
        else:
            print("Result:", result)

    else:
        print("Invalid choice")


        