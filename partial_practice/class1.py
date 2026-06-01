from collections import Counter

#a = [3,1,4,1,5,9,2,6,5,3,5]

#print(Counter(a).most_common(1)[0][1])

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

#from sklearn.neighbors import KNeighborsClassifier

from sklearn import datasets
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.model_selection import cross_val_score


iris = datasets.load_iris()
X, y = iris.data, iris.target
print(X)
print(y)


X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.2, random_state = 1234)

for i in range(3):
  print(f"el {i} aparece ",Counter(y_train)[i]/len(y_train), Counter(y_test)[i]/len(y_test))


def euclidian_distance(x,y):
  v1,v2=np.array(x),np.array(y)
  return np.sqrt(np.sum((v1-v2)**2))


#print(euclidian_distance([5,6],[6,7]))


class KNN:
  def _init_(self,k=3):
    self.k = k
  
  def fit(self, X, y):
    self.X_train = X
    self.y_train = y
  
  def predict(self, x):
    distances = [euclidian_distance(x, e) for e in self.X_train]
    k_indices = np.argsort(distances)[:self.k]
    k_nearest_labels = [self.y_train[i] for i in k_indices]
    return Counter(k_nearest_labels).most_common(1)[0][0]


knn = KNN(3)
knn.fit(X, y) 

miFlor = [6.39,2.9,4.3,1.3]
print(knn.predict(miFlor))

  
def predictMany(self, X):
  predicted_labels = [self.predict(x) for x in X]


Ejercicio que dio en el final

#ejercicio: aplicarlo a tablas conocidas
#ejercicio: modificarlo para que tome 5 vecinos, considere el 25% de los casos para test, y con la métrica de Manhattan
#ejercicio: usando lo hecho en la medida de lo posible, calcular la planta más alejada de la primera que aparece en la tabla