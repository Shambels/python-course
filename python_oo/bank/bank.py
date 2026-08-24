from person import Person
from account import Account, NegativeAmount, NoMoreMoney
from checking import Checking
from savings import Savings



person = Person(1, "Scott",  "Michael" )
account = Account(person)
checking = Checking(person, 100)
savings = Savings(person)
print("Person:", person.name, person.first_name, person.id)
# print("Account:", account.holder.id, account.number, account.amount)

tries = [
    50,
    # -5,
    # 2000,
    # 100
]

for attempt in tries:
    try:

        checking.deposit(10)
        print("checkings in the black:",checking.amount, checking.interest) 
        checking.apply_interest()
        print("after applying interest:", checking.amount)
        checking.withdraw(attempt)
        print("checkings in the red", checking.interest, checking.amount)
        checking.apply_interest()
        print("after applying interest:", checking.amount)
    except (NegativeAmount, NoMoreMoney, TypeError) as e:
        print("ERROR: ", attempt, " | ", e.message)
        pass
