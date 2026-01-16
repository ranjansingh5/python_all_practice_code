'''#Write a python program to print numbers from 1 to 10 using a while loop.

i=1
while i<=10:
    print(i)
    i+=1

#write a program to print numbers from 10 down to 1 using a while loop.

j = 10
while j>=1:
    print(j)
    j=j-1

#WAP to print all even numbers between 1 to 50 using while loop

num = 1
while num<=50:
    if(num%2 == 0):
        print(num)

    num = num+1

#WAP that prints the sum of first n natural numbers.
#For example , if n = 5, then output should be 1+2+3+4+5 = 15

n = int(input("Enter a number:"))
sum = 0

while n>=1:
   sum = sum+n
   n= n-1

print("Sum=",sum)
print("n=",n)

#WAP to print this pattern using a while loop:
#*
#* *
#* * *
#* * * *

n=1

while n<=4:
    print("*" * n)
    n = n+1

print("We are out of the while loop. and value of n should be 5. Is it 5? check :5", n)

#Ranjan wants to print his name 5 times, but each time with a number in front of it. Write a program using a while loop that prints:

n = 1

while n<=5:
    print(n ,"Ranjan Singh")
    n=n+1
'''
#WAPtp print the multiplication table of any number using a while loop.
#(Hint: Start i = 1 and run the loop until i <= 10.)
n = int(input("Enter a number:"))
i = 1

while i<=10:
    print(f"{n}*{i} = {n*i}")
    i=i+1
