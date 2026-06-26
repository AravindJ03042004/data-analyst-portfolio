import csv
with open(r"C:\data analysis\python\file handling\data.csv",'r')as file:
    reader=csv.reader(file)
    for row in reader:
        print(row)


import csv
with open(w'C:\data analysis\python\file handling\data.csv','w')as file:
    writer=csv.writer(file)
    writer.writerrow(["INK",25])
    writer.writerrow(["BALLPEN",10])

import csv
with open('C:\data analysis\python\file handling\data.csv','r')as file:
   reader=csv.dictreader(file)
   for row in reader:
    totalsales=totalsales+int(row['sales'])
    print(row)

    

