#Chapter 01 - Python Variables and Fundamentals
#Q1
print("Hello, Python")
print("Ranjan Singh")
print("Learning Python is Fun!")

#how to print 10 times your name without using loops
print(("Ranjan Singh" + "\n") * 10)

age = 20 #integer
pi = 3.14 #float 
name = "Ranjan" #string
is_raining = True #Boolean
print(age, pi, name, is_raining)


'''To check data types in python'''
print(type(age))
print(type(pi))
print(type(name))
print(type(is_raining))
#Q2
name = input("Enter your name: ")
print("Hello," + name + " Welcome to python.")

#Explicit Conversion
n1 = int(input("Enter first number:"))
n2 = int(input("Enter second number:"))
sum = n1 + n2
print("The sum is:",sum)


a=10
b=5
print(a//b)#floor Division
print(a**b)#Exponentiation


#Membership operator
fruits = ["apple","banana","orange"]
print("apple" in fruits)
print("mango" not in fruits)

#Q3 Take a diameter as input and calculate the area of circle

diameter = int(input("Enter a diameter: "))
r = diameter / 2
pi = 3.14
Area = pi *(r**2) 
print("the area of circle is: ", Area)

#Implicit Conversion (automatically)
x = 5
y = 4.5
z = x + y
print("The value of z is", z)
print("data types of answer is ", type(z))