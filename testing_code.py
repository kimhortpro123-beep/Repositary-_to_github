#the code is from Jomnum Tech lesson 

#protected membeer
class Protected:
    def __init__(self):
        self._age = 30  # Protected attribute
class Subclass(Protected):
    def display_age(self):
        print(self._age)  # Accessible in subclass
class Person:
    def my_age(self):
        print(self._age) # Not accessible, will raise AttributeError
obj = Subclass()
obj.display_age()

#private member

class person:
    def __init__(self):
        self.__salary = 5000
    def get_salary(self):
        return self.__salary
person = person()
print(person.get_salary())

#declaring Protected and Private method 

class Bankaccount:
    def __init__(self):
        self.__balance = 5000  #Private member 

    def show_balance(self):    #Protect member
        print(f"The update Balance is {self.__balance}")

    def update_balance(self, amount): #Private emember 
        self.__balance+=amount

account = Bankaccount()

account.update_balance(1000)
account.show_balance()

#Getter and Setter method 
'''
Getter and Setter Methods
In Python, getter and setter methods are used to access and modify private 
attributes safely. Instead of accessing private data directly, these methods 
provide controlled access, allowing you to:
• Read data using a getter method.
• Update data using a setter method with optional validation or restrictions.

'''
class Emplyee:
    def __init__(self):
        self.__salary = 2000 #private member 
    def get_salary(self):  #getter
        return self.__salary 
    def set_salary(self, amount): #setter
        if amount > 0:
            self.__salary = amount
emp = Emplyee()
print(f"The initial salary is: {emp.get_salary()}")

emp.set_salary(4000)
print(f"The update salary is: {emp.get_salary()}")

'''
Data Abstraction 
Abstraction hides the internal implementation details while exposing only the 
necessary functionality. It helps focus on "what to do" rather than "how to do it."
ABC and abstractmethod in Python
Python provides the abc module (Abstract 
OOP.

'''
#Data Abstraction
 