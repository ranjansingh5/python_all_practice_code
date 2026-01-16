#take input and print positive if num is grater than zero and so on
# num = int(input("Enter a number:"))

# if(num>0):
#     print("Positive")
# elif(num==0):
#     print("Zero")
# else:
#     print("Negative")

#Q1
num = int(input("Enter a integer:"))
if num == 0:
  print(" The number is zero")
else:
  if num % 2 == 0:
    print("It's positive number")
  else:
    print("It's negative number")

#Q2
num = int(input("Enter a Integer:"))
if num > 100:
  print("It's lagre")
else:
  print("It's small")

#Q3
year = int(input("Enter a year: "))
if(year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
  print(f"{year} is a Leap Year") #(f"") stand for formatted string, it allows you to expression directly inside a string using curly braces{}.
else:
  print("f{year} is not a Leap Year")

#Take 3 food and store in list, print list and lentgth

# food1 = input("Enter a food1:")
# food2 = input("Enter a food2:")
# food3 = input("Enter a food3:")

# foodlist = [food1, food2, food3]

# print(foodlist)
# print(len(foodlist))

#tuples assignment
#1 ask the user for their 3 favourite movies and store them in a list.

movie1 = "kgf chapter 1"
movie2 = "Ramayan"
movie3 = "toxic"

movietuples = (movie1, movie2, movie3)
print(movietuples) 

#create a tuple of marks (87,64,33,95,76) and print the height and lowest marks using max() and min().

# marks = (87,62,33,95,76)
# print(max(marks))
# print(min(marks))

#Just practice
marks = int(input("Enter your marks:"))

if marks >= 80:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Grade D")