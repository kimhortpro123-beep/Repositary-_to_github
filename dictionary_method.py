# dictionary method 

car = {"Brand" : "Ford",
       "Model" : "Mustang",
       "Year"  : 1999}
#car.clear()
#print(car)

#copy method in dictionary 

x = car.copy()
print(x)

#list insert method ----

fruit = ["apple","banana","chery","mango"]
fruit.insert(1, "papaya")
print(fruit)

#fromkey() in dictionary method

x = ('key1', 'key2', 'key3')
y = ['none']
thisdict = dict.fromkeys(x,y)

print(thisdict)

#python dictionary get() method 

car = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

x = car.get("price", 12000)
a = car["brand"]
print(x)
print(a)
y=car.keys()
print(y)
z= car.values()
print(z)
car["color"] = "Red"
print(z)

#Get Items
#The items() method will return each item in a dictionary, as tuples in a list.

motor = {"Brand" : "Honda",
         "Model" : "Dream 2023",
         "Year"  : "2023"}
g = motor.items()
print(g) #items() method is use tp order the dictionary into list element 
motor["Color"] = "Black and Yellow"
print(g)

#Check if Key Exists
#To determine if a specified key is present in a dictionary use the in keyword:

Animal = {"name" : "Coco",
          "high" : "100cm",
          "type" : "Buldog",
          "born" : "01/Mach/2013"}
if "name" in Animal:
    print("Yes name is the key of dic! ")
else:
    print("No, it not the path of the dictionary!") 

#Change Values
#You can change the value of a specific item by referring to its key name:
Animal["born"] = "02/May/2026"
print(Animal["born"])

# update() method:
Animal.update({"type" : "Cat"})
print(f'The animal type has update to: {Animal["type"]} Moew Moew')