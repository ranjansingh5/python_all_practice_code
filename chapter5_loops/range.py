#About Range
"""range() is a built- in function in python used to generate a sequence of numbers
it is especially use in for loops
basic syntax of range
range(start,stop,step)
for i in range(1,11,2):
   print(i)
   output:
   1
   3
   5
   7
   9
"""
for i in range(1,6):
    print(i)
#range(start, stop, step)

for item in range(2,20,2):
    print(item)

#Nested Loop
for i in range(1,4):
    for j in range(1,3):
        print(f"i={i},j={j}")