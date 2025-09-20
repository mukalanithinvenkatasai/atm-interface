# ATM Interface Simulation in Python

class ATM:
    def __init__(self, account_holder, pin, balance=1000):
        self.account_holder = account_holder
        self.pin = pin
        self.balance = balance

    def authenticate(self, entered_pin):
        if self.pin == entered_pin:
            return True
        else:
            return False

    def check_balance(self):
        print(f"Your current balance is: ${self.balance}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Successfully withdrawn ${amount}. Your new balance is ${self.balance}.")
        else:
            print("Insufficient funds.")

    def deposit(self, amount):
        self.balance += amount
        print(f"Successfully deposited ${amount}. Your new balance is ${self.balance}.")

    def print_receipt(self):
        print("Receipt:")
        print(f"Account Holder: {self.account_holder}")
        print(f"Balance: ${self.balance}")


def atm_interface():
    print("Welcome to the ATM!")
    account_holder = input("Enter account holder name: ")
    pin = input("Set your PIN: ")
    atm = ATM(account_holder, pin)

    attempts = 0
    while attempts < 3:
        entered_pin = input("Enter your PIN: ")
        if atm.authenticate(entered_pin):
            print(f"Welcome, {account_holder}!")
            while True:
                print("\nATM Menu:")
                print("1. Check Balance")
                print("2. Deposit")
                print("3. Withdraw")
                print("4. Print Receipt")
                print("5. Exit")

                choice = input("Choose an option: ")

                if choice == "1":
                    atm.check_balance()
                elif choice == "2":
                    try:
                        deposit_amount = float(input("Enter the amount to deposit: $"))
                        atm.deposit(deposit_amount)
                    except ValueError:
                        print("Invalid amount. Please enter a valid number.")
                elif choice == "3":
                    try:
                        withdraw_amount = float(input("Enter the amount to withdraw: $"))
                        atm.withdraw(withdraw_amount)
                    except ValueError:
                        print("Invalid amount. Please enter a valid number.")
                elif choice == "4":
                    atm.print_receipt()
                elif choice == "5":
                    print("Thank you for using the ATM. Goodbye!")
                    break
                else:
                    print("Invalid choice. Please try again.")
        else:
            attempts += 1
            print(f"Invalid PIN. You have {3 - attempts} attempts remaining.")
            if attempts == 3:
                print("Too many failed attempts. Your card has been locked.")
                break


if __name__ == "__main__":
    atm_interface()
