from transactions import addincome, addexpense, viewtransactions
from balances import viewbalance
from data import savetransactions, loadtransactions
import json
def openingdisplay():
    print("1. Adding income")
    print("2. Add expense")
    print("3. View transactions")
    print("4. View Available Balance")
    print("5. Close")

def main(): 
    print("Personal Finance Tracker\n")
    transactions = loadtransactions("transactions.json")
    openingdisplay()
    while True:
        choice = input("Choose an option 1-5: ")
        if choice == "1":
            addincome(transactions)
        elif choice == "2":
            addexpense(transactions)
        elif choice == "3":
            print("-----Transactions-----")
            print("")
            viewtransactions(transactions)
        elif choice == "4":
            viewbalance(transactions)
        elif choice == "5": 
            savetransactions(transactions, "transactions.json")
            print("Close selected")
            break
        else:
            print("invalid option, try again")


if __name__ == "__main__": 
    main()