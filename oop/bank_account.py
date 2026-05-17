"""Bank account class demonstrating basic OOP — credit and debit operations."""


class Account:
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self.balance = balance

    def credit(self, amount):
        if amount <= 0:
            print("Credit amount must be positive.")
            return
        self.balance += amount
        print(f"Rs {amount} credited. Total balance: Rs {self.balance}")

    def debit(self, amount):
        if amount <= 0:
            print("Debit amount must be positive.")
            return
        if amount > self.balance:
            print(f"Insufficient funds. Current balance: Rs {self.balance}")
            return
        self.balance -= amount
        print(f"Rs {amount} debited. Total balance: Rs {self.balance}")


def main():
    account = Account(account_number=1122, balance=10000)
    print(f"Opened account #{account.account_number} with balance Rs {account.balance}\n")

    account.credit(5500)
    account.debit(1100)
    account.debit(50000)  # demonstrates insufficient funds


if __name__ == "__main__":
    main()
