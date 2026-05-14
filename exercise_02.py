import json

# Function to parse transactions
def parse_transactions(data):
    completed = []
    pending = []
    failed = []

    for txn in data:
        txn_id = txn.get("id", "UNKNOWN")
        amount = txn.get("amount", 0)
        currency = txn.get("currency", "N/A")
        status = txn.get("status", "unknown").lower()

        try:
            # Bonus: raise error
            if amount < 0:
                raise ValueError(f"Invalid amount in transaction {txn_id}: {amount}")

            clean_txn = {
                "id": txn_id,
                "amount": amount,
                "currency": currency,
                "status": status
            }

            # Categorize
            if status == "completed":
                completed.append(clean_txn)
            elif status == "pending":
                pending.append(clean_txn)
            elif status == "failed":
                failed.append(clean_txn)

        except ValueError as e:
            print(f"{e}")  # Print error but continue

    return completed, pending, failed

# Main program
try:
    # Step 1: Read file
    with open("exercise_02_transactions.json", "r") as file:
        data = json.load(file)

    # Step 2 & 3: Parse and categorize
    completed, pending, failed = parse_transactions(data)

    # Step 4: Save to separate files
    with open("completed.json", "w") as f:
        json.dump(completed, f, indent=4)

    with open("pending.json", "w") as f:
        json.dump(pending, f, indent=4)

    with open("failed.json", "w") as f:
        json.dump(failed, f, indent=4)

    print("Transactions processed successfully!")
    print("Files created: completed.json, pending.json, failed.json")

# Handle missing file
except FileNotFoundError:
    print(" File not found!")

# Handle negative amount error
except ValueError as e:
    print(f" Error: {e}")