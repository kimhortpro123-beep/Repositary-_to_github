# addition +, substraction - , multiplication * , division / , modulas % , exponentiation ** , Floor Division // ---------------

def num(a,b):
    return a+b
def num1(a,b):
    return a-b
def num2(a,b):
    return a*b
def num3(a,b):
    return a*b
def num4(a,b):
    return a/b
def num5(a,b):
    return a%b
def num6(a,b):
    return a//b
print(num(1,2))
print(num1(1,2))
print(num3(1,2))
print(num2(1,2))
print(num4(1,2))
print(num5(1,2))
print(num6(1,2))


'''
# assignment operator =	x = 5	x = 5	
+=	x += 3	x = x + 3	
-=	x -= 3	x = x - 3	
*=	x *= 3	x = x * 3	
/=	x /= 3	x = x / 3	
%=	x %= 3	x = x % 3	
//=	x //= 3	x = x // 3	
**=	x **= 3	x = x ** 3	
&=	x &= 3	x = x & 3	
|=	x |= 3	x = x | 3	
^=	x ^= 3	x = x ^ 3	
>>=	x >>= 3	x = x >> 3	
<<=	x <<= 3	x = x << 3	
:=	print(x := 3)	x = 3
print(x)
'''
print(x := 3) #mean x=3 print(x) the output is 3

#Ternary operator 

num = int(input("Enter the num here: "))

x = "WEEKEND!" if num > 5 else "Workday"

print(x)

#another example with AI 
while True:
    # 1. Ask for the number input
    num = int(input("Enter the num here (or type a negative number to quit): "))
    
    # 2. Check for a special exit condition (optional alternative to explicit 'quit' prompt)
    if num < 0:
        print("Goodbye!")
        break
        
    # 3. Determine if it's a Weekend or Workday
    x = "WEEKEND!" if num > 5 else "Workday"
    print(x)
    
    # 4. Ask the user if they want to try another number
    choice = input("Do you want to check another number? (y/n): ").lower()
    if choice == 'n':
        print("Exiting loop. Have a good day!")
        break  # This breaks the 'while True' loop
    
    print("-" * 20) # Just a visual divider for the next round

#-------- another example ----

num = 6

x = "Fri" if num == 5 else "Sat" if num == 6 else "Sun" if num == 7 else "weekday"

print(x)

# comparition operator ------

'''
==	Equal	x == y	
!=	Not equal	x != y	
>	Greater than	x > y	
<	Less than	x < y	
>=	Greater than or equal to	x >= y	
<=	Less than or equal to	x <= y
'''

x = 5
y = 3

print(x == y)
print(x != y)
print(x > y)
print(x < y)
print(x >= y)
print(x <= y)

print(1<x<10)
print(10<x and x>2)

#logical operator 'and', 'or', and 'not'

x = 5

print(x>6 and x<7)
print(x<6 or x>3)
# it mean that x<=3 or x>=10 because we has not infront -----
print(not(x > 3 and x < 10))

# Python identity operator has two 'is' and 'is not' --
'''
Identity operators are used to compare the objects, not if they are equal, but if they are actually the same object, with the same memory location:

Operator	Description	Example
is 	        Returns True if both variables are the same object	x is y	
is not	    Returns True if both variables are not the same object	x is not y
'''
#example with the identity operator 

x = ["apple", "banana"]
y = ["apple", "banana"]
z = x

print(x is z)
print(x is y)
print(x == y)

print("*" * 11)
a = ["BMW","Marcedez","Toyota","Nissan"]
b = ["BMW","Marcedez","Toyota","Nissan"]
print(a is b) #output False
print(a is not b) #ouput True

#Python Membership Of operators ----

'''
Membership operators are used to test if a sequence is presented in an object:
 
Operator	                        Description	                                                    Example	
in 	        Returns True if a sequence with the specified value is present in the object	        x in y	
not in	    Returns True if a sequence with the specified value is not present in the object	    x not in y

'''
print("BMW" in a )
print("Volvo" not in a)

text = "Hello World, My name is Lath Kimhorth"

print("H" in text)
print("N" in text)
print("z" not in text)


print(6 & 3)



"""
The & operator compares each bit and set it to 1 if both are 1, otherwise it is set to 0:

6 = 0000000000000110
3 = 0000000000000011
--------------------
2 = 0000000000000010
====================

Decimal numbers and their binary values:
0 = 0000000000000000
1 = 0000000000000001
2 = 0000000000000010
3 = 0000000000000011
4 = 0000000000000100
5 = 0000000000000101
6 = 0000000000000110
7 = 0000000000000111
"""

print(4 & 2)

#Python Operator Procedence ----


print((6 + 3) - (6 + 3))
print(100 + 5 * 3)

print(100 - 3 ** 3)
"""
Exponentiation has higher precedence than subtraction, and needs to be evaluated first.
The calculation above reads 100 - 27 = 73
"""

'''
+x  -x  ~x	Unary plus, unary minus, and bitwise NOT
'''
print(100 + ~3)

"""
Bitwise NOT has higher precedence than addition, and needs to be evaluated first.
The calculation above reads 100 + -4 = 96
"""

print(8 >> 4 - 2)

"""
Bitwise right shift has a lower precedence than subtraction, and we need to calculate the subtraction first.
The calculation above reads 8 >> 2 = 2

More explanation:
The >> operator moves each bit the specified number of times to the right. Empty holes at the left are filled with 0's.

If you move each bit 2 times to the right, 8 becomes 2:
 8 = 0000000000001000
becomes
 2 = 0000000000000010
Decimal numbers and their binary values:
 0 = 0000000000000000
 1 = 0000000000000001
 2 = 0000000000000010
 3 = 0000000000000011
 4 = 0000000000000100
 5 = 0000000000000101
 6 = 0000000000000110
 7 = 0000000000000111
 8 = 0000000000001000
 9 = 0000000000001001
10 = 0000000000001010
11 = 0000000000001011
12 = 0000000000001100
"""

'''
Python Collections (Arrays)
There are four collection data types in the Python programming language:

List is a collection which is ordered and changeable. Allows duplicate members.
Tuple is a collection which is ordered and unchangeable. Allows duplicate members.
Set is a collection which is unordered, unchangeable*, and unindexed. No duplicate members.
Dictionary is a collection which is ordered** and changeable. No duplicate members.
'''

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[2:5])
print(thislist[:4])
#it will count the element in the list start from 0 to 4 mean apple to orange
print(thislist[2:])
thislist[1] = "Blackberry"
thislist[2:3] = ["blackcurrant", "watermelon"]
thislist[0:1] = ["Jack fruit"]
print(thislist)
thislist.insert(1, "Dragon fruit")
thislist.append("Durain")
print(thislist)
car = ["BMW", "Toyota", "Ford"]
thislist.extend(car)
print(thislist)

#------ remove element from the list  

thislist = ["apple", "banana", "cherry", "banana", "kiwi"]
thislist.remove("banana")

# ------ we can remove element from the list with with pop()
thislist.pop(1)
# if we use the pop () with only parenteses it will auto delete to the element at the end -----
print(thislist)

# 'del'  is use to delete the specific element in the list 

del thislist[0]
print(thislist)
del thislist
# we can ordered the element in the list by use 'loop'

phone = ["Iphone","Samsung","Oppo","Vivo"]
for x in phone:
    print(x)
    for i in range(len(phone)):
        print(i)

# another example 