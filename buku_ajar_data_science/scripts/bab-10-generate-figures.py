#!/usr/bin/env python3
"""
Skrip untuk menghasilkan gambar Bab 10: Klasifikasi dengan Machine Learning.
Menghasilkan: confusion-matrix-contoh, decision-tree-struktur, knn-boundary,
              iris-classification-result, model-comparison-bar.
Simpan ke images/bab-10/
"""
import os
import numpy as np
import matplotlib.pyplot as plt

try:
    import seaborn as sns
    HAS_SEABORN = True
except ImportError:
    HAS_SEABORN = False

try:
    from sklearn.datasets import load_iris
    from sklearn.linear_model import LogisticRegression
    from sklearn.tree import DecisionTreeClassifier, plot_tree
    from sklearn.neighbors import KNeighborsClassifier
    from sklearn.preprocessing import StandardScaler
    from sklearn.model_selection import train_test_split
    from sklearn.metrics import confusion_matrix
    HAS_SKLEARN = True
except ImportError:
    HAS_SKLEARN = False

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(SCRIPT_DIR, "..", "images", "bab-10")
os.makedirs(OUTPUT_DIR, exist_ok=True)

plt.rcParams['font.size'] = 10

# --- 1. Confusion Matrix Contoh (Iris atau sintetis) ---
if HAS_SKLEARN:
    iris = load_iris()
    X, y = iris.data, iris.target
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )
    scaler = StandardScaler()
    X_train_s = scaler.fit_transform(X_train)
    X_test_s = scaler.transform(X_test)
    model = LogisticRegression(max_iter=200, random_state=42)
    model.fit(X_train_s, y_train)
    y_pred = model.predict(X_test_s)
    cm = confusion_matrix(y_test, y_pred)
    labels = iris.target_names
else:
    cm = np.array([[13, 0, 0], [0, 15, 1], [0, 2, 14]])
    labels = ['Setosa', 'Versicolor', 'Virginica']

fig1, ax1 = plt.subplots(figsize=(5, 4))
if HAS_SEABORN:
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=labels,
                yticklabels=labels, ax=ax1, cbar_kws={'label': 'Jumlah'})
else:
    im = ax1.imshow(cm, cmap='Blues')
    ax1.set_xticks(range(len(labels)))
    ax1.set_yticks(range(len(labels)))
    ax1.set_xticklabels(labels)
    ax1.set_yticklabels(labels)
    for i in range(len(labels)):
        for j in range(len(labels)):
            ax1.text(j, i, str(cm[i, j]), ha='center', va='center')
    plt.colorbar(im, ax=ax1, label='Jumlah')
ax1.set_xlabel('Prediksi')
ax1.set_ylabel('Aktual')
ax1.set_title('Contoh Confusion Matrix (Logistic Regression pada Iris)')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "confusion-matrix-contoh.pdf"), format='pdf', bbox_inches='tight')
plt.savefig(os.path.join(OUTPUT_DIR, "confusion-matrix-contoh.png"), format='png', dpi=150, bbox_inches='tight')
plt.close()

# --- 2. Decision Tree struktur (plot_tree) ---
if HAS_SKLEARN:
    dt = DecisionTreeClassifier(max_depth=3, random_state=42)
    dt.fit(X_train, y_train)  # tanpa scaling untuk interpretasi
    fig2, ax2 = plt.subplots(figsize=(12, 6))
    plot_tree(dt, feature_names=iris.feature_names, class_names=iris.target_names,
              filled=True, rounded=True, fontsize=9, ax=ax2)
    ax2.set_title('Struktur Decision Tree (max_depth=3) pada Dataset Iris')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "decision-tree-struktur.pdf"), format='pdf', bbox_inches='tight')
    plt.savefig(os.path.join(OUTPUT_DIR, "decision-tree-struktur.png"), format='png', dpi=150, bbox_inches='tight')
    plt.close()
else:
    # Fallback: diagram konseptual decision tree
    fig2, ax2 = plt.subplots(figsize=(8, 5))
    ax2.text(0.5, 0.9, 'Decision Tree Konsep', ha='center', fontsize=14, fontweight='bold')
    ax2.text(0.5, 0.7, 'Akar: pertanyaan fitur (mis. petal length <= 2.45?)', ha='center')
    ax2.text(0.5, 0.5, 'Cabang kiri/kanan: hasil Ya/Tidak', ha='center')
    ax2.text(0.5, 0.3, 'Daun: prediksi kelas', ha='center')
    ax2.axis('off')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "decision-tree-struktur.pdf"), format='pdf', bbox_inches='tight')
    plt.savefig(os.path.join(OUTPUT_DIR, "decision-tree-struktur.png"), format='png', dpi=150, bbox_inches='tight')
    plt.close()

# --- 3. KNN Decision boundary (2D, petal length vs petal width) ---
if HAS_SKLEARN:
    X_2d = iris.data[:, 2:4]  # petal length, petal width
    X_train_2d, X_test_2d, y_train_2d, y_test_2d = train_test_split(
        X_2d, y, test_size=0.3, random_state=42, stratify=y
    )
    scaler_2d = StandardScaler()
    X_train_2d_s = scaler_2d.fit_transform(X_train_2d)
    X_test_2d_s = scaler_2d.transform(X_test_2d)
    knn = KNeighborsClassifier(n_neighbors=5)
    knn.fit(X_train_2d_s, y_train_2d)
    h = 0.02
    x_min, x_max = X_train_2d_s[:, 0].min() - 0.5, X_train_2d_s[:, 0].max() + 0.5
    y_min, y_max = X_train_2d_s[:, 1].min() - 0.5, X_train_2d_s[:, 1].max() + 0.5
    xx, yy = np.meshgrid(np.arange(x_min, x_max, h), np.arange(y_min, y_max, h))
    Z = knn.predict(np.c_[xx.ravel(), yy.ravel()])
    Z = Z.reshape(xx.shape)
    fig3, ax3 = plt.subplots(figsize=(7, 5))
    ax3.contourf(xx, yy, Z, alpha=0.3, cmap='Set1')
    scatter = ax3.scatter(X_train_2d_s[:, 0], X_train_2d_s[:, 1], c=y_train_2d,
                          cmap='Set1', edgecolor='black', s=50)
    ax3.set_xlabel('Petal length (scaled)')
    ax3.set_ylabel('Petal width (scaled)')
    ax3.set_title('KNN (K=5) Decision Boundary pada Iris (2 fitur)')
    legend1 = ax3.legend(scatter.legend_elements()[0], iris.target_names, loc='upper right')
    ax3.add_artist(legend1)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "knn-boundary.pdf"), format='pdf', bbox_inches='tight')
    plt.savefig(os.path.join(OUTPUT_DIR, "knn-boundary.png"), format='png', dpi=150, bbox_inches='tight')
    plt.close()
else:
    np.random.seed(42)
    fig3, ax3 = plt.subplots(figsize=(6, 4))
    ax3.text(0.5, 0.5, 'KNN: daerah warna = keputusan K tetangga terdekat', ha='center', va='center')
    ax3.axis('off')
    plt.savefig(os.path.join(OUTPUT_DIR, "knn-boundary.pdf"), format='pdf', bbox_inches='tight')
    plt.savefig(os.path.join(OUTPUT_DIR, "knn-boundary.png"), format='png', dpi=150, bbox_inches='tight')
    plt.close()

# --- 4. Iris classification scatter (2D dengan kelas) ---
if HAS_SKLEARN:
    fig4, ax4 = plt.subplots(figsize=(6, 5))
    colors = ['#e74c3c', '#3498db', '#2ecc71']
    for i, name in enumerate(iris.target_names):
        mask = y == i
        ax4.scatter(X[mask, 2], X[mask, 3], c=colors[i], label=name, alpha=0.7, s=40)
    ax4.set_xlabel('Petal length (cm)')
    ax4.set_ylabel('Petal width (cm)')
    ax4.set_title('Dataset Iris: Separabilitas Kelas (Petal)')
    ax4.legend()
    ax4.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "iris-classification-result.pdf"), format='pdf', bbox_inches='tight')
    plt.savefig(os.path.join(OUTPUT_DIR, "iris-classification-result.png"), format='png', dpi=150, bbox_inches='tight')
    plt.close()
else:
    fig4, ax4 = plt.subplots(figsize=(6, 5))
    ax4.text(0.5, 0.5, 'Iris: Petal length vs width separabilitas kelas', ha='center', va='center')
    ax4.axis('off')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "iris-classification-result.pdf"), format='pdf', bbox_inches='tight')
    plt.savefig(os.path.join(OUTPUT_DIR, "iris-classification-result.png"), format='png', dpi=150, bbox_inches='tight')
    plt.close()

# --- 5. Model comparison bar chart ---
if HAS_SKLEARN:
    models = {'Logistic Regression': LogisticRegression(max_iter=200, random_state=42),
              'Decision Tree': DecisionTreeClassifier(max_depth=3, random_state=42),
              'KNN (K=5)': KNeighborsClassifier(n_neighbors=5)}
    accuracies = []
    for name, m in models.items():
        m.fit(X_train_s, y_train)
        acc = m.score(X_test_s, y_test)
        accuracies.append(acc)
    fig5, ax5 = plt.subplots(figsize=(7, 4))
    bars = ax5.bar(models.keys(), accuracies, color=['steelblue', 'seagreen', 'coral'], edgecolor='black')
    ax5.set_ylabel('Akurasi')
    ax5.set_title('Perbandingan Akurasi Tiga Model Klasifikasi (Iris)')
    ax5.set_ylim(0, 1.05)
    for bar, acc in zip(bars, accuracies):
        ax5.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.02,
                 f'{acc:.2f}', ha='center', fontsize=11)
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "model-comparison-bar.pdf"), format='pdf', bbox_inches='tight')
    plt.savefig(os.path.join(OUTPUT_DIR, "model-comparison-bar.png"), format='png', dpi=150, bbox_inches='tight')
    plt.close()
else:
    fig5, ax5 = plt.subplots(figsize=(6, 4))
    models = ['Logistic Reg.', 'Decision Tree', 'KNN']
    accs = [0.96, 0.93, 0.98]
    ax5.bar(models, accs, color=['steelblue', 'seagreen', 'coral'])
    ax5.set_ylabel('Akurasi')
    ax5.set_title('Contoh Perbandingan Model')
    ax5.set_ylim(0, 1.05)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "model-comparison-bar.pdf"), format='pdf', bbox_inches='tight')
    plt.savefig(os.path.join(OUTPUT_DIR, "model-comparison-bar.png"), format='png', dpi=150, bbox_inches='tight')
    plt.close()

print("Gambar Bab 10 tersimpan di:", os.path.abspath(OUTPUT_DIR))
