#Create a class BankAccount with:
#account number
#balance
#Add methods to deposit and withdraw money.

class Bank:
    def __init__(self):
        pass

    def input_bank(self):
        self.acc_no=int(input("Enter Account no: "))
        self.balance=float(input("Enter Balance: "))

    def deposit(self):
        self.deposit=float(input("Enter the deposit: "))
        self.t_balance=self.balance+self.deposit
        print(f"Total balance after deposit: {self.t_balance}")

    def withdraw(self):
        self.withdraw=float(input("Enter the withdraw: "))
        if (self.balance>=self.withdraw):
            print(f"Total balance after withdrawal: {self.t_balance-self.withdraw}")
        else:
            print("You don't have enough money to withdraw...")
b1=Bank()
b1.input_bank()
b1.deposit()
b1.withdraw()
