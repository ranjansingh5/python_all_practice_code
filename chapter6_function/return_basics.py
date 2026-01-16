# Return Statement

def squqre(num):
    return num*num
result = squqre(4)
print(result)

# Return Statement Example
def multiply(a=5 ,b=5):
    return a*b

print(multiply(10,10))
result = multiply(5,4)
print(result)

#write a function square(num) that returns the square of a number.

def square(num = 10):
    return num**2

print(square(5))

# Write a function that takes a string and returns the count of vowels and consonants separately.

def countVowConso(userInput):
    vowels = "aeiouAEIOU"

    countVowel = 0
    countConsonants = 0

    for eachChar in userInput:
        if(eachChar.isalpha()):
            if(eachChar in vowels):
                countVowel += 1
            else:
                countConsonants += 1
    return countVowel, countConsonants

#function Call

vowels, consonants = countVowConso("Ranjan Singh")
print(vowels, consonants)


#define a function convert_to_upper(word) that returns the uppercase version of the string.

def convert_to_upper(word):
    return word.upper()

result = convert_to_upper("hello")
print(result)  


#create a function full_name(fname,lname) that returns the full name joined with a space.
def full_name(fname, lname):
    return fname + " " + lname

print(full_name("Ranjan", "Singh"))  

