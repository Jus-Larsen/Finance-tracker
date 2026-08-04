import json
title = "expense tracker".upper()


def save_data(income, expense):
    with open("data.json", "w") as ft_save_data:
        json.dump({"income": income, "expense": expense}, ft_save_data)


def load_data():
    try:
        with open("data.json", "r") as read_data:
            loaded = json.load(read_data)
            income = loaded["income"]
            expense = loaded["expense"]
    except FileNotFoundError:
        income = {}
        expense = {}
    return income, expense


def get_valid_amount(prompt):
    while True:
        try:
            amount = float(input(prompt))
            return amount
        except ValueError:
            print("That's not a valid number, try again ")


income, expense = load_data()


def add_income(inc, source_name, amount):
    inc[source_name] = inc.get(source_name, 0) + amount
    return inc[source_name]


def add_expense(exp, expense_name, amount):
    exp[expense_name] = exp.get(expense_name, 0) + amount
    return exp[expense_name]


def get_balance(income, expense):
    total_income = sum(income.values())
    total_expense = sum(expense.values())
    balance = total_income - total_expense
    return total_income, total_expense, balance


while True:
    print(title.center(20, "="))
    print("expense   - view expenses")
    print("income    - view income")
    print("addexp    - add expense")
    print("addinc    - add income")
    print("balance   - show current balance")
    print("exit      - quit program")

    user_input = input("Choose an option: ")

    if user_input == "expense":
        print(expense)
    elif user_input == "income":
        print(income)
    elif user_input == "exit":
        print("Goodbye")
        break
    elif user_input == "addinc":
        source_name = input("What is the income source ?: ")
        amount = get_valid_amount("What is the amount ?: ")
        add_income(income, source_name, amount)
        save_data(income, expense)
        print(income)
    elif user_input == "addexp":
        expense_name = input("What is the expense name ?: ")
        amount = get_valid_amount("What is the amount ?: ")
        add_expense(expense, expense_name, amount)
        save_data(income, expense)
        print(expense)
    elif user_input == "balance":
        total_income, total_expense, balance = get_balance(income, expense)
        print(f" Your total income is ${total_income}")
        print(f" Your expenses are  ${total_expense}")
        print(f"Current balance :  ${balance}")

    else:
        print("Invalid option")
