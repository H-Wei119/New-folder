from transactionediting import filtering
from transactions import addincome, addexpense, viewtransactions
from balances import viewbalance
from data import savetransactions, loadtransactions
from transactionediting.filtering import deletetransaction, filter_transactions
import json

def openingdisplay():
    print("1. Adding income")
    print("2. Add expense")
    print("3. View transactions")
    print("4. View Available Balance")
    print("5. Close")
    print("6. Delete Transaction")
    print("7. Filter Transactions")

def main(): 
    print("Personal Finance Tracker\n")
    transactions = loadtransactions("transactions.json")
    openingdisplay()
    while True:
        choice = input("Choose an option 1-7: ")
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
        elif choice == "6":
            index = int(input("Enter the index number of the transaction to delete: (1 for first transaction)" ))
            deletetransaction(transactions, index)
        elif choice == "7": 
            filter_type = input("Enter the type of transactions to display (income/expense): ")
            filtered_transactions = filter_transactions(transactions, filter_type)
            print(f"-----{filter_type.capitalize()} Transactions-----")
            print("")
            viewtransactions(filtered_transactions)
        else:
            print("invalid option, try again")


if __name__ == "__main__": 
    main()