#WAP using for and range() to print all even numbers between 1 and 20.

for i in range(2,21,2):
    print(i)

#(Multiplification table using for loop)
num = int(input("Enter  a number: "))
for i in range(1,11):
  print(f"{num} * {i} = {num * i}")

#(Even numbers between 1 and 50 using a for loop)
for num in range(1,51):
    if num % 2 == 0:
        print(num)

#Show Prime number
num = int(input("Enter a number:"))
if num > 1:
    for i in range(2, num): #loop runs from 2 to num-1
      if num % i == 0:
        print(num,"It's not a prime number.")
        break 
    else:
        print(num,"It's prime number.")
else:
    print(num,"it's not prime number.")


#Goal:
#Print a countdown before something "exciting" happens (like "Lanching.
# "Happy New Year!").

import time 
count = int(input("Enter the counter num:"))
print("\n Countdown Starts Now: ")

for i in range(count,0,-1):
    print(i)
    time.sleep(1)

print("\nWOHOO! Happy New Year")