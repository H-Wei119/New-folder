from calenderdates import validdate
from transactionediting.categorization import getcategory
transactions = []
categories = ["Food", "Transport", "Entertainment", "Utilities", "Healthcare", "Education", "Shopping", "Travel", "Other"]

def addincome(transactions):
    source = input("Source of income: ")
    try:
        income = float(input("Enter income amount: "))
        if income <= 0:
            print("Income must be greater than 0")
            return
    except ValueError:
        print("Provide valid income number")
        return
    year, month, day = validdate()
    date = f"{year:04d}-{month:02d}-{day:02d}"
    incomestatement = {
        "source": source,
        "amount": income,
        "type": "income",
        "date": date
    }
    transactions.append(incomestatement)
    print("Income added")


def addexpense(transactions): 
    expense = getcategory()
    try:  
        expensecost = float(input("Enter expense amount: "))
        if expensecost <= 0:
            print("Expense must be greater than 0")
            return
    except ValueError: 
        print("Expense amount must be a valid number")
        return
    year, month, day = validdate()
    date = f"{year:04d}-{month:02d}-{day:02d}"
    expensestatement = {
        "source": expense,
        "amount": expensecost,
        "type": "Expense",
        "date": date
    }
    transactions.append(expensestatement)
    print("expense added")

def viewtransactions(transactions):
    if not transactions:
        print("No transactions yet.")
        return
    for i, t in enumerate(transactions, 1):
        sign = "+" if t["type"] == "income" else "-"
        print(f"{i}. {t['date']} {t['type']:<2} {t['source']:<2} {sign}${t['amount']:.2f}")
