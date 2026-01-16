#Create a class Car with attriute brand = "Scorpio".

class Car:
    brand = "Scorpio"

obj1 = Car()
print("Brand name is -", obj1.brand)


#Create a class Laptop with attributes: brand, RAM, price
#Create 2 objects with different values.

class Laptop:
    brand = "default"
    RAM = "8GB"
    price = "1 Lakh"

laptop1 = Laptop()
laptop1.brand = "Macbook"
laptop1.RAM = "16GB"
print("Laptop1 Brand -", laptop1.brand)

laptop2 = Laptop()
laptop2.brand = "HP"
print("Laptop2 Brand -", laptop2.brand)

#Create class Student that takes 3 marks and has a method average().

class Student:
    def __init__(self, name, listOfMarks):
        self.name = name
        self.listOfMarks =listOfMarks

    def average(self):
        sum = 0
        for eachValue in self.listOfMarks:
            sum = sum+eachValue

        average = sum/3
        print("Average is:", average)

Student1= Student("Ranjan", [90 , 98, 99])
Student1.average()

#Write a program to create a class for a rectangle and calculate its area
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

# Create object of Rectangle
rect1 = Rectangle(5, 3)

# Calculate and print area
print("Length:", rect1.length)
print("Width:", rect1.width)
print("Area of rectangle:", rect1.area())

#Design a class to store student details and display them
class Student:
    def __init__(self, name, age, roll_no):
        self.name = name
        self.age = age
        self.roll_no = roll_no

    def display_details(self):
        print("Student Details:")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Roll No:", self.roll_no)

# Create object of Student
student1 = Student("Ravi Kumar", 20, "A101")
student1.display_details()


#class and object example
#defining a class
class Car:
   def __init__(self, brand, model):
       self.brand = brand #Attribute
       self.model = model #Attribte

   def display(self): #Method
       print(f"Car: {self.brand} {self.model}")

#Creating objects from the class
car1 = Car("Toyota", "Corolla")
car2 = Car("Tesla","Model 3")

#Accessing object methods
car1.display()
car2.display()

#Inheritance example
# Parent class
class Parent:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"I am the parent, my name is {self.name}.")

# Child class
class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name)  # Call parent's constructor
        self.age = age

    def play(self):
        print(f"I am {self.name}, and I am {self.age} years old. I love playing!")

# Create objects and call methods
parent1 = Parent("John")
parent1.speak()      # Parent's method

child1 = Child("Emma", 10)
child1.speak()       # Inherited from Parent
child1.play()        # Child's own method

#Encapsulation example
class BankAccount:
    def __init__(self, account_number, balance):
        # Private attributes (not directly accessible outside the class)
        self.__account_number = account_number
        self.__balance = balance

    # Getter method for account number
    def get_account_number(self):
        return self.__account_number

    # Getter method for balance
    def get_balance(self):
        return self.__balance

    # Setter method to deposit money (controlled modification)
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New Balance: {self.__balance}")
        else:
            print("Invalid deposit amount.")

    # Setter method to withdraw money
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew {amount}. New Balance: {self.__balance}")
        else:
            print("Invalid or Insufficient funds.")

# Example usage
acc = BankAccount("123456789", 5000)

# Access balance via method, not directly
print("Account Number:", acc.get_account_number())
print("Balance:", acc.get_balance())

# Update balance using deposit/withdraw methods
acc.deposit(2000)
acc.withdraw(1000)

#Polymorphism Example
class Dog:
    def speak(self):
        return "Woof!"
class Cat:
    def speak(self):
        return "Meow!"

class Cow:
    def speak(self):
        return "Moo!"

# Function that works for any animal
def animal_sound(animal):
    print(animal.speak())

# Create objects
dog = Dog()
cat = Cat()
cow = Cow()

# Same function, different behaviors (polymorphism)
animal_sound(dog)  # Woof!
animal_sound(cat)  # Meow!
animal_sound(cow)  # Moo!

#Abstraction Example
from abc import ABC, abstractmethod

# Abstract class
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass  # Abstract method (no implementation here)

    @abstractmethod
    def perimeter(self):
        pass

# Concrete class 1
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

# Concrete class 2
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

    def perimeter(self):
        return 2 * 3.14 * self.radius

# Create objects
rect = Rectangle(5, 3)
circle = Circle(4)

print("Rectangle Area:", rect.area())
print("Rectangle Perimeter:", rect.perimeter())
print("Circle Area:", circle.area())
print("Circle Perimeter:", circle.perimeter())
