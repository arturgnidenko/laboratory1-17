cars = {
    "Toyota": 25000,
    "BMW": 42000,
    "Audi": 39000,
    "Honda": 22000,
    "Ford": 19500,
    "Mazda": 24000,
    "Volvo": 36000
}

search_car = input("Введіть марку авто для перевірки наявності: ")
if search_car in cars:
    print("Автомобіль є у словнику.")
else:
    print("Такого автомобіля немає у словнику.")

n = int(input("Скільки нових автомобілів додати? "))
for i in range(n):
    brand = input("Введіть марку авто: ")
    price = float(input("Введіть ціну авто: "))
    cars[brand] = price

print("Оновлений словник:", cars)

price_car = input("Введіть марку авто, щоб дізнатися ціну: ")
if price_car in cars:
    print("Ціна автомобіля:", cars[price_car])
else:
    print("Автомобіль не знайдено.")
