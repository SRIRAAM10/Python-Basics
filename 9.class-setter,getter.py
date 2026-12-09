class Student:
    def __init__(self):
        self.name=""
        self.rollno=0
    @property
    def setter1(self):
        return f'{self.name}-{self.rollno}'
    @setter1.setter
    def setter1(self,name):
        name,rollno=name.split(' ')
        self.name=name
        self.rollno=rollno
s1=Student()
s1.setter1="Sriraam 21"
print(s1.setter1)
        
