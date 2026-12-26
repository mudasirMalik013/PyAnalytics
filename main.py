
import csv


def load_expenses(path):
    expenses = []

    with open(path, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["amount"] = float(row["amount"])
            expenses.append(row)

    return expenses


def total_spent(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total


def totals_by_category(expenses):
    totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        totals[category] = totals.get(category, 0) + amount

    return totals


def biggest_expense(expenses):
    return max(expenses, key=lambda expense: expense["amount"])


def show_all(expenses):
    print("\nDATE         CATEGORY       DESCRIPTION       AMOUNT")
    print("-" * 60)

    for expense in expenses:
        print(
            f'{expense["date"]:<12}'
            f'{expense["category"]:<15}'
            f'{expense["description"]:<18}'
            f'{expense["amount"]:>8.2f}'
        )


def main():
    path = "data/expenses.csv"
    expenses = load_expenses(path)

    while True:
        print("\n===== PyAnalytics Expense Tracker =====")
        print("1. Show all expenses")
        print("2. Total spending")
        print("3. Totals by category")
        print("4. Biggest expense")
        print("5. Quit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            show_all(expenses)

        elif choice == "2":
            print(f"\nTotal spent: {total_spent(expenses):.2f}")

        elif choice == "3":
            print("\nCategory-wise spending:")
            for category, amount in totals_by_category(expenses).items():
                print(f"{category:<15} {amount:.2f}")

        elif choice == "4":
            biggest = biggest_expense(expenses)
            print("\nBiggest expense:")
            print(biggest)

        elif choice == "5":
            print("Thank you for using PyAnalytics!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
