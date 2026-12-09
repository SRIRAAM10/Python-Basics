# class Employee:
#     def __init__(self,id,job,salary):
#         self.id=id
#         self.job=job
#         self.salary=salary
#     def display(self):
#         return self.id

# class Manager(Employee):
#     def __init__(self, id, job, salary,mid):
#         super().__init__(id, job, salary)
#         self.mid=mid
#     def display(self):
#         return super().display()
# officer=Manager(1,"Er",10000,2)
# id=officer.display()
# print(id)
# print(officer.__dict__)
class Manager:
    def __init__(self):
        self.name=""
        self.id=0
    @property
    def setter1(self):
        return f"{self.name},{self.id}"
        
    @setter1.setter
    def setter1(self,name):
        name,id=name.split(' ')
        self.name=name
        self.id=int(id)
   
m1=Manager()
m1.setter1="Sriraam 2"
print(m1.setter1)


