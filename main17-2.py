import os
import json
import numpy as np
import pandas as pd

if not os.path.exists("tetraedr.json"):
    vertices_data = {
        "A": (0, 0, 0),
        "B": (3, 0, 0),
        "C": (0, 4, 0),
        "D": (0, 0, 5)
    }
    with open("tetraedr.json", "w", encoding="utf-8") as f:
        json.dump(vertices_data, f, ensure_ascii=False, indent=4)

with open("tetraedr.json", "r", encoding="utf-8") as f:
    raw_data = json.load(f)

vertices_series = pd.Series(raw_data)

p0 = np.array(vertices_series.iloc[0], dtype=float)
p1 = np.array(vertices_series.iloc[1], dtype=float)
p2 = np.array(vertices_series.iloc[2], dtype=float)
p3 = np.array(vertices_series.iloc[3], dtype=float)

v1 = p1 - p0
v2 = p2 - p0
v3 = p3 - p0

matrix = np.vstack((v1, v2, v3))
volume = round(abs(float(np.linalg.det(matrix))) / 6.0, 4)

result = {
    "vertices": vertices_series.to_dict(),
    "tetrahedron_volume": volume
}

with open("volume.json", "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=4)

print(f"Готово! Об'єм тетраедра = {volume}. Результат збережено у файл volume.json")
