#!/usr/bin/env python3
"""
Skrip untuk menghasilkan gambar Bab 11: Regresi.
Menghasilkan: regression-line-scatter, residual-plot-acak-berpola,
              actual-vs-predicted, california-housing-coefficients.
Simpan ke images/bab-11/
"""
import os
import numpy as np
import matplotlib.pyplot as plt

try:
    from sklearn.datasets import fetch_california_housing
    from sklearn.linear_model import LinearRegression
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import StandardScaler
    HAS_SKLEARN = True
except ImportError:
    HAS_SKLEARN = False

# Fallback: simple OLS dengan numpy jika sklearn tidak tersedia
class _NumpyOLS:
    def __init__(self):
        self.coef_ = None
        self.intercept_ = None
    def fit(self, X, y):
        X = np.asarray(X)
        if X.ndim == 1:
            X = X.reshape(-1, 1)
        Xb = np.c_[np.ones(len(X)), X]
        beta = np.linalg.lstsq(Xb, np.asarray(y).ravel(), rcond=None)[0]
        self.intercept_ = beta[0]
        self.coef_ = beta[1:]
        return self
    def predict(self, X):
        X = np.asarray(X)
        if X.ndim == 1:
            X = X.reshape(-1, 1)
        return self.intercept_ + X @ self.coef_

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(SCRIPT_DIR, "..", "images", "bab-11")
os.makedirs(OUTPUT_DIR, exist_ok=True)

plt.rcParams['font.size'] = 10

# --- Helper untuk menyimpan figure ---
def save_fig(name):
    plt.savefig(os.path.join(OUTPUT_DIR, f"{name}.pdf"), format='pdf', bbox_inches='tight')
    plt.savefig(os.path.join(OUTPUT_DIR, f"{name}.png"), format='png', dpi=150, bbox_inches='tight')
    plt.close()

def _get_lr():
    return LinearRegression() if HAS_SKLEARN else _NumpyOLS()

def _train_test_split(X, y, test_size=0.2, random_state=42):
    if HAS_SKLEARN:
        return train_test_split(X, y, test_size=test_size, random_state=random_state)
    np.random.seed(random_state)
    n = len(X)
    idx = np.random.permutation(n)
    n_test = int(n * test_size)
    test_idx, train_idx = idx[:n_test], idx[n_test:]
    return X[train_idx], X[test_idx], y[train_idx], y[test_idx]

# --- 1. Regression line scatter (1 fitur vs target) ---
if HAS_SKLEARN:
    try:
        data = fetch_california_housing(as_frame=False)
        X, y = data.data, data.target
        # Gunakan 1 fitur: MedInc (indeks 0)
        X1 = X[:, 0:1]
        X_train, X_test, y_train, y_test = train_test_split(
            X1, y, test_size=0.2, random_state=42
        )
        model = _get_lr()
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        x_plot = np.linspace(X1.min(), X1.max(), 100).reshape(-1, 1)
        y_line = model.predict(x_plot)
        feat_name = "Median Income"
    except Exception:
        X1 = np.random.uniform(1, 10, 200).reshape(-1, 1)
        y = 2.5 * X1.ravel() + np.random.normal(0, 1, 200)
        model = _get_lr()
        model.fit(X1, y)
        x_plot = np.linspace(X1.min(), X1.max(), 100).reshape(-1, 1)
        y_line = model.predict(x_plot)
        X_train, y_train = X1, y
        feat_name = "Fitur X"
else:
    np.random.seed(42)
    X1 = np.random.uniform(1, 10, 200).reshape(-1, 1)
    y = 2.5 * X1.ravel() + np.random.normal(0, 1, 200)
    model = _get_lr()
    model.fit(X1, y)
    x_plot = np.linspace(X1.min(), X1.max(), 100).reshape(-1, 1)
    y_line = model.predict(x_plot)
    X_train, y_train = X1, y
    feat_name = "Fitur X"

fig1, ax1 = plt.subplots(figsize=(6, 4))
ax1.scatter(X_train, y_train, alpha=0.5, c='steelblue', s=20, label='Data latih')
ax1.plot(x_plot, y_line, 'r-', linewidth=2, label='Garis regresi')
ax1.set_xlabel(feat_name)
ax1.set_ylabel('Target (nilai rumah)')
ax1.set_title('Regresi Linier: Scatter + Garis Regresi')
ax1.legend()
ax1.grid(alpha=0.3)
plt.tight_layout()
save_fig("regression-line-scatter")

# --- 2. Residual plot: acak (homoskedastik) vs berpola (heteroskedastik) ---
fig2, axes = plt.subplots(1, 2, figsize=(10, 4))

# Kiri: residual acak (homoskedastik)
np.random.seed(42)
x_good = np.linspace(0, 10, 80)
y_good = 2 * x_good + np.random.normal(0, 1, 80)
model_good = _get_lr()
model_good.fit(x_good.reshape(-1, 1), y_good)
y_pred_good = model_good.predict(x_good.reshape(-1, 1))
resid_good = y_good - y_pred_good
axes[0].scatter(y_pred_good, resid_good, alpha=0.6, c='steelblue')
axes[0].axhline(0, color='red', linestyle='--', linewidth=1)
axes[0].set_xlabel('Nilai prediksi')
axes[0].set_ylabel('Residual')
axes[0].set_title('Residual Acak (Homoskedastik)\nAsumsi terpenuhi')
axes[0].grid(alpha=0.3)

# Kanan: residual berpola (heteroskedastik / nonlinier)
x_bad = np.linspace(0, 10, 80)
y_bad = 0.5 * x_bad ** 2 + np.random.normal(0, 0.5 * x_bad, 80)  # varians naik
model_bad = _get_lr()
model_bad.fit(x_bad.reshape(-1, 1), y_bad)
y_pred_bad = model_bad.predict(x_bad.reshape(-1, 1))
resid_bad = y_bad - y_pred_bad
axes[1].scatter(y_pred_bad, resid_bad, alpha=0.6, c='coral')
axes[1].axhline(0, color='red', linestyle='--', linewidth=1)
axes[1].set_xlabel('Nilai prediksi')
axes[1].set_ylabel('Residual')
axes[1].set_title('Residual Berpola (Heteroskedastik)\nTransformasi atau model lain')
axes[1].grid(alpha=0.3)

plt.tight_layout()
save_fig("residual-plot-acak-berpola")

# --- 3. Actual vs Predicted scatter (y=x) ---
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
        model = _get_lr()
        model.fit(X_train_s, y_train)
        y_pred = model.predict(X_test_s)
    except Exception:
        np.random.seed(42)
        X = np.random.randn(200, 3)
        y = 2 * X[:, 0] + 1.5 * X[:, 1] + np.random.normal(0, 1, 200)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        model = _get_lr()
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
else:
    np.random.seed(42)
    X = np.random.randn(200, 3)
    y = 2 * X[:, 0] + 1.5 * X[:, 1] + np.random.normal(0, 1, 200)
    X_train, X_test, y_train, y_test = _train_test_split(X, y)
    model = _get_lr()
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

fig3, ax3 = plt.subplots(figsize=(5, 5))
ax3.scatter(y_test, y_pred, alpha=0.5, c='steelblue')
lims = [min(y_test.min(), y_pred.min()), max(y_test.max(), y_pred.max())]
ax3.plot(lims, lims, 'r--', linewidth=2, label='y = x (prediksi sempurna)')
ax3.set_xlabel('Nilai aktual')
ax3.set_ylabel('Nilai prediksi')
ax3.set_title('Aktual vs Prediksi (titik mendekati garis = baik)')
ax3.legend()
ax3.grid(alpha=0.3)
ax3.set_aspect('equal')
plt.tight_layout()
save_fig("actual-vs-predicted")

# --- 4. California Housing: bar chart koefisien ---
if HAS_SKLEARN:
    try:
        data = fetch_california_housing(as_frame=True)
        X = data.data
        y = data.target
        feat_names = list(X.columns)
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        scaler = StandardScaler()
        X_train_s = scaler.fit_transform(X_train)
        X_test_s = scaler.transform(X_test)
        model = _get_lr()
        model.fit(X_train_s, y_train)
        coef = model.coef_
        fig4, ax4 = plt.subplots(figsize=(8, 4))
        colors = ['steelblue' if c > 0 else 'coral' for c in coef]
        bars = ax4.barh(feat_names, coef, color=colors)
        ax4.axvline(0, color='black', linewidth=0.5)
        ax4.set_xlabel('Koefisien (setelah StandardScaler)')
        ax4.set_title('Interpretasi Koefisien: Pengaruh Fitur terhadap Harga Rumah')
        ax4.grid(axis='x', alpha=0.3)
        plt.tight_layout()
        save_fig("california-housing-coefficients")
    except Exception:
        # Fallback: koefisien sintetis
        fig4, ax4 = plt.subplots(figsize=(8, 4))
        feat_names = ['F1', 'F2', 'F3', 'F4']
        coef = [0.8, -0.3, 0.5, 0.1]
        colors = ['steelblue' if c > 0 else 'coral' for c in coef]
        ax4.barh(feat_names, coef, color=colors)
        ax4.axvline(0, color='black', linewidth=0.5)
        ax4.set_xlabel('Koefisien')
        ax4.set_title('Contoh Interpretasi Koefisien Regresi')
        ax4.grid(axis='x', alpha=0.3)
        plt.tight_layout()
        save_fig("california-housing-coefficients")
else:
    fig4, ax4 = plt.subplots(figsize=(8, 4))
    feat_names = ['F1', 'F2', 'F3', 'F4']
    coef = [0.8, -0.3, 0.5, 0.1]
    colors = ['steelblue' if c > 0 else 'coral' for c in coef]
    ax4.barh(feat_names, coef, color=colors)
    ax4.axvline(0, color='black', linewidth=0.5)
    ax4.set_xlabel('Koefisien')
    ax4.set_title('Contoh Interpretasi Koefisien Regresi')
    ax4.grid(axis='x', alpha=0.3)
    plt.tight_layout()
    save_fig("california-housing-coefficients")

print("Gambar Bab 11 tersimpan di:", os.path.abspath(OUTPUT_DIR))
