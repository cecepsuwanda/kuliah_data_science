#!/usr/bin/env python3
"""
Skrip untuk menghasilkan gambar Bab 7: Statistik Deskriptif dan EDA.
Menghasilkan: mean-median-outlier, korelasi-interpretasi, eda-histogram-boxplot,
              eda-heatmap-korelasi, eda-scatter-pasangan.
Simpan ke images/bab-07/
"""
import os
import numpy as np
import matplotlib.pyplot as plt

try:
    import seaborn as sns
    HAS_SEABORN = True
except ImportError:
    HAS_SEABORN = False

# Path output relatif ke lokasi skrip
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(SCRIPT_DIR, "..", "images", "bab-07")
os.makedirs(OUTPUT_DIR, exist_ok=True)

plt.rcParams['font.size'] = 10

# --- 1. Mean vs median dengan outlier ---
np.random.seed(42)
data_normal = np.random.normal(50, 8, 90)
data_outlier = np.array([120, 115, 125])  # outlier tinggi
data_all = np.concatenate([data_normal, data_outlier])
mean_val = np.mean(data_all)
median_val = np.median(data_all)

fig1, ax1 = plt.subplots(figsize=(6, 4))
ax1.hist(data_all, bins=20, color='steelblue', edgecolor='white', alpha=0.8)
ax1.axvline(mean_val, color='red', linestyle='--', linewidth=2, label=f'Mean = {mean_val:.1f}')
ax1.axvline(median_val, color='green', linestyle='-', linewidth=2, label=f'Median = {median_val:.1f}')
ax1.set_xlabel('Nilai')
ax1.set_ylabel('Frekuensi')
ax1.set_title('Mean vs Median: Mean sensitif terhadap outlier')
ax1.legend()
ax1.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "mean-median-outlier.pdf"), format='pdf', bbox_inches='tight')
plt.savefig(os.path.join(OUTPUT_DIR, "mean-median-outlier.png"), format='png', dpi=150, bbox_inches='tight')
plt.close()

# --- 2. Korelasi: positif, negatif, lemah ---
np.random.seed(123)
n = 50

# Korelasi positif kuat
x1 = np.linspace(0, 10, n)
y1 = 2 * x1 + np.random.normal(0, 2, n)

# Korelasi negatif
y2 = -1.5 * x1 + np.random.normal(0, 2, n) + 15

# Korelasi lemah
y3 = np.random.normal(5, 3, n)

fig2, axes = plt.subplots(1, 3, figsize=(10, 3.5))
axes[0].scatter(x1, y1, alpha=0.7, c='steelblue')
axes[0].set_title('Korelasi positif kuat (r mendekati 1)')
axes[0].set_xlabel('X')
axes[0].set_ylabel('Y')

axes[1].scatter(x1, y2, alpha=0.7, c='coral')
axes[1].set_title('Korelasi negatif (r mendekati -1)')
axes[1].set_xlabel('X')
axes[1].set_ylabel('Y')

axes[2].scatter(x1, y3, alpha=0.7, c='seagreen')
axes[2].set_title('Korelasi lemah (r mendekati 0)')
axes[2].set_xlabel('X')
axes[2].set_ylabel('Y')

for ax in axes:
    ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "korelasi-interpretasi.pdf"), format='pdf', bbox_inches='tight')
plt.savefig(os.path.join(OUTPUT_DIR, "korelasi-interpretasi.png"), format='png', dpi=150, bbox_inches='tight')
plt.close()

# --- 3. EDA: Histogram dan box plot ---
np.random.seed(42)
data = np.concatenate([
    np.random.normal(30, 5, 60),
    np.random.normal(70, 8, 40)
])

fig3, axes = plt.subplots(1, 2, figsize=(9, 4))
axes[0].hist(data, bins=20, color='steelblue', edgecolor='white', alpha=0.8)
axes[0].set_title('Histogram: distribusi variabel')
axes[0].set_xlabel('Nilai')
axes[0].set_ylabel('Frekuensi')
axes[0].grid(axis='y', alpha=0.3)

bp = axes[1].boxplot([data], patch_artist=True, widths=0.5)
bp['boxes'][0].set_facecolor('lightblue')
axes[1].set_title('Box plot: kuartil dan outlier')
axes[1].set_ylabel('Nilai')
axes[1].set_xticklabels(['Variabel'])
axes[1].grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "eda-histogram-boxplot.pdf"), format='pdf', bbox_inches='tight')
plt.savefig(os.path.join(OUTPUT_DIR, "eda-histogram-boxplot.png"), format='png', dpi=150, bbox_inches='tight')
plt.close()

# --- 4. Heatmap korelasi ---
np.random.seed(42)
# Buat data 4 variabel dengan korelasi berbeda
n = 100
v1 = np.random.normal(0, 1, n)
v2 = 0.8 * v1 + np.random.normal(0, 0.5, n)  # korelasi tinggi dengan v1
v3 = -0.6 * v1 + np.random.normal(0, 0.6, n)  # korelasi negatif
v4 = np.random.normal(0, 1, n)  # independen
data_4 = np.column_stack([v1, v2, v3, v4])
corr = np.corrcoef(data_4.T)
labels = ['A', 'B', 'C', 'D']

fig4, ax4 = plt.subplots(figsize=(5, 4))
im = ax4.imshow(corr, cmap='coolwarm', vmin=-1, vmax=1, aspect='auto')
for i in range(4):
    for j in range(4):
        ax4.text(j, i, f'{corr[i,j]:.2f}', ha='center', va='center', fontsize=11)
ax4.set_xticks(range(4))
ax4.set_yticks(range(4))
ax4.set_xticklabels(labels)
ax4.set_yticklabels(labels)
ax4.set_title('Heatmap Matriks Korelasi')
plt.colorbar(im, ax=ax4, label='Korelasi')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "eda-heatmap-korelasi.pdf"), format='pdf', bbox_inches='tight')
plt.savefig(os.path.join(OUTPUT_DIR, "eda-heatmap-korelasi.png"), format='png', dpi=150, bbox_inches='tight')
plt.close()

# --- 5. Scatter plot pasangan variabel (studi kasus Iris-like) ---
try:
    from sklearn.datasets import load_iris
    iris = load_iris()
    X = iris.data[:, :4]
    y = iris.target
    feat_names = ['Sepal Length', 'Sepal Width', 'Petal Length', 'Petal Width']
    colors = ['#e74c3c', '#3498db', '#2ecc71']
    c = [colors[i] for i in y]
    source = "Iris"
except Exception:
    np.random.seed(42)
    n = 150
    X = np.column_stack([
        np.random.normal(5.8, 0.8, n),
        np.random.normal(3.0, 0.4, n),
        np.random.normal(3.7, 1.7, n),
        np.random.normal(1.2, 0.8, n)
    ])
    feat_names = ['F1', 'F2', 'F3', 'F4']
    c = np.random.choice(['#e74c3c', '#3498db', '#2ecc71'], n)
    source = "Sintetis"

fig5, axes = plt.subplots(2, 2, figsize=(8, 7))
pairs = [(0, 1), (0, 2), (1, 2), (2, 3)]
for idx, (i, j) in enumerate(pairs):
    ax = axes.flat[idx]
    ax.scatter(X[:, i], X[:, j], c=c, alpha=0.6, s=30)
    ax.set_xlabel(feat_names[i])
    ax.set_ylabel(feat_names[j])
    ax.set_title(f'{feat_names[i]} vs {feat_names[j]}')
    ax.grid(alpha=0.3)
plt.suptitle('Scatter plot pasangan variabel (EDA)', fontsize=12, y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "eda-scatter-pasangan.pdf"), format='pdf', bbox_inches='tight')
plt.savefig(os.path.join(OUTPUT_DIR, "eda-scatter-pasangan.png"), format='png', dpi=150, bbox_inches='tight')
plt.close()

print("Gambar Bab 7 tersimpan di:", os.path.abspath(OUTPUT_DIR))
