import csv
##with open('details.csv','r') as cf:
##    csv_read=csv.reader(cf,delimiter='\t')
##    for line in csv_read:
##        print(line)
##    with open('newdetails.csv','w') as nd:
##        csv_writer=csv.writer(nd,delimiter='-')
##        for line in csv_read:
##            csv_writer.writerow(line)
##            firstname,lastname,name=line #file parsing
##
##print(f"{firstname},{lastname},{name}")
       
with open('details.csv','r') as cf:
    csv_read=csv.DictReader(cf)
    with open('newdetails2.csv','w') as nd:
        fieldnames=['FirstName','LastName']
        csv_write=csv.DictWriter(nd,fieldnames=fieldnames,delimiter=',')
        csv_write.writeheader()
        for line in csv_read:
            del line['Name']
            csv_write.writerow(line)
