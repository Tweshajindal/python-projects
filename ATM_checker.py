# ATM withdrawal checker
balance = 5000
withdraw = int(input("Enter withdrawal amount: "))

if withdraw <= 0:
    print("Invalid amount")
elif withdraw > balance:
    print("Insufficient balance")
elif withdraw % 100 != 0:
    print("Amount must be a multiple of 100")
else:
    new_balance = balance - withdraw
    print(f"Withdrawal successful. New balance: ₹{new_balance}")