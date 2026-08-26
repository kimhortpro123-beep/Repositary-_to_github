#Abstraction in python 

from abc import ABC,abstractmethod

class person(ABC):
    @abstractmethod
    def show_profile(self):
        pass
class student(person):
    def show_profile(self):
        print("--- Student Profile ---")
        # You can call the other methods inside here to make it functional
        self.show_name()
        self.show_age()
        self.show_grade()
        self.show_gender()
        print("-----------------------")
    def show_name(self):
        print("This is student name ")
    def show_age(self):
        print("This is student age")

    def show_grade(self):
        print("This is student grade")
    def show_gender(self):
        print("This is gender")
st1 = student()
st1.show_profile()
st1.show_name()
st1.show_age()
st1.show_grade()
st1.show_gender()

# onather example ----

from abc import ABC, abstractmethod

class school(ABC):
    def __init__(self, name, year):
        self.__name = name
        self.__year = year
        
    @property
    def name(self):
        return self.__name
        
    @property
    def year(self):
        return self.__year

    @abstractmethod
    def show_name(self):
        pass
        
    def show_year(self):
        print(f"School has been operating for {self.__year} years")

class teacher(school):
    def __init__(self, name, year, position):
        # Fixed: Added parentheses to super()
        super().__init__(name, year) 
        self.__position = position

    def show_name(self):
        # Fixed: Replaced self.show_name with self.name to pull the property value
        print(f"Teacher name is {self.name}, Position: {self.__position}")

class student(school):
    def __init__(self, name, year, major):
        # Fixed: Added a constructor for student to handle the 3rd argument (major)
        super().__init__(name, year)
        self.__major = major

    def show_name(self):
        print(f"Student name is {self.name}, Major: {self.__major}")
#Teacher position 
t1 = teacher("Vanndy", 3, "English")
t1.show_name() 
#student position 
s1 = student("Lath Kimhorth", 5, "Mathematic")
s1.show_name()

msg = 'It\'s a sunny day'
quote = "She said, \"Hello!\"" 
print(msg)
print(quote)      

#String Slicing: This is when you can extract portions of a string. Here is the basic syntax:
#str[start:stop:step]

#in Operator: This returns a boolean that specifies whether the character or characters exist in the string or not:
