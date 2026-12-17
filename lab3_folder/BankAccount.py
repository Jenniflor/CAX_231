class BankAccount:
    def __init__(self, account_number, account_owner, balance=0):
        self.account_number = account_number
        self.account_owner = account_owner
        self.balance = balance
        
    def deposit(self, amount):
        if amount < 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += amount

    def withdraw(self, amount):
        if amount < 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        self.balance -= amount
    def __str__(self):
        return f"BankAccount(account_number={self.account_number}, account_owner={self.account_owner}, balance={self.balance})"

if __name__ == "__main__":
    balance = 1000
    owner = "John Doe"
    account = BankAccount("12345", owner, balance)
    print("Your Balance is: ", account.balance)
    print("Want to deposit or withdraw? (d/w): ")
    choice = input().lower()
    try:
        if choice == 'd':
            print("Enter amount to deposit: ")
            amount = float(input())
            account.deposit(amount)
            print(f"Deposited {amount}. New balance is: {account.balance}")
        elif choice == 'w':
            print("Enter amount to withdraw: ")
            amount = float(input())
            account.withdraw(amount)
            print(f"Withdrew {amount}. New balance is: {account.balance}")
        else:
            print("Invalid. Please enter 'd' for deposit or 'w' for withdraw.")
    except ValueError as e:
        print(f"Error: {e}")
    print("Thank you for using our banking system.")