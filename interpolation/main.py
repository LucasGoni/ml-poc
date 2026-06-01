import numpy as np
from scipy.interpolate import lagrange
import matplotlib.pyplot as plt

# n = 2
x2 = np.array([1, 3])
y2 = np.array([10, 30])

f2 = lagrange(x2, y2)

print("Interpolacion n=2")
print(f2)
print("Valor interpolado en x=2:", f2(2))

# n = 3
x3 = np.array([1, 2, 4])
y3 = np.array([10, 20, 40])

f3 = lagrange(x3, y3)

print("\nInterpolacion n=3")
print(f3)
print("Valor interpolado en x=3:", f3(3))

# grafico
xn = np.linspace(0, 5, 100)

plt.scatter(x2, y2)
plt.plot(xn, f2(xn))
plt.show()

plt.scatter(x3, y3)
plt.plot(xn, f3(xn))
plt.show()