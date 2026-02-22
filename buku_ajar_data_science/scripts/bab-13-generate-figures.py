#!/usr/bin/env python3
"""
Skrip untuk menghasilkan gambar Bab 13: Evaluasi Model dan Etika Data.
Menghasilkan: confusion-matrix, precision-recall-tradeoff, metrik-regresi-comparison,
              silhouette-score-example, misleading-chart, data-storytelling-framework.
Simpan ke images/bab-13/
"""
import os
import numpy as np
import matplotlib.pyplot as plt

try:
    from sklearn.datasets import load_iris, fetch_california_housing
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import StandardScaler
    from sklearn.linear_model import LinearRegression
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.metrics import confusion_matrix
    from sklearn.metrics import silhouette_score
    from sklearn.cluster import KMeans
    import seaborn as sns
    HAS_SKLEARN = True
except ImportError:
    HAS_SKLEARN = False

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(SCRIPT_DIR, "..", "images", "bab-13")
os.makedirs(OUTPUT_DIR, exist_ok=True)

plt.rcParams['font.size'] = 10


def save_fig(name):
    plt.savefig(os.path.join(OUTPUT_DIR, f"{name}.pdf"), format='pdf', bbox_inches='tight')
    plt.savefig(os.path.join(OUTPUT_DIR, f"{name}.png"), format='png', dpi=150, bbox_inches='tight')
    plt.close()


# --- 1. Confusion Matrix (klasifikasi biner) ---
if HAS_SKLEARN:
    iris = load_iris()
    X = iris.data
    y = (iris.target != 0).astype(int)  # Biner: 0 vs 1
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
    model = RandomForestClassifier(n_estimators=50, random_state=42)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    cm = confusion_matrix(y_test, y_pred)

    fig1, ax1 = plt.subplots(figsize=(6, 5))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=ax1,
                xticklabels=['Prediksi Negatif', 'Prediksi Positif'],
                yticklabels=['Aktual Negatif', 'Aktual Positif'],
                cbar_kws={'label': 'Jumlah'}, annot_kws={'size': 14})
    ax1.set_xlabel('Prediksi')
    ax1.set_ylabel('Aktual')
    ax1.set_title('Contoh Confusion Matrix (Klasifikasi Biner)\nTP, TN, FP, FN')
    plt.tight_layout()
    save_fig("confusion-matrix")
else:
    # Fallback: confusion matrix manual
    cm = np.array([[45, 5], [3, 47]])
    fig1, ax1 = plt.subplots(figsize=(6, 5))
    im = ax1.imshow(cm, cmap='Blues')
    for i in range(2):
        for j in range(2):
            ax1.text(j, i, str(cm[i, j]), ha='center', va='center', fontsize=16)
    ax1.set_xticks([0, 1])
    ax1.set_xticklabels(['Prediksi Negatif', 'Prediksi Positif'])
    ax1.set_yticks([0, 1])
    ax1.set_yticklabels(['Aktual Negatif', 'Aktual Positif'])
    ax1.set_xlabel('Prediksi')
    ax1.set_ylabel('Aktual')
    ax1.set_title('Contoh Confusion Matrix')
    plt.colorbar(im, ax=ax1, label='Jumlah')
    plt.tight_layout()
    save_fig("confusion-matrix")

# --- 2. Precision-Recall Tradeoff (skema ilustratif) ---
fig2, ax2 = plt.subplots(figsize=(6, 4))
thresholds = np.linspace(0, 1, 50)
# Ilustrasi: precision naik saat threshold naik, recall turun
precision_curve = 0.5 + 0.4 * np.tanh((thresholds - 0.5) * 3)
recall_curve = 1 - 0.6 * np.tanh((thresholds - 0.3) * 2)
ax2.plot(thresholds, precision_curve, 'b-', linewidth=2, label='Precision')
ax2.plot(thresholds, recall_curve, 'g--', linewidth=2, label='Recall')
ax2.set_xlabel('Threshold klasifikasi')
ax2.set_ylabel('Nilai metrik')
ax2.set_title('Trade-off Precision vs Recall\n(naikkan threshold → precision naik, recall turun)')
ax2.legend()
ax2.grid(alpha=0.3)
ax2.set_xlim(0, 1)
ax2.set_ylim(0, 1.05)
plt.tight_layout()
save_fig("precision-recall-tradeoff")

# --- 3. Metrik Regresi: Aktual vs Prediksi + Residual ---
if HAS_SKLEARN:
    try:
        data = fetch_california_housing(as_frame=False)
        X, y = data.data, data.target
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        scaler = StandardScaler()
        X_train_s = scaler.fit_transform(X_train)
        X_test_s = scaler.transform(X_test)
        model = LinearRegression()
        model.fit(X_train_s, y_train)
        y_pred = model.predict(X_test_s)
    except Exception:
        np.random.seed(42)
        X = np.random.randn(300, 3)
        y = 2 * X[:, 0] + 1.5 * X[:, 1] + np.random.normal(0, 1, 300)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        model = LinearRegression()
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
else:
    np.random.seed(42)
    X = np.random.randn(300, 3)
    y = 2 * X[:, 0] + 1.5 * X[:, 1] + np.random.normal(0, 1, 300)
    n = len(X)
    idx = np.random.permutation(n)
    n_test = int(n * 0.2)
    X_train, X_test = X[idx[n_test:]], X[idx[:n_test]]
    y_train, y_test = y[idx[n_test:]], y[idx[:n_test]]
    # OLS manual
    Xb = np.c_[np.ones(len(X_train)), X_train]
    beta = np.linalg.lstsq(Xb, y_train, rcond=None)[0]
    y_pred = np.c_[np.ones(len(X_test)), X_test] @ beta

fig3, (ax3a, ax3b) = plt.subplots(1, 2, figsize=(11, 5))
# Aktual vs Prediksi
ax3a.scatter(y_test, y_pred, alpha=0.5, c='steelblue')
lims = [min(y_test.min(), y_pred.min()), max(y_test.max(), y_pred.max())]
ax3a.plot(lims, lims, 'r--', linewidth=2, label='y = x (prediksi sempurna)')
ax3a.set_xlabel('Nilai aktual')
ax3a.set_ylabel('Nilai prediksi')
ax3a.set_title('Aktual vs Prediksi (regresi)\nTitik mendekati garis = R² tinggi')
ax3a.legend()
ax3a.grid(alpha=0.3)
ax3a.set_aspect('equal')

# Residual plot
residuals = y_test - y_pred
ax3b.scatter(y_pred, residuals, alpha=0.5, c='coral')
ax3b.axhline(0, color='red', linestyle='--', linewidth=1)
ax3b.set_xlabel('Nilai prediksi')
ax3b.set_ylabel('Residual')
ax3b.set_title('Residual Plot (regresi)\nTitik acak = asumsi terpenuhi')
ax3b.grid(alpha=0.3)
fig3.suptitle('Evaluasi Model Regresi: Aktual vs Prediksi dan Residual Plot', fontsize=12, fontweight='bold', y=1.02)
plt.tight_layout()
save_fig("metrik-regresi-comparison")

# --- 4. Silhouette Score untuk Clustering ---
if HAS_SKLEARN:
    iris = load_iris()
    X = iris.data
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    K_range = range(2, 8)
    sil_scores = []
    for k in K_range:
        kmeans = KMeans(n_clusters=k, random_state=42)
        labels = kmeans.fit_predict(X_scaled)
        sil_scores.append(silhouette_score(X_scaled, labels))

    fig4, ax4 = plt.subplots(figsize=(6, 4))
    ax4.plot(list(K_range), sil_scores, 'bo-', linewidth=2, markersize=8)
    ax4.set_xlabel('Jumlah cluster (K)')
    ax4.set_ylabel('Skor siluet (rata-rata)')
    ax4.set_title('Skor Siluet vs K (Dataset Iris)\nNilai tinggi = cluster terpisah dengan baik')
    ax4.set_xticks(list(K_range))
    ax4.grid(alpha=0.3)
    ax4.axhline(max(sil_scores), color='green', linestyle=':', alpha=0.7, label=f'Max: {max(sil_scores):.3f}')
    ax4.legend()
else:
    K_range = [2, 3, 4, 5, 6, 7]
    sil_scores = [0.55, 0.59, 0.50, 0.48, 0.45, 0.43]
    fig4, ax4 = plt.subplots(figsize=(6, 4))
    ax4.plot(K_range, sil_scores, 'bo-', linewidth=2, markersize=8)
    ax4.set_xlabel('Jumlah cluster (K)')
    ax4.set_ylabel('Skor siluet')
    ax4.set_title('Skor Siluet vs K')
    ax4.grid(alpha=0.3)
plt.tight_layout()
save_fig("silhouette-score-example")

# --- 5. Visualisasi Menyesatkan vs Benar (contoh bar chart) ---
fig5, (ax5a, ax5b) = plt.subplots(1, 2, figsize=(11, 5))
categories = ['A', 'B', 'C']
values = [96, 97, 98]  # Perbedaan kecil
# Menyesatkan: sumbu Y dimulai dari 95
ax5a.bar(categories, values, color=['#e74c3c', '#3498db', '#2ecc71'])
ax5a.set_ylim(95, 100)
ax5a.set_ylabel('Nilai')
ax5a.set_title('MENYESATKAN: Sumbu Y dimulai dari 95\nPerbedaan kecil tampak sangat besar!')
ax5a.grid(axis='y', alpha=0.3)

# Benar: sumbu Y dimulai dari 0
ax5b.bar(categories, values, color=['#e74c3c', '#3498db', '#2ecc71'])
ax5b.set_ylim(0, 100)
ax5b.set_ylabel('Nilai')
ax5b.set_title('BENAR: Sumbu Y dimulai dari 0\nPerbedaan sesungguhnya tampak proporsional')
ax5b.grid(axis='y', alpha=0.3)

fig5.suptitle('Contoh Visualisasi Menyesatkan vs Visualisasi Jujur', fontsize=12, fontweight='bold', y=1.02)
plt.tight_layout()
save_fig("misleading-chart")

# --- 6. Data Storytelling Framework (diagram alur) ---
fig6, ax6 = plt.subplots(figsize=(8, 5))
ax6.axis('off')

# Kotak untuk setiap tahap
stages = [
    ('1. Konteks\nMasalah', 0.12, 0.7),
    ('2. Data &\nMetode', 0.37, 0.7),
    ('3. Temuan\nUtama', 0.62, 0.7),
    ('4. Rekomendasi\nTindak Lanjut', 0.87, 0.7),
]
colors_stage = ['#3498db', '#2ecc71', '#e67e22', '#9b59b6']

for i, (text, x, y) in enumerate(stages):
    box = plt.Rectangle((x - 0.08, y - 0.08), 0.16, 0.16, fill=True,
                         facecolor=colors_stage[i], edgecolor='black', alpha=0.7)
    ax6.add_patch(box)
    ax6.text(x, y, text, ha='center', va='center', fontsize=9, fontweight='bold', wrap=True)

# Panah
for i in range(len(stages) - 1):
    ax6.annotate('', xy=(stages[i + 1][1] - 0.09, 0.7), xytext=(stages[i][1] + 0.09, 0.7),
                 arrowprops=dict(arrowstyle='->', lw=2, color='gray'))

ax6.text(0.5, 0.4, 'Alur Data Storytelling\nKomunikasi Hasil Analisis', ha='center', va='center',
         fontsize=14, fontweight='bold')
ax6.set_xlim(0, 1)
ax6.set_ylim(0, 1)
ax6.set_title('Struktur Presentasi Hasil Analisis yang Efektif', fontsize=12, fontweight='bold')
plt.tight_layout()
save_fig("data-storytelling-framework")

print("Gambar Bab 13 tersimpan di:", os.path.abspath(OUTPUT_DIR))
