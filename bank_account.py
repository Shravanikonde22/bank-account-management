class Account:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
            return
        self.balance += amount
        self.transactions.append(f"Deposited: +{amount}")
        print(f"Deposited ₹{amount}. New balance: ₹{self.balance}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
            return
        if amount > self.balance:
            print("Insufficient balance!")
            return
        self.balance -= amount
        self.transactions.append(f"Withdrew: -{amount}")
        print(f"Withdrew ₹{amount}. New balance: ₹{self.balance}")

    def check_balance(self):
        print(f"\nAccount: {self.name}")
        print(f"Balance: ₹{self.balance}")

    def transaction_history(self):
        print(f"\n--- Transaction History for {self.name} ---")
        if not self.transactions:
            print("No transactions yet.")
        for t in self.transactions:
            print(t)
        print("-----------------------------------")


class Bank:
    def __init__(self):
        self.accounts = {}

    def create_account(self, name, initial_balance=0):
        if name in self.accounts:
            print("Account already exists!")
            return
        self.accounts[name] = Account(name, initial_balance)
        print(f"Account created for {name} with ₹{initial_balance}.")

    def get_account(self, name):
        return self.accounts.get(name, None)


def main():
    bank = Bank()

    while True:
        print("\n==== Bank Menu ====")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. Transaction History")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter account holder name: ")
            bal = int(input("Initial deposit: ₹"))
            bank.create_account(name, bal)

        elif choice in ["2", "3", "4", "5"]:
            name = input("Enter account name: ")
            acc = bank.get_account(name)
            if not acc:
                print("Account not found!")
                continue
            if choice == "2":
                amt = int(input("Amount to deposit: ₹"))
                acc.deposit(amt)
            elif choice == "3":
                amt = int(input("Amount to withdraw: ₹"))
                acc.withdraw(amt)
            elif choice == "4":
                acc.check_balance()
            elif choice == "5":
                acc.transaction_history()

        elif choice == "6":
            print("Thank you for using the bank. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()