from storage import save_expenses
def add_expense(expenses):
    try:
        date = input("Enter date (YYYY-MM-DD): ")
        category = input("Enter category (Food, Travel, Rent,Others): ")
        description = input("Enter description: ")
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be positive")
            return

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expenses.append(expense)
        save_expenses(expenses)
        print("Expense added successfully")

    except ValueError:
        print("Invalid input. Please enter correct values.")


def view_expenses(expenses):
    if not expenses:
        print("No expenses found")
        return

    print("\n===== ALL EXPENSES =====")
    for i, expense in enumerate(expenses, start=1):
        print(
            f"{i}. {expense['date']} | "
            f"{expense['category']} | "
            f"{expense['description']} | ₹{expense['amount']}"
        )


def view_total(expenses):
    total = sum(expense["amount"] for expense in expenses)
    print(f"\nTotal Expenses: ₹{total}")


def category_summary(expenses):
    if not expenses:
        print("No expenses found")
        return

    summary = {}
    for expense in expenses:
        category = expense["category"]
        summary[category] = summary.get(category, 0) + expense["amount"]

    print("\n===== CATEGORY-WISE SUMMARY =====")
    for category, amount in summary.items():
        print(f"{category}: ₹{amount}")
def filter_by_month(expenses):
    month = input("Enter month (YYYY-MM): ")

    filtered = [
        expense for expense in expenses
        if expense["date"].startswith(month)
    ]

    if not filtered:
        print("No expenses found for this month")
        return

    print(f"\n===== EXPENSES FOR {month} =====")
    for i, expense in enumerate(filtered, start=1):
        print(
            f"{i}. {expense['date']} | "
            f"{expense['category']} | "
            f"{expense['description']} | ₹{expense['amount']}"
        )

    total = sum(e["amount"] for e in filtered)
    print(f"\nTotal for {month}: ₹{total}")
def delete_expense(expenses):
    view_expenses(expenses)
    index = int(input("Enter expense number to delete: ")) - 1

    if 0 <= index < len(expenses):
        expenses.pop(index)
        save_expenses(expenses)
        print("Expense deleted")
    else:
        print("Invalid index")

