##f=open('output.txt','r')
##print(f.name)
##print(f.mode)

##with open('output.txt','r') as f:
##    size=10
##    line=f.read(size)
##    print(line)
##    f.seek(0)
##    line=f.read(10)
##    print(line)
##    for line in f:
##        print(line)
    

##with open ('output.txt','a') as o:
##    line="\nGentleMan10"
##    o.write(line)
##    

with open('muruga.jpg','rb') as mu:
    with open('muruga_copy.jpg','wb') as muc:
        for line in mu:
            muc.write(line)
