
def deletetransaction(transactions, index):
     if 0 <= index < len(transactions):
         deleted_transaction = transactions.pop(index - 1)
         print(f"Deleted transaction: {deleted_transaction}")
     else:
         print("Invalid index number. No transaction deleted.")


def filter_transactions(transactions, filter_type):
    filtered_transactions = []
    for transaction in transactions:
        if transaction["type"] == filter_type:
            filtered_transactions.append(transaction)
    return filtered_transactions

def search_by_month(transactions, month, year):
    filtered_transactions = []
    for transaction in transactions:
        if "date" in transaction:
            transaction_year = transaction["date"].split("-")[0]
            transaction_month = transaction["date"].split("-")[1]
            if transaction_year == year and transaction_month == month:
                filtered_transactions.append(transaction)
    return filtered_transactions

def search_by_year(transactions, year):
    filtered_transactions = []
    for transaction in transactions:
        if "date" in transaction:
            transaction_year = transaction["date"].split("-")[0]
            if transaction_year == year:
                filtered_transactions.append(transaction)
    return filtered_transactions

