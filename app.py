from flask import Flask, render_template, request, redirect
import json

app = Flask(__name__)


def load_expenses():
    try:
        with open("expenses.json", "r") as file:
            return json.load(file)
    except:
        return []


def save_expenses(expenses):
    with open("expenses.json", "w") as file:
        json.dump(expenses, file)


@app.route("/")
def home():
    expenses = load_expenses()
    total = 0
    for expense in expenses:
        total = total + expense["amount"]
    return render_template("index.html", expenses=expenses, total=total)


@app.route("/add", methods=["GET", "POST"])
def add_expense():
    if request.method == "POST":
        try:
            amount = float(request.form["amount"])
            category = request.form["category"]
            note = request.form["note"]

            if amount > 0:
                expenses = load_expenses()
                expense = {"amount": amount, "category": category, "note": note}
                expenses.append(expense)
                save_expenses(expenses)
                return redirect("/")
            else:
                return "Amount must be greater than zero. <a href='/add'>Try again</a>"
        except:
            return "Invalid amount. <a href='/add'>Try again</a>"
    else:
        return render_template("add.html")


@app.route("/delete/<int:index>")
def delete_expense(index):
    expenses = load_expenses()
    if index >= 0 and index < len(expenses):
        expenses.pop(index)
        save_expenses(expenses)
    return redirect("/")


@app.route("/category", methods=["GET", "POST"])
def view_by_category():
    if request.method == "POST":
        search_category = request.form["category"]
        expenses = load_expenses()
        total = 0
        found = False

        for expense in expenses:
            if expense["category"] == search_category:
                total = total + expense["amount"]
                found = True

        return render_template("category.html", search_category=search_category, total=total, found=found)
    else:
        return render_template("category.html", search_category=None, total=None, found=None)


if __name__ == "__main__":
    app.run(debug=True)