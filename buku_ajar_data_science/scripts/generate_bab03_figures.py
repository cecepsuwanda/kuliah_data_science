"""
Generate figures for Bab 3 (Lingkungan Python dan Jupyter).
Output: images/bab-03/*.png
Requires: matplotlib, numpy
"""
import os
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(SCRIPT_DIR, "..", "images", "bab-03")
os.makedirs(OUT_DIR, exist_ok=True)

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["font.size"] = 10


def fig_opsi_instalasi():
    """Diagram alur opsi instalasi Python: python.org | Anaconda | Miniconda."""
    fig, ax = plt.subplots(1, 1, figsize=(8, 5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 8)
    ax.axis("off")

    boxes = [
        (2, 6, 1.8, 1.2, "python.org\nStandalone", "lightblue", "Manual, fleksibel"),
        (5, 6, 1.8, 1.2, "Anaconda\n(Full)", "lightgreen", "Pemula, lengkap"),
        (8, 6, 1.8, 1.2, "Miniconda\n(Ringan)", "lightyellow", "Ringan, essential"),
    ]
    for x, y, w, h, label, color, note in boxes:
        box = FancyBboxPatch(
            (x - w / 2, y - h / 2),
            w,
            h,
            boxstyle="round,pad=0.05",
            facecolor=color,
            edgecolor="black",
            linewidth=1.5,
        )
        ax.add_patch(box)
        ax.text(x, y, label, fontsize=9, ha="center", va="center", fontweight="bold")
        ax.text(x, y - 1.0, note, fontsize=7, ha="center", va="center", style="italic")

    ax.text(5, 4.5, "Python + Jupyter", fontsize=11, fontweight="bold", ha="center")
    for x, _, _, _, _, _, _ in boxes:
        ax.annotate(
            "",
            xy=(5, 3.8),
            xytext=(x, 4.8),
            arrowprops=dict(arrowstyle="->", color="gray", lw=1),
        )

    ax.text(5, 7.5, "Opsi Instalasi Python untuk Data Science", fontsize=12, fontweight="bold", ha="center")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "opsi-instalasi-python.png"), dpi=150, bbox_inches="tight")
    plt.close()


def fig_arsitektur_jupyter():
    """Diagram arsitektur Jupyter: cell -> kernel -> output; Notebook vs JupyterLab."""
    fig, ax = plt.subplots(1, 1, figsize=(8, 5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)
    ax.axis("off")

    # Cell (code/Markdown)
    box1 = FancyBboxPatch((1, 3), 2, 1.2, boxstyle="round,pad=0.05",
                          facecolor="lightblue", edgecolor="navy", linewidth=2)
    ax.add_patch(box1)
    ax.text(2, 3.6, "Cell\n(Code / Markdown)", fontsize=9, ha="center", va="center", fontweight="bold")

    # Arrow 1
    ax.annotate("", xy=(4, 3.6), xytext=(3.1, 3.6),
                arrowprops=dict(arrowstyle="->", color="black", lw=2))
    ax.text(3.5, 3.9, "execute", fontsize=8, ha="center", style="italic")

    # Kernel
    box2 = FancyBboxPatch((4, 2.8), 2, 1.6, boxstyle="round,pad=0.05",
                          facecolor="lightgreen", edgecolor="darkgreen", linewidth=2)
    ax.add_patch(box2)
    ax.text(5, 3.6, "Kernel\n(Python)", fontsize=9, ha="center", va="center", fontweight="bold")

    # Arrow 2
    ax.annotate("", xy=(7.1, 3.6), xytext=(6, 3.6),
                arrowprops=dict(arrowstyle="->", color="black", lw=2))
    ax.text(6.5, 3.9, "output", fontsize=8, ha="center", style="italic")

    # Output
    box3 = FancyBboxPatch((7, 3), 2, 1.2, boxstyle="round,pad=0.05",
                          facecolor="lightyellow", edgecolor="darkorange", linewidth=2)
    ax.add_patch(box3)
    ax.text(8, 3.6, "Output\n(Teks/Grafik)", fontsize=9, ha="center", va="center", fontweight="bold")

    # Jupyter Notebook vs JupyterLab
    ax.text(2, 1.5, "Jupyter Notebook", fontsize=9, ha="center", fontweight="bold")
    ax.text(2, 1.0, "(antarmuka klasik)", fontsize=7, ha="center", style="italic")
    ax.text(5, 1.5, "JupyterLab", fontsize=9, ha="center", fontweight="bold")
    ax.text(5, 1.0, "(antarmuka modular)", fontsize=7, ha="center", style="italic")
    ax.text(8, 1.25, "Keduanya memakai\narsitektur yang sama", fontsize=8, ha="center")

    ax.text(5, 6.2, "Arsitektur Jupyter", fontsize=12, fontweight="bold", ha="center")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "arsitektur-jupyter.png"), dpi=150, bbox_inches="tight")
    plt.close()


def fig_pipeline_pustaka():
    """Diagram pipeline pustaka data science: Data -> NumPy/Pandas -> Visualisasi -> scikit-learn -> Insight."""
    fig, ax = plt.subplots(1, 1, figsize=(9, 4))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis("off")

    stages = [
        (1.2, 2.5, "Data\n(CSV, Excel, ...)", "lightgray"),
        (3.2, 2.5, "NumPy\nPandas", "lightblue"),
        (5.2, 2.5, "Matplotlib\nSeaborn", "lightgreen"),
        (7.2, 2.5, "scikit-learn", "lightcoral"),
        (9.0, 2.5, "Insight", "lightyellow"),
    ]
    for i, (x, y, label, color) in enumerate(stages):
        box = FancyBboxPatch(
            (x - 0.9, y - 0.6),
            1.8,
            1.2,
            boxstyle="round,pad=0.04",
            facecolor=color,
            edgecolor="black",
            linewidth=1.5,
        )
        ax.add_patch(box)
        ax.text(x, y, label, fontsize=8, ha="center", va="center", fontweight="bold")
        if i < len(stages) - 1:
            ax.annotate(
                "",
                xy=(stages[i + 1][0] - 1.0, y),
                xytext=(x + 0.95, y),
                arrowprops=dict(arrowstyle="->", color="black", lw=1.5),
            )

    ax.text(5, 4.2, "Pipeline Pustaka Data Science", fontsize=12, fontweight="bold", ha="center")
    ax.text(5, 0.5, "Loading -> Manipulasi -> Visualisasi -> Modeling -> Komunikasi", fontsize=8, ha="center")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "pipeline-pustaka-ds.png"), dpi=150, bbox_inches="tight")
    plt.close()


def main():
    fig_opsi_instalasi()
    fig_arsitektur_jupyter()
    fig_pipeline_pustaka()
    print(f"Figures saved to {OUT_DIR}")


if __name__ == "__main__":
    main()
