
print("===== PYTHON CALCULATOR =====")
print("1. Addition\n2. Subtraction\n3. Multiplication\n4. Division\n5. Exit")

while True:
    choice = input("\nEnter choice (1-5): ")

    if choice == "5":
        print("Thank you!")
        break

    if choice in ["1", "2", "3", "4"]:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == "1":
            print("Result:", a + b)
        elif choice == "2":
            print("Result:", a - b)
        elif choice == "3":
            print("Result:", a * b)
        elif choice == "4":
            print("Result:", a / b if b != 0 else "Cannot divide by zero")
    else:
        print("Invalid choice!")
