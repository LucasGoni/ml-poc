 PROGRAMACIÓN 3 EJERCICIOS POR TEMAS

 Radio y diámetro de clusters
 Ejercicio 1
 Clustering
 Calcular dado un cluster, su radio y su diámetro
 Input
 $$
 [

 (1.2, 2.3),
 (4.5, 5.8),
 (1.1, 2.1),
 (9.0, 8.5),
 (2.0, 3.1),
 (4.8, 6.0),
 (0.5, 0.8),
 (8.7, 9.2),
 (5.1, 5.5),
 (1.5, 1.9)

 ]
 $$

 Output
 $$Radio: 5.0$$
 $$Diametro: 10.0$$

 Distancias / clustering
 Ejercicio 2
 Clustering: Suponer que representamos cada cluster de puntos de dos coordenadas numéricas mediante listas (o arrays).
 Definir una función que, dado un cluster y dado un punto adicional (con 2 coordenadas), determine cuál punto del cluster
 ese el más cercano.

 KMeans / clustering
 Ejercicio 3
 Para los datos de iris, aplicar un algoritmo de aprendizaje no supervisado, definiendo como número de grupos la tercera
 parte de un valor razonable, y determinar alguna medida de centralidad de los diámetros obtenidos excluyendo al
 primero de los grupos.

 KMeans / clustering
 Ejercicio 4
 Escribir un script para obtener un clustering a partir del archivo clientes.csv, empleando como número de clusters un
 valor razonable calculado por el script, que grafique los clusters cada uƒcsvno representado por un ícono distinto, y que
 imprima la mediana de las edades para cada cluster y el máximo de los radios de estos. No se asume conocido el
 número de filas, debiendo la función calcularlo si hiciera falta.

 KMeans
 Ejercicio 5
 Escribir un script que, para clientes.csv, calcule diversos clusterings usando k-means, e informe con cuál valor de k da el
 "mejor" resultado de acuerdo con las "inercias".
 Graficar para dicho valor de k.
 Informar cuántos clusters tienen tamaño 2.
 Calcular también el promedio de puntos por cluster.

 KMeans + elección de k
 Ejercicio 6
 Escribir un script que (sobre un ejemplo como el anterior) calcule KMeans con distintos valores de k (n_clusters) desde
 un mínimo hasta un máximo, y determine el mejor k, en el sentido de que sea mínima la varianza entre los diámetros de
 los clusters obtenidos.

 Input:
 $$Dataframe$$
 Output:
 $$kmeans$$

 KNN
 Ejercicio 7
 KNN
 •    ejercicio: aplicarlo a tablas conocidas
 •    ejercicio: modificarlo para que tome 5 vecinos, considere el 25% de los casos para test, y con la métrica de Manhattan
 •    ejercicio: usando lo hecho en la medida de lo posible, calcular la planta más alejada de la primera que aparece en la
 tabla

 Árboles de decisión
 Ejercicio 8
 Escribir una función que reciba un valor c y un valor f, y usando un algoritmo adecuado, arme un árbol de decisión sobre
 mushrooms.csv con el fin de predecir si un hongo es comestible, teniendo en cuenta sólo los datos de las columnas 2
 hasta la c, usando como testing f filas pares tomadas al azar entre las 800 últimas, y como entrenamiento el resto de las
 filas del archivo. No se asumen conocidos el número de filas ni el de columnas, debiendo la función calcularlos si hiciera
 falta. Luego, escribir una función o script que determine la proporción de predicciones sobre el conjunto de testing que
 marcan como comestible un hongo venenoso.

 Árboles de decisión
 Ejercicio 9
 Para las columnas pares de la tabla de hongos (excepto posiblemente alguna que sea necesario saltear), crear un árbol de
 decisión para determinar si el hongo es venenoso, que tenga en cuenta para el entrenamiento una mitad de los casos
 presentes elegida al azar, de modo que ninguna rama tenga longitud mayor que 2, e imprimirlo. Sacar alguna conclusión
 relevante en cuanto a qué tan adecuado resultó prediciendo la otra mitad de los casos de la misma tabla.

