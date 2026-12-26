class Bank():
    def __init__(self,acc_no,balance):
        self.acc_no=acc_no
        self.balance=balance

    def deposit(self,amount):
        self.balance=self.balance+amount
        print(f"current balance:{amount}")
        print(f"Deposited:{amount}")
        print(f"self balance:{self.balance}")

    def withdraw(self,amount):
        if amount<=self.balance:
           self.balance=self.balance-amount
           print(f"Withdrawn={amount}")
           print(f"self balance:{self.balance}")

b1=Bank(2401,100)


b1.deposit(100)
b1.withdraw(50)
