import random

def fraud_detection(amount):
    if amount > 50000:
        return "Fraudulent Transaction Detected"
    return "Legitimate Transaction"

transaction_amount = random.randint(1000, 100000)

print("Transaction Amount:", transaction_amount)
print(fraud_detection(transaction_amount))