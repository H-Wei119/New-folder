from transactions import addincome
def openingdisplay():
    print("1. Adding income")
    print("2. Add expense")
    print("3. View transactions")
    print("4. View Available Balance")
    print("5. Close")

def main(): 
    print("Personal Finance Tracker\n")
    openingdisplay()
    while True:
        choice = input("Choose an option 1-5: ")
        if choice == "1":
            addincome()
        elif choice == "2":
            print("Add expense selected")
        elif choice == "3":
            print("Previous transactions selected")
        elif choice == "4":
            print("View Avaiable balance selected")
        elif choice == "5": 
            print("Close selected")
            break
        else:
            print("invalid option, try again")


if __name__ == "__main__": 
    main()