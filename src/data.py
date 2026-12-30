def savetransactions(transactions, filename):
    """
    Save transactions to a file.

    Args:
        transactions (list): A list of transaction dictionaries.
        filename (str): The name of the file to save the transactions to.
    """
    import json

    with open(filename, 'w') as f:
        json.dump(transactions, f, indent=4)

def loadtransactions(filename):
    """
    Load transactions from a file.

    Args:
        filename (str): The name of the file to load the transactions from.

    Returns:
        list: A list of transaction dictionaries.
    """
    import json

    try:
        with open(filename, 'r') as f:
            transactions = json.load(f)
            return transactions
    except FileNotFoundError:
        print(f"File '{filename}' not found. Starting with an empty transaction list.")
        return []
     