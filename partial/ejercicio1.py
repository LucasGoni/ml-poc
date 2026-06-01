# # A partir del archivo de datos sobre hongos, exhibir un script que reciba un valor k, y usando un algoritmo adecuado construya un árbol de decisión de profundidad
# # no mayor que 6 donde cada nodo interno contenga una pregunta y cada hoja contenga una predicción del valor de la antepenúltima columna. Para las preguntas se
# # tendrá en cuenta sólo los datos de las columnas múltiplos de 4 de la tabla (excluyendo la que se va a predecir). Para testearlo se usarán k filas tomadas al azar,
# # y para entrenarlo todo el resto de las filas. No se asumen conocidos el número de filas ni el de columnas, debiendo calcularse. Luego, exhibir un script que determine
# # si las predicciones sobre los casos de testing mencionados arrojan todos valores iguales entre sí.

# import pandas as pd
# from sklearn.tree import DecisionTreeClassifier
# from sklearn.model_selection import train_test_split


# def ejercicio1(k):

#     tabla = pd.read_csv('mushrooms.csv')

#     total_filas = len(tabla)
#     total_columnas = len(tabla.columns)
#     print("Total filas:", total_filas)
#     print("Total columnas:", total_columnas)

#     columna_objetivo = total_columnas - 3
#     print("Columna objetivo:", tabla.columns[columna_objetivo])

#     # múltiplos de 4 (1-indexed): posiciones 4,8,12,16,20
#     columnas_seleccionadas = []
#     for i in range(3, total_columnas, 4):
#         if i != columna_objetivo:
#             columnas_seleccionadas.append(i)
#     print("Columnas seleccionadas:", tabla.columns[columnas_seleccionadas].tolist())

#     # one-hot para que el árbol pueda procesar columnas categóricas
#     entradas = pd.get_dummies(tabla.iloc[:, columnas_seleccionadas])
#     salidas = tabla.iloc[:, columna_objetivo]

#     entradas_entrenamiento, entradas_testeo, salidas_entrenamiento, salidas_testeo = train_test_split(
#         entradas, salidas, test_size=k, random_state=42
#     )

#     # max_depth=6 lo pide el enunciado
#     arbol = DecisionTreeClassifier(max_depth=6, random_state=42)
#     arbol.fit(entradas_entrenamiento, salidas_entrenamiento)

#     return arbol.predict(entradas_testeo)


# def verificar_iguales(predicciones):
#     referencia = predicciones[0]
#     for valor in predicciones:
#         if valor != referencia:
#             return False
#     return True


# predicciones = ejercicio1(5)
# print("Predicciones:", predicciones)
# print("¿Todas iguales?", verificar_iguales(predicciones))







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