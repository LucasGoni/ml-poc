# Notas de sesión — P3

---

## INTERPOLACIÓN — COMPLETADO

### Archivo final
`scripts/interpolation/interpolacion.py` (renombrado desde `lagrang.py`)

### Qué hace
Carga 3 snapshots de RAM de un juego de Atari (archivos `1`, `2`, `3`) y extrapola el cuarto momento usando `scipy.interpolate.lagrange`. Lo aplica byte a byte (130 bytes por archivo). Grafica las 4 series con `plt.scatter` + `plt.legend`.

### Datos
- Archivos `1`, `2`, `3` están en `C:\Users\Lucas\Desktop\SOFT ENG\ORT\2_2\P3\scripts\` (root de scripts, NO en la subcarpeta interpolation)
- Path en el script: `Path(__file__).resolve().parent.parent` desde `scripts/interpolation/interpolacion.py`

### Matemática
- Con 3 puntos → polinomio de grado 2 (parábola), más preciso que la versión anterior con 2 puntos (recta)
- Con 2 puntos equivale a la fórmula lineal: `m3[i] = 2*m2[i] - m1[i]`

### Comparación con el profesor
- Profesor (`image.png`): usa 2 archivos (.txt), fórmula manual `2*byte2 - byte1`, bitwise `& 255` para clipping, escribe output a archivo, sin scipy, sin plot
- Nuestro script: usa scipy `lagrange` explícitamente (más fiel al enunciado), 3 puntos, con plot, sin guardar output
- Ejemplo del profesor (`lagrang_example.py`): 3 puntos hardcodeados `x=[2,3,5]`, construye un solo polinomio, grafica la curva

### Estado
**COMPLETO**. Script funciona y corre desde `scripts/`.

---

## CLUSTERING — EN PROGRESO

### Material leído
`docs/Clustering.pdf` — cubre clustering jerárquico, k-means y K-NN.

### Ejercicio 1 (de `partial_practice/exercises.py`)
> Para los datos de iris, aplicar un algoritmo de aprendizaje no supervisado, definiendo como número de grupos la tercera parte de un valor razonable (codo/raíz cuadrada), y determinar alguna medida de centralidad de los diámetros obtenidos excluyendo al primero de los grupos.

### Decisiones tomadas
- Algoritmo: **k-means** (no supervisado + enunciado menciona codo/raíz cuadrada → criterio de k-means)
- k razonable: `√150 ≈ 12` → tercera parte → `k = 4`
- Dataset: iris de sklearn (150 filas, 4 features numéricas, ignorar etiquetas)

### Fases de implementación
- [x] **Fase 1** — Carga de datos: `ejercicio1.py` creado en `partial_practice/`, carga iris como DataFrame, `print(df.shape)` y `print(df.head())`
- [ ] **Fase 2** — Calcular k (`int(√150 / 3)`)
- [ ] **Fase 3** — Correr KMeans con ese k
- [ ] **Fase 4** — Calcular diámetro de cada cluster (máxima distancia euclidiana entre dos puntos del cluster)
- [ ] **Fase 5** — Medida de centralidad (promedio o mediana) de los diámetros, excluyendo el cluster 0

### Archivo
`scripts/partial_practice/ejercicio1.py`

### Pendiente para próxima sesión
Continuar desde **Fase 2**.
