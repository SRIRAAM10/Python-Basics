nums=[1,2,2,3,4,5]
mylist=[]
#for n in nums:
#    mylist.append(n)

     
mylist=list(map(lambda n:n*n,nums))
print(mylist)
mylist=list(filter(lambda n:n%2==0,nums))
print(mylist)
mylist=[(letter,n) for letter in "abcd"  for n in nums]
print(mylist)
names=['Bruce','Steve']
heros=['Batman','Captain']
marvel={names:heros for names,heros in zip(names,heros) if names!="Bruce"}
print(marvel)
myset={n for n in nums}
print( myset)

def genfunc(nums):
    
    for n in nums:
        yield n*n
my_gen=genfunc(nums)

for i in my_gen:
    print(i)
