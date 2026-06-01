Ejercicio 1

Código actual:

    def ejercicio1(k):

        tabla = pd.read_csv('mushrooms.csv')

        total_filas = len(tabla)
        total_columnas = len(tabla.columns)

        print("Total filas:", total_filas)
        print("Total columnas:", total_columnas)

        if k <= 0:
            print("k debe ser mayor que 0")
            exit()

        if k >= total_filas:
            print("k debe ser menor que la cantidad total de filas")
            exit()

        columna_objetivo = total_columnas - 3
        print("Columna objetivo:", tabla.columns[columna_objetivo])

        columnas_seleccionadas = []
        for i in range(4, total_columnas + 1, 4):
            indice_python = i - 1
            if indice_python != columna_objetivo:
                columnas_seleccionadas.append(indice_python)

        print("Columnas seleccionadas:")
        print(tabla.columns[columnas_seleccionadas].tolist())

        entradas = pd.get_dummies(tabla.iloc[:, columnas_seleccionadas])
        salidas = tabla.iloc[:, columna_objetivo]

        indices_test = tabla.sample(n=k, random_state=42).index
        indices_train = tabla.index.difference(indices_test)

        entradas_entrenamiento = entradas.loc[indices_train]
        salidas_entrenamiento = salidas.loc[indices_train]

        entradas_testeo = entradas.loc[indices_test]
        salidas_testeo = salidas.loc[indices_test]

        arbol = DecisionTreeClassifier(max_depth=6, random_state=42)
        arbol.fit(entradas_entrenamiento, salidas_entrenamiento)
        predicciones = arbol.predict(entradas_testeo)

        print("Predicciones sobre testing:")
        print(list(predicciones))
        return predicciones


    def verificar_iguales(predicciones):
        referencia = predicciones[0]
        for valor in predicciones:
            if valor != referencia:
                return False
        return True

    predicciones = ejercicio1(5)
    print("¿Todas las predicciones son iguales?")
    print(verificar_iguales(predicciones))

---
1. Lectura del enunciado y mapeo a técnica

  "Construya un árbol de decisión de profundidad no mayor que 6 donde cada nodo interno contenga una
  pregunta y cada hoja contenga una predicción del valor de la antepenúltima columna."

  La herramienta que vimos en clase para esto es el algoritmo CART, implementado en sklearn como
  DecisionTreeClassifier. Por eso:

      from sklearn.tree import DecisionTreeClassifier

  - Cada nodo interno = una pregunta sobre el valor de una feature ("¿cap_color = brown?").
  - Cada hoja = una predicción (la clase mayoritaria de los ejemplos que cayeron en esa hoja).
  - Profundidad <= 6 se respeta vía el hiperparámetro max_depth=6.

  Material del curso: partial_practice/class4.py — ahí se introdujo DecisionTreeClassifier con
  train_test_split e iris. partial_practice/Examen P3 Sergio Carbajal ejercicio1 y 2.py (Ej4)
  — mismo patrón sobre mushrooms.csv, con max_depth=3 y pd.get_dummies. docs/Árboles de decisión.md
  — teoría de entropía, ganancia de información y control de profundidad.

---
2. Por qué función con parámetro y no input()

  El enunciado dice "reciba un valor k". Lo implementé como función con parámetro:

      def ejercicio1(k):

  Esto permite llamarla con distintos valores de k desde el mismo script, reutilizarla, y testearla
  sin interacción del usuario. Un input() hubiera requerido tipear un número cada vez que se ejecuta
  el script, incluyendo durante la corrección. El parámetro es la forma más directa y limpia.

---
3. Carga y cálculo dinámico de dimensiones

      tabla = pd.read_csv('mushrooms.csv')
      total_filas = len(tabla)
      total_columnas = len(tabla.columns)

  El enunciado dice "no se asumen conocidos el número de filas ni el de columnas, debiendo calcularse".
  Uso len(tabla) para las filas y len(tabla.columns) para las columnas. No hardcodeo "23 columnas" ni
  "8124 filas" en ningún lado — el código funciona para cualquier CSV con la misma estructura.

  Por qué dos len() separados y no df.shape: df.shape devuelve una tupla (8124, 23), que también sirve,
  pero hacerlo explícito con len() sobre tabla y sobre tabla.columns deja más claro qué se está midiendo
  en cada caso.

---
4. Validación de k

      if k <= 0:
          print("k debe ser mayor que 0")
          exit()

      if k >= total_filas:
          print("k debe ser menor que la cantidad total de filas")
          exit()

  Antes de continuar, verifico que el valor de k tenga sentido para el problema. Si k <= 0, no hay
  filas de testing. Si k >= total_filas, no quedan filas para entrenamiento. En ambos casos el script
  se detiene con un mensaje claro.

  Puse dos if separados y no un elif para que cada mensaje sea específico. El exit() es la forma que
  vimos en el curso para cortar la ejecución limpiamente dentro de una función.

---
5. Identificación de la antepenúltima columna

      columna_objetivo = total_columnas - 3

  "Antepenúltima" = tercera contando desde el final. En Python la última tiene índice total_columnas - 1,
  la anteúltima total_columnas - 2, y la antepenúltima total_columnas - 3. Con 23 columnas eso da el
  índice 20, que corresponde a spore_print_color.

  Es agnóstico al tamaño del CSV: si mañana el archivo tuviera 30 columnas, total_columnas - 3 seguiría
  apuntando a la antepenúltima.

---
6. Selección de columnas múltiplos de 4

      columnas_seleccionadas = []
      for i in range(4, total_columnas + 1, 4):
          indice_python = i - 1
          if indice_python != columna_objetivo:
              columnas_seleccionadas.append(indice_python)

  El enunciado dice "columnas múltiplos de 4 (excluyendo la que se va a predecir)". Interpreto
  "múltiplos de 4" en sentido 1-indexed (columna 4, 8, 12, 16, 20 contando desde 1), que es como
  se habla en castellano cuando se dice "la cuarta columna".

  El loop recorre i = 4, 8, 12, 16, 20 (posiciones 1-indexed). Dentro del loop, indice_python = i - 1
  convierte a la posición 0-indexed que usa Python:
  - columna 4  (1-indexed)  →  índice 3  (0-indexed)
  - columna 8  (1-indexed)  →  índice 7  (0-indexed)
  - columna 12 (1-indexed)  →  índice 11 (0-indexed)
  - columna 16 (1-indexed)  →  índice 15 (0-indexed)
  - columna 20 (1-indexed)  →  índice 19 (0-indexed)

  Separar el i (posición 1-indexed) del indice_python (posición 0-indexed) hace explícita la conversión
  en lugar de mezclar las dos indexaciones dentro de la misma expresión.

  El if indice_python != columna_objetivo cubre el caso en que un múltiplo de 4 coincida con la columna
  a predecir. En este dataset no pasa (columna_objetivo = 20, 0-indexed), pero el enunciado lo pide
  explícito y el código lo respeta.

  Features resultantes: cap_color, gill_spacing, stalk_root, stalk_color_below_ring, ring_type.

---
7. One-hot encoding con pd.get_dummies

      entradas = pd.get_dummies(tabla.iloc[:, columnas_seleccionadas])
      salidas = tabla.iloc[:, columna_objetivo]

  Las columnas del CSV de hongos son categóricas (strings como "brown", "close", "green"). sklearn
  solo acepta números. Para convertirlas sin inventar un orden artificial uso one-hot encoding:
  pd.get_dummies transforma cada categoría en una columna binaria 0/1.

  Por qué no LabelEncoder: LabelEncoder asigna 0, 1, 2, 3... a las categorías, lo que implica un
  orden (brown < green < yellow). Ese orden no existe en la realidad y puede confundir al árbol.
  Con one-hot no hay orden: cada categoría es una columna independiente.

  salidas queda como serie de strings (los colores de esporas). sklearn maneja multiclase
  nativamente, no necesito codificar la variable objetivo.

  Material del curso: partial_practice/Examen P3 Sergio Carbajal ejercicio1 y 2.py (Ej4) — usa
  exactamente pd.get_dummies(X) sobre las mismas columnas categóricas de mushrooms.csv.

---
8. Split: k filas para test, el resto para train

      indices_test = tabla.sample(n=k, random_state=42).index
      indices_train = tabla.index.difference(indices_test)

      entradas_entrenamiento = entradas.loc[indices_train]
      salidas_entrenamiento = salidas.loc[indices_train]
      entradas_testeo = entradas.loc[indices_test]

  tabla.sample(n=k, random_state=42) selecciona exactamente k filas al azar de manera reproducible.
  random_state=42 fija la semilla del sorteo — corriendo dos veces con el mismo k, siempre se eligen
  las mismas filas.

  .index devuelve solo los índices de esas filas (no los datos). tabla.index.difference(indices_test)
  construye el complemento: todos los índices que NO están en el test, es decir, el conjunto de
  entrenamiento.

  Luego .loc[indices_train] y .loc[indices_test] seleccionan las filas correspondientes de entradas
  y salidas usando esos índices. El DataFrame original no se modifica en ningún momento.

  Por qué tabla.sample y no train_test_split: el enunciado pide "k filas tomadas al azar", no un
  porcentaje. train_test_split recibe test_size como fracción o entero, pero tabla.sample deja más
  claro que estamos eligiendo exactamente k filas de la tabla original.

  Material del curso: partial_practice/Examen P3 Sergio Carbajal ejercicio1 y 2.py (Ej4) — usa
  train_test_split con test_size=0.5, random_state=42, mismo espíritu de split reproducible.
  partial_practice/class4.py — introduce train_test_split con random_state sobre iris.

---
9. Entrenamiento del árbol

      arbol = DecisionTreeClassifier(max_depth=6, random_state=42)
      arbol.fit(entradas_entrenamiento, salidas_entrenamiento)

  max_depth=6 es el límite duro del enunciado: ninguna rama puede tener más de 6 niveles.
  Si el problema fuera fácil, sklearn puede detenerse antes por el criterio de pureza sin
  llegar a 6. El árbol no siempre tiene profundidad exactamente 6; 6 es el techo.

  random_state=42 asegura que, ante empates de criterio (igual ganancia de información en dos
  splits posibles), sklearn rompe el empate siempre de la misma forma.

  Por debajo, el árbol elige en cada nodo el feature que maximiza la ganancia de información
  (vimos esto en la unidad de árboles). Por default sklearn usa Gini, que es equivalente a
  entropía en términos de convergencia.

  Material del curso: docs/Árboles de decisión.md — teoría de ganancia de información, entropía,
  criterio de corte y por qué max_depth controla el overfitting. partial_practice/class4.py —
  la función h(p1,p2) implementa la fórmula de entropía que el árbol usa internamente.

---
10. Predicción sobre el test

      predicciones = arbol.predict(entradas_testeo)
      print("Predicciones sobre testing:")
      print(list(predicciones))

  predict hace pasar cada fila de testeo por el árbol entrenado y devuelve la clase predicha
  en la hoja correspondiente. El array resultante tiene longitud k.

  Con k=5 y random_state=42:
  Predicciones: ['black', 'white', 'white', 'brown', 'white']

---
11. Segunda parte: verificar si todas las predicciones son iguales

      def verificar_iguales(predicciones):
          referencia = predicciones[0]
          for valor in predicciones:
              if valor != referencia:
                  return False
          return True

  El enunciado dice "determinar si las predicciones arrojan todos valores iguales entre sí".

  Tomo la primera predicción como referencia y recorro el resto. En cuanto encuentro una distinta,
  devuelvo False inmediatamente (early return), sin seguir iterando. Si termino el loop sin
  encontrar ninguna distinta, devuelvo True.

  Por qué no len(set(predicciones)) == 1: el set también funciona, pero el loop es más explícito
  sobre la lógica que está ocurriendo, y muestra que se entiende el recorrido elemento por elemento.

  Con las predicciones actuales ['black', 'white', 'white', 'brown', 'white'] el resultado es False
  porque no son todas iguales.

---
Trazabilidad al material

  | Bloque del código              | Archivo del curso que lo respalda                                         |
  |--------------------------------|---------------------------------------------------------------------------|
  | DecisionTreeClassifier         | partial_practice/class4.py, partial_practice/Examen Sergio (Ej4)          |
  | pd.get_dummies                 | partial_practice/Examen Sergio (Ej4)                                      |
  | max_depth, entropía, Gini      | docs/Árboles de decisión.md, partial_practice/class4.py (función h)       |
  | tabla.sample + index.difference| partial_practice/Examen Sergio (Ej4) — misma semilla random_state=42      |
  | verificar_iguales (early return)| ningún archivo lo copia; es lógica pura de recorrido lineal              |

---
Posibles repreguntas del profesor

  - "¿Por qué max_depth=6 y no menos?" → El enunciado pone un techo "no mayor que 6". Dejarlo en 6
    permite al árbol explotar toda la profundidad permitida; si el problema fuera más simple, sklearn
    se podría detener antes por el criterio de pureza.

  - "¿Qué pasa si k >= total_filas?" → Lo valido explícitamente antes de llegar al sample: el script
    imprime un mensaje y llama a exit().

  - "¿Por qué no escalás las features?" → Los árboles no son sensibles a escala: comparan valores en
    cada nodo individualmente, no usan distancias. Escalar no aporta nada.

  - "¿Cómo funciona multiclase?" → DecisionTreeClassifier lo maneja nativamente: en cada hoja predice
    la clase mayoritaria de las muestras que cayeron ahí, sea binario o multiclase.

  - "¿Por qué one-hot y no LabelEncoder?" → LabelEncoder introduce un orden que no existe en la
    realidad. One-hot no asume ningún orden entre categorías.

  - "¿Por qué tabla.sample y no train_test_split?" → El enunciado pide exactamente k filas, no un
    porcentaje. tabla.sample(n=k) expresa esa intención directamente.




Ejercicio 2

Código actual:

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

---
1. Lectura del enunciado y mapeo a técnica

  "Aplique un algoritmo de aprendizaje no supervisado"

  Aprendizaje no supervisado = no hay etiquetas verdaderas para entrenar; el algoritmo descubre
  estructura sola. El algoritmo no supervisado visto en el curso es KMeans. Por eso:

      from sklearn.cluster import KMeans

  No uso KNN ni árboles de decisión porque esos son supervisados: necesitan una variable objetivo
  para entrenar. Acá no tenemos etiquetas, solo queremos agrupar clientes.

  Material del curso: partial_practice/class3.py — primera clase donde se usa KMeans sobre datos
  reales (housing prices). partial_practice/Examen P3 Sergio Carbajal ejercicio1 y 2.py (Ej3)
  — misma técnica sobre iris. docs/Clustering.md — teoría de KMeans, centroides, convergencia.

---
2. Carga y selección de columnas numéricas

      tabla = pd.read_csv('clientes.csv')
      total_filas = len(tabla)
      puntos = tabla[['edad', 'gasto']]

  El CSV tiene tres columnas: mail, edad, gasto. KMeans agrupa por distancia euclidiana, que
  requiere números. El mail es texto — no tiene orden ni magnitud, no aporta a la distancia —
  así que lo descarto. Quedan edad y gasto, que son enteros y viven naturalmente en un espacio
  euclidiano de 2 dimensiones.

  No hace falta .values: KMeans de sklearn acepta un DataFrame directamente.

  Por qué no escalar: edad y gasto están en órdenes de magnitud similares (decenas), así que
  la distancia no queda dominada por una sola variable. Si la diferencia fuera muy grande
  (ej: salario en miles vs edad en decenas) sí aplicaría StandardScaler.

---
3. Número de grupos calculado por el código

      cantidad_grupos = int(round(np.sqrt(total_filas)))

  El enunciado pide "un número razonable de grupos calculado por el código". La rule of thumb
  del curso es k = √n.

  Con n = 26 filas: √26 ≈ 5.099 → round(5.099) = 5 → cantidad_grupos = 5.

  Uso int(round(...)) y no int(...) solo para redondear matemáticamente (5.5 → 6) en vez de
  truncar (5.99 → 5). Con n=26 el redondeo no cambia el resultado, pero es la forma correcta.

  Material del curso: partial_practice/Examen P3 Sergio Carbajal ejercicio1 y 2.py (Ej3) —
  usa np.sqrt(n_samples) como rule of thumb (con /3 extra porque ese enunciado lo pedía).
  docs/Clustering.md — rule of thumb √n explicado en la sección de elección de k.

---
4. Ajuste del modelo

      agrupador = KMeans(n_clusters=cantidad_grupos, random_state=42)
      grupos_asignados = agrupador.fit_predict(puntos)

  El algoritmo KMeans visto en clase:
  1. Elige k centroides iniciales al azar.
  2. Asigna cada punto al centroide más cercano (distancia euclidiana).
  3. Recalcula cada centroide como la media de los puntos asignados.
  4. Repite 2 y 3 hasta que los centroides no se mueven (convergencia).

  random_state=42 fija la semilla del sorteo inicial. Sin esto, dos corridas pueden dar
  agrupamientos distintos por azar. Con seed fija el resultado es reproducible.

  fit_predict entrena el modelo y devuelve las etiquetas de cluster en un solo paso. Es
  equivalente a llamar fit() y luego labels_, pero más directo.

  Material del curso: partial_practice/class3.py — usa KMeans(n_clusters=5).fit(df) con el
  mismo flujo. partial_practice/Examen Sergio (Ej3) — KMeans(n_clusters=n_clusters, random_state=42)
  es idéntico al nuestro.

---
5. Cantidad de puntos por grupo — doble loop manual

      cantidades = []
      for i in range(cantidad_grupos):
          contador = 0
          for etiqueta in grupos_asignados:
              if etiqueta == i:
                  contador += 1
          cantidades.append(contador)

  Para cada cluster i recorro todos los grupos_asignados y cuento cuántas etiquetas son igual
  a i. El resultado es [6, 7, 5, 6, 2]: el cluster 0 tiene 6 clientes, el 1 tiene 7, etc.

  Por qué no np.sum(grupos_asignados == i): esa es la forma compacta con operaciones vectorizadas.
  El doble loop manual muestra explícitamente qué está ocurriendo: un recorrido elemento por
  elemento, que es la lógica natural del problema.

---
6. Dispersión de los tamaños — desvío estándar

      desvio_cantidades = np.std(cantidades)
      print("Desvío de cantidades:", round(desvio_cantidades, 4))

  El enunciado dice "evalúe de algún modo adecuado la dispersión de las cantidades de puntos".
  Elijo el desvío estándar porque:

  - Es la medida de dispersión clásica vista en la unidad de estadística descriptiva.
  - Está en las mismas unidades que los tamaños (cantidad de clientes), así que es interpretable
    directo: "los tamaños se desvían en promedio 1.7205 clientes del tamaño medio de 5.2".
  - La varianza también sería válida, pero queda en "clientes al cuadrado", menos intuitivo.

  Resultado: desvío = 1.7205. Comparado con la media de 5.2 el desvío es moderado: los clusters
  son razonablemente parejos, salvo el cluster 4 con solo 2 puntos que es el que más tira la
  dispersión hacia arriba.

  Material del curso: docs/Clustering.md — dispersión de clusters con np.std. partial_practice/Examen
  Sergio (Ej3) — usa np.var y np.std sobre los diámetros para la misma idea de dispersión.

---
7. Grupo con la edad mayor — loop manual con condición estricta

      edad_mayor = tabla['edad'].iloc[0]
      grupo_edad_mayor = grupos_asignados[0]
      for i in range(total_filas):
          if tabla['edad'].iloc[i] > edad_mayor:
              edad_mayor = tabla['edad'].iloc[i]
              grupo_edad_mayor = grupos_asignados[i]

      print("Grupo con la edad mayor:", grupo_edad_mayor)

  El enunciado dice "informe cuál de los grupos contiene el máximo valor de edades (ignorar empates)".

  Arranco asumiendo que el máximo es la primera persona del dataset y su grupo correspondiente.
  Luego recorro todas las filas. Cada vez que encuentro una edad estrictamente mayor, actualizo
  tanto el máximo como el grupo. Al terminar el loop tengo la primera ocurrencia del máximo.

  La condición > estricta (y no >=) implementa "ignorar empates": si dos personas tienen 55 años,
  la segunda no reemplaza a la primera porque 55 > 55 es falso. Eso es equivalente a "quedarse
  con el primero que aparece", que es lo que pide el enunciado.

  Por qué no idxmax(): esa función de pandas hace exactamente lo mismo de forma compacta, pero
  el loop manual muestra explícitamente la lógica del recorrido y cómo se maneja el empate.

  Resultado: grupo_edad_mayor = 3.

---
8. Output esperado

  Total filas: 26
  Cantidad de grupos: 5
  Cantidades por grupo: [6, 7, 5, 6, 2]
  Desvío de cantidades: 1.7205
  Grupo con la edad mayor: 3

  Cumple los tres mandatos del enunciado:
  1. No supervisado con k calculado: KMeans con k = round(√26) = 5.
  2. Dispersión adecuada: desvío estándar de los tamaños = 1.7205.
  3. Grupo con la edad máxima (ignorando empates): grupo 3.

---
Trazabilidad al material

  | Bloque del código              | Archivo del curso que lo respalda                                         |
  |--------------------------------|---------------------------------------------------------------------------|
  | KMeans(n_clusters, random_state)| partial_practice/class3.py, partial_practice/Examen Sergio (Ej3)        |
  | Rule of thumb √n               | partial_practice/Examen Sergio (Ej3), docs/Clustering.md                 |
  | fit_predict                    | partial_practice/Examen Sergio (Ej3)                                      |
  | np.std para dispersión         | partial_practice/Examen Sergio (Ej3), docs/Clustering.md                 |
  | Loop manual con > estricto     | lógica pura de recorrido; empates explicados en docs/Clustering.md        |

---
Posibles repreguntas del profesor

  - "¿Y si querés la edad mínima?" → Mismo loop pero con < en vez de >. Arranco con
    edad_menor = tabla['edad'].iloc[0] y actualizo cuando encuentro una estrictamente menor.

  - "¿Por qué no el grupo cuyo centroide tiene la mayor edad?" → El enunciado pide el grupo que
    contiene al cliente con la mayor edad, no el grupo con mayor edad promedio. Son cosas distintas:
    la persona de 55 años podría estar en un grupo donde el resto es más joven.

  - "¿Por qué no escalás?" → edad y gasto están en rangos similares. Escalar con StandardScaler
    sería necesario si una variable dominara la distancia por tener valores mucho más grandes.

  - "¿Por qué std y no varianza?" → Ambas son válidas. Preferí std porque está en las mismas
    unidades que los tamaños (cantidad de clientes), lo que hace la interpretación directa.

  - "¿Cómo elige KMeans los centroides iniciales?" → Por default sklearn usa KMeans++ que elige
    los centroides iniciales de forma inteligente (más separados entre sí) para evitar converger
    a mínimos locales malos. random_state fija el sorteo de esa inicialización.

  - "¿Por qué no usás tabla.groupby para contar?" → groupby también funciona, pero el doble loop
    manual muestra explícitamente el recorrido, igual que hacemos con los diámetros en el archivo
    del examen de Sergio (Ej3).
