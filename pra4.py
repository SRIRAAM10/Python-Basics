# list1=[1,2,3,4]
# list2=list(map(lambda n:n*2,list1))
# print(list2)
# list3=list(filter(lambda n:n%2==0,list1))
# print(list3)
names=["Tony","Steve","Peter"]
demo=["Iron","Cap","Spidey"]
marvel={names:demo for names,demo in zip(names,demo) if names!="Tony"}
print(marvel)
def genfun(nums):
    for n in nums:
        yield n*n

nums={1,2,3,4}
numssquare=genfun(nums)
for n in numssquare:
    print(n)