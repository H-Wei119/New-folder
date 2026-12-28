
from transactions import viewtransactions, transactions

def viewbalance(): #Returns total balance (number)
    totalincome = 0
    totalexpense = 0
    for transaction in transactions:
        if transaction["type"] == "income":
            total_income += transaction["amount"]

        elif transaction["type"] == "expense":
            total_expenses += transaction["amount"]
    balance = totalincome - totalexpense
    print(f"balance is ${balance:.2f}")
    return balance

def totalincome():
    totalincome = 0
    for transaction in transactions:
        if transactions["type"] == "income":
            totalincome += transaction["amount"]
    print(f"total income is {totalincome}")

def totalexpense():
    totalexpense = 0
    for transaction in transactions:
        if transactions["type"] == "expense":
            totalincome += transaction["amount"]
    print(f"total expense is {totalexpense}")

