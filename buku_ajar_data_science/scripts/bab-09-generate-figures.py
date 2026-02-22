#!/usr/bin/env python3
"""
Skrip untuk menghasilkan gambar Bab 9: Preprocessing Data.
Menghasilkan: scaling-sebelum-sesudah, train-test-split-diagram, pipeline-flow.
Simpan ke images/bab-09/
"""
import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

try:
    from sklearn.datasets import load_iris
    from sklearn.preprocessing import StandardScaler
    HAS_SKLEARN = True
except ImportError:
    HAS_SKLEARN = False

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(SCRIPT_DIR, "..", "images", "bab-09")
os.makedirs(OUTPUT_DIR, exist_ok=True)

plt.rcParams['font.size'] = 10


def save_fig(name):
    """Simpan figure ke PDF dan PNG."""
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, f"{name}.pdf"), format='pdf', bbox_inches='tight')
    plt.savefig(os.path.join(OUTPUT_DIR, f"{name}.png"), format='png', dpi=150, bbox_inches='tight')
    plt.close()


# --- 1. Scaling sebelum dan sesudah StandardScaler ---
def fig_scaling_sebelum_sesudah():
    np.random.seed(42)
    # Fitur dengan skala berbeda (seperti sepal length vs petal length)
    f1 = np.random.normal(5.8, 0.8, 150)   # rentang ~4-8
    f2 = np.random.normal(1.2, 0.8, 150)   # rentang ~0-3
    X = np.column_stack([f1, f2])

    scaler = StandardScaler() if HAS_SKLEARN else None
    if HAS_SKLEARN:
        X_scaled = scaler.fit_transform(X)
    else:
        X_scaled = (X - X.mean(axis=0)) / X.std(axis=0)

    fig, axes = plt.subplots(1, 2, figsize=(9, 4))

    axes[0].hist(X[:, 0], bins=20, color='steelblue', alpha=0.8, edgecolor='white', label='Fitur 1')
    axes[0].hist(X[:, 1], bins=20, color='coral', alpha=0.6, edgecolor='white', label='Fitur 2')
    axes[0].set_title('Sebelum scaling (skala berbeda)')
    axes[0].set_xlabel('Nilai asli')
    axes[0].set_ylabel('Frekuensi')
    axes[0].legend()
    axes[0].grid(axis='y', alpha=0.3)

    axes[1].hist(X_scaled[:, 0], bins=20, color='steelblue', alpha=0.8, edgecolor='white', label='Fitur 1')
    axes[1].hist(X_scaled[:, 1], bins=20, color='coral', alpha=0.6, edgecolor='white', label='Fitur 2')
    axes[1].set_title('Sesudah StandardScaler (mean=0, std=1)')
    axes[1].set_xlabel('Nilai distandarisasi')
    axes[1].set_ylabel('Frekuensi')
    axes[1].legend()
    axes[1].grid(axis='y', alpha=0.3)

    plt.suptitle('Feature Scaling: Sebelum vs Sesudah StandardScaler', fontsize=11, fontweight='bold', y=1.02)
    save_fig('scaling-sebelum-sesudah')


# --- 2. Train-Test Split Diagram ---
def fig_train_test_split():
    fig, ax = plt.subplots(1, 1, figsize=(7, 5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 12)
    ax.axis('off')

    # Data
    box = FancyBboxPatch((3.5, 9.5), 3, 1.2, boxstyle='round,pad=0.05',
                         facecolor='lightsteelblue', edgecolor='navy', linewidth=2)
    ax.add_patch(box)
    ax.text(5, 10.1, 'Data (X, y)', fontsize=11, ha='center', va='center', fontweight='bold')

    # Arrow down
    ax.annotate('', xy=(5, 8.8), xytext=(5, 9.3), arrowprops=dict(arrowstyle='->', lw=2))

    # train_test_split
    box2 = FancyBboxPatch((3, 7.8), 4, 1, boxstyle='round,pad=0.05',
                          facecolor='lightgreen', edgecolor='darkgreen', linewidth=2)
    ax.add_patch(box2)
    ax.text(5, 8.3, 'train_test_split (80% / 20%)', fontsize=10, ha='center', va='center', fontweight='bold')

    # Arrows split
    ax.annotate('', xy=(2.5, 6.5), xytext=(4, 7.6), arrowprops=dict(arrowstyle='->', lw=1.5))
    ax.annotate('', xy=(7.5, 6.5), xytext=(6, 7.6), arrowprops=dict(arrowstyle='->', lw=1.5))

    # X_train, y_train
    box3a = FancyBboxPatch((0.5, 5.2), 2.5, 1.2, boxstyle='round,pad=0.05',
                           facecolor='#e8f4f8', edgecolor='steelblue', linewidth=1.5)
    ax.add_patch(box3a)
    ax.text(1.75, 5.8, 'X_train, y_train', fontsize=9, ha='center', va='center')
    ax.text(1.75, 5.4, '(80%)', fontsize=8, ha='center', va='center', style='italic')

    # X_test, y_test
    box3b = FancyBboxPatch((7, 5.2), 2.5, 1.2, boxstyle='round,pad=0.05',
                           facecolor='#ffe8e8', edgecolor='coral', linewidth=1.5)
    ax.add_patch(box3b)
    ax.text(8.25, 5.8, 'X_test, y_test', fontsize=9, ha='center', va='center')
    ax.text(8.25, 5.4, '(20%)', fontsize=8, ha='center', va='center', style='italic')

    ax.set_title('Train-Test Split: Pemisahan Data Latih dan Uji', fontsize=12, fontweight='bold')
    save_fig('train-test-split-diagram')


# --- 3. Pipeline Flow Diagram ---
def fig_pipeline_flow():
    fig, ax = plt.subplots(1, 1, figsize=(9, 4))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6)
    ax.axis('off')

    boxes = [
        (1, 2.5, 1.8, 1, 'Raw\nData', 'lightgray'),
        (3.5, 2.5, 1.8, 1, 'StandardScaler\n(fit on train)', 'lightgreen'),
        (6, 2.5, 1.8, 1, 'Model\n(LogReg, dll.)', 'lightblue'),
        (8.5, 2.5, 1.8, 1, 'Predict', 'lightcoral'),
        (10.5, 2.5, 1.2, 1, 'y_pred', 'wheat'),
    ]
    for x, y, w, h, txt, color in boxes:
        box = FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.05',
                             facecolor=color, edgecolor='black', linewidth=1)
        ax.add_patch(box)
        ax.text(x + w/2, y + h/2, txt, fontsize=9, ha='center', va='center', fontweight='bold')

    for i in range(len(boxes) - 1):
        x1, y1, w1 = boxes[i][0] + boxes[i][2], boxes[i][1] + boxes[i][3]/2, boxes[i][2]
        x2 = boxes[i+1][0]
        ax.annotate('', xy=(x2 - 0.05, y1), xytext=(x1 + 0.05, y1),
                    arrowprops=dict(arrowstyle='->', lw=2))

    ax.text(6, 5, 'Pipeline: scaler → model → predict', fontsize=11, ha='center', fontweight='bold')
    ax.set_title('Alur Pipeline scikit-learn', fontsize=12, fontweight='bold')
    save_fig('pipeline-flow')


if __name__ == '__main__':
    fig_scaling_sebelum_sesudah()
    fig_train_test_split()
    fig_pipeline_flow()
    print("Gambar Bab 9 tersimpan di:", os.path.abspath(OUTPUT_DIR))
