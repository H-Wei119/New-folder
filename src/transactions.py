transactions = []
def addincome():
    source = input("Source of income: ")
    try:
        income = float(input("Enter income amount:"))
        if income <= 0:
            print("Income must be greater than 0")
            return
    except ValueError:
        print("Provide valid income number")
        return
    incomestatement = {
        "source": source,
        "income": income,
        "type": "income"
    }
    transactions.append(incomestatement)
    print("Income added")


def addexpense(): 
    expense = input("Expense type: ")
    try:  
        expensecost = float(input("Enter expense amount: "))
        if expensecost <= 0:
            print("Expense must be greater than 0")
            return
    except ValueError: 
        print("Expense amount must be a valid number")
        return
    expensestatement = {
        "Expense Type": expense,
        "Expense Cost": expensecost,
        "type": "expense"
    }
    transactions.append(expensestatement)

