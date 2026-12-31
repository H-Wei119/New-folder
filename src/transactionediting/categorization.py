
categories = ["Food", "Transport", "Entertainment", "Utilities", "Healthcare", "Education", "Shopping", "Travel", "Other"]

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
