"""#Question on slicing
#take input and print middile 3 character and last 2 character

str = input("Enter a value:")
mid = len(str)//2
output1 = str[mid-1:mid+2]
print(output1)

output2 = str[-2:]
print(output2)

#convert text-based emotions into emojis.

msg = input("Enter your message:")
msg = msg.replace(":)", "😊")
msg = msg.replace(":(", "❤️")
msg = msg.replace(":D","😘")
msg = msg.replace(";)","👌")

print(msg)
"""
#write a program that takes a sentence and prints. -total chracter, uppercase version, lowercase version
sen = input("enter a sentence:")
print(len(sen))
print(sen.upper())
print(sen.lower())