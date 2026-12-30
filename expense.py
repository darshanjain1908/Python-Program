print("===== PERSONAL EXPENSE TRACKER =====")

expenses = []

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        item = input("Enter expense name: ")
        amount = float(input("Enter amount: "))

        expenses.append((item, amount))
        print("Expense added successfully!")

    elif choice == "2":
        print("\nYour Expenses:")

        for item, amount in expenses:
            print(item, ":", amount)

    elif choice == "3":
        total = 0

        for item, amount in expenses:
            total += amount

        print("Total Expenses:", total)

    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice!")