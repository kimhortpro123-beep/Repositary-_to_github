#apend method ------

list = ["Banana","Apple","Mango","Jack Fruit"]
list.append("Strawbery")
print(list)

#example with the vehicle brand name -----

a = ["apple", "banana", "cherry"]
b = ["Ford", "BMW", "Volvo"]
a.append(b)
print(a)

#clear method is one of the method in list that we use to remove all the element in the list -----
list = ["Banana","Apple","Mango","Jack Fruit"]
list.clear()
print(list)

# copy methode is use to copy all of the elements in the list -----

list = ["Banana","Apple","Mango","Jack Fruit"]
list.copy()
print(list)

#----- boolean is use to define the statement that it is true or false ------
#the comparision of the values
print(10>9)
# the output is true 
print(10<9)
#the output is False
print(10==9)
#the output is False

print(bool("Hello"))
print(bool(15))
bool(False)
bool(None)
bool(0)
bool("")
bool(())
bool([])
bool({})
# another example of boolean
class myclass():
  def __len__(self):
    return 0

myobj = myclass()
print(bool(myobj))
# check that it is a integer or not -----
x = 200
print(isinstance(x, int))

#------
def myFunction() :
  return True
if myFunction():
  print("YES!")
else:
  print("NO!")
# in boolean 1 is the value of True and 0 is the value of False
print(bool(1))
print(bool(0))

#sort is use to order the element in the list 
#for letter it show the result as below 

list1 = ["iphone","samsung","Hauwei","oppo"]
list1.sort()
print(list1)
#for number we will see the result as below 

lis2 = [10,9,5,12,7]
lis2.sort()
print(lis2)
#reverse_sort is oposite to sort 
# we can see the example below 

lis2.sort(reverse = True )
print(lis2) # the ouput is order from the lage number to small number 

# copy_list method is used to copy the element from the obviuse list 
#example 

list3 = list1.copy()
print(list3)

#or we can use list() method to copy the element 

computer = ["Asus","Macbook","Lenovo","HP","Dell"]
#computer_1 = list(computer)
#print(computer_1)

# or we can use slide[:]

#computer_1 = computer[:]
#print(computer_1)

#join two lists method 

car1 = ["Hyundai","Volvo","Jeep","Toyota"]
car2 = ["BMW","Mazada","Lexus","Landrover"]
car3 = car1 + car2
print(car3) # the output is combine the elements of this two list to new one list that name is list3

# or in other ways we can use append 
for x in car1:
  car2.append(x)
print(car2) # in this way the all element of list is join to car2 

# extend list method we will see the example below 

car1.extend(car2)
print(car1)

#list method --- 
A = ["Car","Motor","Electric car"]
A.clear()
A.append("Elcetric Motor")
print(A)
# coun is use to count the element of the list from the start sequence to element we define to count
#example 
A.count("Car")
print(A)

# sort and sort(reverse = True)
# A function that returns the length of the value:
def myFunc(e):
  return len(e)

cars = ['Ford', 'Mitsubishi', 'BMW', 'VW','Toyota']

cars.sort(key=myFunc)
print(cars) #this function is sort from letter to letters
#for oposite with this 
cars.sort(reverse=True, key=myFunc)
print(cars) #we see the result is oposite to above 

