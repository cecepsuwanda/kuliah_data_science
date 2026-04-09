# Mata Kuliah Data Science

Repositori perkuliahan **Data Science** untuk Program Studi Teknik Informatika, Fakultas Teknologi Informasi, Universitas Bale Bandung. Isi utama: **RPS (OBE)**, **buku ajar LaTeX** yang dipetakan ke **Sub-CPMK 1–14**, panduan struktur OBE, dan katalog sumber terbuka.

---

## Identitas Mata Kuliah

| Item | Keterangan |
|------|------------|
| Program Studi | Teknik Informatika |
| Mata Kuliah | Data Science |
| Kode | TIF-xxx |
| Semester | 5 (lima) |
| SKS | 3 SKS (60% teori, 40% praktik) |
| Pertemuan | 16 (termasuk UTS dan UAS) |

---

## Capaian Pembelajaran (sesuai RPS)

### CPL Prodi yang dibebankan

- **CPL01** — Menganalisis persoalan *computing* yang kompleks serta menerapkan prinsip *computing* dan disiplin relevan (wawasan transdisiplin) untuk mengidentifikasi solusi.
- **CPL03** — Merancang dan menganalisis algoritma untuk permasalahan organisasi, memilih dan menerapkannya pada bahasa pemrograman tertentu.

### CPMK mata kuliah

- **CPMK1** — Menganalisis persoalan komputasi/bisnis transdisiplin dan merumuskan pendekatan *data-driven* (terkait CPL01).
- **CPMK2** — Pengumpulan data, prapemrosesan, dan EDA dengan Python/R (CPL01, CPL03).
- **CPMK3** — Merancang, memilih, dan menerapkan algoritma ML/statistik (regresi, klasifikasi, klastering) (CPL03).
- **CPMK4** — Mengevaluasi model dan mengkomunikasikan *insight* bisnis (CPL01, CPL03).

### Sub-CPMK

Terdapat **14 Sub-CPMK**; urutan materi perkuliahan dan pemetaannya ke bab buku ajar mengikuti `silabus_data_science.tex` (bagian 4–5).

---

## Struktur repositori

```
kuliah_data_science/
├── silabus_data_science.tex      # RPS Data Science (OBE) — dokumen utama kurikulum MK ini
├── silabus_data_science_org.tex  # Salinan/varian RPS (referensi)
├── silabus.tex                   # Template RPS generik (institusi placeholder)
├── struktur_silabus_OBE.text     # Catatan struktur silabus OBE
├── struktur_bab_buku_ajar_OBE.text  # Panduan struktur bab buku ajar OBE
├── sumber_materi.md              # Tautan sumber terbuka (selaras RPS & Sub-CPMK)
├── book.md                       # Outline panjang materi (dokumen kerja)
├── prompt.txt                    # Catatan/prompt pengembangan materi
├── compile_main.bat              # Kompilasi buku ajar → folder output/
├── compile_silabus_data_science.bat
├── compile_bab.bat               # Kompilasi per bab (opsional)
├── clean_all.bat                 # Pembersihan artefak LaTeX
├── buku_ajar_data_science/       # Buku ajar Data Science (17 bab, selaras RPS)
│   ├── main.tex
│   ├── preamble.tex
│   ├── frontmatter.tex
│   ├── backmatter.tex
│   ├── lampiran.tex
│   ├── references.bib
│   ├── bab/                      # bab-01 … bab-17 + section-*.tex per folder
│   ├── images/                   # Aset gambar (per modul lama / path section)
│   └── scripts/                  # Skrip Python untuk menghasilkan beberapa gambar
├── buku_ajar/                    # Contoh/template buku ajar lain (jalur LaTeX terpisah)
└── README.md
```

**Catatan:** hasil PDF dan artefak kompilasi umumnya masuk folder `output/` (diabaikan Git; lihat `.gitignore`).

---

## Buku ajar Data Science (OBE)

Buku disusun **selaras RPS** `silabus_data_science.tex`: **17 bab** (I–XVII), dengan **Bab III–XVI** memuat **Sub-CPMK 1–14** (teks indikator mengacu silabus).

| Bab | Judul (ringkas) | Sub-CPMK |
|-----|-----------------|----------|
| I | Pendahuluan dan orientasi buku | — |
| II | Landasan teori, peta kompetensi, ringkasan alat Python | Fondasi |
| III | CRISP-DM dan pemahaman bisnis | 1 |
| IV | Pengumpulan data dan struktur awal | 2 |
| V | Pembersihan: missing, outlier, duplikat | 3 |
| VI | Encoding, penskalaan, rekayasa fitur | 4 |
| VII | EDA dan visualisasi | 5 |
| VIII | Pengantar ML; supervised vs unsupervised | 6 |
| IX | Regresi | 7 |
| X | Klasifikasi dasar | 8 |
| XI | Ensemble, SVM, gradient boosting | 9 |
| XII | Klastering dan siluet | 10 |
| XIII | Metrik evaluasi | 11 |
| XIV | Validasi silang dan hiperparameter | 12 |
| XV | Storytelling, ringkasan eksekutif, etika komunikasi | 13 |
| XVI | Proyek end-to-end | 14 |
| XVII | Integrasi kompetensi, rubrik UTS/UAS | — |

### Komponen per bab inti

Sub-CPMK, materi pokok, aktivitas, latihan & refleksi, asesmen, checklist kompetensi, dan rangkuman (lihat `struktur_bab_buku_ajar_OBE.text`).

### Lampiran

Rubrik tugas, template laporan, glosarium, dan rujukan tambahan (`lampiran.tex`).

---

## Alat dan teknologi

- **Bahasa:** Python 3 (materi mengutamakan Python; R disebut di RPS sebagai alternatif).
- **Lingkungan:** Jupyter / JupyterLab atau IDE.
- **Pustaka:** NumPy, Pandas, Matplotlib, Seaborn, scikit-learn.
- **Data:** Dataset terbuka (mis. [data.go.id](https://data.go.id/), Kaggle, UCI); rincian di `sumber_materi.md` dan `references.bib`.

---

## Kompilasi LaTeX

Dari akar repositori (Windows):

```batch
compile_main.bat                 % Buku ajar → output\main.pdf
compile_silabus_data_science.bat % RPS Data Science → output\
compile_bab.bat                  % Per bab (opsional)
clean_all.bat                    % Bersihkan artefak
```

Alur tipikal buku: `pdflatex` → `bibtex` → `pdflatex` (dua kali). `compile_main.bat` sudah mengorkestrasikan ini ke folder `output/`.

---

## Referensi dan sumber terbuka

- Daftar resmi RPS: **Bagian 10** pada `silabus_data_science.tex`.
- Bibliografi buku: `buku_ajar_data_science/references.bib`.
- Katalog tautan pembelajaran: `sumber_materi.md` (selaras CPL/CPMK/Sub-CPMK).

---

## Lisensi dan penggunaan

Materi disiapkan untuk keperluan akademik program studi. Pastikan kepatuhan lisensi dataset dan sitasi saat memakai ulang konten atau kode.
