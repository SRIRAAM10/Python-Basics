class Employee:
    raise_amnt=1.1
    no=0
    def __init__(self,first,last,pay):
        self.first=first
        self.last=last
        self.pay=pay
        self.name=first+""+last
        Employee.no+=1
    def printdetails(self):
        print("",self.first,"",self.last,":",self.pay)
    
    def apply_raise(self):
        self.pay=self.pay*self.raise_amnt
##    @classmethod
##    def set_raise_amt(cls,amount):
##        cls.raise_amnt=amount
##    @staticmethod
##    def isday(day):
##        if day.weekday()==6 or day.weekday()==5:
##            return False
##        return True
class Developer(Employee):
    def __init__(self,first,last,pay,pl):
        super().__init__(first,last,pay)
        self.pl=pl
    def __repr__(self):
        return f'{self.first}'
class Manager(Employee):
    def __init__(self,first,last,pay,employees=None):
        super().__init__(first,last,pay)
        if(employees is None):
            self.employees=[]
        else:
            self.employees=employees
    def add_emp(self,emp):
        if emp not in self.employees:
            self.employees.append(emp)
    def remove_emp(self,emp):
        if(emp in self.employees):
            self.employees.remove(emp)
    def print_emp(self):
        for emp in self.employees:
            print(emp.__dict__)
            
##print(Employee.no)
##emp1=Employee("Sriraam","R",10000)
##emp1.printdetails()
##print(emp1.pay)
##Employee.apply_raise(emp1)
####Employee.set_raise_amt(1.5)
####print(emp1.raise_amnt)
##print(emp1.__dict__)
##print(Employee.no)
##import datetime
##my_date=datetime.date(2026,11,22)
##print(Employee.isday(my_date))
dev1=Developer("Sri","ram",50000,"python")
dev2=Developer("Sai","Kripa",60000,"java")
mgr=Manager("Saketh","Ram",90000,[dev1,dev2])
mgr.print_emp()
print(dev1)
