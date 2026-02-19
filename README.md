# Mata Kuliah Data Science

Repositori mata kuliah **Data Science** untuk Program Studi Teknik Informatika, Fakultas Teknologi Informasi, Universitas Bale Bandung.

---

## Identitas Mata Kuliah

| Item | Keterangan |
|------|------------|
| **Program Studi** | Teknik Informatika |
| **Mata Kuliah** | Data Science |
| **Kode** | TIF-xxx |
| **Semester** | 5 (Lima) |
| **SKS** | 3 SKS (60% teori, 40% praktek) |
| **Pertemuan** | 16 pertemuan |

---

## Capaian Pembelajaran

### Capaian Pembelajaran Lulusan (CPL)

- **CPL-1 (Pengetahuan):** Menguasai konsep teoretis data science meliputi statistik deskriptif dan inferensial dasar, eksplorasi data, machine learning dasar, dan siklus hidup proyek data (pipeline).
- **CPL-2 (Keterampilan Umum):** Mampu menerapkan pemikiran logis, kritis, dan sistematis dalam analisis data serta pengambilan keputusan berbasis data dengan memperhatikan nilai humaniora dan etika.
- **CPL-3 (Keterampilan Khusus):** Mampu merancang dan mengimplementasikan solusi analisis data serta model machine learning dasar dengan Python dan pustaka standar (NumPy, Pandas, Matplotlib/Seaborn, scikit-learn).
- **CPL-4 (Sikap):** Menunjukkan sikap bertanggung jawab dan berintegritas dalam penggunaan serta pengelolaan data, serta mampu bekerja sama dalam tim.

### Capaian Pembelajaran Mata Kuliah (CPMK)

- **CPMK-1:** Memahami konsep data science, tipe data, siklus hidup proyek data, dan peran Python dalam ekosistem data science
- **CPMK-2:** Menganalisis, membersihkan, dan melakukan eksplorasi data dengan statistik deskriptif menggunakan Python (NumPy, Pandas)
- **CPMK-3:** Membuat visualisasi data dan menyajikan insight secara efektif dengan Python (Matplotlib, Seaborn)
- **CPMK-4:** Menerapkan model machine learning dasar (supervised dan unsupervised) serta mengevaluasi performa model dengan scikit-learn
- **CPMK-5:** Memahami etika data, privasi, serta mengomunikasikan hasil analisis secara lisan dan tertulis

---

## Struktur Repositori

```
kuliah_data_science/
├── silabus_data_science.tex    # RPS berbasis OBE
├── buku_ajar_data_science/     # Buku ajar Data Science (LaTeX)
│   ├── main.tex                # File utama buku
│   ├── preamble.tex            # Preamble dan custom environments
│   ├── frontmatter.tex         # Sampul, kata pengantar, daftar isi
│   ├── backmatter.tex          # Daftar pustaka
│   ├── lampiran.tex            # Rubrik, template, glosarium, referensi
│   ├── references.bib          # Bibliografi
│   └── bab/                    # Bab-bab buku ajar
│       ├── bab-01/             # Pendahuluan dan Orientasi Buku
│       ├── bab-02/             # Landasan Teori dan Konsep Dasar
│       ├── bab-03/             # Lingkungan Python dan Jupyter
│       ├── bab-04/             # NumPy Dasar
│       ├── bab-05/             # Pandas: Series dan DataFrame
│       ├── bab-06/             # Pengambilan dan Pembersihan Data
│       ├── bab-07/             # Statistik Deskriptif dan EDA
│       ├── bab-08/             # Visualisasi dengan Matplotlib dan Seaborn
│       ├── bab-09/             # Preprocessing Data
│       ├── bab-10/             # Klasifikasi dengan Machine Learning
│       ├── bab-11/             # Regresi
│       ├── bab-12/             # Clustering dan Unsupervised Learning
│       ├── bab-13/             # Evaluasi Model dan Etika Data
│       └── bab-14/             # Evaluasi, Refleksi, dan Integrasi Kompetensi
├── compile_main.bat            # Skrip kompilasi buku utama
├── compile_bab.bat             # Skrip kompilasi per bab
├── clean_all.bat               # Skrip pembersihan file bantu
└── README.md
```

---

## Buku Ajar: Data Science (OBE)

Buku ajar disusun dengan pendekatan **Outcome-Based Education (OBE)** dan mencakup 14 bab berikut:

| Bab | Judul | Sub-CPMK / Topik |
|-----|-------|------------------|
| 1 | Pendahuluan dan Orientasi Buku | Tujuan buku, keterkaitan RPS, konteks OBE |
| 2 | Landasan Teori dan Konsep Dasar Data Science | Definisi data science, tipe data, siklus proyek data |
| 3 | Lingkungan Python dan Jupyter | Instalasi, Jupyter/IDE, pustaka utama (NumPy, Pandas, Matplotlib, Seaborn, scikit-learn) |
| 4 | NumPy Dasar | Array, operasi, indexing, broadcasting |
| 5 | Pandas: Series dan DataFrame | I/O data CSV/Excel, operasi dasar |
| 6 | Pengambilan dan Pembersihan Data | Missing value, outlier, duplikat |
| 7 | Statistik Deskriptif dan EDA | Mean, median, std, korelasi, eksplorasi data |
| 8 | Visualisasi dengan Matplotlib dan Seaborn | Histogram, bar, line, scatter, pemilihan visualisasi |
| 9 | Preprocessing Data | Feature scaling, encoding, train-test split |
| 10 | Klasifikasi dengan Machine Learning | Logistic Regression, Decision Tree, KNN |
| 11 | Regresi | Linear Regression, MSE, RMSE, R² |
| 12 | Clustering dan Unsupervised Learning | K-Means, clustering hierarkis, skor siluet |
| 13 | Evaluasi Model dan Etika Data | Metrik evaluasi, etika data, privasi, komunikasi hasil |
| 14 | Evaluasi, Refleksi, dan Integrasi Kompetensi | Asesmen komprehensif seluruh CPMK |

### Komponen Setiap Bab

- **Sub-CPMK** — Indikator kompetensi yang dicapai
- **Materi Pokok** — Teori dan contoh kode Python
- **Aktivitas Pembelajaran** — Tugas praktik dan eksplorasi
- **Latihan dan Refleksi** — Penguatan pemahaman
- **Asesmen** — Evaluasi kinerja untuk Sub-CPMK
- **Checklist Kompetensi** — Self-assessment

### Lampiran Buku

- **Lampiran A:** Rubrik penilaian tugas praktik
- **Lampiran B:** Template laporan tugas/proyek
- **Lampiran C:** Glosarium istilah data science
- **Lampiran D:** Referensi tambahan (sumber terbuka)

---

## Alat dan Teknologi

- **Bahasa:** Python 3
- **Lingkungan:** Jupyter Notebook / IDE (VS Code, PyCharm)
- **Pustaka Utama:** NumPy, Pandas, Matplotlib, Seaborn, scikit-learn
- **Sumber Data:** Kaggle, UCI ML Repository, data.go.id, BPS

---

## Kompilasi LaTeX

```batch
# Kompilasi buku utama
compile_main.bat

# Kompilasi per bab (jika diperlukan)
compile_bab.bat

# Membersihkan file bantu
clean_all.bat
```

---

## Referensi Utama

- Python 3 Documentation, NumPy, Pandas, Matplotlib, Seaborn, scikit-learn
- Jupyter Documentation, Anaconda/Conda
- OpenIntro Statistics, Python Data Science Handbook (VanderPlas)
- Kaggle Learn & Datasets, UCI ML Repository
- fast.ai Practical Data Ethics, GDPR
- Sumber lengkap tercantum dalam `silabus_data_science.tex` (Bagian 10) dan `buku_ajar_data_science/references.bib`
