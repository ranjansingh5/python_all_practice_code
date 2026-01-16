#if Statement
age = 18
if age>=18:
    print("You are elibible to vote.")

#elif statenemt
marks = 75
if marks >= 90:
    print("Grade:A")
elif marks >= 75:
    print("Grade:B")
elif marks >= 60:
    print("Grade:c") 
else:
    print("Grade:D")    

#else statement
temperature = 15
if temperature > 30:
    print("It's hot outside")
elif temperature > 20:
    print("It's warm outside")
else:
    print("It's cold outside")

#Nested conditional statement
num = 10
if num > 0:
    if num % 2 == 0:
        print("It's is positive and even")
    else:
        print("It's is negative and odd")
else:
    print("The number is zero")
