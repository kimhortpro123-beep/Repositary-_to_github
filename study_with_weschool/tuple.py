'''
Tuples are used to store multiple items in a single variable.

Tuple is one of 4 built-in data types in Python used to store collections of data, the other 3 are List, Set, and Dictionary, all with different qualities and usage.

A tuple is a collection which is ordered and unchangeable.

Tuples are written with round brackets*.
'''
thistuple = ("apple", "banana", "cherry")
print(thistuple)

#tuple can create without the parentheses
#example 

this_tuple = "Banana", "Apple" , "Papaya"
print(this_tuple)
#in tuple the element unchangable, ordered, and duplicate

this_tple_1 = ("Car","Motor","Bikecicle","Motor")
print(this_tple_1) 

#tuple lenth represent by len()

print(len(thistuple)) # len() in tuple is use like list it count the element of the tuple 

# create the tuple with one item we need to put the cammas infront of the element
tuple_1  = ("Mango",)
print(type(tuple_1))
#if we don't put the cammas infront of it 
tuple_2 = ("Mango")
print(type(tuple_2)) #the output is string 

#creat ampty tuple 

car = ()
print(type(car)) # the output is class tuple 

#String, int and boolean data types. 
tuple1 = ("apple", "banana", "cherry")
tuple2 = (1, 5, 7, 9, 3)
tuple3 = (True, False, False)
print(type(tuple1)) #tuple string
print(type(tuple2)) #tuple integer
print(type(tuple3)) #tuple boolean

#A tuple with strings, integers and boolean values.
# it mix the elemrnt of the data type

tuple4 = ("abc", 34, True, 40, "male")
print(tuple4)

#we can creat the tuple by constructor

a =tuple(("A","B","C","D"))
print(type(a))

#Acces tuple item 

b = tuple1[1]
print (b)

#negative index in tuple 
#Negative Indexing
#Negative indexing means start from the end.
#-1 refers to the last item, -2 refers to the second last item etc.
c = tuple1[-1]
print(c)

'''
Range of Indexes
You can specify a range of indexes by specifying where to start and where to end the range.
When specifying a range, the return value will be a new tuple with the specified items.
'''

thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
a = input("enter the element in the list: ")
print(thistuple[2:5])
print(thistuple[2:]) 
print(thistuple[:5])
print(thistuple[-4:-1])

'''
Check if Item Exists
To determine if a specified item is present in a tuple use the in keyword:

'''
if a in thistuple:
    print("Yes, it is in the tuple!")
else:
    print("No, it hasn't in the tuple!")

'''
Python - Update Tuples
Tuples are unchangeable, meaning that you cannot change, add, or remove items once the tuple is created.

But there are some workarounds.

Change Tuple Values
Once a tuple is created, you cannot change its values. Tuples are unchangeable, or immutable as it also is called.

But there is a workaround. You can convert the tuple into a list, change the list, and convert the list back into a tuple.
'''
#example 
a = ("BMW","Corola","Hummer","Rabicon","Rangrover")
b = list(a)
b[1] = "Lexeus"
a = tuple(b)
print(a)

'''
Python - Update Tuples
Tuples are unchangeable, meaning that you cannot change, add, or remove items once the tuple is created.

But there are some workarounds.

Change Tuple Values
Once a tuple is created, you cannot change its values. Tuples are unchangeable, or immutable as it also is called.

But there is a workaround. You can convert the tuple into a list, change the list, and convert the list back into a tuple.
'''
x = ("Mazada","Honda","Suzuki")
y = list(x)
y.append("Yamaha")
x =tuple(y)
print(x)

#2. Add tuple to a tuple. You are allowed to add tuples to tuples, so if you want to add one item, (or many)
# , create a new tuple with the item(s), and add it to the existing tuple:
z = (1,2,3,4,5)
s = (6,) #singleton tuple
h = z + s
print(h) #the result of adding tuple

#Python - Unpack Tuples
#Unpacking a Tuple
#When we create a tuple, we normally assign values to it. This is called "packing" a tuple:

#example of packing tuple 
fruit_x =("Banana","Apple","Papaya")
#example of unpacking tuple 

(Yellow , Green , Red) = fruit_x
print(Yellow)
print(Green)
print(Red)
#feel like dictionary that when we call pair of key-value .

#loop tuple we use it as in the list 


thistuple_10 = ("Airplane","Car","Motor","Airplane")
for x in thistuple_10:
    print(x)

#Loop Through the Index Numbers
#You can also loop through the tuple items by referring to their index number.
#Use the range() and len() functions to create a suitable iterable.

for i in range(len(thistuple_10)):
    print(thistuple_10[i]) #it is the same way as above 

#Using a While Loop
#You can loop through the tuple items by using a while loop.
#Use the len() function to determine the length of the tuple, then start at 0 and loop your way 
# through the tuple items by referring to their indexes.
#Remember to increase the index by 1 after each iteration.
i = 0
while i < len(thistuple_10):
    print(thistuple_10[i])
    i+=1

#Join Two Tuples
#To join two or more tuples you can use the + operator:

h = ("Cow","Hend","Monkey","Bee")
o = ("dog","cat","Elephan")
r = h + o
t = h*2
print(f"The join tuple is: {r}")
print(t) #note that we can multiply tuple 
#we can count the element in the tuple

g = thistuple_10.count("Airplane") 
print(f"We have the duplicate element of it is: {g}")

#index() method use to know element position 
# it syntax is tuple.index(value, start, end)
f = h.index("Monkey")
print(f"The index of monkey is: {f}")
