from storage import load_expenses
from operations import (
    add_expense,
    view_expenses,
    view_total,
    category_summary,
    filter_by_month,
    delete_expense
)


def show_menu():
    print("\n===== EXPENSE TRACKER MENU =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Expenses")
    print("4. Category-wise Summary")
    print("5. Filter by month")
    print("6. Delete Expense")
    print("7. Exit")


def main():
    expenses = load_expenses()
    print("Welcome to Expense Tracker")

    while True:
        show_menu()
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number")
            continue

        if choice == 1:
            add_expense(expenses)
        elif choice == 2:
            view_expenses(expenses)
        elif choice == 3:
            view_total(expenses)
        elif choice == 4:
            category_summary(expenses)
        elif(choice==5):
            filter_by_month(expenses)
        elif(choice==6):
            delete_expense(expenses)
        elif choice == 7:
            print("Thank you for using Expense Tracker")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
