import random
import datetime
from abc import ABC, abstractmethod

class Account(ABC):
    def __init__(self, person):
        self.holder = person
        # person.account = self
        self.number = self.generate_account_number(person.id) 
        self.__amount = 0
        self.last_withdrawal_at = ''
        self.__interest = self.calculate_interest()

    def __new__(cls, *args, **kwargs):
        if cls is Account:
            raise TypeError()
        return super().__new__(cls)

    @property
    def interest(self):
        return self.__interest

    @interest.setter
    def interest(self, value):
        self.__interest = value

    @property
    def amount(self):
        return self.__amount

    @amount.setter
    def amount(self, value):
        self.__amount = value
    

    def generate_account_number(self, id):
        string_id = str(id)
        random_numbers = (str(random.randint(0,9)) for i in range(9))
        number = string_id.join(random_numbers)
        return number
    
    def deposit(self, amount) -> None:
        if amount < 0:
            raise NegativeAmount

        self.__amount += amount
        self.calculate_interest()
        return amount


    def withdraw(self, amount):
        if amount < 0:
            raise NegativeAmount

        if self.__amount - amount < 0:
            raise NoMoreMoney

        self.__amount -= amount
        self.last_withdrawal_at = datetime.datetime.now()
        self.calculate_interest()
        return self.__amount

   
    def apply_interest(self):
        new_amount = self.__amount + (self.__amount * self.__interest)
        self.amount = new_amount

class NegativeAmount(Exception):
    def __init__(self, *args):
        super().__init__(*args)
        self.message = "Do not enter negative values"

class NoMoreMoney(Exception):
    def __init__(self, *args):
        super().__init__(*args)
        self.message = "No more money"