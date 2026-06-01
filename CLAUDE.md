# CLAUDE.md — Guía de examen P3 (ORT, Ciencia de Datos)

Directorio de scripts del curso P3 ORT. El código aquí es **didáctico**: claridad pedagógica sobre elegancia de producción.

**Regla maestra: no usar nada que no esté ya en este repo. Cero excepciones.**

---

## Workflow al recibir un ejercicio

1. Identificar el tema: clustering / KNN / árbol de decisión / interpolación / regresión / estadística.
2. Leer el archivo del repo que más se parece al ejercicio (ver tabla de mapeo abajo).
3. **Presentar un plan de 3-5 bullets** — qué técnica usar, qué archivo del repo imita, por qué entra en scope — y **esperar confirmación antes de escribir código**.
4. Codear siguiendo el estilo del archivo oro.

---

## Archivo oro de referencia

`partial_practice/Examen P3 Sergio Carbajal ejercicio1 y 2.py`

- Ejercicios validados y correctos. Este archivo define el estilo, los patrones y el nivel de detalle esperado.
- **No modificar este archivo.**
- Antes de escribir cualquier solución, leer el bloque relevante de este archivo.

---

## Scope PERMITIDO

### Librerías

```
numpy          pandas          matplotlib.pyplot       math
collections.Counter            pathlib.Path
scipy.interpolate.lagrange     scipy.interpolate.interp1d

sklearn.datasets.load_iris
sklearn.cluster.KMeans
sklearn.neighbors.KNeighborsClassifier
sklearn.neighbors.NearestNeighbors
sklearn.tree.DecisionTreeClassifier
sklearn.tree.plot_tree
from sklearn import tree
sklearn.model_selection.train_test_split
sklearn.preprocessing.StandardScaler
sklearn.metrics.accuracy_score
```

### Técnicas

- Clustering: KMeans con rule of thumb `√n / 3`; métricas: radio, diámetro, densidad, inercia.
- KNN: distancia euclidiana, K votos (manual o sklearn), normalización con `StandardScaler`.
- Árboles de decisión: `DecisionTreeClassifier` con `max_depth`, `plot_tree`, one-hot con `pd.get_dummies`, split 50/50.
- Interpolación / extrapolación: polinomio de Lagrange con scipy.
- Estadística descriptiva: media, mediana, moda, varianza (`np.var`), std (`np.std`), z-scores, Chebyshev.
- Distancias: euclidiana (`np.sqrt(np.sum(...))`), Manhattan (mencionada en docs, calcular a mano si se pide).

---

## FUERA de scope — no usar, no mencionar, no sugerir

- Redes neuronales / deep learning (tensorflow, pytorch, keras).
- Modelos no vistos: `RandomForest`, `GradientBoosting`, `XGBoost`, `SVM`, `LogisticRegression`, `NaiveBayes`.
- `sklearn.ensemble`, `sklearn.svm`, `sklearn.linear_model`, `sklearn.decomposition`, `sklearn.pipeline`.
- `GridSearchCV`, `cross_val_score` (aparece importado en algún archivo, pero nunca se usa).
- `AgglomerativeClustering`, `DBSCAN` (solo conceptuales en docs).
- PCA, t-SNE, UMAP.
- seaborn, plotly (solo matplotlib).
- Métricas: F1, ROC-AUC, confusion_matrix de sklearn.
- NLP, time series, statsmodels.

---

## Estilo de código obligatorio

- Variables y comentarios en **español** (`diametros`, `puntos`, `modelo`, `errores_peligrosos`).
- `random_state=42` siempre en KMeans, DecisionTree, train_test_split.
- Comentarios "del por qué", estilo pedagógico (ej: `# uso rule of thumb para estimar un k razonable`).
- Números con `round(..., 4)` o `f"...{x:.4f}"` para prints.
- `exit()` entre ejercicios cuando se concatenan en un mismo archivo.
- Loops manuales explícitos (triple for para diámetros, no `pdist`, no broadcasting).
- No type hints, no docstrings extensos, no logging.

---

## Snippets clave

### a) KMeans con rule of thumb `√n / 3`

```python
n_samples = X.shape[0]
rule_of_thumb = np.sqrt(n_samples)
n_clusters = max(1, int(round(rule_of_thumb / 3)))
kmeans = KMeans(n_clusters=n_clusters, random_state=42).fit(X)
labels = kmeans.labels_
```

### b) Diámetro de clusters — triple loop manual

```python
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
```

### c) Árbol de decisión con one-hot (estilo Ej2)

```python
y = df['class'].map({'e': 0, 'p': 1})
X = pd.get_dummies(df.drop(columns=['class']))
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.5, random_state=42)
modelo = DecisionTreeClassifier(max_depth=3, random_state=42)
modelo.fit(X_train, y_train)
y_pred = modelo.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")
plot_tree(modelo, feature_names=X.columns, class_names=['comestible','venenoso'], filled=True)
plt.show()
```

### d) Interpolación / extrapolación de Lagrange

```python
from scipy.interpolate import lagrange
poly = lagrange(x, y)   # x, y son arrays de los puntos conocidos
y_nuevo = poly(x_nuevo)
```

### e) KNN con sklearn + escalado

```python
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)
knn = KNeighborsClassifier(n_neighbors=k)
knn.fit(X_train_s, y_train)
y_pred = knn.predict(X_test_s)
```

---

## Mapeo tema → archivo del repo a leer antes de codear

| Tema del ejercicio | Archivo(s) de referencia |
|---|---|
| KMeans, diámetro, rule of thumb | `partial_practice/Examen P3 Sergio Carbajal ejercicio1 y 2.py` (Ej1) + `clustering/clusters_exercise1.py` |
| KMeans básico, inercia, codo | `partial_practice/class3.py` + `clustering/clusters_exercise1.py` |
| Árbol de decisión | `partial_practice/Examen P3 Sergio Carbajal ejercicio1 y 2.py` (Ej2) + `partial_practice/class4.py` |
| KNN manual (clase, distancia) | `partial_practice/class1.py` |
| KNN con sklearn | `partial_practice/class2.py` |
| Interpolación / extrapolación | `interpolation/interpolacion.py` + `interpolation/lagrang_example.py` |
| Teoría (entropía, IG, regresión, Chebyshev) | `docs/*.md` — leer antes de responder |

---

## Anti-patrones — Claude NO debe hacer esto

- Importar algo de `sklearn.ensemble`, `sklearn.svm`, `sklearn.linear_model`, `sklearn.decomposition`, `sklearn.pipeline`.
- Reescribir el archivo oro "más concisamente" o "más pythonico".
- Proponer técnicas alternativas fuera de scope ni como nota al pie.
- Agregar tests, type hints, logging, docstrings largos.
- Crear archivos nuevos si el enunciado no lo requiere explícitamente.
- Escribir código antes de que el usuario confirme el plan.
