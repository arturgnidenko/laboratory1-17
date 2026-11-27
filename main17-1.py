import os
import pandas as pd

if not os.path.exists("trains.csv"):
    sample_data = {
        "train_number": ["043К", "091К", "105Ш", "715К", "012Л", "081К", "749Д"],
        "route": [
            "Київ - Івано-Франківськ",
            "Київ - Львів",
            "Київ - Одеса",
            "Київ - Перемишль",
            "Львів - Одеса",
            "Київ - Ужгород",
            "Київ - Львів"
        ]
    }
    pd.DataFrame(sample_data).to_csv("trains.csv", index=False, encoding="utf-8-sig")

df = pd.read_csv("trains.csv", encoding="utf-8-sig")

user_route = input("Введіть назву маршруту (наприклад, Київ - Львів): ").strip()

matched = df[df["route"].str.lower() == user_route.lower()]

if not matched.empty:
    result_df = matched[["train_number"]]
    print(f"Знайдено потягів: {len(result_df)}. Номери записано у search.csv")
else:
    result_df = pd.DataFrame({"Результат": ["Потягів за вказаним маршрутом не знайдено"]})
    print("Потягів не знайдено. Повідомлення записано у search.csv")

result_df.to_csv("search.csv", index=False, encoding="utf-8-sig")
