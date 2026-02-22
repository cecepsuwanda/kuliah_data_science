"""
Generate figures for Bab 2 (Landasan Teori dan Konsep Dasar Data Science).
Output: images/bab-02/*.png
Requires: matplotlib, pandas, numpy
"""
import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
# Output directory
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(SCRIPT_DIR, "..", "images", "bab-02")
os.makedirs(OUT_DIR, exist_ok=True)

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["font.size"] = 10


def fig_tiga_pilar():
    """Diagram 3 pilar Data Science (statistik, pemrograman, domain knowledge)."""
    fig, ax = plt.subplots(1, 1, figsize=(7, 5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 8)
    ax.set_aspect("equal")
    ax.axis("off")

    # Three overlapping circles (simplified Venn) using patches
    circle1 = plt.Circle((3.5, 4.5), 2, color="steelblue", alpha=0.4, ec="navy", lw=2)
    circle2 = plt.Circle((5.5, 4.5), 2, color="forestgreen", alpha=0.4, ec="darkgreen", lw=2)
    circle3 = plt.Circle((4.5, 3), 2, color="coral", alpha=0.4, ec="darkred", lw=2)

    ax.add_patch(circle1)
    ax.add_patch(circle2)
    ax.add_patch(circle3)

    ax.text(2.2, 5.8, "Statistik", fontsize=12, fontweight="bold", ha="center")
    ax.text(6.8, 5.8, "Pemrograman", fontsize=12, fontweight="bold", ha="center")
    ax.text(4.5, 1.6, "Domain\nKnowledge", fontsize=12, fontweight="bold", ha="center")
    ax.text(4.5, 4.2, "Data Science", fontsize=14, fontweight="bold", ha="center")

    ax.set_title("Tiga Pilar Data Science", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "tiga-pilar-datascience.png"), dpi=150, bbox_inches="tight")
    plt.close()


def fig_tiga_pilar_simple():
    """Alternative: 3 pilar without matplotlib-venn (circles only)."""
    fig_tiga_pilar()  # use the non-venn version above


def fig_tipe_data():
    """Contoh visualisasi per tipe data: histogram, bar chart, line plot."""
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.5))

    # Histogram (numerik kontinu)
    np.random.seed(42)
    x = np.random.normal(70, 15, 200)
    axes[0].hist(x, bins=15, color="steelblue", edgecolor="white")
    axes[0].set_title("Numerik Kontinu\n(histogram)")
    axes[0].set_xlabel("Nilai")

    # Bar chart (kategorik)
    cats = ["A", "B", "C", "D"]
    vals = [23, 45, 12, 30]
    axes[1].bar(cats, vals, color=["#2ecc71", "#3498db", "#e74c3c", "#9b59b6"])
    axes[1].set_title("Kategorik\n(bar chart)")
    axes[1].set_xlabel("Kategori")

    # Line plot (temporal)
    t = np.linspace(0, 10, 50)
    y = 50 + 10 * np.sin(t) + np.random.normal(0, 3, 50)
    axes[2].plot(t, y, "b-", linewidth=2)
    axes[2].set_title("Temporal\n(line plot)")
    axes[2].set_xlabel("Waktu")

    plt.suptitle("Contoh Visualisasi per Tipe Data", fontsize=12, fontweight="bold", y=1.02)
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "tipe-data-contoh.png"), dpi=150, bbox_inches="tight")
    plt.close()


def fig_siklus_proyek():
    """Flowchart siklus proyek data (7 tahap)."""
    fig, ax = plt.subplots(1, 1, figsize=(6, 8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 16)
    ax.axis("off")

    steps = [
        "1. Problem\nDefinition",
        "2. Data\nCollection",
        "3. Data Cleaning\n& Preparation",
        "4. EDA",
        "5. Modeling",
        "6. Evaluation",
        "7. Communication",
    ]
    y_pos = 14
    box_h = 1.4
    box_w = 3

    for i, s in enumerate(steps):
        box = FancyBboxPatch(
            (3.5, y_pos - box_h / 2),
            box_w,
            box_h,
            boxstyle="round,pad=0.05",
            facecolor="lightblue",
            edgecolor="navy",
            linewidth=2,
        )
        ax.add_patch(box)
        ax.text(5, y_pos, s, fontsize=9, ha="center", va="center", fontweight="bold")
        if i < len(steps) - 1:
            ax.annotate(
                "",
                xy=(5, y_pos - box_h / 2 - 0.3),
                xytext=(5, y_pos - box_h / 2 - 0.1),
                arrowprops=dict(arrowstyle="->", color="black", lw=2),
            )
        y_pos -= 2.1

    ax.text(5, 15.2, "Siklus Proyek Data", fontsize=14, fontweight="bold", ha="center")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "siklus-proyek-data.png"), dpi=150, bbox_inches="tight")
    plt.close()


def fig_peta_konsep():
    """Peta konsep alur pembelajaran Bab I-XIV."""
    fig, ax = plt.subplots(1, 1, figsize=(8, 6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 12)
    ax.axis("off")

    boxes = [
        (5, 10.5, 4, 0.8, "Dasar: Bab I-II", "lightyellow"),
        (5, 8.5, 4, 0.8, "Alat: Bab III-V", "lightgreen"),
        (5, 6.5, 4, 0.8, "Data Wrangling: Bab V-VII", "lightblue"),
        (5, 4.5, 4, 0.8, "Visualisasi: Bab VIII", "lavender"),
        (5, 2.5, 4, 0.8, "Machine Learning: Bab IX-XII", "lightcoral"),
        (5, 0.8, 4, 0.6, "Etika & Komunikasi: Bab XIII", "wheat"),
    ]

    for x, y, w, h, label, color in boxes:
        box = FancyBboxPatch(
            (x - w / 2, y - h / 2),
            w,
            h,
            boxstyle="round,pad=0.03",
            facecolor=color,
            edgecolor="black",
            linewidth=1.5,
        )
        ax.add_patch(box)
        ax.text(x, y, label, fontsize=9, ha="center", va="center", fontweight="bold")

    for i in range(len(boxes) - 1):
        ax.annotate(
            "",
            xy=(5, boxes[i + 1][1] + boxes[i + 1][3] / 2 + 0.1),
            xytext=(5, boxes[i][1] - boxes[i][3] / 2 - 0.1),
            arrowprops=dict(arrowstyle="->", color="gray", lw=1.5),
        )

    ax.text(5, 11.5, "Peta Konsep Mata Kuliah Data Science", fontsize=12, fontweight="bold", ha="center")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "peta-konsep.png"), dpi=150, bbox_inches="tight")
    plt.close()


def main():
    fig_tiga_pilar_simple()
    fig_tipe_data()
    fig_siklus_proyek()
    fig_peta_konsep()
    print(f"Figures saved to {OUT_DIR}")


if __name__ == "__main__":
    main()
