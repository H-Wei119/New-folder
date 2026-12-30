
from transactions import viewtransactions, transactions

def viewbalance(transactions): #Returns total balance (number)
    totalincome = 0
    totalexpense = 0
    for transaction in transactions:
        if transaction["type"] == "income":
            totalincome += transaction["amount"]

        elif transaction["type"] == "Expense":
            totalexpense += transaction["amount"]
    balance = totalincome - totalexpense
    print(f"balance is ${balance:.2f}")
    return balance

def totalincome(transactions):
    totalincome = 0
    for transaction in transactions:
        if transaction["type"] == "income":
            totalincome += transaction["amount"]
            return totalincome
    print(f"total income is {totalincome}")
    return totalincome

def totalexpense(transactions):
    totalexpense = 0
    for transaction in transactions:
        if transaction["type"] == "Expense":
            totalexpense += transaction["amount"]
    print(f"total expense is {totalexpense}")
    return totalexpense

