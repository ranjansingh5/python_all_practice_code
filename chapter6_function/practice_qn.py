#Write a function named welcome_message() that prints "Welcome to python Programming!" three times.

def welcome_message():
    print("Welcome to Python Programming!")

welcome_message()#function is being called
welcome_message()
welcome_message()

#Define a function inspire() that prints a motivational quote with your name.

def inspire():
    print("You are the master of your destiny: Ranjan Singh")

inspire()

#parameter and argument questions
#Write a function show_age(name, agr) that prints: "Ranjan Singh is 20 years old".

def show_name(name, age):
    print(f"{name} is {age} years old")

show_name("Ranjan Singh", 20)

#Write a function fav_food(food) that prints "Ranjan loves <food>.

def fav_food(food):
    print(f"Ranjan singh loves {food}")

fav_food("banana")

#Return statements questions

#write a function square(num) that returns the square of a number.

def square(num = 10):
    return num**2

print(square(5))

#Q1 return count of vowel
text = "Learning Python is fun"
vowels = "aeiouAEIOU"
count = 0
for char in text:
    if char in vowels:
        count += 1
print("Number of Vowels:", count)

#Write a function that takes a string and returns the count of vowels and consonants separately.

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

