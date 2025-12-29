import csv 
with open('names.csv','r') as csv_file:
    csv_reader = csv.reader(cvs_file)
    next(csv_reader)
    for line in csv_reader:
        print(line[2])