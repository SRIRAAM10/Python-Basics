with open('output2.txt','w') as file:
    with open('output.txt','r') as file2:
        for line in file2.read():
            file.write(line)

