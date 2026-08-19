# Expense Tracker

expenses = []

while True:
    print("\n" + "=" * 30)
    print("      EXPENSE TRACKER")
    print("=" * 30)
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total")
    print("4. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        item = input("Enter expense name: ")
        amount = float(input("Enter amount: "))

        expenses.append([item, amount])

        print("Expense added successfully!")

    elif choice == "2":
        print("\nExpenses List:")

        if len(expenses) == 0:
            print("No expenses recorded.")
        else:
            for item, amount in expenses:
                print(f"{item} - Rs. {amount}")

    elif choice == "3":
        total = 0

        for item, amount in expenses:
            total += amount

        print(f"\nTotal Expenses: Rs. {total}")

    elif choice == "4":
        print("Thank you for using Expense Tracker.")
        break

    else:
        print("Invalid choice.")