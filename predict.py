try:
    theta0, theta1 = map(float, open("theta.txt").read().split())
except (FileNotFoundError, ValueError):
    theta0, theta1 = 0.0, 0.0

try:
    km = float(input("Mileage: "))
    print(f"Estimated price: {theta0 + theta1 * km:.2f}")
except (ValueError, EOFError):
    print("Invalid mileage")