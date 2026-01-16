#Create a dictionary named marks to store marks of 3 subjects.
#Add the subjects one by one print the final dictionary

marks = {}
print(type(marks))

marks["Maths"] = 99
marks["computer"] = 95
marks["Accounts"] = 98

print(marks)

#sets Questions

#you are given a list of programming languages:
#["Python","Java","C++","Python","Java","C"]
#Convert it into a set and print how many unique languages Ranjan knows

programminglist = ["Python","Java","C++","Python","Java","C"]
print(type(programminglist))

programmingSet = set(programminglist)
print(type(programmingSet))
print("Ranjan knows these many languages", len(programmingSet))