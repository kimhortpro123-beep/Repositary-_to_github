#using 'with' statement 
FILE_NAME = "New_text.txt"
CREATE_MODE = "a"
READ_MODE ="r"
with open(FILE_NAME,CREATE_MODE) as file:
    file.write("New tex file has created!\n")

with open(FILE_NAME,READ_MODE) as file :
    files = file.readline()
    for i in files:
        print(i)
