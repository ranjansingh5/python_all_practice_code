#Rule-Based Personal Chat Assistant in Python

import datetime

import time

name = input("Welcome!, Enter your name:")

presentHour = datetime.datetime.now().hour

if 5 <= presentHour <=11:

    print("Good Morning,", name)

elif 11 <= presentHour <= 17:

    print("Good Afternoon,", name)

elif 17 <= presentHour <= 20:

    print("Good Evening,", name)

else:

    print("Good Night,", name)

print("Namaste! Welcome to Your Personal ChatBot")

print("You can ask me basic question, Type 'bye' to exist from the bot")

#Chatbot Memory Creation [dictionary of responses]

responses = {
    "hello": "Hi, welcome. How can I help you?",

    "how are you": "I am very fine. Thank you",

    "who are you": "I am smart AI chatbot",

    "motivate me": "keep going. Every bug of you project makes you a better developer",

    "happy": "Great to hear that",

    "define function": "Function is simple reuseable or readable code without any redudency or dublicacy"
}

# Method/Function to get response of ChatBot

def getResponseOfBot(userQuestion):

    userQuestion = userQuestion.lower()

    for eachKey in responses:

        if eachKey in userQuestion:

            return responses[eachKey] 
        
    return "I am not able to tell that yet. I would learn that soon"

#Take user input

while True:

    userInput = input("Please ask your question:")

    reply = getResponseOfBot(userInput)

    print("Bot Response:", reply)

    if  "Bye" in userInput.lower():
        
        break