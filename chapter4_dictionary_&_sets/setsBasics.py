#setBasics
languages = {"python", "C++", "java", "JS", "python"}
print(type(languages))
print(languages)
languages.add("C")
print(languages)
languages.remove("python")
print(languages)
#stes do not entertain dublicacy

emptyset = set()#emptyset
print(emptyset)
nums = {1,4,5,7}#nonempty
print(nums)

#Sets example
numbers ={1,2,3,4}
#Add and remove elements
numbers.add(5)
print(numbers)
numbers.remove(3)
print(numbers)
  #set operation
set1 = {1,2,3}
set2 = {3,4,5}
print(set1.union(set2))
print(set1.intersection(set2))