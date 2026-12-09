courses=['Maths','Science','English','Tamil']
print(courses[0:4])
courses.append("Social")
print(courses)
courses2=['Arts','Hindhi']
courses2.extend(courses)
print(courses2)
courses2.pop()
courses2.reverse()
print(courses2)
print(sorted(courses2))#sorted version not change the list
nums=[1,3,4,2]
print(min(nums))
print(nums.index(3))
for index,item in enumerate(courses2,start=1):
    print(index,item)
coursestr='-'.join(courses2)
print(coursestr)
#tuple
tuple_1=('History','Science','Tamil','Physics')
tuple2=tuple_1
print(tuple2)
#set
s1={1,2,3,4,5,6}
sl1={3,4,5,6,7,8}

print(2 in s1)
print(s1.intersection(sl1))
print(s1.union(sl1))

#Dictionary
student={'name':'Jones','age':25}

print(student['name'])
student['phone']=905868060
student.update({'name':'Jane'})
del student['age']
for key,value in student.items():
    print(key,value)

print(student)

