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
    incomestatement = {
        "source": source,
        "amount": income,
        "type": "income"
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
    expensestatement = {
        "source": expense,
        "amount": expensecost,
        "type": "Expense"
    }
    transactions.append(expensestatement)
    print("expense added")

def viewtransactions(transactions):
    if not transactions:
        print("No transactions yet.")
        return
    for i, t in enumerate(transactions, 1):
        sign = "+" if t["type"] == "income" else "-"
        print(f"{i}. {t['type']:<2} {t['source']:<2} {sign}${t['amount']:.2f}")

def printcategories():
    for i, category in enumerate(categories, 1):
        print(f"{i}. {category}")

def getcategory():
    print("Select a category:")
    printcategories()
    while True:
        try:
            choice = int(input("Enter the number of the category: "))
            if 1 <= choice <= len(categories):
                return categories[choice - 1]
            else:
                print(f"Please enter a number between 1 and {len(categories)}.")
        except ValueError:
            print("Invalid input. Please enter a number.")
