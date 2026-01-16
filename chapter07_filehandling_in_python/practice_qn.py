#Q1
#Write to a file
file = open("example.txt", "w")
file.write("Hello, this a file example")
file.close()

#reading from a file
file = open("example.txt","r")#Open the file in read mode
content = file.read()#Read the content of the file
print(content)#print the contents
file.close()#Close the file 

#Q2
# Writing to a file
with open("myfile.txt", "w") as file:
    file.write("Hello, Python\n")
    file.write("This is file handling example.\n")

# Reading from the file
with open("myfile.txt", "r") as file:
    content = file.read()
    print(content)