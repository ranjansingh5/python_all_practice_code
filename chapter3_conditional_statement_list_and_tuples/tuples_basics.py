#tuples basics
studenttuple = ("Ram", "Shyam","Sita","Shyam")

#studenttuple[1] = "Hari" Tuples are imutable / not changable

print(studenttuple[1])

#emptytuple

emptytuple = ()
print(type(emptytuple))
singletuple =(1,)
print(type(singletuple))
print(studenttuple.index("Ram"))
print(studenttuple.count("Shyam"))

#Tuples(Once created, it's element cannot be modified) example
person = ("John",25,"Engineer")
print(person[0])#First
print(person[-1])#last

