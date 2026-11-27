import json

triangle_data = {"a": 3, "b": 4, "c": 5}
with open("triangle.json", "w", encoding="utf-8") as f:
    json.dump(triangle_data, f)

with open("triangle.json", "r", encoding="utf-8") as f:
    data = json.load(f)

a = data["a"]
b = data["b"]
c = data["c"]

print(f"Сторони трикутника: a = {a}, b = {b}, c = {c}")

if a + b > c and a + c > b and b + c > a and a > 0 and b > 0 and c > 0:
    print("Трикутник існує.")
    sides = sorted([a, b, c])
    
    if a == b == c:
        print("Вид трикутника: рівносторонній")
    elif round(sides[0]**2 + sides[1]**2, 5) == round(sides[2]**2, 5):
        if a == b or b == c or a == c:
            print("Вид трикутника: прямокутний і рівнобедрений")
        else:
            print("Вид трикутника: прямокутний")
    elif a == b or b == c or a == c:
        print("Вид трикутника: рівнобедрений")
    else:
        print("Вид трикутника: різносторонній")
else:
    print("Трикутник із такими сторонами не існує.")
