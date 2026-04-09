#!/usr/bin/env python3
"""
Skrip untuk menghasilkan gambar Bab 8: Visualisasi dengan Matplotlib dan Seaborn.
Menghasilkan: matplotlib-jenis-plot, df-plot-contoh, seaborn-boxplot-contoh,
              seaborn-scatter-hue, heatmap-korelasi-contoh.
Simpan ke images/bab-08/
"""
import os
import numpy as np
import matplotlib.pyplot as plt

import pandas as pd

try:
    import seaborn as sns
    HAS_SEABORN = True
except ImportError:
    HAS_SEABORN = False

try:
    from sklearn.datasets import load_iris
    HAS_IRIS = True
except ImportError:
    HAS_IRIS = False

# Path output relatif ke lokasi skrip
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(SCRIPT_DIR, "..", "images", "bab-08")
os.makedirs(OUTPUT_DIR, exist_ok=True)

plt.rcParams['font.size'] = 10

# --- 1. Matplotlib: 2x2 panel (line, bar, scatter, histogram) ---
np.random.seed(42)
x = np.linspace(0, 10, 20)
y_line = 2 * x + np.random.normal(0, 1, 20)
categories = ['A', 'B', 'C', 'D']
values_bar = [23, 45, 56, 33]
x_scatter = np.random.randn(50)
y_scatter = 2 * x_scatter + np.random.randn(50) * 0.5
data_hist = np.random.normal(50, 15, 100)

fig1, axes = plt.subplots(2, 2, figsize=(9, 7))

axes[0, 0].plot(x, y_line, 'b-o', markersize=4)
axes[0, 0].set_title('Line plot (plt.plot)')
axes[0, 0].set_xlabel('X')
axes[0, 0].set_ylabel('Y')
axes[0, 0].grid(alpha=0.3)

axes[0, 1].bar(categories, values_bar, color='steelblue', edgecolor='black')
axes[0, 1].set_title('Bar chart (plt.bar)')
axes[0, 1].set_xlabel('Kategori')
axes[0, 1].set_ylabel('Nilai')

axes[1, 0].scatter(x_scatter, y_scatter, alpha=0.7, c='seagreen')
axes[1, 0].set_title('Scatter plot (plt.scatter)')
axes[1, 0].set_xlabel('X')
axes[1, 0].set_ylabel('Y')
axes[1, 0].grid(alpha=0.3)

axes[1, 1].hist(data_hist, bins=15, color='coral', edgecolor='white')
axes[1, 1].set_title('Histogram (plt.hist)')
axes[1, 1].set_xlabel('Nilai')
axes[1, 1].set_ylabel('Frekuensi')

plt.suptitle('Empat jenis plot dasar Matplotlib', fontsize=12, y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "matplotlib-jenis-plot.pdf"), format='pdf', bbox_inches='tight')
plt.savefig(os.path.join(OUTPUT_DIR, "matplotlib-jenis-plot.png"), format='png', dpi=150, bbox_inches='tight')
plt.close()

# --- 2. df.plot() contoh (bar dan histogram) ---
df_simple = pd.DataFrame({
    'Kategori': ['Jan', 'Feb', 'Mar', 'Apr', 'Mei'],
    'Nilai': [100, 150, 120, 180, 160]
})

fig2, axes = plt.subplots(1, 2, figsize=(9, 4))

df_simple.plot(x='Kategori', y='Nilai', kind='bar', ax=axes[0], legend=False, color='steelblue', edgecolor='black')
axes[0].set_title("df.plot(kind='bar')")
axes[0].set_xlabel('Bulan')
axes[0].set_ylabel('Nilai')

np.random.seed(42)
df_hist = pd.DataFrame({'usia': np.random.normal(35, 10, 80)})
df_hist['usia'].hist(ax=axes[1], bins=15, color='seagreen', edgecolor='white')
axes[1].set_title("df['kolom'].hist()")
axes[1].set_xlabel('Usia')
axes[1].set_ylabel('Frekuensi')

plt.suptitle('Plot cepat dengan Pandas (df.plot)', fontsize=12, y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "df-plot-contoh.pdf"), format='pdf', bbox_inches='tight')
plt.savefig(os.path.join(OUTPUT_DIR, "df-plot-contoh.png"), format='png', dpi=150, bbox_inches='tight')
plt.close()

# --- 3. Box plot per kategori (Seaborn atau Matplotlib) ---
if HAS_IRIS:
    iris = load_iris()
    df_iris = pd.DataFrame(iris.data, columns=iris.feature_names)
    df_iris['species'] = pd.Categorical.from_codes(iris.target, iris.target_names)
    data_box = df_iris
    x_col = 'species'
    y_col = 'sepal length (cm)'
else:
    np.random.seed(42)
    data_box = pd.DataFrame({
        'kategori': np.repeat(['A', 'B', 'C'], 30),
        'nilai': np.concatenate([
            np.random.normal(30, 5, 30),
            np.random.normal(45, 8, 30),
            np.random.normal(60, 6, 30)
        ])
    })
    x_col = 'kategori'
    y_col = 'nilai'

fig3, ax3 = plt.subplots(figsize=(6, 4))
if HAS_SEABORN:
    sns.boxplot(data=data_box, x=x_col, y=y_col, palette='Set2')
else:
    groups = [data_box[data_box[x_col] == cat][y_col].values for cat in data_box[x_col].unique()]
    bp = ax3.boxplot(groups, patch_artist=True)
    for patch in bp['boxes']:
        patch.set_facecolor('lightsteelblue')
    ax3.set_xticklabels(data_box[x_col].unique())
ax3.set_title('Box plot per kategori')
ax3.set_xlabel(x_col.replace('_', ' ').title())
ax3.set_ylabel(y_col.replace('_', ' ').title())
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "seaborn-boxplot-contoh.pdf"), format='pdf', bbox_inches='tight')
plt.savefig(os.path.join(OUTPUT_DIR, "seaborn-boxplot-contoh.png"), format='png', dpi=150, bbox_inches='tight')
plt.close()

# --- 4. Scatter plot dengan hue/kategori ---
if HAS_IRIS:
    df_scatter = df_iris.copy()
    x_col = 'petal length (cm)'
    y_col = 'petal width (cm)'
    hue_col = 'species'
else:
    np.random.seed(42)
    df_scatter = pd.DataFrame({
        'X': np.concatenate([
            np.random.normal(2, 0.5, 30),
            np.random.normal(4, 0.5, 30),
            np.random.normal(6, 0.5, 30)
        ]),
        'Y': np.concatenate([
            np.random.normal(0.5, 0.3, 30),
            np.random.normal(1.2, 0.3, 30),
            np.random.normal(2.0, 0.3, 30)
        ]),
        'kategori': np.repeat(['Setosa', 'Versicolor', 'Virginica'], 30)
    })
    x_col, y_col, hue_col = 'X', 'Y', 'kategori'

fig4, ax4 = plt.subplots(figsize=(6, 5))
if HAS_SEABORN:
    sns.scatterplot(data=df_scatter, x=x_col, y=y_col, hue=hue_col, palette='Set1', s=50, alpha=0.8)
else:
    colors = ['#e41a1c', '#377eb8', '#4daf4a']
    for i, cat in enumerate(df_scatter[hue_col].unique()):
        subset = df_scatter[df_scatter[hue_col] == cat]
        ax4.scatter(subset[x_col], subset[y_col], c=colors[i % 3], label=cat, s=50, alpha=0.8)
    ax4.legend()
ax4.set_title('Scatter plot dengan hue (kategori)')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "seaborn-scatter-hue.pdf"), format='pdf', bbox_inches='tight')
plt.savefig(os.path.join(OUTPUT_DIR, "seaborn-scatter-hue.png"), format='png', dpi=150, bbox_inches='tight')
plt.close()

# --- 5. Heatmap korelasi ---
if HAS_IRIS:
    iris = load_iris()
    df_heat = pd.DataFrame(iris.data, columns=iris.feature_names)
    corr = df_heat.corr()
else:
    np.random.seed(42)
    n = 100
    v1 = np.random.normal(0, 1, n)
    v2 = 0.8 * v1 + np.random.normal(0, 0.5, n)
    v3 = -0.6 * v1 + np.random.normal(0, 0.6, n)
    v4 = np.random.normal(0, 1, n)
    df_heat = pd.DataFrame({'A': v1, 'B': v2, 'C': v3, 'D': v4})
    corr = df_heat.corr()

fig5, ax5 = plt.subplots(figsize=(5, 4))
if HAS_SEABORN:
    sns.heatmap(corr, annot=True, cmap='coolwarm', center=0, fmt='.2f', square=True)
else:
    im = ax5.imshow(corr.values, cmap='coolwarm', vmin=-1, vmax=1, aspect='auto')
    for i in range(len(corr)):
        for j in range(len(corr)):
            ax5.text(j, i, f'{corr.values[i, j]:.2f}', ha='center', va='center', fontsize=10)
    ax5.set_xticks(range(len(corr.columns)))
    ax5.set_yticks(range(len(corr.columns)))
    ax5.set_xticklabels(corr.columns)
    ax5.set_yticklabels(corr.columns)
    plt.colorbar(im, ax=ax5, label='Korelasi')
ax5.set_title('Heatmap Matriks Korelasi')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "heatmap-korelasi-contoh.pdf"), format='pdf', bbox_inches='tight')
plt.savefig(os.path.join(OUTPUT_DIR, "heatmap-korelasi-contoh.png"), format='png', dpi=150, bbox_inches='tight')
plt.close()

print("Gambar Bab 8 tersimpan di:", os.path.abspath(OUTPUT_DIR))
