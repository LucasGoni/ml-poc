import numpy as np
from sklearn.datasets import load_iris
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Cargar el dataset iris
iris = load_iris()
X = iris.data  # Aprendizaje no supervisado

# Calcular la cantidad de muestras
n = X.shape[0]

# Definir un valor razonable de cantidad de grupos usando sqrt(n)
k_razonable = np.sqrt(n)

# Calcular la tercera parte de ese valor razonable
k = round(k_razonable / 3)

# Asegurar que k sea al menos 1
k = max(k, 1)

# Aplicar KMeans con n_clusters=k
kmeans = KMeans(n_clusters=k, random_state=42)
kmeans.fit(X)
labels = kmeans.labels_

# Calcular el diámetro de cada cluster
cluster_diameters = []
for cluster_id in range(k):
    cluster_points = X[labels == cluster_id]
    if cluster_points.shape[0] < 2:
        diameter = 0.0
    else:
        # calcular todas las distancias euclidianas entre pares de puntos
        diffs = cluster_points[:, np.newaxis, :] - cluster_points[np.newaxis, :, :]
        distances = np.sqrt(np.sum(diffs ** 2, axis=2))
        diameter = np.max(distances)
    cluster_diameters.append(diameter)

# Excluir el diámetro del primer cluster (cluster 0)
diameters_excluding_first = cluster_diameters[1:]

# Calcular la medida de centralidad (media) de los diámetros restantes
mean_diameter = np.mean(diameters_excluding_first) if diameters_excluding_first else 0.0

# Imprimir resultados
print(f"Cantidad total de datos: {n}")
print(f"Valor razonable sqrt(n): {k_razonable:.6f}")
print(f"Cantidad final de clusters elegida: {k}")
print(f"Diámetro de cada cluster: {cluster_diameters}")
print(f"Diámetros considerados excluyendo el primero: {diameters_excluding_first}")
print(f"Media de esos diámetros: {mean_diameter:.6f}")

# Mostrar una visualización simple con matplotlib
# Usamos solo las dos primeras características para el scatter plot,
# y una barra para los diámetros de cada cluster.
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
for cluster_id in range(k):
    cluster_points = X[labels == cluster_id]
    plt.scatter(
        cluster_points[:, 0],
        cluster_points[:, 1],
        label=f"Cluster {cluster_id}",
        alpha=0.7,
        edgecolors='k',
        s=50,
    )
plt.title("Clusters en iris (2 primeras características)")
plt.xlabel("Longitud del sépalo")
plt.ylabel("Anchura del sépalo")
plt.legend(fontsize='small', loc='best')
plt.grid(True, linestyle='--', alpha=0.5)

plt.subplot(1, 2, 2)
cluster_ids = list(range(k))
plt.bar(cluster_ids, cluster_diameters, color='skyblue', edgecolor='k')
plt.title("Diámetro de cada cluster")
plt.xlabel("Cluster")
plt.ylabel("Diámetro máximo")
plt.xticks(cluster_ids)
for idx, val in enumerate(cluster_diameters):
    plt.text(idx, val + 0.02, f"{val:.2f}", ha='center', va='bottom', fontsize='small')

plt.tight_layout()
plt.show()
