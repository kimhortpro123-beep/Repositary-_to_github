#Today is 8/14/2026 we will leant about the list method
# while loop in list
thislist = ["apple", "banana", "cherry"]
i = 0
while i < len(thislist):
  print(thislist[i])
  i = i + 1

#that is the example of 'for' loop 
#use it as while loop
[print(x) for x in thislist]
# make it duplicable of 'apple' -------
fruits = ['apple', 'banana', 'cherry']
newlist = ['apple' for x in fruits]
print(newlist)


import math

def is_prime(n):
    if n <= 1:
        return False
    
    # Check all potential factors from 2 up to sqrt(n)
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
            
    # Only return True after checking ALL factors in range
    return True

#num = int(input("Enter number: "))
#print(f"{num} is prime: {is_prime(num)}")


import math

def is_prime(n):
    if n <= 1:
        return False
    
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
            
    return True

# Main loop that continues until user enters 0
while True:
   # num = int(input("Enter number (0 to quit): "))
    
   # if num == 0:
        print("Goodbye!")
        break  # Exits the loop immediately
        
   # print(f"{num} is prime: {is_prime(num)}\n")

#List Comprehension 

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []

for x in fruits:
  if "a" in x:
    newlist.append(x)
#That is the element with letter 'a' will  fill to the newlist such that apple, banana , mango 
print(newlist)

car = ["Ford", "Toyota"," CYD " ,  "Tesla", "Hyundia","Jeep"]
new_car = []
for x in car:
    if "a" in x:
        new_car.append(x)
print(new_car)

#or we can do it in other ways 
new_car = [x for x in car if 'a' in x]
print(new_car)
fruits = ["apple", "banana", "cherry", "kiwi", "Jack fruit"]
newlist = [x for x in fruits if x != "apple"]
newlist_1 = [x for x in fruits if x == "apple"]
newlist_2 = [x for x in fruits if x!= "Mango"]
newlist_3 = [x for x in range(2)]
newlist_4 = [x for x in range(3) if x < 4]
newlist_5 = [x.upper() for x in fruits]
newlist_6 = ["Hello" for x in fruits]
newlist_7 = [x if x!="banana" else "Orange" for x in fruits]
print(newlist)
print(newlist_1)
print(newlist_2)
print(newlist_3)
print(newlist_4)
print(newlist_5)
print(newlist_6)
print(newlist_7)