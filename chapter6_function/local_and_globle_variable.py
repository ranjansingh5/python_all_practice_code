#local and globle basics

x = 10 #globle variable
def show():
    x = 5 #local variable
    print("Insdie function:", x) 

show()
print("Outside function:", x)

#scope of variable
x = 6 #Global variable
def my_function():
  x = 5 #Local variable
  print(x) 
 #call a function
my_function()
print(x)

#lambda function
square = lambda x: x*x
print(square(5))
#using lambda with map
nums =[1,2,3]
squared_nums = list(map(lambda x:x**2,nums))
print(squared_nums)
