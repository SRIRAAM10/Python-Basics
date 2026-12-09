list=['ram','raju','ramani']
list.append('rajesh')
print(list)
print(list[-1])
list2=['gokul','krishna','kanna']
list.extend(list2)
print(list)
list.insert(0,'vishnu')
print(list)
list.sort(reverse=True)
print(list)
print(list.index("vishnu"))
for index,val in enumerate(list):
    print(index,val)
names=','.join(list)
print(names)