import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-10, 10, 400)
y = np.sin(0.4 * x) + 0.1 * x

plt.figure(figsize=(8, 5))
plt.plot(x, y, linestyle="-", color="red", linewidth=2, label="y = sin(0.4x) + 0.1x")

plt.title("Графік функції y = sin(0.4x) + 0.1x")
plt.xlabel("x")
plt.ylabel("y")
plt.grid(True)
plt.legend()

plt.savefig("x.png", dpi=300, bbox_inches="tight")
plt.show()
