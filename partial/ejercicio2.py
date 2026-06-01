# Implementar un script que aplique un algoritmo de aprendizaje no supervisado a partir de clientes.csv, para agruparlos en un número razonable de grupos calculado por
# el código, que evalúe de algún modo adecuado la dispersión de las cantidades de puntos de todos los grupos obtenidos, y que informe cuál de los grupos contiene el
# máximo valor de "edades" de toda la tabla (ignorar empates).

import pandas as pd
import numpy as np
from sklearn.cluster import KMeans

tabla = pd.read_csv('clientes.csv')

total_filas = len(tabla)

# rule of thumb: k = √n como valor razonable para la cantidad de grupos
cantidad_grupos = int(round(np.sqrt(total_filas)))

puntos = tabla[['edad', 'gasto']]

agrupador = KMeans(n_clusters=cantidad_grupos, random_state=42)
grupos_asignados = agrupador.fit_predict(puntos)

print("Total filas:", total_filas)
print("Cantidad de grupos:", cantidad_grupos)

cantidades = []
for i in range(cantidad_grupos):
    contador = 0
    for etiqueta in grupos_asignados:
        if etiqueta == i:
            contador += 1
    cantidades.append(contador)

print("Cantidades por grupo:", cantidades)

desvio_cantidades = np.std(cantidades)
print("Desvío de cantidades:", round(desvio_cantidades, 4))

# condición > estricta: si hay empate se toma el primero que aparece
edad_mayor = tabla['edad'].iloc[0]
grupo_edad_mayor = grupos_asignados[0]
for i in range(total_filas):
    if tabla['edad'].iloc[i] > edad_mayor:
        edad_mayor = tabla['edad'].iloc[i]
        grupo_edad_mayor = grupos_asignados[i]

print("Grupo con la edad mayor:", grupo_edad_mayor)
