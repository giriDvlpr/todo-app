import csv

with open('../files/weather.csv', 'r') as file:
    data = list(csv.reader(file))

city = input('Enter a City: ')
for row in data:
    print(row)
    if row[0] == city:
        print(row[1])