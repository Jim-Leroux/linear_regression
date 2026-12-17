import csv
import matplotlib.pyplot as plt 

def main():
    with open("data.csv") as file:
        data_list = list(csv.reader(file))[1:]

    km_list = [float(km_value[0]) for km_value in data_list]
    price_list = [float(price_value[1]) for price_value in data_list]
    number_of_cars = len(km_list)

    highest_km = max(km_list)

    scaled_km_list = [km_value / highest_km for km_value in km_list]


    price_for_zero_km, price_loss_by_km, learning_rate = 0.0, 0.0, 0.5

    for _ in range(10000):
        err = [price_for_zero_km + price_loss_by_km * scaled_km_list[i] - price_list[i] for i in range(number_of_cars)]
        tmp0 = learning_rate * sum(err) / number_of_cars
        tmp1 = learning_rate * sum(err[i] * scaled_km_list[i] for i in range(number_of_cars)) / number_of_cars
        price_for_zero_km, price_loss_by_km = price_for_zero_km - tmp0, price_loss_by_km - tmp1
    

    price_loss_by_km /= highest_km
    
    theta0 = price_for_zero_km

    theta1 = price_loss_by_km

    with open("theta.txt", "w") as file:
        file.write(f"{theta0}, {theta1}")
    
    plt.scatter(km_list, price_list)
    plt.plot([0, max(km_list)], [theta0, theta0 + theta1 * max(km_list)], "r")
    plt.show()


if __name__ == "__main__":
    main()