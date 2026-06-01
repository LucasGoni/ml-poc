import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from scipy.interpolate import lagrange

base = Path(__file__).resolve().parent.parent
m1 = np.loadtxt(base / "1", dtype=int)
m2 = np.loadtxt(base / "2", dtype=int)
m3 = np.loadtxt(base / "3", dtype=int)

x = np.array([1, 2, 3])
m4 = np.zeros(len(m1))

for i in range(len(m1)):
    f = lagrange(x, [m1[i], m2[i], m3[i]])
    m4[i] = f(4)

print(m4)

indices = np.arange(len(m1))
plt.scatter(indices, m1, label="t=1")
plt.scatter(indices, m2, label="t=2")
plt.scatter(indices, m3, label="t=3")
plt.scatter(indices, m4, label="t=4")
plt.legend()
plt.show()
