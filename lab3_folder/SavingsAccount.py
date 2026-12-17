from BankAccount import BankAccount
#Subclass of BankAccount that adds interest
class SavingsAccount(BankAccount):
    def __init__(self, account_number, account_owner, balance=0, interest_rate=2.0):
       #Reuse BankAccount initialization, for core account fields
        super().__init__(account_number, account_owner, balance)
        # Storing the interest % to decimal value
        self.interest_rate = interest_rate

    def apply_interest(self):
    #Calculates interest on current balance and adds it to the current balance    
        interest = self.balance * (self.interest_rate / 100)
        self.balance += interest

    def __str__(self):
       return f"{super().__str__()}, Interest Rate: {self.interest_rate}%"
if __name__ == "__main__":
    sav = SavingsAccount("67890", "John Doe", 1000, interest_rate=2.0)
    print("Before transaction:", sav)

    choice = input("Want to deposit or withdraw? (d/w): ").strip().lower()
    try:
        if choice == 'd':
            amount = float(input("Enter amount to deposit: "))
            sav.deposit(amount)
            print(f"Deposited {amount}. New balance is: {sav.balance}")
        elif choice == 'w':
            amount = float(input("Enter amount to withdraw: "))
            sav.withdraw(amount)
            print(f"Withdrew {amount}. New balance is: {sav.balance}")
        else:
            print("Invalid. Please enter 'd' for deposit or 'w' for withdraw.")
    except ValueError as e:
        print(f"Error: {e}")

    sav.apply_interest()
    print("After interest:", sav)