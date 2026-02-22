#!/usr/bin/env python3
"""
Skrip untuk menghasilkan gambar Bab 12: Clustering dan Unsupervised Learning.
Menghasilkan: kmeans-iris-clusters, elbow-method, silhouette-plot-contoh,
              dendrogram-iris, kmeans-vs-hierarchical.
Simpan ke images/bab-12/
"""
import os
import numpy as np
import matplotlib.pyplot as plt

try:
    import matplotlib.cm as cm
    HAS_MATPLOTLIB_CM = True
except ImportError:
    HAS_MATPLOTLIB_CM = False

try:
    from sklearn.datasets import load_iris
    from sklearn.cluster import KMeans, AgglomerativeClustering
    from sklearn.preprocessing import StandardScaler
    from sklearn.metrics import silhouette_samples, silhouette_score
    HAS_SKLEARN = True
except ImportError:
    HAS_SKLEARN = False

try:
    from scipy.cluster.hierarchy import dendrogram, linkage
    from scipy.spatial.distance import pdist
    HAS_SCIPY = True
except ImportError:
    HAS_SCIPY = False

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(SCRIPT_DIR, "..", "images", "bab-12")
os.makedirs(OUTPUT_DIR, exist_ok=True)

plt.rcParams['font.size'] = 10


def save_fig(name):
    plt.savefig(os.path.join(OUTPUT_DIR, f"{name}.pdf"), format='pdf', bbox_inches='tight')
    plt.savefig(os.path.join(OUTPUT_DIR, f"{name}.png"), format='png', dpi=150, bbox_inches='tight')
    plt.close()


# --- 1. K-Means Iris clusters (2 fitur, K=3) ---
if HAS_SKLEARN:
    iris = load_iris()
    X = iris.data[:, 2:4]  # petal length, petal width
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    kmeans = KMeans(n_clusters=3, random_state=42)
    labels = kmeans.fit_predict(X_scaled)
    centers = kmeans.cluster_centers_

    fig1, ax1 = plt.subplots(figsize=(6, 5))
    colors = ['#e74c3c', '#3498db', '#2ecc71']
    for i in range(3):
        mask = labels == i
        ax1.scatter(X_scaled[mask, 0], X_scaled[mask, 1], c=colors[i], label=f'Cluster {i}',
                    alpha=0.7, s=40, edgecolor='black', linewidth=0.5)
    ax1.scatter(centers[:, 0], centers[:, 1], c='black', marker='X', s=200, linewidth=2,
                edgecolor='white', label='Centroid', zorder=5)
    ax1.set_xlabel('Petal length (scaled)')
    ax1.set_ylabel('Petal width (scaled)')
    ax1.set_title('K-Means (K=3) pada Dataset Iris (2 fitur)')
    ax1.legend()
    ax1.grid(alpha=0.3)
    plt.tight_layout()
    save_fig("kmeans-iris-clusters")
else:
    np.random.seed(42)
    X = np.random.randn(150, 2) * 2
    X[:50] += [2, 2]
    X[50:100] += [-2, 2]
    X[100:] += [0, -2]
    fig1, ax1 = plt.subplots(figsize=(6, 5))
    ax1.scatter(X[:, 0], X[:, 1], alpha=0.7)
    ax1.set_title('K-Means Clustering (data sintetis)')
    ax1.set_xlabel('Fitur 1')
    ax1.set_ylabel('Fitur 2')
    plt.tight_layout()
    save_fig("kmeans-iris-clusters")

# --- 2. Elbow method (inertia vs K) ---
if HAS_SKLEARN:
    iris = load_iris()
    X = iris.data
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    inertias = []
    K_range = range(2, 11)
    for k in K_range:
        kmeans = KMeans(n_clusters=k, random_state=42)
        kmeans.fit(X_scaled)
        inertias.append(kmeans.inertia_)

    fig2, ax2 = plt.subplots(figsize=(6, 4))
    ax2.plot(list(K_range), inertias, 'bo-', linewidth=2, markersize=8)
    ax2.set_xlabel('Jumlah cluster (K)')
    ax2.set_ylabel('Inertia (within-cluster sum of squares)')
    ax2.set_title('Elbow Method: Pemilihan K (Dataset Iris)')
    ax2.set_xticks(list(K_range))
    ax2.grid(alpha=0.3)
    plt.tight_layout()
    save_fig("elbow-method")
else:
    np.random.seed(42)
    inertias = [250, 180, 100, 75, 55, 45, 38, 32, 28]
    fig2, ax2 = plt.subplots(figsize=(6, 4))
    ax2.plot(range(2, 11), inertias, 'bo-', linewidth=2, markersize=8)
    ax2.set_xlabel('Jumlah cluster (K)')
    ax2.set_ylabel('Inertia')
    ax2.set_title('Elbow Method: Pemilihan K')
    ax2.grid(alpha=0.3)
    plt.tight_layout()
    save_fig("elbow-method")

# --- 3. Silhouette plot per cluster (K=3) ---
if HAS_SKLEARN and HAS_MATPLOTLIB_CM:
    iris = load_iris()
    X = iris.data
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    n_clusters = 3
    clusterer = KMeans(n_clusters=n_clusters, random_state=42)
    cluster_labels = clusterer.fit_predict(X_scaled)
    silhouette_avg = silhouette_score(X_scaled, cluster_labels)
    sample_silhouette_values = silhouette_samples(X_scaled, cluster_labels)

    fig3, ax1 = plt.subplots(figsize=(7, 5))
    ax1.set_xlim([-0.15, 1])
    ax1.set_ylim([0, len(X_scaled) + (n_clusters + 1) * 10])
    y_lower = 10
    cmap = cm.nipy_spectral if hasattr(cm, 'nipy_spectral') else cm.get_cmap('nipy_spectral')
    for i in range(n_clusters):
        ith_cluster_silhouette_values = sample_silhouette_values[cluster_labels == i]
        ith_cluster_silhouette_values.sort()
        size_cluster_i = ith_cluster_silhouette_values.shape[0]
        y_upper = y_lower + size_cluster_i
        color = cmap(float(i) / n_clusters)
        ax1.fill_betweenx(np.arange(y_lower, y_upper), 0, ith_cluster_silhouette_values,
                          facecolor=color, edgecolor=color, alpha=0.7)
        ax1.text(-0.05, y_lower + 0.5 * size_cluster_i, str(i), fontsize=12)
        y_lower = y_upper + 10

    ax1.axvline(x=silhouette_avg, color='red', linestyle='--', linewidth=2, label=f'Rata-rata: {silhouette_avg:.3f}')
    ax1.set_xlabel('Koefisien siluet')
    ax1.set_ylabel('Label cluster')
    ax1.set_yticks([])
    ax1.legend()
    ax1.set_title(f'Silhouette Plot untuk K={n_clusters} (Dataset Iris)')
    plt.tight_layout()
    save_fig("silhouette-plot-contoh")
else:
    fig3, ax1 = plt.subplots(figsize=(6, 4))
    ax1.text(0.5, 0.5, 'Silhouette plot: panjang bar = kualitas per-sampel', ha='center', va='center')
    ax1.axis('off')
    ax1.set_title('Contoh Silhouette Plot')
    plt.tight_layout()
    save_fig("silhouette-plot-contoh")

# --- 4. Dendrogram Iris ---
if HAS_SKLEARN and HAS_SCIPY:
    iris = load_iris()
    X = iris.data
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    linkage_matrix = linkage(X_scaled, method='ward')

    fig4, ax4 = plt.subplots(figsize=(10, 6))
    dendrogram(linkage_matrix, truncate_mode='lastp', p=30, leaf_rotation=90., leaf_font_size=10,
               show_contracted=True, ax=ax4)
    ax4.set_xlabel('Sampel atau (ukuran cluster)')
    ax4.set_ylabel('Jarak (ward)')
    ax4.set_title('Dendrogram: Clustering Hierarkis pada Dataset Iris')
    plt.tight_layout()
    save_fig("dendrogram-iris")
else:
    fig4, ax4 = plt.subplots(figsize=(8, 5))
    ax4.text(0.5, 0.5, 'Dendrogram: hierarki penggabungan cluster', ha='center', va='center')
    ax4.axis('off')
    ax4.set_title('Dendrogram Clustering Hierarkis')
    plt.tight_layout()
    save_fig("dendrogram-iris")

# --- 5. K-Means vs Hierarchical (perbandingan visual) ---
if HAS_SKLEARN:
    iris = load_iris()
    X = iris.data[:, 2:4]  # petal length, petal width
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    kmeans = KMeans(n_clusters=3, random_state=42)
    kmeans_labels = kmeans.fit_predict(X_scaled)
    agg = AgglomerativeClustering(n_clusters=3)
    agg_labels = agg.fit_predict(X_scaled)

    fig5, (ax5a, ax5b) = plt.subplots(1, 2, figsize=(11, 5))
    colors = ['#e74c3c', '#3498db', '#2ecc71']
    for i in range(3):
        mask = kmeans_labels == i
        ax5a.scatter(X_scaled[mask, 0], X_scaled[mask, 1], c=colors[i], alpha=0.7, s=40, edgecolor='black', linewidth=0.5)
    ax5a.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1],
                 c='black', marker='X', s=150, label='Centroid', zorder=5)
    ax5a.set_xlabel('Petal length (scaled)')
    ax5a.set_ylabel('Petal width (scaled)')
    ax5a.set_title('K-Means (K=3)')
    ax5a.legend()
    ax5a.grid(alpha=0.3)

    for i in range(3):
        mask = agg_labels == i
        ax5b.scatter(X_scaled[mask, 0], X_scaled[mask, 1], c=colors[i], alpha=0.7, s=40, edgecolor='black', linewidth=0.5)
    ax5b.set_xlabel('Petal length (scaled)')
    ax5b.set_ylabel('Petal width (scaled)')
    ax5b.set_title('Agglomerative Clustering (K=3)')
    ax5b.grid(alpha=0.3)
    fig5.suptitle('Perbandingan K-Means vs Hierarchical pada Iris', fontsize=12, fontweight='bold', y=1.02)
    plt.tight_layout()
    save_fig("kmeans-vs-hierarchical")
else:
    fig5, ax5 = plt.subplots(figsize=(6, 4))
    ax5.text(0.5, 0.5, 'Perbandingan K-Means vs Hierarchical', ha='center', va='center')
    ax5.axis('off')
    plt.tight_layout()
    save_fig("kmeans-vs-hierarchical")

print("Gambar Bab 12 tersimpan di:", os.path.abspath(OUTPUT_DIR))
