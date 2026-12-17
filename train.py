import csv

def load_csv(path):
    with open(path, newline="", encoding="utf-8") as file:
        rows = list(csv.reader(file))[1:]
        km = [float(row[0]) for row in rows]
        price = [float(row[1]) for row in rows]

        return km, price

def main():
    km, price = load_csv("data.csv")
    m = len(km)

    print(f"Number of cars : {m}")
    print(f"km   -> min {min(km):.0f} | max = {max(km):.0f} | moyenne = {sum(km) / m:.2f}")
    print(f"price   -> min {min(price):.0f} | max = {max(price):.0f} | moyenne = {sum(price) / m:.2f}")

    for i, (k, p) in enumerate(zip(km[:3], price[:3])):
        print(f"[{i}] {k:.0f} km -> {p:.0f}")

if __name__ == "__main__":
    main()