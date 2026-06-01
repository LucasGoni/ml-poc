# Resumen técnico P3 — Guía de estudio para el examen

Orden sugerido de repaso: **Clustering → Árboles → Interpolación → Estadística** (ese es el peso del programa según los `.py` del repo). Si el examen dice "clasificación supervisada" → árbol; "agrupamiento" → KMeans/KNN; "ajustar función a puntos" → Lagrange/regresión.

---

## 1. Estadística descriptiva

### Conceptos centrales

- **Media aritmética**: promedio clásico, sensible a outliers.
- **Mediana**: valor central de la serie ordenada, resistente a outliers.
- **Moda**: valor más frecuente (puede haber más de una).
- **Varianza / desvío estándar**: miden la dispersión alrededor de la media.
- **Z-score**: cuántos desvíos está un valor de la media. Estandariza los datos.
- **Chebyshev**: garantía mínima de cobertura para *cualquier* distribución.
- **Percentil p**: el menor valor que supera al p% de los datos.

### Fórmulas

```
media:     µ = (1/n) * Σ xi

mediana:   n impar  → x[(n+1)/2]
           n par    → (x[n/2] + x[n/2+1]) / 2

varianza:  σ² = (1/n) Σ (xi − µ)²
               = (1/n Σ xi²) − µ²       ← forma alternativa útil

desvío:    σ = √σ²

z-score:   zi = (xi − µ) / σ
           recuperar xi: xi = µ + zi * σ

coef. var: cv = σ / µ

Chebyshev: para k ≥ 1,
           al menos (1 − 1/k²) de los datos caen en (µ − k*σ, µ + k*σ)
           a lo sumo 1/k² quedan fuera

Propiedades con constante c:
  mean(x + c) = mean(x) + c        sd(x + c) = sd(x)
  mean(c * x) = c * mean(x)        sd(c * x) = |c| * sd(x)
  var(x + c)  = var(x)             var(c * x) = c² * var(x)
```

---

### Ejercicio 1.1 — Media, mediana, moda, varianza y desvío

**Enunciado**: dado el vector `[4, 8, 6, 5, 3, 2, 8, 9, 2, 5]`, calcular media, mediana, moda, varianza y desvío estándar.

**Resolución**:

```
Ordenado: [2, 2, 3, 4, 5, 5, 6, 8, 8, 9]    n = 10

Media:
  µ = (2+2+3+4+5+5+6+8+8+9) / 10 = 52/10 = 5.2

Mediana (n=10, par):
  x[5] = 5,  x[6] = 5
  mediana = (5 + 5) / 2 = 5.0

Moda: 2, 5 y 8 (frecuencia 2 cada uno) → multimodal

Varianza:
  desviaciones al cuadrado (xi − 5.2)²:
    (2-5.2)²  = 10.24
    (2-5.2)²  = 10.24
    (3-5.2)²  =  4.84
    (4-5.2)²  =  1.44
    (5-5.2)²  =  0.04
    (5-5.2)²  =  0.04
    (6-5.2)²  =  0.64
    (8-5.2)²  =  7.84
    (8-5.2)²  =  7.84
    (9-5.2)²  = 14.44
              --------
              suma = 57.6

  σ² = 57.6 / 10 = 5.76

Desvío:
  σ = √5.76 = 2.4
```

**Respuesta**: µ=5.2 | mediana=5.0 | moda={2,5,8} | σ²=5.76 | σ=2.4

---

### Ejercicio 1.2 — Chebyshev

**Enunciado**: ¿Qué fracción mínima de los datos está garantizada dentro de `(µ − 2σ, µ + 2σ)`? ¿Y dentro de `(µ − 3σ, µ + 3σ)`?

**Resolución**:

```
k=2: 1 − 1/k² = 1 − 1/4 = 0.75   →  al menos 75%
k=3: 1 − 1/k² = 1 − 1/9 = 0.889  →  al menos 88.9%

Interpretación: sin importar la distribución, sabemos que al menos
el 75% de los datos cae dentro de 2 desvíos de la media.
```

**Respuesta**: k=2 → mín 75%; k=3 → mín 88.9%

---

### Ejercicio 1.3 — Z-scores y verificación

**Enunciado**: calcular los z-scores de `[3, 5, 7, 7, 9]` y verificar que su media es 0 y su desvío es 1.

**Resolución**:

```
µ  = (3+5+7+7+9) / 5 = 31/5 = 6.2
σ² = [(3-6.2)² + (5-6.2)² + (7-6.2)² + (7-6.2)² + (9-6.2)²] / 5
   = [10.24 + 1.44 + 0.64 + 0.64 + 7.84] / 5 = 20.8 / 5 = 4.16
σ  = √4.16 ≈ 2.04

z-scores:
  z1 = (3 − 6.2) / 2.04 ≈ -1.569
  z2 = (5 − 6.2) / 2.04 ≈ -0.588
  z3 = (7 − 6.2) / 2.04 ≈  0.392
  z4 = (7 − 6.2) / 2.04 ≈  0.392
  z5 = (9 − 6.2) / 2.04 ≈  1.372

Suma = -1.569 − 0.588 + 0.392 + 0.392 + 1.372 ≈ 0   ✓ media = 0
Desvío de los z ≈ 1                                   ✓
```

**Respuesta**: los z-scores estandarizados siempre tienen µ=0 y σ=1.

---

## 2. Clustering

### Conceptos centrales

- **Clustering**: aprendizaje **no supervisado** — no hay etiquetas. Agrupa puntos por similitud.
- **Centroide**: promedio de coordenadas de un cluster. Puede quedar fuera del cluster.
- **Radio**: distancia máxima entre cualquier punto del cluster y su centroide.
- **Diámetro**: distancia máxima entre dos puntos cualesquiera del mismo cluster.
- **Desigualdad**: `radio ≤ diámetro ≤ 2 * radio`.
- **Rule of thumb para k**: `k = √n` (KNN, clustering en general). En el examen Carbajal se usa `k = round(√n / 3)`.
- **Inercia**: suma de distancias cuadradas de cada punto a su centroide. Menor = mejor compactación.
- **KNN**: supervisado, lazy learning. Clasifica por votación de los `k` vecinos más cercanos.
- **Normalización**: necesaria antes de KNN para que las escalas no distorsionen las distancias.

### Fórmulas

```
distancia euclidiana:
  dist(p, q) = √( Σ (pi − qi)² )    para puntos de dimensión d

centroide(c) = ( mean(x de puntos en c), mean(y de puntos en c) )

radio(c)  = max { dist(p, centroide(c)) : p ∈ c }
diam(c)   = max { dist(p, q) : p,q ∈ c }
densidad  = |c| / diam(c)²            (puntos por unidad de área)

radio ≤ diam ≤ 2 * radio

rule of thumb (Examen Carbajal):
  k = max(1, round( √n / 3 ))

normalización min-max:
  x_norm = (x − min(x)) / (max(x) − min(x))

normalización z-score:
  x_norm = (x − µ) / σ
```

### Algoritmo K-Means

```
1. Elegir k puntos iniciales como centroides (al azar o por max-min)
2. PARA cada punto p:
     asignarlo al cluster cuyo centroide sea más cercano
     recalcular el centroide de ese cluster
3. Opcionalmente: reasignar TODOS los puntos con los centroides finales
4. Repetir hasta convergencia (centroides estables)
```

### Algoritmo KNN (clasificación)

```
Para un punto nuevo p:
1. Calcular distancia euclidiana de p a todos los puntos de entrenamiento
2. Ordenar de menor a mayor distancia
3. Tomar los k más cercanos
4. La clase más frecuente entre esos k es la predicción
```

### Patrón de código del repo

```python
# extraído de partial_practice/Examen P3 Sergio Carbajal ejercicio1 y 2.py

import numpy as np
from sklearn.datasets import load_iris
from sklearn.cluster import KMeans

iris = load_iris()
X = iris.data

# rule of thumb del examen
n_samples = X.shape[0]
rule_of_thumb = np.sqrt(n_samples)
n_clusters = max(1, int(round(rule_of_thumb / 3)))

kmeans = KMeans(n_clusters=n_clusters, random_state=42).fit(X)
labels = kmeans.labels_

# diámetro por triple loop (estilo requerido en el examen)
diametros = []
for i in range(n_clusters):
    puntos = X[labels == i]
    max_dist = 0
    for j in range(len(puntos)):
        for k in range(j + 1, len(puntos)):
            d = np.sqrt(np.sum((puntos[j] - puntos[k]) ** 2))
            if d > max_dist:
                max_dist = d
    diametros.append(max_dist)

# excluir cluster 0, calcular varianza y desvío de los demás
diametros_sin_0 = diametros[1:]
print(f"Varianza de diámetros: {round(np.var(diametros_sin_0), 4)}")
print(f"Desvío de diámetros:   {round(np.std(diametros_sin_0), 4)}")
```

---

### Ejercicio 2.1 — Radio y diámetro a mano

**Enunciado**: dado el cluster de 4 puntos `[(1,1), (1,3), (4,1), (4,3)]`, calcular el centroide, el radio y el diámetro.

**Resolución**:

```
Centroide:
  cx = (1+1+4+4) / 4 = 2.5
  cy = (1+3+1+3) / 4 = 2.0
  centroide = (2.5, 2.0)

Distancias al centroide:
  (1,1): √((1-2.5)² + (1-2.0)²) = √(2.25 + 1.00) = √3.25 ≈ 1.803
  (1,3): √((1-2.5)² + (3-2.0)²) = √(2.25 + 1.00) = √3.25 ≈ 1.803
  (4,1): √((4-2.5)² + (1-2.0)²) = √(2.25 + 1.00) = √3.25 ≈ 1.803
  (4,3): √((4-2.5)² + (3-2.0)²) = √(2.25 + 1.00) = √3.25 ≈ 1.803

Radio = max = 1.803

Distancias entre pares:
  (1,1)↔(4,3): √(9 + 4) = √13 ≈ 3.606   ← máxima
  (1,3)↔(4,1): √(9 + 4) = √13 ≈ 3.606
  (1,1)↔(1,3): √(0 + 4) = 2.0
  (1,1)↔(4,1): √(9 + 0) = 3.0
  (1,3)↔(4,3): √(9 + 0) = 3.0
  (4,1)↔(4,3): √(0 + 4) = 2.0

Diámetro = 3.606

Verificar desigualdad: 1.803 ≤ 3.606 ≤ 2*1.803 = 3.606  ✓
```

**Respuesta**: radio=1.803 | diámetro=3.606

---

### Ejercicio 2.2 — KMeans sobre iris con rule of thumb

**Enunciado**: aplicar KMeans sobre el dataset iris (150 muestras) usando la rule of thumb `round(√n / 3)`. Calcular la mediana de los diámetros excluyendo el cluster 0.

**Resolución** (código comentado):

```python
# extraído de partial_practice/Examen P3 Sergio Carbajal ejercicio1 y 2.py

import numpy as np
from sklearn.datasets import load_iris
from sklearn.cluster import KMeans

iris = load_iris()
X = iris.data

n_samples = X.shape[0]            # 150
rule_of_thumb = np.sqrt(n_samples) # √150 ≈ 12.25
n_clusters = max(1, int(round(rule_of_thumb / 3)))  # round(4.08) = 4

kmeans = KMeans(n_clusters=4, random_state=42).fit(X)
labels = kmeans.labels_

diametros = []
for i in range(n_clusters):
    puntos = X[labels == i]
    max_dist = 0
    for j in range(len(puntos)):
        for k in range(j + 1, len(puntos)):
            d = np.sqrt(np.sum((puntos[j] - puntos[k]) ** 2))
            if d > max_dist:
                max_dist = d
    diametros.append(max_dist)

# excluir cluster 0
mediana = np.median(diametros[1:])
print(f"Diámetros (sin cluster 0): {[round(d,4) for d in diametros[1:]]}")
print(f"Mediana: {round(mediana, 4)}")
```

**Respuesta**: k=4, la mediana de los diámetros de los clusters 1, 2 y 3 se calcula al correr el script.

---

### Ejercicio 2.3 — KNN a mano

**Enunciado**: dado el conjunto de entrenamiento a continuación y un punto nuevo `(3,3)`, clasificarlo usando KNN con `k=3`.

```
Entrenamiento:
  (1,1) → A    (2,2) → A    (3,4) → A
  (5,5) → B    (6,6) → B    (4,3) → B
```

**Resolución**:

```
Distancias desde (3,3) a cada punto:
  (1,1): √((3-1)² + (3-1)²) = √8 ≈ 2.83  → A
  (2,2): √((3-2)² + (3-2)²) = √2 ≈ 1.41  → A   ← 2do
  (3,4): √((3-3)² + (3-4)²) = √1 = 1.00  → A   ← 1ro
  (5,5): √((3-5)² + (3-5)²) = √8 ≈ 2.83  → B
  (6,6): √((3-6)² + (3-6)²) = √18 ≈ 4.24 → B
  (4,3): √((3-4)² + (3-3)²) = √1 = 1.00  → B   ← 1ro (empate)

Ordenados por distancia:
  1. (3,4) d=1.00 → A
  2. (4,3) d=1.00 → B
  3. (2,2) d=1.41 → A

k=3: votos → A:2, B:1  →  clase = A
```

**Respuesta**: el punto (3,3) se clasifica como **A**.

---

## 3. Árboles de decisión

### Conceptos centrales

- **ZeroR**: predice siempre la clase mayoritaria. Baseline tonto pero útil como referencia.
- **1R**: encuentra el atributo individual que minimiza el error de clasificación.
- **Entropía H(S)**: mide el desorden de un conjunto. H=0 → puro; H=1 → mitad y mitad (binario).
- **Information Gain IG(T,a)**: cuánto reduce la entropía dividir por el atributo `a`. Se maximiza.
- **C4.5 / C5.0**: árbol recursivo, elige en cada nodo el atributo con mayor IG.
- **max_depth**: limita la profundidad para evitar sobreajuste (overfitting).
- **One-hot encoding**: convierte categorías en columnas binarias (0/1). Necesario para sklearn.
- **Accuracy**: fracción de predicciones correctas.
- **Error peligroso** (mushrooms): predecir "comestible" cuando el hongo es venenoso → falso negativo peligroso.

### Fórmulas

```
Entropía:
  p_i = |S_i| / |S|         con Σ p_i = 1 y 0 ≤ p_i ≤ 1
  H(S) = − Σ p_i * log2(p_i)

  Casos extremos:
    H = 0   → un solo valor (máximo orden)
    H = 1   → 50/50 en binario (máximo desorden)

Information Gain:
  IG(T, a) = H(T) − Σ_v  (|S_v| / |T|) * H(S_v)
  donde S_v son los subconjuntos al dividir por valor v del atributo a
  → elegir el atributo a que MAXIMIZA IG(T, a)
```

### Algoritmo 1R

```
Para cada atributo:
  1. Agrupar instancias por valor del atributo
  2. En cada grupo, tomar la clase mayoritaria como predicción
  3. Contar errores (instancias no de la clase mayoritaria)
Elegir el atributo con menor cantidad total de errores
```

### Patrón de código del repo

```python
# extraído de partial_practice/Examen P3 Sergio Carbajal ejercicio1 y 2.py

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

df = pd.read_csv('mushrooms1.csv')

# mapear la clase target a numérico
y = df['class'].map({'e': 0, 'p': 1})

# tomar solo columnas impares (el enunciado define qué columnas usar)
columnas_seleccionadas = df.columns[1:][1::2]
X = pd.get_dummies(df[columnas_seleccionadas])

# split 50/50, random_state siempre 42
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.5, random_state=42
)

# árbol con profundidad controlada para no sobreajustar
modelo = DecisionTreeClassifier(max_depth=3, random_state=42)
modelo.fit(X_train, y_train)

y_pred = modelo.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy:.4f}")

# error peligroso: predijo comestible (0) pero era venenoso (1)
errores_peligrosos = np.sum((y_pred == 0) & (y_test == 1))
print(f"Errores peligrosos: {errores_peligrosos}")

# visualizar el árbol
plt.figure(figsize=(12, 6))
plot_tree(modelo, feature_names=X.columns,
          class_names=['comestible', 'venenoso'], filled=True)
plt.show()
```

---

### Ejercicio 3.1 — Entropía a mano

**Enunciado**: un dataset tiene 7 instancias "sí" y 3 "no". Calcular su entropía.

**Resolución**:

```
n = 10,  p_si = 7/10 = 0.7,  p_no = 3/10 = 0.3

H = − p_si * log2(p_si)  − p_no * log2(p_no)
  = − 0.7 * log2(0.7)   − 0.3 * log2(0.3)

log2(0.7) = ln(0.7)/ln(2) ≈ −0.5146
log2(0.3) = ln(0.3)/ln(2) ≈ −1.7370

H = − 0.7 * (−0.5146) − 0.3 * (−1.7370)
  =   0.3602           +   0.5211
  =   0.8813

Comparar con caso 50/50: p=0.5 → H = −2*(0.5*log2(0.5)) = 1.0  (máximo)
```

**Respuesta**: H ≈ **0.8813** (alto desorden, la muestra está bastante mezclada).

---

### Ejercicio 3.2 — 1R sobre tabla de animales

**Enunciado**: aplicar el algoritmo 1R sobre la tabla de abajo y determinar qué atributo produce la regla con menor error.

```
Animal      | Va por | Tiene pelo | ¿Es mamífero?
------------|--------|------------|---------------
Perro       | tierra | sí         | sí
Gato        | tierra | sí         | sí
Ballena     | agua   | no         | sí
Pájaro      | aire   | no         | no
Murciélago  | aire   | sí         | sí
Tiburón     | agua   | no         | no
Mosca       | aire   | no         | no
```

**Resolución**:

```
Atributo "Va por":
  aire:   pájaro→no, murciélago→sí, mosca→no  → mayoría=no (2 de 3)
          error: murciélago (1)
  tierra: perro→sí, gato→sí                   → mayoría=sí (2 de 2)
          error: 0
  agua:   ballena→sí, tiburón→no              → empate → elegir sí
          error: tiburón (1)
  Total errores = 2/7 ≈ 0.286

Atributo "Tiene pelo":
  sí: perro→sí, gato→sí, murciélago→sí        → mayoría=sí (3 de 3)
      error: 0
  no: ballena→sí, pájaro→no, tiburón→no, mosca→no → mayoría=no (3 de 4)
      error: ballena (1)
  Total errores = 1/7 ≈ 0.143

Ganador: "Tiene pelo" (menor error)

Regla 1R resultante:
  Si tiene_pelo = sí → mamífero
  Si tiene_pelo = no → no es mamífero
```

**Respuesta**: el mejor atributo es **"Tiene pelo"** (1 error de 7). Regla: tiene_pelo=sí → mamífero.

---

### Ejercicio 3.3 — Árbol sobre mushrooms (código)

**Enunciado**: construir un árbol de decisión sobre `mushrooms1.csv` usando solo las columnas impares, con `max_depth=3` y split 50/50. Calcular accuracy y número de errores peligrosos.

**Resolución**: usar el patrón de código del repo de arriba (sección "Patrón de código"), sin modificarlo. Los valores esperados son:

```
Accuracy: ~0.97 (varía según columnas; el árbol es bastante efectivo)
Errores peligrosos: pocos (predecir comestible cuando es venenoso)
```

El árbol plotteado muestra las 3 niveles de reglas con colores según la clase predicha.

---

## 4. Interpolación y regresión lineal

### Conceptos centrales

- **Interpolación**: hallar un polinomio que pase **exactamente** por los puntos dados.
- **Teorema de Lagrange**: dados `n+1` puntos sin abscisas repetidas, existe un **único** polinomio de grado `≤ n` que pasa por todos ellos.
- **Método de Newton**: construye el polinomio interpolador de forma incremental, añadiendo un punto a la vez. Más eficiente para agregar puntos nuevos.
- **Extrapolación**: evaluar el polinomio fuera del rango de los puntos conocidos. Puede dar resultados inesperados.
- **Regresión lineal**: no pasa por los puntos, minimiza el error cuadrático total. Busca la **mejor recta**.

### Fórmulas — Método de Newton

```
Inicio:
  P_0(x) ≡ y_0

Paso m → m+1:
  c_m = (y_{m+1} − P_m(x_{m+1})) / [ (x_{m+1}−x_0)(x_{m+1}−x_1)···(x_{m+1}−x_m) ]

  P_{m+1}(x) = P_m(x) + c_m * (x−x_0)(x−x_1)···(x−x_m)

Polinomio final de n+1 puntos:
  P_n(x) = c_0 + c_1(x−x_0) + c_2(x−x_0)(x−x_1) + ··· + c_n(x−x_0)···(x−x_{n-1})
```

### Fórmulas — Regresión lineal (cuadrados mínimos)

```
Recta:  f(x) = ax + b

Error cuadrático:
  E(a,b) = Σ (a*xi + b − yi)²     → minimizar

Ecuaciones normales (∂E/∂a = 0 y ∂E/∂b = 0):
  [1]  a Σxi²  +  b Σxi  =  Σ(xi*yi)
  [2]  a Σxi   +  b n    =  Σyi

Soluciones cerradas:
  a = (n*Σ(xi*yi) − Σxi*Σyi) / (n*Σxi² − (Σxi)²)
  b = (Σyi − a*Σxi) / n

Alternativa:
  a = Cov(x,y) / Var(x)
  b = (Σyi − a*Σxi) / n
```

### Patrón de código del repo (Lagrange)

```python
# extraído de interpolation/lagrang_example.py

from scipy.interpolate import lagrange
import numpy as np

x = np.array([2.0, 3.0, 5.0])
y = np.array([4.0, 9.0, 25.0])

poly = lagrange(x, y)         # construye el polinomio interpolador
y_nuevo = poly(4.0)           # evalúa en un punto nuevo (interpolación o extrapolación)
print(f"f(4) ≈ {round(float(y_nuevo), 4)}")
```

---

### Ejercicio 4.1 — Método de Newton a mano

**Enunciado**: construir el polinomio interpolador de los puntos `(1,2)`, `(3,4)`, `(4,−1)` usando el método de Newton. Verificar que pasa por los 3 puntos.

**Resolución**:

```
Puntos: (x0,y0)=(1,2)  (x1,y1)=(3,4)  (x2,y2)=(4,−1)

--- Paso 0 ---
P_0(x) = y_0 = 2

--- Paso 1: agregar (3,4) ---
c_0 = (y_1 − P_0(x_1)) / (x_1 − x_0)
    = (4 − 2) / (3 − 1) = 2/2 = 1

P_1(x) = P_0(x) + c_0*(x−x_0)
        = 2 + 1*(x−1)
        = x + 1

--- Paso 2: agregar (4,−1) ---
c_1 = (y_2 − P_1(x_2)) / [(x_2−x_0)(x_2−x_1)]
    = (−1 − P_1(4)) / [(4−1)(4−3)]
    = (−1 − 5) / [3*1]
    = −6/3 = −2

P_2(x) = P_1(x) + c_1*(x−x_0)*(x−x_1)
        = (x+1) − 2*(x−1)*(x−3)
        = (x+1) − 2*(x²−4x+3)
        = x + 1 − 2x² + 8x − 6
        = −2x² + 9x − 5

--- Verificación ---
P_2(1) = −2 + 9 − 5 = 2   ✓
P_2(3) = −18 + 27 − 5 = 4  ✓
P_2(4) = −32 + 36 − 5 = −1 ✓
```

**Respuesta**: `P_2(x) = −2x² + 9x − 5`

---

### Ejercicio 4.2 — Extrapolación con Lagrange (scipy)

**Enunciado**: dados los puntos `(0,1), (1,2), (2,4), (3,8)` (que siguen el patrón `y = 2^x`), construir el polinomio interpolador y evaluar en `x=4`. ¿Da 16?

**Resolución**:

```python
# los puntos siguen y=2^x pero el polinomio interpolador NO es una exponencial
from scipy.interpolate import lagrange
import numpy as np

x = np.array([0.0, 1.0, 2.0, 3.0])
y = np.array([1.0, 2.0, 4.0, 8.0])

poly = lagrange(x, y)
print(f"P(4) = {poly(4.0)}")   # → 15.0, no 16.0
```

Cálculo a mano en `x=4` con bases de Lagrange:

```
L_0(4) = [(4−1)(4−2)(4−3)] / [(0−1)(0−2)(0−3)] = (3*2*1)/(−1*−2*−3) = 6/−6 = −1
L_1(4) = [(4−0)(4−2)(4−3)] / [(1−0)(1−2)(1−3)] = (4*2*1)/(1*−1*−2) = 8/2 = 4
L_2(4) = [(4−0)(4−1)(4−3)] / [(2−0)(2−1)(2−3)] = (4*3*1)/(2*1*−1) = 12/−2 = −6
L_3(4) = [(4−0)(4−1)(4−2)] / [(3−0)(3−1)(3−2)] = (4*3*2)/(3*2*1) = 24/6 = 4

P(4) = 1*(−1) + 2*4 + 4*(−6) + 8*4
     = −1 + 8 − 24 + 32
     = 15
```

**Respuesta**: el polinomio da **15**, no 16. La interpolación polinómica no reproduce el crecimiento exponencial fuera del rango de los datos. Para extrapolar correctamente `2^x` habría que usar un modelo exponencial, no un polinomio.

---

### Ejercicio 4.3 — Regresión lineal a mano

**Enunciado**: encontrar la recta de mínimos cuadrados para los puntos `(1,2), (2,3), (3,5), (4,4), (5,6)`.

**Resolución**:

```
n = 5

Tabla de cálculos:
  xi  yi   xi²   xi*yi
   1   2    1      2
   2   3    4      6
   3   5    9     15
   4   4   16     16
   5   6   25     30
  ─────────────────────
  Σxi=15  Σyi=20  Σxi²=55  Σ(xi*yi)=69

a = (n*Σ(xi*yi) − Σxi*Σyi) / (n*Σxi² − (Σxi)²)
  = (5*69 − 15*20) / (5*55 − 15²)
  = (345 − 300) / (275 − 225)
  = 45 / 50
  = 0.9

b = (Σyi − a*Σxi) / n
  = (20 − 0.9*15) / 5
  = (20 − 13.5) / 5
  = 6.5 / 5
  = 1.3

Recta: f(x) = 0.9x + 1.3

Verificación (valores aproximados):
  f(1) = 2.2  (dato: 2)
  f(3) = 4.0  (dato: 5)
  f(5) = 5.8  (dato: 6)
```

**Respuesta**: `f(x) = 0.9x + 1.3`

---

## Tabla de referencia rápida

| Si el ejercicio dice… | Técnica | Archivo del repo |
|---|---|---|
| "agrupá en grupos sin etiquetas" | KMeans | `Examen Carbajal` Ej1, `clustering/clusters_exercise1.py` |
| "radio y diámetro del cluster" | triple loop manual | `Examen Carbajal` Ej1 |
| "vecinos más cercanos" | KNN | `partial_practice/class1.py` (manual) o `class2.py` (sklearn) |
| "árbol de decisión / predecir clase" | DecisionTreeClassifier | `Examen Carbajal` Ej2, `class4.py` |
| "hongo comestible/venenoso" | árbol + one-hot | `Examen Carbajal` Ej2 |
| "polinomio que pasa por puntos" | Lagrange / Newton | `interpolation/lagrang_example.py` |
| "extrapolá el valor en t=X" | `lagrange` de scipy | `interpolation/interpolacion.py` |
| "recta que minimiza el error" | regresión lineal cuadrados mínimos | solo teoría en `docs/` |
| "media, mediana, desvío, Chebyshev" | estadística descriptiva | solo teoría en `docs/intro.md` |

---

*Generado a partir de `docs/*.md` y `partial_practice/Examen P3 Sergio Carbajal ejercicio1 y 2.py`.*
