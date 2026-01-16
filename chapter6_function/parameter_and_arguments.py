#function defination with parameters
           #default value
def average(a=5,b=5):
    averageValue = (a+b)/2
    print(averageValue)

#Function Calling with arguments
average(5,10)
average(4,8)
average()

#default argument
 #function with a default argument
def greet(name="Guest"):
    print("Hello",name)
#calling function without argument
greet()
#Calling function with argument
greet("ranjan")


#Write a function show_age(name, agr) that prints: "Ranjan Singh is 20 years old".

def show_name(name, age):
    print(f"{name} is {age} years old")

show_name("Ranjan Singh", 20)

#Write a function fav_food(food) that prints "Ranjan loves <food>.

def fav_food(food):
    print(f"Ranjan singh loves {food}")

fav_food("banana")