def load_theta(path):
    try:
        with open(path, encoding="utf-8") as file:
            t0, t1 = map(float, file.read().split())
        return t0, t1
    except (FileNotFoundError, ValueError):
        return 0.0, 0.0

t0, t1 = load_theta("theta.txt")
print(f"Loaded settings : t0={t0}, t1={t1}")

try:
    mileage = float(input("Mileage: "))
    print(f"Estimaed price: {t0 + t1 * mileage:.2f}")
except (ValueError, EOFError):
    print("Invalid mileage")
