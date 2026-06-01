# Module 02 — KMeans Clustering

> **Status: skeleton / coming next**
> This module is not yet implemented. The README is a placeholder that describes what
> will be built. Fill in the two exercises when you are ready to work on this module.

---

## Theory summary (preview)

KMeans is an unsupervised learning algorithm: it groups points by similarity without
needing labels. Core concepts from the course:

```
Distance:  dist(p, q) = sqrt( sum( (pi - qi)^2 ) )   -- Euclidean

Centroid of cluster c:
  cx = mean of x-coordinates of all points in c
  cy = mean of y-coordinates of all points in c

Diameter of cluster c:
  diam(c) = max distance between any two points in c   (triple loop)

Rule of thumb for k:
  k = round( sqrt(n) )     -- course version for clientes.csv
  k = round( sqrt(n) / 3 ) -- Examen Carbajal version (1/3 of reasonable value)

Dispersion metrics:
  std dev of cluster sizes:  np.std(sizes)
  std dev of diameters:      np.std(diameters)
```

Course material references:
- `partial_practice/class3.py` — first class with KMeans (housing dataset).
- `partial_practice/Examen P3 Sergio Carbajal ejercicio1 y 2.py` (Ej3) — KMeans on
  iris with rule of thumb sqrt(n)/3, triple-loop diameters, dispersion of diameters.
- `clustering/clusters_exercise1.py` — standalone clustering exercise.
- `partial/ejercicio2.py` — parcial solution: KMeans on clientes.csv, manual
  double-loop for sizes, std dev as dispersion, max-age group.
- `docs/Clustering.md` — theory: centroids, radius, diameter, density, KMeans++.

---

## Finance mapping (preview)

KMeans is widely used in quantitative finance for **asset classification**:

- Cluster stocks by their statistical behaviour (mean return, volatility) to find groups
  that move similarly — useful for portfolio diversification (you want to hold assets from
  *different* clusters, not the same one).
- Regime detection: cluster market days by daily features (return, volume, VIX) to
  identify bull, bear, and sideways market regimes.
- Credit risk: cluster borrowers by financial ratios to identify risk groups without
  labelled default data.

Related quant concepts: correlation clustering, hierarchical risk parity,
covariance matrix estimation.

---

## Exercises

Exercises are added on demand as they are provided — one numbered file per exercise:
`course_exercise_01.py`, `course_exercise_02.py`, and so on. An optional finance variant
(`finance_exercise_NN.py`) is added when explicitly requested. Datasets appear under
`data/` only when an exercise requires them.

See [`../WORKFLOW.md`](../WORKFLOW.md) for the full exercise-addition handshake.
