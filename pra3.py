student={"name":"rishikanth","age":18,"roll":1}
print(student["name"])
student["age"]=30
# print(student)
student.update({"name":"Michael","age":21,"roll":2})
print(student)
# studentlist=[student]
# studentlist[0]["age"]=38
# print(studentlist)
for key,val in student.items():
    print(key,val)
