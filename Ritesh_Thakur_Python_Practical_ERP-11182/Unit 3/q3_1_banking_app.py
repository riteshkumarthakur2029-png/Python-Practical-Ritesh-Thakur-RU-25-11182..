"""Unit 3 - Object-oriented banking application (in-memory demonstration)."""

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, holder_name, opening_balance=0.0):
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self.account_number = str(account_number)
        self.holder_name = holder_name
        self.__balance = float(opening_balance)
        BankAccount.total_accounts += 1

    def deposit(self, amount):
        if amount <= 0: raise ValueError("Deposit must be positive.")
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0: raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance: raise ValueError("Insufficient balance.")
        self.__balance -= amount

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)

    def get_balance(self):
        return self.__balance

    def display(self):
        print(f"Account: {self.account_number} | Holder: {self.holder_name} | Balance: ₹{self.__balance:.2f}")

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0: raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = rate

    @staticmethod
    def bank_name():
        return "Student Demo Bank"

def main():
    accounts = {}
    print(BankAccount.bank_name())
    while True:
        print("\n1.Create account 2.Deposit 3.Withdraw 4.Transfer 5.Show account 6.Show total accounts 0.Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "0": break
            if choice == "1":
                number = input("Account number: ").strip()
                if not number or number in accounts:
                    print("Account number is empty or already exists.")
                    continue
                name = input("Account holder name: ").strip()
                balance = float(input("Opening balance: "))
                accounts[number] = BankAccount(number, name, balance)
                print("Account created.")
            elif choice in {"2", "3", "4", "5"}:
                number = input("Account number: ").strip()
                if number not in accounts:
                    print("Account not found.")
                    continue
                account = accounts[number]
                if choice == "2":
                    account.deposit(float(input("Deposit amount: ")))
                    print("Deposit successful.")
                elif choice == "3":
                    account.withdraw(float(input("Withdrawal amount: ")))
                    print("Withdrawal successful.")
                elif choice == "4":
                    target = input("Receiver account number: ").strip()
                    if target not in accounts: print("Receiver not found."); continue
                    account.transfer(accounts[target], float(input("Transfer amount: ")))
                    print("Transfer successful.")
                else:
                    account.display()
            elif choice == "6":
                print("Total accounts created:", BankAccount.total_accounts)
            else:
                print("Invalid choice.")
        except ValueError as error:
            print("Input/transaction error:", error)
    print("Banking application closed. Data is not saved after exit.")

if __name__ == "__main__":
    main()
