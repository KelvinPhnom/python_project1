    # starting balance  
balance = 0  
while True:
    print("\n=== Simple Banking System ===")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        print(f"Your current balance is: ${balance}")

    elif choice == "2":
        amount = float(input("Enter amount to deposit: $"))
        balance += amount
        print(f"${amount} deposited successfully! New balance: ${balance}")

    elif choice == "3":
        amount = float(input("Enter amount to withdraw: $"))
        if amount <= balance:
            balance -= amount
            print(f"${amount} withdrawn successfully! New balance: ${balance}")
        else:
            print("Insufficient balance!")

    elif choice == "4":
        print("Thank you for using our banking system. Goodbye!")
        break

    else:
        print("Invalid choice! Please try again.")