from account import Account, NegativeAmount, NoMoreMoney
from datetime import datetime

class Checking(Account):
    def __init__(self, person, credit_line):
        super().__init__(person)
        self.credit_line = credit_line


    def withdraw(self, amount):
        if amount < 0:
                raise NegativeAmount

        if self.amount - amount  + self.credit_line < 0:
            raise NoMoreMoney

        self.amount -= amount
        self.last_withdrawal_at = datetime.now()
        self.calculate_interest()
        print("checking's witdhrawal: ", self.amount, "left" )
        return self.amount

    def calculate_interest(self):
        if self.amount >= 0:
            self.interest = 0.03
        else:
            self.interest = 0.0975
        return self.interest