from account import Account

class Savings(Account):
    def __init__(self, person):
        super().__init__(person)
        self.interest = 0.045



    def calculate_interest(self):
        self.interest = 0.045
        return self.interest