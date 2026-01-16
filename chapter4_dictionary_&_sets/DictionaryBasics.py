#DictBasics

student ={
     "name" : "Ranjan Singh",
     "City" : "Janakpur",
     "age" : 20,
     "rollno" : 5
}
print(type(student))
print(student["name"])
print(student)
print(student["City"])
student["City"] = "Kathmandu" #Updating items
print(student)
student["favsubject"] = "Maths" #Adding items
print(student)
student.pop("age") #remove items
print(student)
print(student.keys())

#Dictionaries example
student ={"name":"Ranjan","age": 20,"grade":"A"}
print("Name:",student["name"])
print(student)
    #Add a new key-value pair
student ["major"] = "IT"
print(student)
    #Use dictionaries method
print(student.keys())
print(student.values())

#create a dictionaries
employee ={"name":"Ram","age": 25, "department":"Finance"}
print("employee details:")
print("Name:", employee["name"])
print(employee)