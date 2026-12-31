from calenderdates import validdate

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
