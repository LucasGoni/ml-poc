#Ejercicio 3
#Para los datos de iris, aplicar un algoritmo de aprendizaje no supervisado, definiendo como número de grupos
#la tercera parte de un valor razonable,y determinar alguna medida de dispersión de los diámetros obtenidos
#excluyendo al primero de los grupos.

import numpy as np
from sklearn.datasets import load_iris
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Cargo los dastos de iris en un dataset
iris = load_iris()
X = iris.data
n_samples = X.shape[0]

# uso la rule of thumb para definir un número razonable de clusters 
rule_of_thumb = np.sqrt(n_samples)

# usamos la tercera parte del valor razonable , uso max para asegurar al menos 1 cluster en mi modelo
n_clusters = max(1, int(round(rule_of_thumb / 3)))

print(f"Número de clusters definido: {n_clusters}")

# aplicamos KMeans con el clasico random_state 42 para reproducibilidad y guardamos las etiquetas
kmeans = KMeans(n_clusters=n_clusters, random_state=42)
kmeans.fit(X)
labels = kmeans.labels_
print('segunda parte')


#Segunda parte del ejercicio: calcular la dispersión de los diámetros excluyendo el primer grupo
#Primero calculo los diámetros por cluster usando distancia euclidiana que vimos en clase
diametros = []
for i in range(n_clusters): #Iteración de clusters: Recorre cada cluster por su índice i desde 0 hasta n_clusters - 1
    puntos = X[labels == i]    #Subconjunto de X que pertenece al cluster i (filtrando por labels == i).
    max_dist = 0
    for j in range(len(puntos)): #Primer índice de par: Recorre cada punto j dentro del cluster actual.
        for k in range(j + 1, len(puntos)):#Segundo índice de par: Recorre cada punto k dentro del cluster actual, comenzando desde j + 1 para evitar duplicados.
            dist = np.sqrt(np.sum((puntos[j] - puntos[k]) ** 2))  #distancia euclidiana entre puntos j y k
            if dist > max_dist:
                max_dist = dist
    diametros.append(max_dist) #Guarda el diámetro máximo encontrado para el cluster i en la lista diametros.

# grafico los clusters obtenidos para hacer mas visual el ejercicio.
plt.figure(figsize=(8, 5))
for i in range(n_clusters): #Iteración de clusters: Recorre cada cluster por su índice i desde 0 hasta n_clusters - 1. Va a graficar cada cluster por separado.
    plt.scatter(X[labels == i, 0], X[labels == i, 1], label=f'Cluster {i}') #Grafica los puntos del cluster i usando las dos primeras características de X.
plt.title(f'Clustering con KMeans (k={n_clusters})')
plt.xlabel(iris.feature_names[0])  #Etiqueta del eje x usando el nombre de la primera característica del dataset de iris.
plt.ylabel(iris.feature_names[1]) #Etiqueta del eje y usando el nombre de la segunda característica del dataset de iris.
plt.legend()
plt.grid(True)
print("Diámetros por cluster:", diametros)

# excluimos el primer grupo (etiqueta 0) y calculamos la varianza y desviación estándar de los diámetros restantes
diametros_sin_0 = diametros[1:]
varianza = np.var(diametros_sin_0)
print("Varianza de los diámetros (excluyendo el grupo 0):", round(varianza, 4))
std_diametros = np.std(diametros_sin_0)
print("Desviación estándar de los diámetros (excluyendo grupo 0):", round(std_diametros, 4))
plt.show()

#usamos exit para evitar que se ejecute el siguiente ejercicio al correr este archivo!!!!!!!!!
exit()
print("___________________________________________________________________________")
#Ejercicio 4
#Para las columnas impares de la tabla hongos conocida (excepto posiblemente alguna que sea necesario saltear),
#crear un árbol de decisión para determinar si el hongo es venenoso, que tenga en cuenta una mitad de los casos
#presentes elegida al azar, de modo que ninguna rama tenga longitud mayor que 3, e imprimirlo. Sacar alguna conclusión
#relevante sobre cuán adecuado resultó prediciendo la otra mitad de los casos de la misma tabla.

import pandas as pd
import numpy as np
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt

# cargamos el dataset de hongos desde el archivo CSV
df = pd.read_csv('mushrooms.csv')

# convertimos los valores de la etiqueta: 'e' (comestible) → 0, 'p' (venenoso) → 1
y = df['class'].map({'e': 0, 'p': 1})

# seleccionamos las columnas impares como características
columnas_impares = df.columns[1:][1::2]
X = df[columnas_impares]

# codificamos las variables categóricas con one-hot encoding
X_encoded = pd.get_dummies(X)

# dividimos el dataset en dos mitades al azar usando train_test_split
X_train, X_test, y_train, y_test = train_test_split(X_encoded, y, test_size=0.5, random_state=42)

# entrenamos el árbol de decisión con profundidad máxima de 3 asi evitamos overfitting
modelo = DecisionTreeClassifier(max_depth=3, random_state=42)
modelo.fit(X_train, y_train)

# visualizamos el árbol entrenado
plt.figure(figsize=(12, 6))
plot_tree(modelo, feature_names=X_encoded.columns, class_names=['comestible', 'venenoso'], filled=True)
plt.title("Árbol de decisión (profundidad máxima = 3)")
plt.show()

# evaluo el modelo sobre la mitad no vista
y_pred = modelo.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
errores_peligrosos = np.sum((y_pred == 0) & (y_test == 1))

# imprimo los resultados
print(f"Accuracy sobre la mitad no vista: {accuracy:.4f}")
print(f"Falsos comestibles (venenosos mal clasificados como comestibles por el modelo): {errores_peligrosos} de {len(y_test)}")
print("El árbol de decisión logró una precisión razonable,pero si aumentamos la profundidad a 4 quedaría perfecto.")
