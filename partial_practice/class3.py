import matplotlib.pyplot as plt
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans


df = pd.read_csv('data', usecols = ['id','longitude', 'latitude', 'median_house_value'])
#print(df.head())
print(df)

df = df.drop('id',axis = "columns")
print(df)



#df.dropna()
print(df.info())

#df = pd.get_dummies(df)
#df.head()


kmeans = KMeans(n_clusters=5)
kmeans.fit(df)

plt.scatter(df["latitude"], df["longitude"],df["median_house_value"],c = kmeans.labels_)
plt.show() 

#ejercicio: escribir un script que (sobre un ejemplo como el anterior) calcule KMenans con distintos valores de k (n_clusters)
#desde un mínimo hasta un máximo, y determine el mejor k, en el sentido de que sea mínima la varianza entre los diámetros de
#los clusters obtenidos.