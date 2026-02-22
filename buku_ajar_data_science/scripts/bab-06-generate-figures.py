#!/usr/bin/env python3
"""
Skrip untuk menghasilkan gambar Bab 6: Pembersihan Data.
Menghasilkan: boxplot-outlier, histogram-normalisasi.
Simpan ke images/bab-06/
"""
import os
import numpy as np
import matplotlib.pyplot as plt

# Path output relatif ke lokasi skrip
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(SCRIPT_DIR, "..", "images", "bab-06")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# --- 1. Box plot dengan outlier ---
np.random.seed(42)
data_normal = np.random.normal(50, 10, 80)
data_outlier = np.array([5, 95, 3, 105, 2])  # nilai ekstrem
data_all = np.concatenate([data_normal, data_outlier])

fig1, ax1 = plt.subplots(figsize=(6, 4))
bp = ax1.boxplot([data_all], patch_artist=True, widths=0.5)
bp['boxes'][0].set_facecolor('lightblue')
bp['boxes'][0].set_alpha(0.7)
ax1.set_ylabel('Nilai')
ax1.set_title('Box Plot: Ilustrasi Outlier (nilai di luar whisker)')
ax1.set_xticklabels(['Data'])
ax1.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "boxplot-outlier.pdf"), format='pdf', bbox_inches='tight')
plt.savefig(os.path.join(OUTPUT_DIR, "boxplot-outlier.png"), format='png', dpi=150, bbox_inches='tight')
plt.close()

# --- 2. Histogram sebelum dan sesudah normalisasi ---
np.random.seed(123)
x = np.random.exponential(2, 200) * 10  # data miring

# MinMax
x_minmax = (x - x.min()) / (x.max() - x.min()) if x.max() > x.min() else x

# StandardScaler
x_std = (x - x.mean()) / x.std() if x.std() > 0 else x

fig2, axes = plt.subplots(1, 3, figsize=(10, 3.5))

axes[0].hist(x, bins=25, color='steelblue', edgecolor='white', alpha=0.8)
axes[0].set_title('Sebelum normalisasi')
axes[0].set_xlabel('Nilai asli')

axes[1].hist(x_minmax, bins=25, color='seagreen', edgecolor='white', alpha=0.8)
axes[1].set_title('Setelah MinMax (0--1)')
axes[1].set_xlabel('Nilai')

axes[2].hist(x_std, bins=25, color='coral', edgecolor='white', alpha=0.8)
axes[2].set_title('Setelah StandardScaler')
axes[2].set_xlabel('Nilai')

for ax in axes:
    ax.set_ylabel('Frekuensi')
    ax.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "histogram-normalisasi.pdf"), format='pdf', bbox_inches='tight')
plt.savefig(os.path.join(OUTPUT_DIR, "histogram-normalisasi.png"), format='png', dpi=150, bbox_inches='tight')
plt.close()

print("Gambar tersimpan di:", OUTPUT_DIR)
