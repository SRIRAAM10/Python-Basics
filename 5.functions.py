def helofun():
   return 'hello'

for i in range(2):
  print(helofun())

def hellofunc(greeting="Sai"):
    return '{} hello'.format(greeting)
print(hellofunc())

def student_info(*args,**kwargs):
    print(args)
    print(kwargs)
course=['Maths','Science']
info={'name':'John','age':22}
student_info(*course,**info)

def leap_year(year):
    if(year%4==0 and year%1000==0):
        print("Not a leap Year")
    elif(year%4==0 and year%100==0):
              print("Century Leap Year")
    elif(year%4==0):
              print("Normal Leap Year")
    else:
              print("Not a Leap Year")
leap_year(1000)
leap_year(2016)
leap_year(1600)
