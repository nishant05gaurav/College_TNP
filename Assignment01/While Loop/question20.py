def atm_simulation():
    balance = 0
    while True:
        print("\nATM Menu:")
        print("1. Check balance")
        print("2. Deposit money")
        print("3. Withdraw money")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("Your balance is:", balance)
        elif choice == "2":
            amount = float(input("Enter amount to deposit: "))
            balance += amount
            print("Deposited", amount)
        elif choice == "3":
            amount = float(input("Enter amount to withdraw: "))
            if amount <= balance:
                balance -= amount
                print("Withdrawn", amount)
            else:
                print("Insufficient balance")
        elif choice == "4":
            print("Exiting ATM. Thank you!")
            break
        else:
            print("Invalid choice, try again.")

atm_simulation()