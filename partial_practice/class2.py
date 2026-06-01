import pandas as pd
import numpy as np
from sklearn.neighbors import NearestNeighbors

X = np.array([[-1, -1], [-2, -1], [-3, -2], [1, 1], [2, 1], [3, 2]])
nbrs = NearestNeighbors(n_neighbors=3, algorithm='ball_tree')

nbrs.fit(X)

distances, indices = nbrs.kneighbors(X)
print(indices)
print(distances)

import matplotlib.pyplot as plt
df = pd.read_csv("df.csv")
#plt.scatter(x=df['dist_from_home'],y=df['purchase_price_ratio'], c=df['fraud'])
#plt.show()



from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.model_selection import cross_val_score

# dividir los datos en  features (X) y target (y)
X = df.drop('fraud', axis=1)
y = df['fraud']

# dividir los datos en conjunto de entrenamiento y de test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3)

# escalar
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

#print(X_train, y_train)

knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train, y_train)

#print(knn)
#exit()

print("Entrenamiento: ",knn.predict(X=X_train))
print("Testing: ", knn.predict(X=X_test))
print("valores reales: ", y_test)

#print(X_train)
#print(y_train)

#plt.scatter(x=X_train[:,0], y=X_train[:,1],c = y_train)
#plt.show()

#exit()

#plt.scatter(x=X_test[:,0], y=X_test[:,1],c = knn.predict(X=X_test), marker="x")
#plt.show()
#exit()


#plt.scatter(x=X_test[:,0], y=X_test[:,1],c = y_test)
#plt.show()

plt.scatter(x=X_test[:,0], y=X_test[:,1],c = knn.predict(X=X_test), marker="x")
plt.show()