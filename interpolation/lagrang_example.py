import matplotlib.pyplot as plt
import numpy as np
import scipy as sp

#dia = np.array([2, 3, 5])
#precio = np.array([4, 9, 25])

#dias = np.array([4])

#precios = np.interp(dias, dia, precio)

#print(precios)


from scipy.interpolate import interp1d
from scipy.interpolate import lagrange

x = np.array([2, 3, 5])
y = np.array([4, 9, 25])

plt.scatter(x,y)
plt.show()

f = lagrange(x, y)

print(f)
print(f(1),f(2),f(3),f(4),f(5))

xn=[]
yn=[]
for i in range(-999,1000):
  xn.append(i)
  yn.append(f(i))

print(yn)

plt.scatter(xn,yn)
plt.show()





# x = np.array([2, 3, 5, 6])
# y = np.array([4, 9, 25, 0])
# x
# f = lagrange(x, y)

# print(f)

# xn=[]
# yn=[]
# for i in range(-999,1000):
#   xn.append(i)
#   yn.append(f(i))

# print(yn)

# plt.scatter(xn,yn)
# plt.show()