num=5
num1=2
if(num==5 and num1==2):
    print("great")
elif(num>0):
    print("no")

else:
   print("Nope")   

a=[1,2,3]
b=[2,3,4]
print(a is b)
print(id(a),id(b))

nums=[1,2,3,4,5]
for i in nums:
   for letter in 'abc':
       print(i,letter)
    
for i in range(1,11):
    print(i)

x=0
while x<10:
    print(x)
    x+=1
