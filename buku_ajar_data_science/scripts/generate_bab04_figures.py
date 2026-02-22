"""
Generate figures for Bab 4 (NumPy Dasar).
Output: images/bab-04/*.png
Requires: matplotlib, numpy
"""
import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(SCRIPT_DIR, "..", "images", "bab-04")
os.makedirs(OUT_DIR, exist_ok=True)

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["font.size"] = 10


def fig_ndarray_vs_list():
    """Diagram perbandingan ndarray (homogen, contiguous) vs list Python (heterogen)."""
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    # ndarray: homogen, contiguous
    ax = axes[0]
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis("off")
    ax.set_title("ndarray (homogen, contiguous)", fontweight="bold")

    vals = [1.0, 2.0, 3.0, 4.0, 5.0]
    for i, v in enumerate(vals):
        rect = Rectangle((1 + i * 1.5, 2), 1.2, 1.5, facecolor="steelblue", edgecolor="navy", lw=1.5)
        ax.add_patch(rect)
        ax.text(1.6 + i * 1.5, 2.75, f"{v}", ha="center", va="center", fontsize=11, color="white")
    ax.text(5, 0.8, "Semua float64, memori berurutan", ha="center", fontsize=9, style="italic")
    ax.text(5, 0.3, "Operasi vektorisasi (cepat)", ha="center", fontsize=9, color="green")

    # list: heterogen
    ax = axes[1]
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis("off")
    ax.set_title("list Python (heterogen)", fontweight="bold")

    items = ["1", "2.0", "'a'", "True", "[1,2]"]
    colors = ["#3498db", "#2ecc71", "#e74c3c", "#9b59b6", "#f39c12"]
    for i, (item, c) in enumerate(zip(items, colors)):
        rect = Rectangle((1 + i * 1.6, 2), 1.3, 1.5, facecolor=c, edgecolor="black", lw=1, alpha=0.8)
        ax.add_patch(rect)
        ax.text(1.65 + i * 1.6, 2.75, item, ha="center", va="center", fontsize=8)
    ax.text(5, 0.8, "Campuran tipe, pointer ke objek", ha="center", fontsize=9, style="italic")
    ax.text(5, 0.3, "Loop per elemen (lambat)", ha="center", fontsize=9, color="red")

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "ndarray-vs-list.png"), dpi=150, bbox_inches="tight")
    plt.close()


def fig_axis_0_vs_axis_1():
    """Visualisasi matriks 3x4 dengan arrow: axis=0 (per kolom), axis=1 (per baris)."""
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    mat = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])

    # axis=0: per kolom
    ax = axes[0]
    im = ax.imshow(mat, cmap="Blues", aspect="auto", vmin=0, vmax=15)
    for i in range(3):
        for j in range(4):
            ax.text(j, i, str(mat[i, j]), ha="center", va="center", fontsize=12, color="white" if mat[i, j] > 6 else "black")
    ax.set_xticks(range(4))
    ax.set_yticks(range(3))
    ax.set_xticklabels(["kolom 0", "kolom 1", "kolom 2", "kolom 3"])
    ax.set_yticklabels(["baris 0", "baris 1", "baris 2"])
    ax.set_title("axis=0: agregasi per kolom\n(mean, sum, dll. turun)")
    ax.set_xlabel("mat.mean(axis=0) -> [5., 6., 7., 8.]")

    # axis=1: per baris
    ax = axes[1]
    im = ax.imshow(mat, cmap="Greens", aspect="auto", vmin=0, vmax=15)
    for i in range(3):
        for j in range(4):
            ax.text(j, i, str(mat[i, j]), ha="center", va="center", fontsize=12, color="white" if mat[i, j] > 6 else "black")
    ax.set_xticks(range(4))
    ax.set_yticks(range(3))
    ax.set_xticklabels(["kolom 0", "kolom 1", "kolom 2", "kolom 3"])
    ax.set_yticklabels(["baris 0", "baris 1", "baris 2"])
    ax.set_title("axis=1: agregasi per baris\n(mean, sum, dll. mendatar)")
    ax.set_xlabel("mat.mean(axis=1) -> [2.5, 6.5, 10.5]")

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "axis-0-vs-axis-1.png"), dpi=150, bbox_inches="tight")
    plt.close()


def fig_broadcasting_visual():
    """Ilustrasi broadcasting: vektor (3,) + matriks (4,3)."""
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    # Vektor (3,)
    ax = axes[0]
    v = np.array([10, 20, 30])
    ax.set_xlim(-0.5, 3.5)
    ax.set_ylim(0, 2)
    ax.axis("off")
    for i, val in enumerate(v):
        rect = Rectangle((i, 0.5), 0.8, 1, facecolor="coral", edgecolor="darkred", lw=2)
        ax.add_patch(rect)
        ax.text(i + 0.4, 1, str(val), ha="center", va="center", fontsize=12)
    ax.text(1.5, 0.2, "vektor shape (3,)", ha="center", fontsize=11, fontweight="bold")

    # Matriks (4, 3) + broadcasting
    ax = axes[1]
    mat = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]])
    v_broadcast = v + np.zeros((4, 3))  # visualisasi: v "diperluas" ke tiap baris
    result = mat + v
    im = ax.imshow(result, cmap="viridis", aspect="auto")
    for i in range(4):
        for j in range(3):
            ax.text(j, i, str(result[i, j]), ha="center", va="center", fontsize=10, color="white")
    ax.set_title("matriks (4,3) + vektor (3,) -> broadcasting\nSetiap baris + [10, 20, 30]")
    ax.set_xlabel("x + col_vector (broadcasting)")
    plt.colorbar(im, ax=ax, shrink=0.6)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "broadcasting-visual.png"), dpi=150, bbox_inches="tight")
    plt.close()


def fig_indexing_slicing_2d():
    """Matriks 3x4 dengan anotasi indexing (mat[i,j]) dan slicing (mat[0:2,1:3])."""
    fig, ax = plt.subplots(1, 1, figsize=(7, 5))
    mat = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])

    im = ax.imshow(mat, cmap="Blues", aspect="auto", vmin=0, vmax=15)
    for i in range(3):
        for j in range(4):
            ax.text(j, i, f"mat[{i},{j}]={mat[i,j]}", ha="center", va="center", fontsize=9)
    ax.set_xticks(range(4))
    ax.set_yticks(range(3))
    ax.set_xticklabels([f"j={j}" for j in range(4)])
    ax.set_yticklabels([f"i={i}" for i in range(3)])
    ax.set_title("Indexing 2D: mat[i, j]\nSlicing: mat[0:2, 1:3] = submatriks 2x2 (baris 0-1, kolom 1-2)")

    # Highlight slice mat[0:2, 1:3]
    from matplotlib.patches import Rectangle as MplRect
    rect = MplRect((1 - 0.5, -0.5), 2, 2, linewidth=3, edgecolor="red", facecolor="none")
    ax.add_patch(rect)
    ax.text(2, -0.85, "mat[0:2, 1:3]", ha="center", fontsize=10, color="red", fontweight="bold")

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "indexing-slicing-2d.png"), dpi=150, bbox_inches="tight")
    plt.close()


def fig_agregasi_contoh():
    """Bar chart hasil mat.mean(axis=0) dan mat.mean(axis=1)."""
    mat = np.array([[70, 80, 75], [65, 90, 70], [85, 75, 88], [72, 78, 82]])
    mean_col = mat.mean(axis=0)
    mean_row = mat.mean(axis=1)

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    ax = axes[0]
    cols = ["Matematika", "Fisika", "Kimia"]
    ax.bar(cols, mean_col, color=["#3498db", "#2ecc71", "#e74c3c"])
    ax.set_ylabel("Rata-rata skor")
    ax.set_title("mean(axis=0): rata-rata per mata pelajaran")
    for i, v in enumerate(mean_col):
        ax.text(i, v + 1, f"{v:.1f}", ha="center", va="bottom", fontsize=10)

    ax = axes[1]
    rows = ["Siswa 1", "Siswa 2", "Siswa 3", "Siswa 4"]
    ax.bar(rows, mean_row, color=["#9b59b6", "#1abc9c", "#e67e22", "#34495e"])
    ax.set_ylabel("Rata-rata skor")
    ax.set_title("mean(axis=1): rata-rata per siswa")
    for i, v in enumerate(mean_row):
        ax.text(i, v + 1, f"{v:.1f}", ha="center", va="bottom", fontsize=10)

    plt.suptitle("Contoh agregasi: matriks skor ujian (4 siswa x 3 mata pelajaran)", fontsize=11, fontweight="bold", y=1.02)
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "agregasi-contoh.png"), dpi=150, bbox_inches="tight")
    plt.close()


def main():
    fig_ndarray_vs_list()
    fig_axis_0_vs_axis_1()
    fig_broadcasting_visual()
    fig_indexing_slicing_2d()
    fig_agregasi_contoh()
    print(f"Figures saved to {OUT_DIR}")


if __name__ == "__main__":
    main()
