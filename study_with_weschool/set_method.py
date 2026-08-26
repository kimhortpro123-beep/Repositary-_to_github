
#Sets are used to store multiple items in a single variable.
#Set is one of 4 built-in data types in Python used to store collections of data, the other 3 are List, Tuple, and Dictionary, 
# all with different qualities and usage.
#A set is a collection which is unordered, unchangeable*, and unindexed.
#* Note: Set items are unchangeable, but you can remove items and add new items.

#Create a Set:

thisset = {"apple", "banana", "cherry"}
print(thisset) #creat it in curlybrace

#Duplicates Not Allowed
#Sets cannot have two items with the same value.

thisset1 = {"apple", "banana", "cherry", "apple"}

print(thisset1) #feel like in math when we study set theory

# Note: The values True and 1 are considered the same value in sets, and are treated as duplicates:

example = {1,True,2,"Banana",0,False}
print(type(example))
#Note: The values False and 0 are considered the same value in sets, and are treated as duplicates:
print(example)
# we can use len() method as the list and tuple 

a = len(thisset1)
print(f"The length of thisset1 is: {a}")
#A set can contain different data types:
#example 
A = {"A",10,True,False,"Lath Kimhorth"}
print(A)

#The set() Constructor
#It is also possible to use the set() constructor to make a set.

B=set(("Apple","Banana","Mango","Jack Fruit"))
print(f"The constructor of set is: {B}")
print("papaya" not in thisset1)


#Access Items
#You cannot access items in a set by referring to an index or a key.
#But you can loop through the set items using a 'for' loop, or ask if a specified value is 
# present in a set, by using the 'in' keyword.

#example 

set1 = {"Lath Kimhorth","Lath Kimhong", 1,10,True, False}
for i in set1:
    print(i)
print("Lath Kimhorth" in set1)

#Python set add item 
#Add Items
#Once a set is created, you cannot change its items, but you can add new items.

d = {"K","I","H"}
w = d.add("Papaya")
print(d)

#to add items from another set into the current set, use the update() method.
#exapme we have two set and we want to update the element of the first set into the second 

set_1 = {"Apple","Banana","Papaya","Mango"}
set_2 = {"Brocoli","Spinach","flower"}

set_2.update(set_1)
print(set_2)

#Add Any Iterable
#The object in the update() method does not have to be a set, it can 
# be any iterable object (tuples, lists, dictionaries etc.).

#we can update the element of the set, list, and dictionary with each other.
#Example below I will update the element of set and list 

set_set = {"Lath Kimhorth",True,False,13,"Lath Kimhong"}
list_list = ["Lath Kimhong", "Papaya","Orange"]
set_set.update(list_list)
print(set_set) # We can see the result of the update item from list into set 
print(type(set_set)) #its class is set

# remove set item we can using remove() and discard() but this card is most useful than remove
#example 
set_11 = {"Cap","Helmade","Trilby Hat"}
set_11.remove("Cap")
b = set_11.discard("Helmade")
print(set_11)
print(b)
# Note: If the item to remove does not exist, discard() will NOT raise an error.
# in other ways we can use pop() method to delete the item in the set

animal = {"Dog","Ant","Red Ant"}
animal.pop() #pop we can't use it with argument
#Note: Sets are unordered, so when using the pop() method, you do not know which item that gets removed.
# feel like it is the random delete
print(animal)

#The clear() method empties the set:
#example 

Q = {"Lath","Kimhorth","Kimhong","Sokla","Sokhorng"}
Q.clear()
print(Q)

# The del keyword will delete the set completely:
#example 
Animal_set1 = {"Monkey","Cat","Bear","Bee"}
del Animal_set1
#print(Animal_set1)

#for loop in set 

set_a = {"animal","vihicle","human"}
for x in set_a:
    print(x)

# Python Join Sets
#There are several ways to join two or more sets in Python.

#The union() and update() methods joins all items from both sets.

#The intersection() method keeps ONLY the duplicates.

#The difference() method keeps the items from the first set that are not in the other set(s).

#The symmetric_difference() method keeps all items EXCEPT the duplicates.

# it like the operator of set

'''
Union
The union() method returns a new set with all items from both sets.
'''
E = {1,2,3,4,5,6,7,8,9}
F = {2,3,4,9,10,11,12,13}
G = {"Lath Kimhorth","Lath Kimhong"}
J = E.union(F,G)
print(J)

#You can use the '|' operator instead of the union() method, and you will get the same result.
J = E |F | G
print(J) # it has the same result as the statement above

#Join a Set and a Tuple
#The union() method allows you to join a set with other data types, like lists or tuples.

#The result will be a set

R = {1,2,3,4,5,6}
l =("Horth",1,2,4,5)
k = R.union(l)
print(k) # The result is the union between set and tuple

#Note: The  '|' operator only allows you to join sets with sets, and not with other data types 
# like you can with the  union() method.

#Update
#The update() method inserts all items from one set into another.

#The update() changes the original set, and does not return a new set.
# exapmle with 3 set I want to upadate the item all of them into set 1

w = {1,2,3,4,5,6}
b = {"Lath Kimhorth","Lath Kimhong","Lorn Sokhorng"}
n = {100,110,200,1999}
w.update(b,n)
print(w)
#Note: Both union() and update() will exclude any duplicate items.
a ={1,1,4,5,6}
b= {4,5,1}
a.update(b)
print(a) # the result is {1,4,5,6}

#Intersection
#Keep ONLY the duplicates
#The intersection() method will return a new set, that only contains the items that are present in both sets.

set_3 = {"Google","Microsoft","apple"}
set_4 = {"Google","Sony","Samsung"}
st_5 = set_3.intersection(set_4)
print(st_5) #The result is only Google

#You can use the '&' operator instead of the intersection() method, and you will get the same result.
st_5 = set_3 & set_4
print(st_5)
# Note: The '&' operator only allows you to join sets with sets, and not with other data types like you can 
# with the intersection() method.

#Intersection
#Keep ONLY the duplicates
#The intersection() method will return a new set, that only contains the items that are present in both sets.
v = {"set","Boolean","Dictionary"}
i = {"stored","data","list","set"}
v.intersection_update(i)
print(f"The answer of this intersetion is: {v}")

# The values True and 1 are considered the same value. The same goes for False and 0.
set__1 = {"apple", 1,  "banana", 0, "cherry"}
set__2 = {False, "google", 1, "apple", 2, True}

set3 = set__1.intersection(set__2)

print(set3)

# Difference
# The difference() method will return a new set that will contain only the items from the first set that are not 
# present in the other set.

set__3 = {"Sun","Moon","Earth"}
set__4 = {"Sun","Jupiter","Niotun","Galaxy"}
set__5 = set__3.difference(set__4)
print(f'The difference operation of set is: {set__5}')

# You can use the '-' operator instead of the difference() method, and you will get the same result.
set__5 = set__3 - (set__4)
print(set__5) # same result as the staement above

# Note: The - operator only allows you to join sets with sets, and not with other data types
#  like you can with the difference() method.

#Use the difference_update() method to keep only the items from the first set that are not present in the other set:
#example 

# Symmetric Differences
# The symmetric_difference() method will keep only the elements that are NOT present in both sets.

hr = {"House","Home","Pagoda","Church"}
rh = {"Building", "School","Church","House"}
htr = hr.symmetric_difference(rh)
print(f'The result of the symmetric difference is: {htr}')

# You can use the ^ operator instead of the symmetric_difference() method, and you will get the same result.
htr = rh ^ hr
print(htr) # Same result as the statement above

# Note: The ^ operator only allows you to join sets with sets,
#  and not with other data types like you can with the symmetric_difference() method.

#The symmetric_difference_update() method will also keep all but the duplicates, but 
# it will change the original set instead of returning a new set.

hy = {"animal","nature","wild","forest"}
ht = {"animal", "water fall","Mountan","jungle"}
hy.symmetric_difference_update(ht)
print(hy)

#Python frozenset
#frozenset is an immutable version of a set.

#Like sets, it contains unique, unordered, unchangeable elements.

#Unlike sets, elements cannot be added or removed from a frozenset.

# we create the frzenet by constructor 

a = frozenset({"Apple","Banana","Papaya"})
print(a)
print(type(a))

# frozen method 
# copy() method

fs = frozenset({"Bear","Bee","Boy"})
sf = fs.copy()
print(f"The result of sf is:{sf}")

#difference method 
# example

p = frozenset({"big","small","medium","tall","short"})

k = frozenset({"fat" , "long","over","small","tall"})

o = p - k
print(f"The result of difference is: {o}")

# intersection() method 
j = p.intersection(k)
l = p & k
print(f"The intersection of l is: {l}")
print(j)

#isdisjoin() method
# Returns True if there is NO intersection between two frozensets
set_a = {"animal","human","tree","nature"}
set_b = {"human", "fruit","city"}
set_c ={"graape","apple","car","house"}
print(set_a.isdisjoint(set_b))
print(set_a.isdisjoint(set_c))

# issubset() method 
print(set_a.issubset(set_c))
print(set_a.issubset(set_b))

# symmetric_difference(),' ^ ' ,  method 
#we will example with the two frozenset

i = frozenset({1,2,3,4,5,6,7,8})
j = frozenset({3,4,5,6,7,8,9,10,11})
a = i.symmetric_difference(j)
print(f"The symmetric_difference result is: {a}")
print(i^j)

#union(), '|' method 
b =i.union(j)
print(f"The union result is: {b}")
print(i | j)
# updaate() set method or we use the symbol '|='

x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}

x |= y

print(x)

# Join more than one set with the '|=' operator:
#example we have three set 