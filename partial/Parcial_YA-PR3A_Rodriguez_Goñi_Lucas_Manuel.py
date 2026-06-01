# A partir del archivo de datos sobre hongos, exhibir un script que reciba un valor k, y usando un algoritmo adecuado construya un árbol de decisión de profundidad
# no mayor que 6 donde cada nodo interno contenga una pregunta y cada hoja contenga una predicción del valor de la antepenúltima columna. Para las preguntas se
# tendrá en cuenta sólo los datos de las columnas múltiplos de 4 de la tabla (excluyendo la que se va a predecir). Para testearlo se usarán k filas tomadas al azar,
# y para entrenarlo todo el resto de las filas. No se asumen conocidos el número de filas ni el de columnas, debiendo calcularse. Luego, exhibir un script que determine
# si las predicciones sobre los casos de testing mencionados arrojan todos valores iguales entre sí.

import pandas as pd
from sklearn.tree import DecisionTreeClassifier


def ejercicio1(k):

    tabla = pd.read_csv('mushrooms.csv')

    # calculo dimensiones sin asumirlas
    total_filas = len(tabla)
    total_columnas = len(tabla.columns)

    print("Total filas:", total_filas)
    print("Total columnas:", total_columnas)

    # validamos k para evitar errores
    if k <= 0:
        print("k debe ser mayor que 0")
        exit()

    if k >= total_filas:
        print("k debe ser menor que la cantidad total de filas")
        exit()

    columna_objetivo = total_columnas - 3
    print("Columna objetivo:", tabla.columns[columna_objetivo])

    # seleccionamos columnas múltiplos de 4 (1-indexed)
    # posiciones: 4, 8, 12, 16, 20...
    columnas_seleccionadas = []

    for i in range(4, total_columnas + 1, 4):
        indice_python = i - 1
        if indice_python != columna_objetivo:
            columnas_seleccionadas.append(indice_python)

    print("Columnas seleccionadas:")
    print(tabla.columns[columnas_seleccionadas].tolist())

    # armamos entradas y salidas
    entradas = pd.get_dummies(tabla.iloc[:, columnas_seleccionadas])
    salidas = tabla.iloc[:, columna_objetivo]

    # tomamos k filas al azar para testing
    indices_test = tabla.sample(n=k, random_state=42).index
    indices_train = tabla.index.difference(indices_test)

    entradas_entrenamiento = entradas.loc[indices_train]
    salidas_entrenamiento = salidas.loc[indices_train]

    entradas_testeo = entradas.loc[indices_test]
    salidas_testeo = salidas.loc[indices_test]

    # construimos el árbol con profundidad máxima 6
    arbol = DecisionTreeClassifier(max_depth=6, random_state=42)

    # entrenamos el modelo
    arbol.fit(entradas_entrenamiento, salidas_entrenamiento)

    # realizamos predicciones sobre testing
    predicciones = arbol.predict(entradas_testeo)

    print("Predicciones sobre testing:")
    print(list(predicciones))

    return predicciones


# función para verificar si todas las predicciones son iguales
def verificar_iguales(predicciones):
    referencia = predicciones[0]
    for valor in predicciones:
        if valor != referencia:
            return False
    return True

predicciones = ejercicio1(5)
print("¿Todas las predicciones son iguales?")
print(verificar_iguales(predicciones))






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
