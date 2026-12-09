# import csv
# with open("practice.csv","w")as csv1:
#     with open("newdetails.csv","r") as csv2:
#         csv_reader=csv.reader(csv2)
#         csv_writer=csv.writer(csv1,delimiter="-")
#         for line in csv_reader:
#             csv_writer.writerow(line)

# with open("practice2.csv","w") as csv1:
#     with open("newdetails.csv","r") as csv2:
#         csv_dictreader=csv.DictReader(csv2,delimiter="-")
#         fieldnames=["FirstName","LastName","Name"]
#         csv_dictwriter=csv.DictWriter(csv1,fieldnames=fieldnames,delimiter=";")
#         csv_dictwriter.writeheader()
#         for line in csv_dictreader:
#             csv_dictwriter.writerow(line)