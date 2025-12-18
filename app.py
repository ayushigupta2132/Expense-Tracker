from flask import Flask, render_template, request, redirect, url_for
from storage import load_expenses, save_expenses

app = Flask(__name__)


@app.route("/")
def index():
    expenses = load_expenses()

    category_totals = {}
    for e in expenses:
        category = e["category"]
        category_totals[category] = category_totals.get(category, 0) + e["amount"]

    categories = list(category_totals.keys())
    amounts = list(category_totals.values())

    return render_template(
        "index.html",
        expenses=expenses,
        categories=categories,
        amounts=amounts
    )




@app.route("/add", methods=["GET", "POST"])
def add_expense():
    if request.method == "POST":
        expenses = load_expenses()

        expense = {
            "date": request.form["date"],
            "category": request.form["category"],
            "description": request.form["description"],
            "amount": float(request.form["amount"])
        }

        expenses.append(expense)
        save_expenses(expenses)

        return redirect(url_for("index"))

    return render_template("add.html")


@app.route("/delete/<int:index>")
def delete_expense(index):
    expenses = load_expenses()

    if 0 <= index < len(expenses):
        expenses.pop(index)
        save_expenses(expenses)

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)

