#Method in list

#list are mutable
marks = [78,98,99,57]
print(marks)

print(marks[1])

# marks[1] = 23
# print(marks)

#slicing
print(marks[1:3])

print(max(marks))
print(min(marks))

marks.append(92)
print(marks)
marks.sort()
print(marks)
marks.remove(57)
print(marks)
marks.pop(1)
print(marks)
marks.insert(1,92)
print(marks)