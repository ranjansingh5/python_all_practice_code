class Student:
    schoolName = "ABC School"

    def __init__(self, name, course):
        #print ("Whenever a new object is created I am automatically")
        #print(self)
        self.name = name
        self.course = course

student1 = Student("Ranjan", "Btech") #init method will be called
print("Student1 Name-", student1.name)
print("Student1 Course-", student1.course)

student2 = Student("Ram", "BIT")
print("Student2 Name-", student2.name)
print("Student2 Course-", student2.course)

