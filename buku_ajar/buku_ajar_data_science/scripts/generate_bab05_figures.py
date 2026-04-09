"""
Skrip untuk menghasilkan gambar Bab 5 (Pandas Series dan DataFrame).
Menghasilkan diagram struktur Series vs DataFrame ke images/bab-05/
"""
import os
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# Path output - relatif terhadap skrip ini
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(SCRIPT_DIR, "..", "buku_ajar_data_science", "images", "bab-05")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def draw_series_dataframe_diagram():
    """Gambar diagram struktur Series dan DataFrame."""
    fig, axes = plt.subplots(2, 1, figsize=(10, 6))
    
    # Series
    ax1 = axes[0]
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 3)
    ax1.axis("off")
    ax1.set_title("Series (1D): indeks berlabel + nilai", fontsize=12, fontweight="bold")
    
    # Series boxes
    for i, (idx, val) in enumerate([("a", 10), ("b", 20), ("c", 30)]):
        x = 1 + i * 2.5
        rect = mpatches.FancyBboxPatch((x, 0.5), 1.5, 1.2, boxstyle="round,pad=0.05",
                                        edgecolor="navy", facecolor="lightblue", linewidth=2)
        ax1.add_patch(rect)
        ax1.text(x + 0.75, 1.1, str(val), ha="center", va="center", fontsize=11, fontweight="bold")
        ax1.text(x + 0.75, 0.2, str(idx), ha="center", va="center", fontsize=10, color="darkblue")
    ax1.text(0.3, 1.1, "nilai:", fontsize=9)
    ax1.text(0.3, 0.2, "indeks:", fontsize=9)
    
    # DataFrame
    ax2 = axes[1]
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 5)
    ax2.axis("off")
    ax2.set_title("DataFrame (2D): baris dan kolom berlabel", fontsize=12, fontweight="bold")
    
    # Header row
    for j, col in enumerate(["nama", "nilai"]):
        rect = mpatches.FancyBboxPatch((1 + j * 2, 3.2), 1.8, 0.8, boxstyle="round,pad=0.02",
                                        edgecolor="darkgreen", facecolor="lightgreen", linewidth=1.5)
        ax2.add_patch(rect)
        ax2.text(1.9 + j * 2, 3.6, col, ha="center", va="center", fontsize=10, fontweight="bold")
    
    # Data cells
    data = [("Ali", 85), ("Budi", 90), ("Citra", 78)]
    for i, (nama, nilai) in enumerate(data):
        for j, val in enumerate([nama, nilai]):
            rect = mpatches.FancyBboxPatch((1 + j * 2, 1.8 - i * 0.9), 1.8, 0.7, boxstyle="round,pad=0.02",
                                            edgecolor="gray", facecolor="white", linewidth=1)
            ax2.add_patch(rect)
            ax2.text(1.9 + j * 2, 2.15 - i * 0.9, str(val), ha="center", va="center", fontsize=9)
    
    ax2.text(0.3, 3.6, "kolom:", fontsize=9)
    ax2.text(0.3, 2.15, "baris 0", fontsize=8)
    ax2.text(0.3, 1.25, "baris 1", fontsize=8)
    ax2.text(0.3, 0.35, "baris 2", fontsize=8)
    
    plt.tight_layout()
    outpath = os.path.join(OUTPUT_DIR, "series-dataframe-struktur.png")
    plt.savefig(outpath, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close()
    print(f"Gambar tersimpan: {outpath}")

if __name__ == "__main__":
    draw_series_dataframe_diagram()
    print("Selesai.")
