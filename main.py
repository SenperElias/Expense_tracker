import json
def load_expenses():
    try:
        with open("expenses.json", "r") as file:
            return json.load(file)
    except:
        return []

def save_expenses():
    with open("expenses.json", "w") as file:
        json.dump(expenses, file)
expenses = load_expenses()
while True:
    print("===== Personal Expense Tracker =====")
    print("===== Personal Expense Tracker =====")
    print("1. Add expense")
    print("2. View all expenses")
    print("3. View total spending")
    print("4. View spending by category")
    print("5. Delete an expense")
    print("6. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        try:
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be greater than zero")
            else:
                category = input("Enter category: ")
                note = input("Enter note: ")

                expense = {"amount": amount, "category": category, "note": note}
                expenses.append(expense)
                save_expenses()

                print("Expense added successfully!")
        except:
            print("Invalid amount. Please enter a number.")
    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses recorded yet.")
        else:
            for expense in expenses:
                print("Amount:", expense["amount"], "| Category:", expense["category"], "| Note:", expense["note"])
    elif choice == "3":
        if len(expenses) == 0:
            print("No expenses recorded yet.")
        else:
            total = 0
            for expense in expenses:
                total = total + expense["amount"]
            print("Total spending:", total)
    elif choice == "4":
        if len(expenses) == 0:
            print("No expenses recorded yet.")
        else:
            search_category = input("Enter category to search: ")
            total = 0
            found = False

            for expense in expenses:
                if expense["category"] == search_category:
                    total = total + expense["amount"]
                    found = True

            if found:
                print("Total for", search_category, ":", total)
            else:
                print("No expenses found in that category.")
    elif choice == "5":
        if len(expenses) == 0:
            print("No expenses recorded yet.")
        else:
            index = 0
            for expense in expenses:
                print(index, "-> Amount:", expense["amount"], "| Category:", expense["category"], "| Note:", expense["note"])
                index = index + 1

            try:
                delete_index = int(input("Enter the number of the expense to delete: "))
                if delete_index >= 0 and delete_index < len(expenses):
                    expenses.pop(delete_index)
                    save_expenses()
                    print("Expense deleted successfully!")
                else:
                    print("Invalid number. No expense deleted.")
            except:
                print("Invalid input. Please enter a valid number.")
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid option, please try again")