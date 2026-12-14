import csv

with open("data.csv", encoding="utf-8") as file:
    lines = list(csv.reader(file))[1:]

km = [int(line[0]) for line in lines]
price = [int(line[1]) for line in lines]

print(f"Number of cars (m) : {len(km)}")
print ("first 3 cars :")

for i in range(3):
    print(f" Car {i + 1} : {km[i]} km -> price {price[i]}")

print(f" km min / max : {min(km)} / {max(km)} km")
print(f" price min / max : {min(price)} / {max(price)}")
