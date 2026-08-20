#task 17  
try:
    f = open("file.txt", "a") 
    f.write("\nHello Jomnum Tech, my name is Lath Kimhorth!")
    f.close()
except FileExistsError:
    print("File already exist")