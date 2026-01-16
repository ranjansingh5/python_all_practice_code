age = 25
print("My age is:", age)


n1 = int(input("Enter first number:")) 
n2 = int(input("Enter second number:"))
product = n1 * n2
print("The product is:",product)

#take num as input, convert to float and print both original & converted value with their data types

num = input("Enter a value: ")
ConvertedValue = float(num)
print("Original Value is :", num,  "Data Type", type(num))
print("ConvertedValue is:", ConvertedValue, "Data Type", type(ConvertedValue))

#Q3
x = int(input("Enter first number:"))
y = int(input("Enter second number:"))
if x > y:
 print("The first number is greater than the second.")
else:
 print("The first number is not greater than the second.")


#Take input celsius and print its equivalent in fahrenheit and kelvin
#take input celsius
celsius = float(input("Enter a value: "))

#print fahrenheit and kelvin equilivent to celsius
fahren = (celsius *(9/5) +32)
kelvin = celsius + 273.15 
print("Fahrenheit value:", fahren)
print("Kelvin value is:", kelvin)