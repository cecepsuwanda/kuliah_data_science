# Data Science dengan Python: Teori dan Praktik

## Table of Contents

1. Chapter: Pengantar Data Science dengan Python

    1. Section: Konsep, Tujuan, Siklus Hidup Proyek dan CRISP-DM

        1. Konsep Data Science, tujuan, dan siklus hidup proyek

        1. CRISP-DM: tahapan, artefak, deliverables

        1. Etika data dan governance: bias, privasi, kebijakan penggunaan

        1. Studi kasus end-to-end: definisi masalah hingga presentasi hasil

    1. Section: Persiapan Lingkungan Pengembangan dan Kolaborasi

        1. Lingkungan pengembangan: Python, virtualenv/conda

        1. Manajemen dependensi dan reproducibility

        1. Jupyter Notebook, IDE, workflow dan dokumentasi

        1. Kolaborasi kode: Git, GitHub, berbagi notebook

1. Chapter: Pengolahan Data dengan NumPy, Pandas, & Pra-pemrosesan

    1. Section: NumPy untuk komputasi numerik

        1. Array, indexing, broadcasting

        1. Operasi vektor dan agregasi

        1. Tipe data, memory usage, dan praktis performa

        1. Contoh implementasi perhitungan numerik dasar

    1. Section: Pandas, Pembersihan Data, Transformasi, EDA

        1. Series/DataFrame, indexing, missing values

        1. Merge/Join, concatenate, dan waktu kerja data

        1. GroupBy, agregasi, dan transformasi

        1. Eksplorasi data & visualisasi: deskriptif, korelasi, outlier

1. Chapter: Pembelajaran Mesin, NLP, dan Deployment

    1. Section: Pembelajaran Mesin Dasar: supervised & evaluasi

        1. Konsep supervised vs unsupervised; pipeline

        1. Regresi linear & regresi logistik

        1. Pohon keputusan, Random Forest, Gradient Boosting

        1. SVM, evaluasi model, cross-validation

    1. Section: Unsupervised, Time Series, NLP, dan MLOps

        1. Algoritma unsupervised dan reduksi dimensi: K-means, DBSCAN, PCA

        1. Pembelajaran dari deret waktu: tren, musiman, ARIMA/Prophet, evaluasi peramalan

        1. NLP dasar: pra-pemrosesan teks, bag-of-words, TF-IDF, analisis sentimen sederhana

        1. Penerapan MLOps: membuat API dengan Flask/FastAPI, Docker, deploy & governance

1. Chapter: Menatap ke Depan: Memperluas Wawasan dan Kemampuan

By youbooks.com - AI Generated

## Pengantar Data Science dengan Python

### Konsep, Tujuan, Siklus Hidup Proyek dan CRISP-DM

Data Science adalah disiplin interdisipliner yang menggabungkan statistik, ilmu komputer, dan pemahaman domain.

• Tujuannya: mengekstrak pengetahuan berharga dari data.

• Manfaat: mendukung pengambilan keputusan yang lebih cerdas dan berbasis bukti.

• Bagi mahasiswa Teknik Informatika, menguasai dasar Data Science membuka peluang merancang solusi teknologi yang lebih canggih dan relevan dengan kebutuhan industri.

• Identifikasi masalah bisnis

• Pengumpulan dan persiapan data

• Pembangunan model

• Penyajian hasil yang dapat diimplementasikan

CRISP‑DM membagi proyek menjadi enam fase:

- pemahaman bisnis

- pemahaman data

- persiapan data

- modeling

- evaluasi

- deployment

Setiap fase menghasilkan artefak dan deliverables spesifik, memudahkan penilaian kemajuan dan memastikan hasil akhir memenuhi tujuan bisnis.

• Kesadaran etika, bias, privasi, dan tata kelola data penting bagi setiap Data Scientist.

• Fokus pada melindungi kepentingan pengguna akhir dan reputasi organisasi.

• Memastikan kepatuhan terhadap regulasi.

• Studi kasus end-to-end akan menggambarkan penerapan konsep-konsep ini, dari pemahaman bisnis awal hingga komunikasi temuan yang efektif.

#### Konsep Data Science, tujuan, dan siklus hidup proyek

Bab 1: Pengenalan Konsep Dasar Data Science

Definisi dan Tujuan Data Science

Data Science adalah disiplin interdisipliner yang memanfaatkan statistik, algoritma komputasi, dan konteks domain.

• Tujuannya: menghasilkan wawasan yang mendukung keputusan berbasis bukti.

• Konteks akademik dan praktis: membaca, membersihkan, memodelkan, dan mengkomunikasikan hasil analisis secara efektif.

Mengapa Mahasiswa Teknik Informatika Perlu Mempelajarinya

• Data Science relevan bagi mahasiswa Teknik Informatika karena banyak aplikasi perangkat lunak modern bergantung pada analisis data: sistem rekomendasi, deteksi anomali, prediksi beban server, dll.

• Menguasai konsep dasar memungkinkan merancang solusi yang didasarkan pada bukti empiris.

• Keterampilan seperti pemodelan statistik, pemrograman Python, dan interpretasi hasil menjadi keunggulan kompetitif saat memasuki dunia kerja.

Siklus Hidup Proyek Data Science

Proyek Data Science umumnya mengikuti tahapan sistematis yang saling terkait:

1. Identifikasi masalah bisnis

2. Pengumpulan data

3. Pembersihan dan persiapan data

4. Eksplorasi dan pemodelan

5. Evaluasi model

6. Deployment dan pemantauan

1. Pengertian Masalah dan Tujuan

Langkah awal adalah merumuskan masalah bisnis dan menetapkan tujuan proyek, serta menentukan metrik keberhasilan, batasan, dan asumsi utama. Pada tahap ini biasanya dihasilkan dokumen *Problem Statement* yang merinci konteks bisnis, ruang lingkup proyek, serta pertanyaan yang akan dijawab. Selain itu, dibuatlah daftar tujuan proyek (business goals) dan spesifikasi metrik keberhasilan yang dapat diukur (misalnya peningkatan pendapatan, pengurangan biaya, atau peningkatan kepuasan pelanggan). Batasan proyek (constraints) seperti batasan waktu, sumber daya, dan regulasi juga dicatat, begitu pula asumsi-asumsi yang dianggap benar selama perencanaan. Detail per tahapan akan dijelaskan lebih lanjut dalam metodologi CRISP‑DM selanjutnya.

2. Pengumpulan dan Pembersihan Data

Pada tahap pengumpulan dan pembersihan data, tujuan utamanya adalah mengumpulkan semua data yang relevan dari berbagai sumber, kemudian membersihkannya agar siap untuk analisis. Proses ini biasanya melibatkan identifikasi *data sources* (misalnya database internal, API eksternal, file CSV), ekstraksi data (extract), transformasi (transform) untuk menstandardisasi format, serta pembersihan (cleaning) untuk mengatasi missing values, duplikat, dan outlier. Output yang dihasilkan meliputi: *data inventory* yang memuat metadata tiap dataset, *cleaned dataset* yang siap digunakan, serta *data cleaning log* yang mencatat semua transformasi dan keputusan pembersihan.

3. Eksplorasi dan pemodelan

Tahap analisis data bertujuan untuk memahami karakteristik dataset dan menjawab pertanyaan bisnis awal tanpa masuk ke prosedur metodologis yang terlalu detail. Aktivitas utama termasuk *descriptive statistics* (mean, median, standar deviasi), visualisasi eksploratif (scatter plot, histogram), dan analisis korelasi antar variabel. Output yang diharapkan adalah laporan *exploratory data analysis* (EDA) yang menjelaskan distribusi, pola, dan potensi masalah data, serta rekomendasi awal untuk pemodelan selanjutnya.

4. Pembangunan Model

Pada fase pembangunan model, fokusnya adalah mengembangkan model prediktif atau penjelasan yang dapat mengatasi masalah bisnis. Langkah-langkah umum termasuk pemilihan algoritma (misalnya regresi linier, decision tree, atau model machine learning), pelatihan (training) dengan *training set*, dan validasi (validation) menggunakan teknik cross-validation. Output yang dihasilkan meliputi: *model artifacts* (file model), *model documentation* yang menjelaskan arsitektur dan parameter, serta *model evaluation report* yang memuat metrik kinerja dasar.

5. Evaluasi

Tahap evaluasi bertujuan untuk menilai kinerja akhir model dan memastikan bahwa model tersebut dapat diimplementasikan dalam lingkungan operasional. Metode evaluasi meliputi pengujian pada *test set*, analisis metrik kinerja (misalnya AUC, RMSE), serta pemeriksaan validitas bisnis (misalnya apakah prediksi memenuhi target KPI). Outputnya adalah *evaluation report* yang memuat temuan teknis dan rekomendasi implementasi, serta *deployment plan* yang menjelaskan langkah-langkah operasional dan monitoring model di masa depan.

Peran Data Scientist dan Pentingnya Pemahaman Domain

Data Scientist memegang peran krusial sepanjang siklus, dari identifikasi masalah bisnis ke pertanyaan teknis hingga memilih metode, membangun model, dan menyampaikan temuan. Pemahaman mendalam terhadap data dan konteks bisnis meningkatkan efektivitas solusi; tanpa konteks, model cenderung kurang relevan.

Output yang Diharapkan dari Setiap Tahapan

Setiap fase menghasilkan output jelas: tujuan proyek, dataset bersih, analisis, dan model yang sudah di deploy, membantu mahasiswa merencanakan eksperimen sistematis dan menilai deliverable.

Bagian ini membentuk landasan untuk bab-bab berikutnya yang akan mengelaborasi teori statistik, algoritma machine learning, praktik pengolahan data dengan Python, dan studi kasus aplikasi nyata.

#### CRISP-DM: tahapan, artefak, deliverables

##### Metodologi CRISP-DM: Kerangka Kerja Sistematis untuk Proyek Data Science

Dengan dasar tersebut, langkah berikutnya adalah merancang alur kerja proyek secara sistematis. Untuk menyusun proyek Data Science secara terstruktur dan dapat direproduksi, salah satu metodologi yang umum digunakan adalah CRISP-DM (Cross-Industry Standard Process for Data Mining). Metodologi ini menyediakan enam fase berulang yang membantu tim menjaga fokus pada tujuan bisnis sekaligus memastikan kualitas teknis solusi. Pada bagian ini akan dijelaskan setiap fase, langkah-langkah praktis yang biasa dilakukan, serta artefak keluaran yang diharapkan — semua disajikan dengan perspektif aplikatif bagi mahasiswa Teknik Informatika.

###### Business Understanding

- Menjelaskan tujuan bisnis: contoh target, mengurangi churn pelanggan sebesar 15% dalam 6 bulan.

- Menjabarkan konteks industri: contoh, pasar e-commerce dengan persaingan tinggi dan tren belanja mobile.

- Menyusun kerangka evaluasi keberhasilan: indikator kinerja seperti Net Promoter Score (NPS), rata‑rata waktu pemrosesan order, dan biaya akuisisi pelanggan.

- Mengumpulkan dokumen bisnis: kontrak pemasok, laporan keuangan, SOP operasional.

- Mengidentifikasi masalah utama: misalnya, tingginya tingkat retur produk karena masalah kualitas.

- Menentukan KPI: churn rate, conversion rate, dan revenue per user (ARPU) sebagai metrik yang akan diukur.

- Mengidentifikasi masalah bisnis yang ingin diselesaikan: contoh, 1) menurunkan churn pelanggan sebesar 10% dalam 12 bulan; 2) meningkatkan akurasi prediksi permintaan produk musiman.

- Memetakan tujuan bisnis menjadi sasaran terukur, mis. penurunan churn sebesar 5 % dalam 12 bulan, peningkatan akurasi prediksi sebesar 10 poin persentase, atau pengurangan waktu klaim sebesar 20 %.

- Menentukan sumber data yang relevan dan mengevaluasi kualitas serta kelengkapan data yang tersedia, contohnya memeriksa database pelanggan, file transaksi, dan data log web.

- Mengumpulkan dokumen bisnis (kontrak pemasok, laporan keuangan, SOP operasional).

- Menetapkan batasan teknis dan operasional, termasuk anggaran, jadwal, dan peraturan kepatuhan.

Mengidentifikasi pemangku kepentingan utama (manajemen puncak, tim operasional, pengguna akhir) dan mengumpulkan pandangan mereka tentang kebutuhan visibilitas real‑time KPI. Menentukan KPI utama: churn rate, conversion rate, dan ARPU. Menyusun kerangka evaluasi keberhasilan dengan indikator NPS, rata‑rata waktu pemrosesan order, dan biaya akuisisi pelanggan.

- Menyusun matriks kepentingan dan prioritas, yang memfokuskan upaya pada area dengan dampak tertinggi.

- Menetapkan batasan proyek, seperti timeline, anggaran, kapasitas infrastruktur, serta regulasi yang harus dipatuhi.

- Melakukan analisis risiko awal, mengidentifikasi potensi hambatan teknis atau bisnis yang dapat memengaruhi kelangsungan proyek.

- Dokumen Tinjauan Bisnis, merangkum wawancara stakeholder, prioritas bisnis, serta hasil analisis kebutuhan.

- Roadmap Bisnis, menjabarkan fase-fase proyek, deliverable utama, dan milestones kunci yang akan dipantau.

- Catatan Risiko dan Asumsi: mencatat risiko awal, mitigasi yang direncanakan, serta asumsi penting yang memengaruhi keputusan.

###### Data Understanding

- Inventarisasi sumber data (basis data, file CSV, API, sensor): misalnya, database pelanggan MySQL, file CSV pelanggan, API layanan pembayaran, dan sensor IoT.

- Menetapkan batasan proyek, termasuk anggaran, jadwal, kapasitas infrastruktur, dan regulasi kepatuhan.

- Verifikasi data: memastikan format, tipe data, dan integritas referensi antar tabel.

- Analisis data: menghitung statistik dasar, membandingkan tren bulanan, dan mengidentifikasi pola anomali.

- Penyajian hasil: membuat dashboard preview dengan contoh visualisasi distribusi penjualan.

Menentukan sumber data yang relevan dan mengevaluasi kualitas serta kelengkapan data yang tersedia, contohnya memeriksa database pelanggan MySQL, file CSV transaksi, API pengiriman logistik, dan sensor suhu produk. Pada tahap ini, tim harus memetakan metadata, memperkirakan volume, dan menilai struktur data (relasional, semi‑struktural, atau tidak terstruktur) untuk menentukan teknik ekstraksi yang sesuai. Jika dataset sangat besar, pertimbangkan penggunaan platform big data seperti Hadoop atau Spark untuk membaca data secara paralel. Menentukan KPI: churn rate, conversion rate, dan revenue per user (ARPU) sebagai metrik yang akan diukur. Identifikasi pemangku kepentingan utama: manajemen puncak, tim operasional, dan pengguna akhir, serta kumpulkan pandangan mereka tentang masalah bisnis, seperti kebutuhan manajemen puncak akan visibilitas real‑time KPI.

- Menetapkan batasan teknis dan operasional, termasuk anggaran, jadwal, dan peraturan kepatuhan. Eksplorasi awal: menghitung rata‑rata penjualan harian, menvisualisasikan histogram pendapatan, dan memeriksa korelasi antara harga dan volume penjualan di dashboard Tableau. Praktik terbaik mencakup pembersihan data (menghapus duplikasi, mengisi nilai hilang dengan strategi imputasi), pemilihan sampel representatif ketika data berukuran besar, serta penggunaan algoritma statistik deskriptif (median, interquartile range) untuk mengidentifikasi outlier. Tantangan yang mungkin muncul termasuk heterogenitas format (mis. tanggal dalam format dd/mm/yyyy vs yyyy-mm-dd) dan latency saat mengambil data dari API real‑time.

- Penilaian kualitas data: 5% missing value pada kolom 'alamat', inkonsistensi format nomor telepon, dan outlier volume penjualan 3 kali rata‑tanda. Langkah selanjutnya melibatkan pembuatan kebijakan pemrosesan (mis. drop row, impute, atau flag), pembuatan skrip konversi standar (contoh: normalisasi nomor telepon ke format E.164), dan pengujian ulang setelah transformasi. Jika dataset memiliki variasi tipe data (string, numerik, waktu), penting untuk mengkonversi ke tipe yang konsisten sebelum analisis lanjutan.

Laporan eksplorasi data awal (sebagai artefak keluaran terpisah): ringkasan atribut, temuan kualitas data, visualisasi distribusi, dan rekomendasi pengumpulan data tambahan atau pembersihan data.

###### Data Preparation

Roadmap Bisnis: Tahap ini menyiapkan dataset yang akan digunakan untuk pemodelan. Aktivitas khas:

- pembersihan data (menghapus duplikat, menangani nilai hilang, memperbaiki inkonsistensi); Output utama: dataset bersih, konsisten, dan siap untuk proses selanjutnya.

Mengapa penting: duplikat dapat mengakibatkan bias, nilai hilang dapat menyebabkan kegagalan algoritma, dan inkonsistensi menurunkan kualitas model.

- normalisasi atau standarisasi fitur agar skala serupa,

- encoding kategori (one‑hot, label, target encoding); Output utama: matriks fitur terstruktur yang siap dimasukkan ke model

Mengapa penting: algoritma seperti regresi linier, SVM, dan neural network memerlukan input numerik, sementara encoding menjaga informasi kategori tanpa mengintroduksi bias ordinal.

- transformasi non‑linier (log, power, polynomial),

- pembuatan fitur derivatif (interaksi antar fitur, agregasi per grup),

- reduksi dimensi (PCA, t‑SNE, UMAP),

- pemilihan fitur (recursive feature elimination, mutual information, Lasso),

- validasi data (train/validation/test split, cross‑validation, stratifikasi).

Semua langkah tersebut disusun dalam sebuah pipeline yang terdokumentasi sehingga dapat direplikasi di masa mendatang.

- Feature engineering: pembuatan fitur baru yang merepresentasikan aspek penting dari data.

Teknik umum meliputi: encoding kategori, normalisasi, transformasi non‑linier, pembuatan fitur interaksi, feature extraction (misalnya TF‑IDF untuk teks atau histogram untuk citra), teknik reduksi dimensi, serta pemilihan fitur berbasis statistik atau regularisasi; Output utama: *matriks fitur* terstruktur yang siap dimasukkan ke model.

Mengapa penting: encoding memungkinkan algoritma tidak berbasis pohon memahami variabel kategori; normalisasi dan transformasi memastikan skala fitur seragam, mempercepat konvergensi dan mencegah overfitting; reduksi dimensi mengurangi kompleksitas komputasi dan mengatasi curse of dimensionality; pemilihan fitur meningkatkan generalisasi.

###### Model Building

Pada fase pemodelan dilakukan pemilihan dan pelatihan model yang sesuai dengan masalah dan karakteristik data. Langkah‑langkah kunci: Output utama: dataset bersih, konsisten, dan siap untuk proses selanjutnya.

Mengapa penting: memilih model yang tepat memastikan kemampuan menangkap pola tanpa overfitting, sementara pelatihan yang baik memastikan model belajar dari data dengan efisien.

- Seleksi algoritma berdasarkan jenis masalah (klasifikasi, regresi, clustering) dan sifat data.

- pembuatan fitur derivatif (interaksi antar fitur, agregasi per grup)

Mengapa penting: setiap algoritma memiliki asumsi dan kekuatan tertentu; memilih sesuai masalah meminimalkan bias dan memaksimalkan performa.

- Pembagian data ke set pelatihan, validasi, dan (opsional) test; serta penerapan cross‑validation untuk mengukur performa secara andal.

Mengapa penting: pemisahan mencegah data leakage, sementara cross-validation memberikan estimasi generalisasi yang lebih stabil, menghindari overfitting pada satu split.

- pemilihan fitur (mis. recursive feature elimination, mutual information, Lasso, atau berbasis statistik/regularisasi)

- Tuning hyperparameter dan pengaturan eksperimen secara terstruktur (mis. grid/random/bayesian search), disertai manajemen versi dan pencatatan hasil.

Mengapa penting: hyperparameter mengontrol kompleksitas model; pencatatan terstruktur memastikan reprodusibilitas dan memungkinkan perbandingan eksperimen.

Contoh: Pada data pengenalan wajah dengan 10.000 fitur piksel, penggunaan PCA untuk mereduksi dimensi menjadi 200 fitur membantu menurunkan waktu komputasi dan meminimalkan overfitting, sehingga proses tuning lebih efisien.

- Evaluasi model dengan metrik yang relevan sekaligus pemeriksaan overfitting/underfitting. Validasi data (train/validation/test split, cross-validation, stratifikasi)

Mengapa penting: metrik yang tepat (mis. AUC, RMSE) mengukur kinerja sesuai tujuan bisnis, dan deteksi over/underfitting memastikan model tidak terlalu spesifik pada data latih.

Contoh: Dalam klasifikasi penyakit dengan 200 variabel, menggunakan teknik Recursive Feature Elimination (RFE) memilih 20 fitur utama yang paling informatif, meningkatkan interpretabilitas dan mengurangi risiko overfitting.

Artefak yang dihasilkan meliputi: model terlatih, konfigurasi eksperimen, catatan/hasil eksperimen, dan kode pelatihan.

###### Evaluation

Sebelum deployment, model dievaluasi secara objektif terhadap tujuan bisnis yang telah ditetapkan. Proses meliputi: Semua langkah tersebut disusun dalam sebuah pipeline yang terdokumentasi. Pipeline ini merupakan artefak output yang dapat direplikasi di masa mendatang, sekaligus bagian integral dari proses evaluasi.

Mengapa penting: evaluasi bisnis memastikan model memberikan nilai tambah nyata, serta meminimalkan risiko kegagalan operasional di lingkungan produksi.

- pemilihan fitur (mis. recursive feature elimination, mutual information, Lasso, atau berbasis statistik/regularisasi)

- Pengukuran kinerja menggunakan metrik relevan (mis. akurasi, F1-score, MSE, AUC) dan visualisasi seperti confusion matrix, ROC curve, serta lift chart.

- pembuatan fitur derivatif (interaksi antar fitur, agregasi per grup)

- Analisis kesalahan menggunakan teknik seperti visualisasi distribusi kesalahan, SHAP values, permutation importance, dan audit bias berdasarkan subkelompok. Validasi data (train/validation/test split, cross-validation, stratifikasi)

- SHAP values: membantu mengidentifikasi kontribusi setiap fitur pada prediksi, sehingga kita bisa memahami mengapa model membuat keputusan tertentu.

- Permutation importance: menilai pentingnya fitur dengan mengacak urutan fitur dan mengamati penurunan kinerja model, memberi pandangan tentang fitur mana yang paling mempengaruhi hasil.

Mengapa penting: memilih model yang tepat memastikan kemampuan menangkap pola tanpa overfitting, pelatihan yang baik memastikan model belajar dari data dengan efisien, serta setiap algoritma memiliki asumsi dan kekuatan tertentu; memilih sesuai masalah meminimalkan bias dan memaksimalkan performa. Penilaian ketepatan model terhadap metrik bisnis, threshold tuning, serta analisis risiko implementasi yang meliputi cost‑benefit dan matriks risiko. Menentukan kriteria pemilihan: jenis masalah, kompleksitas data, kecepatan inferensi, dan kebutuhan interpretabilitas

Mengapa penting: memilih model yang tepat memastikan kemampuan menangkap pola tanpa overfitting, pelatihan yang baik memastikan model belajar dari data dengan efisien, serta setiap algoritma memiliki asumsi dan kekuatan tertentu; memilih sesuai masalah meminimalkan bias dan memaksimalkan performa. Artefak utama: laporan evaluasi yang memuat metrik, interpretasi hasil, dan rekomendasi perbaikan. Menentukan kriteria pemilihan: jenis masalah, kompleksitas data, kecepatan inferensi, dan kebutuhan interpretabilitas. Menentukan alur pelatihan: baseline sederhana, iterasi model, dan pemilihan hiperparameter.

###### Deployment

Fase akhir mengimplementasikan solusi ke lingkungan produksi sehingga memberikan nilai bisnis. Kegiatan utama: Menentukan alur pelatihan: baseline sederhana, iterasi model, pemilihan hiperparameter, dan menetapkan mekanisme evaluasi: validasi silang yang sesuai (k-fold, time‑series split) serta metrik performa yang relevan.

Perencanaan deployment mencakup pemilihan arsitektur (misalnya, monolit atau mikroservis), penentuan API yang akan dipakai, serta bagaimana sistem berbeda akan saling terhubung. Untuk pemula, bayangkan arsitektur sebagai blueprint bangunan, API sebagai jembatan yang menghubungkan aplikasi, dan integrasi sistem sebagai proses menggabungkan semua bagian menjadi satu kerja yang mulus. Menetapkan mekanisme evaluasi: validasi silang yang sesuai (k-fold, time‑series split) serta metrik performa yang relevan. Menentukan kandidat model mulai dari baseline sederhana (misalnya regresi linier, logistik) hingga model kompleks (misalnya XGBoost, LightGBM, neural network) sesuai kebutuhan.

- Penentuan platform cloud (AWS, GCP, Azure) dan skema jaringan.

- Penggunaan container (Docker) dan orkestrasi (Kubernetes).

- Pengaturan keamanan (IAM, VPC, firewall, secret management).

- Dokumentasi endpoint API, skema data, protokol komunikasi.

Implementasi pipeline otomatis (CI/CD) berarti setiap kali kode atau model diperbarui, sistem secara otomatis membangun, menguji, dan menempatkan versi terbaru tanpa campur tangan manusia. Contoh: Pada data pengenalan wajah dengan 10.000 fitur piksel, penggunaan PCA untuk mereduksi dimensi menjadi 200 fitur membantu menurunkan waktu komputasi dan meminimalkan overfitting, sehingga proses tuning lebih efisien. Proses ini mirip dengan mesin produksi yang secara otomatis menyiapkan produk baru setiap kali bahan baku diubah. Menentukan kandidat model mulai dari baseline sederhana (misalnya regresi linier, logistik) hingga model kompleks (misalnya XGBoost, LightGBM, neural network) sesuai kebutuhan. Cross‑validation yang sesuai (k‑fold, time‑series split) untuk penilaian yang andal; memilih metrik evaluasi (R², RMSE, AUC, F1) sesuai jenis tugas.

- Konfigurasi repo Git dengan branch strategy (dev, stage, prod).

- Pipeline build: linting kode, unit test, integration test.

- Build Docker image model dan data processor.

- Model validation: test prediksi, perbandingan MSE, confusion matrix.

- Data drift detection: menghitung statistik distribusi, alert threshold.

- Pemanfaatan hasil evaluasi untuk memilih model final dan merencanakan mitigasi risiko bila ditemukan bias atau performa buruk.

- Deployment ke environment stage, kemudian ke prod via blue‑green atau canary.

- Scheduled retraining: cron job atau event trigger berdasarkan jadwal atau deteksi drift.

Monitoring berarti memeriksa kinerja model secara terus‑menerus, misalnya dengan mengukur akurasi atau kecepatan respon. Mengapa penting: metrik yang tepat (mis. AUC, RMSE) mengukur kinerja sesuai tujuan bisnis, dan deteksi over/underfitting memastikan model tidak terlalu spesifik pada data latih. Jika kinerja menurun, kita melakukan retraining – proses melatih ulang model dengan data terbaru. Laporan disampaikan kepada stakeholder supaya semua pihak tahu status sistem. Cross‑validation yang sesuai (k‑fold, time‑series split) untuk penilaian yang andal; memilih metrik evaluasi (R², RMSE, AUC, F1) sesuai jenis tugas. Tuning hyperparameter dilakukan dengan grid search atau Bayesian search sambil mempertimbangkan biaya komputasi.

- Pengumpulan metrik: latensi inference, throughput, error rate, prediksi accuracy.

- Alat monitoring: Prometheus, Grafana, ELK stack, atau cloud monitoring services.

- Alerting: threshold berbasis SLA, anomaly detection.

- Log pencatatan: request/response, feature values, model version.

- Retraining workflow: trigger otomatis jika drift > threshold, atau manual by data scientist.

- Dashboard KPI: visualisasi performa model dan data pipeline.

- Laporan bulanan: ringkasan KPI, perbaikan yang diambil, rekomendasi.

Artefak utama adalah produk akhir yang sudah berjalan di server (aplikasi atau layanan), catatan operasional (panduan penggunaan dan pemeliharaan), sistem monitoring (dashboard atau alarm), dan laporan kinerja yang dapat dibagikan kepada pemangku kepentingan. Dokumentasikan alasan pemilihan model termasuk trade‑off interpretabilitas versus performa dan implikasi etis. Sebagai contoh: dalam klasifikasi penyakit dengan 200 variabel, teknik Recursive Feature Elimination (RFE) dipakai untuk memilih 20 fitur utama yang paling informatif, sehingga meningkatkan interpretabilitas dan mengurangi risiko overfitting. Tuning hyperparameter dilakukan dengan grid search atau Bayesian search sambil mempertimbangkan biaya komputasi.

- Artefak deploy: Docker images, helm charts, Terraform scripts, IAM role definitions.

- Dokumentasi operasional: runbook deployment, rollback, hotfix, scale up/down.

- Mekanisme monitoring: konfigurasi Prometheus scrape, Alertmanager, Grafana dashboards.

- Laporan performa: file CSV/JSON berisi metrik, PDF/Slide untuk stakeholder, CI/CD build logs.

Menyoroti metrik dan analisis spesifik untuk model akhir. Metrik yang dipilih harus mencerminkan tujuan operasional (mis. akurasi, AUC, MAE, latency-sensitive metrics). CRISP‑DM bersifat iteratif; temuan dari fase evaluasi atau deployment sering memicu kembali fase sebelumnya, menegaskan keterkaitan setiap tahap. Dokumentasikan alasan pemilihan model termasuk trade‑off interpretabilitas versus performa dan implikasi etis. Siklus iteratif ini memungkinkan mahasiswa untuk mengevaluasi dampak etis setiap kali fase dipicu ulang, sehingga proyek terukur, terdokumentasi, dan siap diintegrasikan ke lingkungan nyata, selaras dengan praktik rekayasa perangkat lunak yang baik. Mengapa penting: evaluasi bisnis memastikan model memberikan nilai tambah nyata sekaligus meminimalkan risiko kegagalan operasional di lingkungan produksi.

#### Etika data dan governance: bias, privasi, kebijakan penggunaan

\subsection{Etika Data dalam Siklus Hidup Proyek Data Science}

Menyoroti metrik dan analisis spesifik untuk model akhir. Analisis kualitatif subpopulasi untuk mengidentifikasi ketidakadilan.

Setelah memahami kerangka kerja CRISP‑DM, langkah berikutnya adalah mengintegrasikan prinsip etika data ke dalam setiap fase proyek. Metrik yang dipilih harus mencerminkan tujuan operasional (mis. akurasi, AUC, MAE, latency-sensitive metrics). Etika data tidak lagi dianggap sebagai modul terpisah, melainkan komponen inti dari perencanaan bisnis, pemahaman data, persiapan data, analisis, evaluasi, dan deployment. Pengujian sensitivitas terhadap perubahan data dan skenario edge‑case.

**Business Understanding** – tim harus menetapkan pemilik data dan penanggung jawab etika, serta menyiapkan kebijakan penggunaan data yang transparan.

**Data Understanding** – prosedur verifikasi kualitas data diimplementasikan, termasuk audit data untuk mendeteksi bias dan ketidaksesuaian privasi.

**Data Preparation** – verifikasi kualitas data dipertingkat dengan memeriksa representasi data yang adil dan menghilangkan atribut yang dapat memicu diskriminasi.

**Modeling** – peninjauan model secara iteratif dengan mempertimbangkan dampak sosial, serta pengujian keadilan model (bias‑mitigation).

**Evaluation** – selain metrik kinerja, evaluasi melibatkan penilaian dampak etis, seperti transparansi penjelasan dan audit ketidaksetaraan.

**Deployment** – rencana mitigasi dampak negatif disusun; kebijakan monitoring berkelanjutan diterapkan untuk memantau perilaku model di lingkungan produksi.

Tanggung jawab moral dan profesional mencakup semua langkah tersebut, dengan penekanan pada penerapan prosedur verifikasi kualitas data pada fase Data Understanding dan Data Preparation, serta penyusunan rencana mitigasi dampak negatif sebelum deployment.

Etika data, ketika dilarutkan di setiap tahapan, meminimalkan bias, melindungi privasi, mematuhi regulasi, memperkuat transparansi penggunaan data, dan meningkatkan tata kelola data yang efektif.

- Menetapkan pemilik data dan penanggung jawab etika di fase **Business Understanding**: misalnya, seorang analis bisnis ditunjuk sebagai *Data Ethics Champion* untuk menilai apakah tujuan bisnis memperlakukan semua pelanggan secara adil dan tidak diskriminatif. Analisis kualitatif subpopulasi untuk mengidentifikasi ketidakadilan.

- Pemanfaatan hasil evaluasi untuk memilih model final dan merencanakan mitigasi risiko bila ditemukan bias atau performa buruk.

- Menentukan standar privasi dan kepatuhan regulasi yang relevan (misalnya, GDPR atau UU ITE) sebelum memulai pengumpulan data.

- Menyusun kebijakan penggunaan data yang transparan dan memastikan akses audit bagi pihak terkait.

- Menerapkan prosedur verifikasi kualitas data pada fase **Data Understanding** dan **Data Preparation**: contoh, menggunakan tool audit metadata untuk memastikan tidak ada kolom sensitif yang disalahgunakan, serta memeriksa adanya outlier yang dapat memperkuat bias. Pengujian sensitivitas terhadap perubahan data dan skenario edge‑case.

- Melakukan cleansing data secara etis, seperti tidak menghapus data minoritas secara tidak proporsional, dan mendokumentasikan keputusan tersebut dalam catatan audit.

- Melakukan audit data untuk mendeteksi bias, kesalahan, dan pelanggaran privasi serta memastikan integritas dataset sebelum diproses.

Praktik-praktik ini mendukung mitigasi bias, perlindungan privasi, kepatuhan regulasi, transparansi penggunaan data, dan tata kelola data yang efektif.

Selain itu, penerapan kebijakan audit berkelanjutan dan pelaporan dampak sosial membantu organisasi mematuhi standar etika yang terus berkembang, menjaga reputasi, dan membangun kepercayaan dengan pemangku kepentingan.

\subsubsection{Mengenali dan Mengatasi Bias}

Bias dapat masuk melalui data tidak representatif, preprocessing yang menghilangkan kelompok tertentu, atau pemilihan model yang tidak sesuai. Sebagai contoh, dalam sistem penilaian kredit di Indonesia, data historis seringkali mengandung ketidakseimbangan antara nasabah pria dan wanita. Untuk mengidentifikasi dan menanggulangi bias, lakukan audit dataset: hitung distribusi atribut demografis, visualisasikan distribusi skor kredit per kelompok, dan hitung ukuran bias seperti statistical parity difference. Jika ditemukan ketidakseimbangan, tambahkan data sampel yang hilang (mis. menambah data nasabah wanita dengan skor kredit rendah) atau gunakan teknik re-sampling. Evaluasi model dengan metrik per subgroup, misalnya precision, recall, dan fairness metric seperti disparate impact (rasio rata‑rata skor pria terhadap wanita). Sertakan skrip Python reproducible yang memuat audit, re-sampling, dan evaluasi fairness, sehingga proses dapat direplikasi oleh rekan data scientist lain.

Untuk memberi konteks pada fungsi `model.predict` dan `model.fit`, berikut contoh bagaimana model tersebut dibuat dan dilatih menggunakan scikit‑learn:

```

from sklearn.model_selection import train_test_split

from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression

from sklearn.pipeline import Pipeline

# X: fitur, y: target

X = df.drop('target', axis=1)

y = df['target']

X_train, X_test, y_train, y_test = train_test_split(

X, y, stratify=y, test_size=0.2, random_state=42

)

pipe = Pipeline([

('scaler', StandardScaler()),

('clf', LogisticRegression(max_iter=1000))

])

# Melatih model

pipe.fit(X_train, y_train)

# Menggunakan model untuk prediksi

y_pred = pipe.predict(X_test)

```

Setelah model terlatih, evaluasi fairness dapat dilakukan seperti berikut:

```

from sklearn.metrics import classification_report

import numpy as np

# Hitung metrik per subgroup (misalnya berdasarkan gender)

subgroups = X_test['gender'].unique()

for sg in subgroups:

idx = X_test['gender'] == sg

report = classification_report(y_test[idx], y_pred[idx], output_dict=True)

print(f"Subgroup {sg}:", report)

```

Dengan contoh ini, pembaca dapat mengikuti setiap langkah mulai dari pembuatan data, pelatihan model, hingga evaluasi fairness yang spesifik per sub‑kelompok.

- Gunakan teknik sampling atau penambahan data (oversampling, stratified sampling) untuk memperbaiki representasi. Contohnya: di dataset churn pelanggan telekomunikasi, rasio pelanggan churn pada kelas 1:1, dan kelas 2:3. Terapkan *SMOTE* (Synthetic Minority Over-sampling Technique) untuk kelas minoritas atau lakukan *stratified_train_test_split* agar setiap subset mewakili proporsi asli.

```

# contoh penerapan SMOTE dengan imbalanced-learn

from imblearn.over_sampling import SMOTE

X_res, y_res = SMOTE(sampling_strategy='minority').fit_resample(X, y)

```

- Evaluasi model dengan metrik yang adil (mis. precision/recall per subgroup, disparate impact) serta uji sensitivitas. Misalnya, pada model prediksi penyakit diabetes, hitung recall bagi setiap sub‑kelompok usia (20‑40, 41‑60, >60) dan bandingkan rasio *fairness* (mis. ratio of recall_60plus / recall_20to40). Lakukan uji sensitivitas dengan menurunkan threshold score dan amati perubahan metrik fairness untuk memastikan model tidak terlalu mengandalkan satu fitur saja.

```

# menghitung recall per subgroup

from sklearn.metrics import recall_score

recall_20to40 = recall_score(y_true[ages_in_20_to_40], y_pred[ages_in_20_to_40])

recall_41to60  = recall_score(y_true[ages_in_41_to_60],  y_pred[ages_in_41_to_60])

recall_over60  = recall_score(y_true[ages_over_60],      y_pred[ages_over_60])

fairness_ratio = recall_over60 / recall_20to40

print(f'Fairness ratio (60+ / 20-40): {fairness_ratio}')

```

Skrip Python untuk eksplorasi ketidakseimbangan dan perhitungan metrik per-subgroup sebaiknya menjadi bagian dari pipeline reproducible. Contoh snippet:

```

# Eksplorasi ketidakseimbangan

import pandas as pd

import seaborn as sns

sns.countplot(data=df, x='target')

plt.title('Distribusi Target')

plt.show()

# Perhitungan fairness per subgroup

group = df['age_group']

for g in group.unique():

subset = df[df['age_group'] == g]

recall = recall_score(subset['true_label'], subset['pred_label'])

print(f'Recall {g}: {recall:.3f}')

```

```python

import pandas as pd

from sklearn.metrics import precision_recall_fscore_support

df = pd.read_csv('data.csv')

# hitung ketidakseimbangan kelas

class_counts = df['label'].value_counts()

# eksplorasi per subgroup

grouped = df.groupby('gender')['label'].value_counts(normalize=True).unstack()

# hitung metrik per subgroup

Baris berikut mem-iterasi setiap nilai unik pada kolom 'gender' dan melakukan pemrosesan subset data:

```

for g in df['gender'].unique():

```

Baris ini memisahkan data subset dengan gender tertentu ke variabel X_g, menghapus kolom 'label' untuk fitur input:

```

X_g = df[df['gender'] == g].drop('label', axis=1)

```

Baris ini mengambil label target untuk subset tersebut ke variabel y_g:

```

y_g = df[df['gender'] == g]['label']

```

# prediksi contoh placeholder

y_pred = model.predict(X_g)

precision, recall, f1, _ = precision_recall_fscore_support(y_g, y_pred, average='binary')

print(f'{g}: precision={precision:.3f}, recall={recall:.3f}, f1={f1:.3f}')

```

Script ini dapat dikelola dalam *Git* dan dijalankan ulang pada setiap pembaruan data.

\subsubsection{Privasi dan Kepatuhan Regulasi}

Contoh pelanggaran: pada tahun 2018, Cambridge Analytica mengumpulkan data milimeter dari jutaan pengguna Facebook tanpa persetujuan, memicu krisis privasi global. Di Indonesia, kasus pelanggaran data pada Bank Central Asia (BCA) pada 2020 menimbulkan kerugian finansial dan reputasi. Kisah‑kisah ini menekankan pentingnya mematuhi prinsip minimisasi data, anonymisasi/pseudonimisasi, serta enkripsi saat penyimpanan dan transmisi. <br></br>

Tim proyek harus memahami kebijakan lokal dan internasional, mencatat legal basis pengolahan, dan menyusun Data Protection Impact Assessment (DPIA) untuk proyek dengan risiko tinggi. Kebijakan transparan membangun kepercayaan: jelaskan tujuan pengumpulan data, lama retensi, pihak yang memiliki akses, serta mekanisme bagi individu untuk menolak atau mengoreksi penggunaan data mereka. Pada tingkat operasional, sediakan README dataset, kontrak data processing, dan log akses sebagai artefak proyek. Kebijakan Penggunaan Data yang Transparan dan Adil (subsubsection 73) menjadi bagian integral dari tata kelola data ini.

Perlindungan data pribadi dan kepatuhan regulasi harus dijaga melalui prinsip minimisasi data (collect only what is needed), anonymisasi/pseudonimisasi, dan enkripsi saat penyimpanan serta transmisi. Tim proyek wajib memahami kebijakan lokal dan internasional (mis. undang-undang perlindungan data), mencatat legal basis pengolahan data, serta menyusun Data Protection Impact Assessment (DPIA) untuk proyek dengan risiko tinggi. Kebijakan transparan membangun kepercayaan: jelaskan tujuan pengumpulan data, lama retensi, pihak yang mempunyai akses, serta mekanisme bagi individu untuk menolak atau mengoreksi penggunaan data mereka. Pada tingkat operasional, sediakan README dataset, kontrak data processing, dan log akses sebagai artefak proyek. Kebijakan Penggunaan Data yang Transparan dan Adil (subsubsection 73) menjadi bagian integral dari tata kelola data ini. <br></br>

Misalnya, proyek prediksi kredit di Bank XYZ menggunakan data sensitif; bila enkripsi tidak diterapkan, data terselundup dan identitas nasabah dicuri. Oleh karena itu, setiap transfer data harus dienkripsi end-to-end dan aksesnya dibatasi pada peran yang diperlukan saja.

Kebijakan Penggunaan Data yang Transparan dan Adil

Kebijakan penggunaan data yang transparan dan adil harus menjelaskan tujuan pengumpulan data, lama retensi, pihak yang memiliki akses, serta mekanisme bagi individu untuk menolak atau mengoreksi penggunaan data mereka. Pada tingkat operasional, sediakan README dataset, kontrak data processing, serta log akses sebagai artefak proyek. <br></br>

Sebagai contoh, dalam proyek analisis churn pelanggan, data pelanggan diungkapkan secara transparan kepada tim marketing dan data privacy officer, sehingga pelanggan dapat mengakses dan memverifikasi data pribadi mereka sebelum disimpan lebih lama dari 6 bulan.

Kebijakan ini menjadi landasan bagi semua proses pengolahan data.

Kebijakan penggunaan data yang transparan dan adil harus menjelaskan tujuan pengumpulan data, lama retensi, pihak yang memiliki akses, serta mekanisme bagi individu untuk menolak atau mengoreksi penggunaan data mereka. Pada tingkat operasional, sediakan README dataset, kontrak data processing, serta log akses sebagai artefak proyek. <br></br>

Contohnya, di platform streaming musik, data preferensi pengguna disimpan 7 tahun tanpa penjelasan; pelanggan mengeluh karena tidak tahu bagaimana data tersebut digunakan untuk rekomendasi. Kebijakan transparan yang jelas dapat mencegah ketidaksetujuan dan meningkatkan loyalitas.

\subsubsection{Dampak Sosial dan Tata Kelola Data}

Contoh: proyek AI untuk penegakan hukum di Jakarta, tanpa kontrol yang tepat, dapat memperkuat bias rasial terhadap komunitas tertentu, menimbulkan ketidakadilan sosial. Di sektor kesehatan, penggunaan data pasien tanpa persetujuan dapat mengakibatkan diskriminasi dalam penetapan prioritas perawatan. Oleh karena itu, setiap proyek data science harus menilai dampak sosial secara sistematis dan menerapkan prinsip keadilan, inklusi, dan akuntabilitas dalam tata kelola data.

* Contoh analisis dampak sosial:

**Otomatisasi industri manufaktur**: Penggantian pekerja manual dengan robot mengakibatkan penurunan lapangan kerja di sektor rendah, namun menciptakan permintaan untuk keahlian pemeliharaan dan pemrograman. Prinsip fairness yang digunakan untuk mengukur bias pada sistem kredit juga dapat diterapkan untuk menilai distribusi pekerjaan baru yang dihasilkan oleh otomatisasi, memastikan bahwa peningkatan kompetensi tidak menguntungkan hanya satu kelompok tertentu.

- **Algoritma rekrutmen**: Sistem yang memilih kandidat berdasarkan data historis dapat memperkuat bias gender atau ras, sehingga mengurangi akses bagi kelompok minoritas.

- **Kesehatan digital**: Penerapan model prediktif dalam diagnosis dapat mempercepat perawatan, tetapi juga dapat menimbulkan ketidakpastian jika data pelatihan tidak representatif.

* Praktik implementasi tata kelola data:

1. **Pembentukan dewan tata kelola** yang terdiri dari penanggung jawab data, perwakilan regulasi, dan stakeholder publik.

2. **Penunjukan data steward** untuk setiap domain data, bertugas memastikan integritas, kualitas, dan kepatuhan.

3. **Penyusunan kebijakan data** (misalnya, prinsip privasi, kebijakan akses, dan penggunaan data).

4. **Pembuatan katalog data** dengan metadata terstandarisasi, memudahkan pencarian dan pemantauan kepatuhan.

5. **Pengembangan dashboard kualitas data** (misalnya skor keakuratan, kelengkapan, konsistensi) yang diperbarui secara real‑time.

6. **Prosedur audit berkelanjutan** yang meliputi audit internal, audit eksternal, serta audit etika algoritma.

7. **Sistem umpan balik publik** melalui forum online, survei, dan mekanisme pelaporan transparan.

Dengan langkah‑langkah ini, organisasi dapat menilai dampak sosial secara komprehensif dan menjaga integritas data sepanjang siklus hidup proyek.

Evaluasi konsekuensi sosial harus meliputi analisis dampak otomatisasi terhadap lapangan kerja, perubahan pola pengambilan keputusan publik, serta potensi bias dalam algoritma. Untuk itu, integrasikan kerangka tata kelola data yang mencakup kebijakan, peran, tanggung jawab, standar kualitas, serta prosedur audit berkelanjutan. Kerangka ini memfasilitasi keamanan, akuntabilitas, dan kepatuhan etis sepanjang siklus hidup proyek. Sertakan mekanisme konsultasi publik dan feedback loop sehingga keputusan berbasis data dapat ditinjau secara transparan.

Berikut contoh kode Python yang memeriksa ketidakseimbangan kelas dan menghitung metrik subkelompok. Penjelasan singkat untuk setiap barisnya:

- **Baris pertama** menghitung distribusi kelas secara keseluruhan, sehingga kita dapat mengidentifikasi ketidakseimbangan dasar sebelum melakukan pembagian subkelompok.

- **Baris kedua** menghitung jumlah setiap kelas dalam setiap subkelompok (mis. gender), sehingga kita dapat menilai apakah ketidakseimbangan bersifat relatif terhadap subkelompok tertentu.

- **Baris ketiga** menghitung ukuran subkelompok, penting untuk menyesuaikan metode pembobotan atau resampling yang akan diterapkan.

Kegunaan: Metode ini memungkinkan peneliti menilai apakah model dapat memperlakukan semua subkelompok secara adil, serta menyesuaikan strategi mitigasi bias sebelum melatih model akhir.

**Contoh implementasi praktis:**

1. **Penyusunan kebijakan data**: Tentukan tujuan, batasan, dan prinsip etika (misalnya, prinsip “data minimization” dan “fairness”).

2. **Pembentukan dewan tata kelola**: Anggota terdiri dari data steward, perwakilan regulator, dan perwakilan masyarakat. Dewan bertanggung jawab menetapkan standar kualitas dan melakukan review keputusan algoritma.

3. **Standar kualitas data**: Tetapkan metrik (misalnya, skor kelengkapan 90%, akurasi 95%) dan gunakan dashboard monitoring untuk memantau secara real‑time.

4. **Audit berkelanjutan**: Lakukan audit rutin terhadap proses data collection, storage, dan pemrosesan, serta audit algoritma untuk mendeteksi bias.

5. **Prosedur eskalasi**: Buat jalur eskalasi bagi temuan audit yang signifikan, sehingga dapat segera direspons.

6. **Konsultasi publik**: Adakan sesi terbuka (online/offline) dan publikasi laporan audit, memungkinkan pemangku kepentingan memberikan masukan.

7. **Feedback loop**: Integrasikan mekanisme umpan balik otomatis (misalnya, modul pengumpulan feedback dalam aplikasi) yang mendorong perbaikan berkelanjutan.

Dengan menggabungkan contoh konkret dan langkah implementasi, kerangka tata kelola data menjadi lebih terarah, transparan, dan responsif terhadap kebutuhan sosial.

Ringkasnya, integrasi prinsip etika, privasi, dan tata kelola dalam praktik teknik data menjadi fondasi solusi data science yang bertanggung jawab. Prinsip etika menuntun keputusan moral; privasi melindungi data pribadi dan hak subjek; tata kelola menetapkan kebijakan, prosedur, dan kepatuhan. Bab berikutnya akan menampilkan contoh checklist etika serta potongan kode Python—seperti fungsi audit bias dan skrip dokumentasi dataset—yang bisa langsung Anda adaptasi ke proyek Anda.

#### Studi kasus end-to-end: definisi masalah hingga presentasi hasil

Sebagai kelanjutan dari pembahasan prinsip etika, privasi, dan tata kelola, kita akan melihat contoh konkret implementasinya dalam studi kasus end-to-end.

\section{Gambaran Menyeluruh Proyek Data Science: Studi Kasus End-to-End}

Untuk mengikat prinsip etika dan tata kelola data yang telah dibahas sebelumnya ke praktik nyata, bagian ini menyajikan kerangka kerja end-to-end proyek data science melalui pendekatan studi kasus. Tujuan utama adalah memberikan panduan yang sistematis mulai dari pemahaman konteks bisnis hingga komunikasi hasil sehingga mahasiswa dapat menerapkan langkah-langkah ini dalam proyek nyata.

\subsection{Memahami Konteks Bisnis dan Mendefinisikan Masalah}

Pada konteks studi kasus end-to-end, langkah pertama adalah memformulasikan masalah secara eksplisit: apa tujuan organisasi, metrik keberhasilan apa yang relevan, dan batasan apa yang ada (waktu, anggaran, kepatuhan regulasi). Proses ini meliputi:

\subsection{Eksplorasi Data Awal (Exploratory Data Analysis)}

Berbeda dengan Data Understanding, EDA menitikberatkan pada visualisasi dan statistik deskriptif untuk mengidentifikasi pola serta hubungan antar variabel.

Eksplorasi Data Awal (EDA) bertujuan untuk mengungkap pola, distribusi, dan hubungan antar variabel sebelum memulai proses modeling. Pada studi kredit ini, EDA membantu mengidentifikasi potensi bias yang dapat mempengaruhi skor kredit secara tidak adil. Berikut langkah praktis yang dapat diikuti:

```python

import pandas as pd

import seaborn as sns

import matplotlib.pyplot as plt

df = pd.read_csv('credit_data.csv')

# Statistik deskriptif

print(df.describe())

# Distribusi skor kredit per gender

sns.histplot(data=df, x='score', hue='gender', kde=True)

plt.title('Distribusi Skor Kredit per Gender')

plt.show()

```

Kode di atas memberikan gambaran awal tentang perbedaan skor kredit antara pria dan wanita, memetakan area potensial bias sebelum memulai feature engineering dan model building.

Pada bagian ini, kita meninjau proses pembersihan dan transformasi data yang spesifik untuk eksperimen ini, berfokus pada langkah‑langkah yang sama dengan yang dijelaskan di fase “Data Preparation” dalam kerangka kerja CRISP‑DM.

Inventarisasi sumber data dan atributnya penting untuk memastikan bahwa data yang digunakan mencakup semua variabel relevan dan dapat dipertanggungjawabkan. Berikut contoh skrip Python untuk memeriksa struktur dataset kredit:

```python

# Daftar kolom dan tipe data

print(df.dtypes)

# Hitung nilai hilang per kolom

print(df.isnull().sum())

# Frekuensi setiap gender

print(df['gender'].value_counts())

```

Output ini memberi gambaran lengkap tentang komposisi data, ketidakseimbangan demografis, serta area yang memerlukan pemrosesan lebih lanjut dalam analisis selanjutnya.

Deteksi outlier merupakan bagian krusial dalam EDA, karena outlier dapat memperparah bias jika tidak ditangani. Berikut contoh visualisasi boxplot per gender:

```python

# Boxplot untuk mendeteksi outlier per gender

sns.boxplot(x='gender', y='score', data=df)

plt.title('Outlier Skor Kredit per Gender')

plt.show()

```

Dengan memeriksa outlier per kelompok, kita dapat memastikan bahwa model tidak belajar dari nilai ekstrem yang tidak representatif, sehingga memperkuat fairness model.

Analisis korelasi sederhana membantu mengidentifikasi kandidat fitur dan multikolinearitas yang dapat memengaruhi interpretasi model kredit. Contoh implementasi:

```python

corr = df.corr()

sns.heatmap(corr, annot=True)

plt.title('Matriks Korelasi')

plt.show()

```

Korelasi antar fitur dan skor kredit dapat menunjukkan variabel mana yang berpotensi menyebabkan bias jika tidak diolah dengan benar, sehingga memandu proses seleksi fitur selanjutnya.

Catat temuan eksplorasi secara terstruktur: asumsi yang dapat diuji, potensi bias sumber data, serta kebutuhan anonymisasi atau agregasi untuk kepatuhan privasi. Berikut contoh penyimpanan catatan:

```python

notes = {

'bias_detected': True,

'gender_imbalance': df['gender'].value_counts(normalize=True).to_dict(),

'outlier_summary': df.boxplot(column='score', by='gender')

}

import json

with open('eda_notes.json', 'w') as f:

json.dump(notes, f, indent=2)

```

Dokumentasi ini memudahkan replikasi dan audit ulang proses identifikasi bias, sekaligus menyediakan referensi bagi langkah selanjutnya dalam pipeline credit scoring.

Setelah tahap EDA, kita masuk ke tahap pembersihan dan transformasi data. Berikut contoh pembersihan:

```python

# Menghapus baris dengan missing pada fitur kritis

df_clean = df.dropna(subset=['score', 'income'])

# Normalisasi fitur

from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

df_clean[['income', 'age']] = scaler.fit_transform(df_clean[['income', 'age']])

```

Pembersihan ini menyeimbangkan distribusi fitur sehingga tidak memperkuat bias yang sudah ada.

- Pembersihan data (menghapus outlier, menangani missing values)

- Transformasi fitur (normalisasi, encoding)

- Pemilihan subset fitur.

Langkah‑langkah ini dirancang agar data siap untuk pelatihan model, menambahkan kedalaman pada konsep yang telah dibahas di bagian sebelumnya. Dengan data yang kini telah dipersiapkan, langkah berikutnya adalah memilih dan melatih model yang tepat.

Penanganan nilai hilang menggunakan strategi yang terdokumentasi (misalnya imputasi berbasis domain, penghapusan, atau segmentasi). Contoh imputasi berbasis median per gender:

```python

# Imputasi nilai hilang berdasarkan median per gender

df['income'] = df.groupby('gender')['income'].transform(lambda x: x.fillna(x.median()))

```

Metode ini menghindari bias yang dapat muncul jika nilai hilang diimputasi secara global tanpa memperhatikan per kelompok.

- Normalisasi atau standardisasi fitur numerik, encoding fitur kategorikal, serta rekayasa fitur tambahan yang relevan dengan masalah.

- Sertakan pipeline preprocessing yang dapat direplikasi (mis. menggunakan scikit-learn Pipeline di Python) dan versioning dataset untuk audit.

- Pembagian data menjadi set pelatihan, validasi, dan tes dengan menjaga integritas temporal/spasial untuk mencegah kebocoran data.

\subsection{Pemilihan dan Pelatihan Model}

Bagian ini secara khusus membahas kriteria pemilihan algoritme dan praktik pelatihan yang langsung memengaruhi kinerja dan kesiapan operasional model. Untuk menghindari pengulangan, topik lain seperti pembersihan data, rekayasa fitur, dan pipeline pra-pemrosesan dibahas secara terpisah; fokus di sini adalah pada keputusan algoritmis, strategi pelatihan, dan aspek yang berkaitan dengan penyebaran dan pemeliharaan model.

Setelah data siap, fase berikutnya adalah memilih model yang paling sesuai. Proses ini menilai karakter tugas (regresi, klasifikasi, ranking), ukuran dan distribusi dataset, serta batasan operasional. Fokus utama di sini adalah menetapkan strategi pelatihan tanpa mengulang detail pra‑pemrosesan atau rekayasa fitur.

- Menetapkan kriteria pemilihan: jenis masalah, kompleksitas data, kecepatan inferensi, dan kebutuhan interpretabilitas.

- Menentukan alur pelatihan: baseline sederhana, iterasi model, dan pemilihan hiperparameter.

- Menetapkan mekanisme evaluasi: validasi silang yang sesuai (k-fold, time‑series split) dan metrik performa yang relevan.

Pemilihan model sebaiknya berlandaskan pada karakter tugas (mis. regresi, klasifikasi, ranking), sifat data, dan batasan operasional. Berikut langkah praktis yang berfokus pada pemilihan dan pelatihan tanpa mengulang rincian pra-pemrosesan atau rekayasa fitur:

Dengan demikian, semua langkah pelatihan telah diselesaikan dan model siap untuk fase evaluasi berikutnya.

- Tentukan tujuan bisnis dan metrik evaluasi yang relevan. Metrik yang dipilih harus mencerminkan tujuan operasional (mis. akurasi, AUC, MAP, latency-sensitive metrics).

- Identifikasi kendala operasional: batasan latensi, throughput, memori, biaya inferensi, dan kebutuhan interpretabilitas atau kepatuhan.

- Shortlist kandidat algoritme berdasarkan tugas dan kendala: model sederhana (linear, logistic) untuk baseline cepat dan interpretabilitas; tree-based (Random Forest, Gradient Boosting) untuk tabular; neural networks untuk data besar atau fitur kompleks; algoritme khusus untuk ranking atau time-series bila diperlukan.

- Bangun baseline sederhana terlebih dahulu untuk menetapkan tolok ukur praktis sebelum melanjutkan ke model yang lebih kompleks.

- Rancang strategi pembagian data yang sesuai: train/validation/test, cross-validation, atau skema temporal untuk data deret waktu; pastikan tidak ada kebocoran data.

- Rencanakan prosedur tuning hyperparameter: pilih metode (grid, random, Bayesian), ruang pencarian, dan metrik validasi; gunakan early stopping dan regularisasi untuk menghindari overfitting.

- Perhatikan detail pelatihan yang memengaruhi reproduktibilitas: seed random, logging eksperimen, versi paket, checkpointing, dan pipeline pelatihan yang terdokumentasi (misalnya, menggunakan seed 42, log dengan MLflow, menyimpan checkpoint setiap 5 epoch).

- Evaluasi mendalam setelah pelatihan: analisis kesalahan, distribusi kesalahan menurut segmen data, uji robustnes dan fairness, serta validasi cross-domain jika relevan (contoh: menganalisis kesalahan pada segmen usia 18‑25 dan menguji fairness antara gender).

- Siapkan langkah optimasi untuk deployment: quantization, pruning, model distillation, atau konversi format untuk inference cepat; ukur performa di lingkungan produksi yang menyerupai kondisi nyata (misalnya, mengaplikasikan quantization INT8 pada model LightGBM dan mengukur latensi di edge device).

- Rencanakan monitoring dan siklus pemeliharaan: metrik performa di produksi, deteksi drift, kebijakan retraining, dan mekanisme rollback.

Langkah-langkah di atas menekankan keputusan praktis pada pemilihan dan pelatihan model—seperti trade-off kompleksitas vs. interpretabilitas, strategi tuning, dan kesiapan operasional—sementara aspek pra-pemrosesan dan rekayasa fitur tetap menjadi domain yang terpisah dan saling melengkapi proses ini.

- Menentukan kandidat model mulai dari baseline sederhana (mis. regresi linier, logistik) hingga model kompleks (mis. XGBoost, LightGBM, neural network) sesuai kebutuhan (misalnya, untuk prediksi retensi pelanggan, regresi logistik menjadi baseline; kemudian XGBoost diuji untuk peningkatan akurasi).

- Cross‑validation yang sesuai (k‑fold, time‑series split) untuk penilaian yang andal; memilih metrik evaluasi (R², RMSE, AUC, F1) sesuai jenis tugas (contoh: menggunakan 5‑fold k‑fold karena data tidak teratur, dan memilih AUC untuk tugas klasifikasi churn).

- tuning hyperparameter dengan grid atau Bayesian search sambil mempertimbangkan biaya komputasi (misalnya, grid search pada 3 nilai learning rate dan 2 depth untuk XGBoost, kemudian Bayesian search jika resource terbatas).

- Dokumentasikan alasan pemilihan model termasuk trade-off interpretabilitas versus performa dan implikasi etis saat model akan memengaruhi keputusan manusia (contoh: memilih regresi logistik karena interpretabilitas bagi tim marketing, walau performa sedikit lebih rendah).

Selanjutnya, kita akan mengevaluasi kinerja model sebagaimana didiskusikan sebelumnya.

\subsection{Evaluasi Kinerja Model}

Bagian ini memfokuskan pada evaluasi performa model akhir yang telah dipilih, meliputi metrik teknis dan analisis subpopulasi. Konsep evaluasi secara umum telah dibahas pada bagian sebelumnya (47–50).

Berbeda dengan evaluasi umum yang telah dibahas di bagian sebelumnya, evaluasi model berikut ini menyoroti metrik dan analisis spesifik untuk model akhir. Evaluation model mencakup pemilihan metrik yang mencerminkan dampak bisnis dan karakter kesalahan, penggunaan metrik berbeda untuk aspek berbeda (mis. precision‑recall untuk class imbalance, MAE/MSE untuk regresi), analisis kualitatif subpopulasi untuk mengidentifikasi ketidakadilan, pengujian sensitivitas terhadap perubahan data dan skenario edge‑case, serta pemanfaatan hasil evaluasi untuk memilih model final dan merencanakan mitigasi risiko bila ditemukan bias atau performa buruk pada subgrup tertentu.

\subsection{Interpretasi Temuan Model}

Bagian ini memfokuskan pada cara mengoperasionalkan hasil interpretasi—mengubah temuan teknis menjadi keputusan, dokumentasi, dan mekanisme tata kelola yang siap digunakan oleh pemangku kepentingan.

Berikutnya, kita mengidentifikasi metode evaluasi yang digunakan untuk menilai temuan model. Metode evaluasi meliputi:

- **Akurasi** (persentase prediksi benar)

- **Precision** (ketepatan prediksi positif)

- **Recall** (sensitivitas atau coverage prediksi positif)

- **F1‑Score** (harmonik rata‑rata antara precision dan recall)

- **Confusion Matrix** (menampilkan distribusi TP, FP, TN, FN)

- **ROC‑AUC** (mengukur trade‑off antara true‑positive dan false‑positive rate)

Data model dibagi 80 % pelatihan dan 20 % validasi, dengan cross‑validation 5‑fold pada set pelatihan untuk menguji kestabilan. Hasil evaluasi disajikan dalam tabel per kelas serta grafik ROC untuk memudahkan pemangku kepentingan menilai kinerja model dalam konteks bisnis spesifik.

\subsection{Interpretasi Temuan Model}

Dengan metode evaluasi yang telah diidentifikasi, kita selanjutnya menggunakan beberapa metode explainability secara komplementer (mis. feature importance, SHAP, LIME) untuk mengungkap pola pada tingkat global dan lokal; bandingkan hasilnya untuk mengecek konsistensi. Selanjutnya, kita mengoperasionalkan hasil interpretasi—mengubah temuan teknis menjadi keputusan, dokumentasi, dan mekanisme tata kelola.

- Berdasarkan definisi masalah studi kasus, gunakan beberapa metode explainability secara komplementer (mis. feature importance, SHAP, LIME) untuk mengungkap pola pada tingkat global dan lokal; bandingkan hasilnya untuk mengecek konsistensi. Sertakan visualisasi dan contoh kasus nyata agar temuan mudah dipahami oleh non-teknis.

- Hubungkan fitur penting dengan hipotesis domain serta kebutuhan solusi yang diangkat dalam definisi masalah studi kasus, dan terjemahkan setiap pengaruh utama ke rekomendasi tindakan konkret (mis. prioritas intervensi, perubahan proses bisnis, atau aturan pengambilan keputusan), lengkap dengan estimasi dampak dan langkah implementasi. Metode evaluasi meliputi: 1. Akurasi (persentase prediksi benar).

- Dokumentasikan keterbatasan model secara spesifik (mis. sumber bias, ketidakpastian pada segmen data tertentu, asumsi yang dilanggar) dan identifikasi kebutuhan data tambahan atau eksperimen lanjutan, serta rancangan singkat eksperimennya, semua terkait dengan tujuan yang ditetapkan dalam definisi masalah studi kasus. 1. Precision (ketepatan prediksi positif)

Interpretasi yang terdokumentasi dengan baik, berlandaskan definisi masalah studi kasus, meningkatkan akseptabilitas dan mempermudah perancangan kebijakan mitigasi dampak sosial, penetapan batas penggunaan, serta mekanisme pemantauan dan respons setelah model dideploy. Metode evaluasi meliputi: 1. Recall (sensitivitas atau coverage prediksi positif).

Selanjutnya, hasil interpretasi ini dapat disajikan melalui komunikasi hasil dan implementasi. Metode evaluasi meliputi: 1. F1‑Score (harmonik rata‑rata antara precision dan recall).

\subsection{Komunikasi Hasil dan Implementasi}

Temuan studi kasus akan dipresentasikan sesuai kebutuhan, dengan detail teknis bagi tim teknis dan ringkasan bisnis bagi eksekutif.

Langkah akhir berfokus pada penyampaian temuan kepada pemangku kepentingan non-teknis serta perencanaan integrasi solusi dalam konteks bisnis. Sementara fase Deployment menitikberatkan pada konfigurasi teknis, pengujian, dan deployment sistem, bagian ini menekankan komunikasi, penyesuaian strategi, pelatihan pengguna, serta manajemen perubahan agar solusi dapat diadopsi secara efektif. Temuan studi kasus akan dipresentasikan sesuai kebutuhan, dengan detail teknis bagi tim teknis dan ringkasan bisnis bagi eksekutif. Metode evaluasi meliputi: 1. Confusion Matrix (menampilkan distribusi TP, FP, TN, FN)

- Buat ringkasan eksekutif yang menyoroti hasil utama, rekomendasi tindakan, risiko, dampak bisnis, dan keputusan yang diperlukan, disajikan tanpa terminologi teknis agar mudah dipahami oleh pengambil keputusan. Metode evaluasi meliputi: 1. Akurasi (persentase prediksi benar). 2. ROC‑AUC (mengukur trade‑off antara true‑positive dan false‑positive rate).

- Sajikan temuan studi kasus dengan format berbeda: presentasi teknis untuk tim teknis dan ringkasan visual bagi eksekutif bisnis.

- Susun dashboard atau laporan interaktif untuk pemangku kepentingan yang menampilkan KPI bisnis utama, tren performa, status integrasi, dan kontak penanggung jawab—dashboard ini mendukung pemantauan pasca‑implementasi pada tingkat keputusan, bukan konfigurasi teknis.

- Dashboard tersebut akan disesuaikan untuk menampilkan detail teknis kepada tim teknis dan visualisasi ringkas kepada eksekutif bisnis.

Rencana implementasi (tingkat perencanaan) harus mencakup strategi pemeliharaan, metrik performa yang akan dipantau, jadwal pembaruan, pemilik tugas, dan prosedur rollback; detail teknis pelaksanaan dan konfigurasi dicatat dalam dokumen implementasi terpisah. Rencana implementasi harus mencakup langkah untuk mengoperasionalkan hasil interpretasi—mengubah temuan teknis menjadi keputusan, dokumentasi, dan mekanisme tata kelola. Langkah tambahan: Sertakan visualisasi dan contoh kasus nyata agar temuan mudah dipahami oleh non-teknis. Bandingkan hasilnya untuk mengecek konsistensi dianggap sebagai langkah terpisah yang harus dilakukan setelah mengoperasionalkan hasil interpretasi.

- Rencana ini akan disajikan dalam format yang berbeda kepada tim teknis dan eksekutif bisnis, dengan fokus pada strategi dan hasil bagi yang terakhir.

Dokumentasi lengkap—termasuk ringkasan non-teknis untuk pemangku kepentingan serta dokumentasi teknis seperti pipeline, skrip pelatihan, metrik versi, dan catatan etika—menjamin reproduktibilitas, akuntabilitas, dan keterlacakan keputusan, lengkap dengan estimasi dampak dan langkah implementasi. Hubungkan fitur penting dengan hipotesis domain serta kebutuhan solusi yang diangkat dalam definisi masalah studi kasus. Terjemahkan setiap pengaruh utama ke rekomendasi tindakan konkret (mis. prioritas intervensi, perubahan proses bisnis, atau aturan pengambilan keputusan). Sajikan temuan studi kasus dalam dua format—presentasi teknis untuk tim teknis dan ringkasan visual bagi eksekutif bisnis—untuk memastikan setiap pemangku kepentingan menerima informasi sesuai kebutuhan mereka.

- Ringkasan ini akan disajikan secara berbeda kepada tim teknis dan eksekutif bisnis, menekankan aspek teknis bagi satu pihak dan nilai bisnis bagi pihak lain.

\subsection{Ringkasan dan Panduan Praktis}

identifikasi kebutuhan data tambahan atau eksperimen lanjutan, serta rancangan singkat eksperimennya, semua terkait dengan tujuan yang ditetapkan dalam definisi masalah studi kasus. Dashboard tersebut akan disesuaikan untuk menampilkan detail teknis kepada tim teknis, sementara eksekutif bisnis hanya melihat visualisasi ringkas, sehingga masing-masing pihak dapat mengakses informasi yang relevan sesuai kebutuhan mereka.

Ringkasan non-teknis untuk pemangku kepentingan serta dokumentasi teknis seperti pipeline, skrip pelatihan, metrik versi, dan catatan etika. Ringkasan dan Panduan Praktis: Dalam studi kasus end‑to‑end ini, permasalahan utama adalah data tidak terstruktur—misalnya teks bebas, gambar, dan log—serta bias yang timbul karena metode pengumpulan yang tidak konsisten dan heterogenitas sumber. Solusi yang diterapkan menitikberatkan pada tahap preprocessing yang ketat, pemilihan model yang tepat, dan evaluasi metrik yang transparan, dilaksanakan melalui pipeline CRISP‑DM yang menekankan sifat iteratif dan saling terkait antara fase‑fase analisis. Keputusan awal mengenai tujuan bisnis menetapkan metrik evaluasi yang relevan, sehingga pemilihan data dan model dapat diselaraskan dengan sasaran bisnis. Mahasiswa diharapkan mengikuti urutan ini secara disiplin, menjaga dokumentasi, dan tetap memperhatikan aspek etika—seperti keadilan, transparansi, dan bias—serta tata kelola data—misalnya kebijakan akses, audit, dan kepatuhan—pada setiap langkah. Hubungkan fitur penting dengan hipotesis domain serta kebutuhan solusi yang diangkat dalam definisi masalah studi kasus. Terjemahkan setiap pengaruh utama ke rekomendasi tindakan konkret (mis. prioritas intervensi, perubahan proses bisnis, atau aturan pengambilan keputusan), lengkap dengan estimasi dampak dan langkah implementasi. Interpretasi yang terdokumentasi dengan baik, berlandaskan definisi masalah studi kasus, meningkatkan akseptabilitas dan mempermudah perancangan kebijakan mitigasi dampak sosial. Penetapan batas penggunaan, serta mekanisme pemantauan dan respons setelah model dideploy, harus diatur. Rencana ini akan disajikan dalam format yang berbeda kepada tim teknis dan eksekutif bisnis, dengan fokus pada strategi dan hasil bagi yang terakhir.

### Persiapan Lingkungan Pengembangan dan Kolaborasi

Ringkasan non-teknis untuk pemangku kepentingan serta dokumentasi teknis seperti pipeline, skrip pelatihan, metrik versi, dan catatan etika. Setelah menyoroti **Pentingnya Tahap Evaluasi dan Etika dalam CRISP‑DM pada Studi Kasus Sebelumnya**, kita beralih ke aspek fondasi teknis proyek data science. Setiap proyek data science dimulai dari ide, namun transformasi ide tersebut menjadi output konkret memerlukan fondasi teknis solid. Organisasi lingkungan pengembangan yang rapi menjadi pilar utama dalam menjaga efisiensi, konsistensi, serta reproduktivitas setiap fase analisis. Ketiadaan persiapan yang memadai dapat menimbulkan hambatan kompatibilitas perangkat lunak, kesulitan kolaborasi, serta ketidakpastian dalam hasil akhir. identifikasi kebutuhan data tambahan atau eksperimen lanjutan, serta rancangan singkat eksperimennya, semua terkait dengan tujuan yang ditetapkan dalam definisi masalah studi kasus. Ringkasan ini disajikan secara berbeda: bagi tim teknis, fokus pada aspek teknis dan detail implementasi; bagi eksekutif bisnis, menyoroti nilai bisnis dan hasil strategis.

Setelah membahas fondasi teknis yang penting, selanjutnya kita menyoroti persiapan lingkungan pengembangan. Persiapan lingkungan pengembangan merupakan langkah awal yang menentukan kelancaran fase eksplorasi, eksperimen, dan reproduksibilitas proyek. Lingkungan yang terstruktur meminimalkan konflik dependensi, mempercepat onboarding anggota tim baru, dan memastikan hasil eksperimen dapat direplikasi di berbagai mesin. Interpretasi yang terdokumentasi dengan baik, berlandaskan definisi masalah studi kasus, meningkatkan akseptabilitas dan mempermudah perancangan kebijakan mitigasi dampak sosial. Penetapan batas penggunaan, serta mekanisme pemantauan dan respons setelah model dideploy, harus diatur.

Berikut langkah-langkah praktis untuk menyiapkan lingkungan pengembangan Python dalam proyek data science: Mulailah dengan instalasi Python yang sesuai, kemudian atur manajemen dependensi menggunakan `virtualenv` atau `conda` agar tiap proyek terisolasi. Selanjutnya, manfaatkan Jupyter Notebook sebagai platform interaktif, dan integrasikan notebook tersebut ke dalam workflow pengembangan Python. Akhirnya, lakukan kontrol versi dengan Git serta hosting repositori di GitHub untuk memfasilitasi kolaborasi tim dan reproduksi hasil analisis.

\section{Persiapan Lingkungan Pengembangan untuk Proyek Data Science}

#### Lingkungan pengembangan: Python, virtualenv/conda

\section{Persiapan Lingkungan Pengembangan untuk Proyek Data Science}

lakukan kontrol versi dengan Git dan hosting repositori di GitHub untuk memfasilitasi kolaborasi tim dan reproduksi hasil analisis. Hal ini memungkinkan setiap anggota melakukan pull request, review kode, serta mereproduksi hasil analisis secara konsisten. Atur manajemen dependensi menggunakan virtualenv atau conda agar tiap proyek terisolasi. Manfaatkan Jupyter Notebook sebagai platform interaktif, dan integrasikan notebook tersebut ke dalam workflow pengembangan Python.

Dalam praktiknya, mengatur lingkungan dengan baik sangat memengaruhi stabilitas dan kolaborasi tim. Menggunakan virtual environments seperti virtualenv atau conda memungkinkan setiap anggota proyek memiliki dependensi yang konsisten, mirip dengan mengemas bahan makanan berbeda dalam kotak yang terpisah agar tidak tercampur ketika dimasak.

Setiap proyek data science bermula dari ide, tetapi untuk mengubah ide menjadi keluaran yang dapat diandalkan diperlukan fondasi teknis yang kuat. Menata lingkungan pengembangan secara rapi menjadi kunci untuk menjaga efisiensi kerja, konsistensi kode, dan kemampuan reproduksi hasil eksperimen. Tanpa persiapan yang memadai, tim rentan menghadapi masalah kompatibilitas dependensi, hambatan kolaborasi, serta ketidakpastian ketika mencoba mereplikasi atau mengulang eksperimen di mesin lain.

Untuk praktiknya, langkah-langkah dasar meliputi instalasi versi Python yang sesuai; pengelolaan dependensi dan isolasi proyek menggunakan `virtualenv` atau `conda`; pemanfaatan Jupyter Notebook sebagai lingkungan interaktif yang kemudian diintegrasikan ke dalam alur kerja pengembangan; serta penerapan kontrol versi dengan Git dan hosting repositori di GitHub untuk memudahkan kolaborasi tim dan pelacakan perubahan. Lingkungan yang tersusun dengan baik juga mempercepat proses onboarding anggota baru dan meminimalkan konflik dependensi sehingga hasil eksperimen lebih mudah direplikasi di berbagai lingkungan.

\subsection{Fondasi Teknis Proyek Data Science}

Penggunaan lingkungan virtual menghindari konflik versi paket yang sering terjadi ketika dua proyek berbeda memerlukan versi berbeda dari library yang sama.

Berikutnya, kita akan membahas kebutuhan perangkat lunak dasar yang diperlukan dalam proyek data science.

lakukan kontrol versi dengan Git dan hosting repositori di GitHub untuk memfasilitasi kolaborasi tim dan reproduksi hasil analisis. Pengelolaan dependensi dan isolasi proyek menggunakan virtualenv atau conda. Untuk praktik Data Science berbasis Python diperlukan komponen perangkat lunak minimum: Manfaatkan Jupyter Notebook sebagai platform interaktif, dan integrasikan notebook tersebut ke dalam workflow pengembangan Python.

Hal ini memungkinkan reprodusibilitas eksperimen, sehingga hasil analisis dapat diperbarui atau diverifikasi tanpa mengganggu proyek lain.

- **Interpreter Python**

- **Manajer paket** (pip, conda)

- **Editor atau IDE** (VS Code, PyCharm, Jupyter Notebook/JupyterLab)

Python dipilih karena ekosistemnya yang luas—pustaka seperti *pandas*, *NumPy*, *matplotlib*, dan *scikit‑learn* menyediakan fondasi untuk pemrosesan data, analisis numerik, visualisasi, dan pembelajaran mesin. Alat bantu seperti Jupyter Notebook atau JupyterLab sering digunakan untuk eksperimen interaktif dan dokumentasi analisis.

Dengan pemahaman komponen dasar di atas, langkah berikutnya adalah memilih serta menginstal Python secara tepat, meminimalkan risiko konflik lingkungan yang sering muncul ketika paket terinstal secara global.

Proses instalasi yang benar meminimalkan risiko konflik lingkungan yang sering muncul ketika paket terinstal secara global.

\subsection{Memilih dan Menginstal Python}

Pemilihan versi Python harus mempertimbangkan kompatibilitas pustaka yang digunakan. Untuk proyek baru direkomendasikan menggunakan versi stabil terbaru dalam seri minor yang umum dipakai di komunitas. Unduh installer dari situs resmi Python dan ikuti langkah instalasi; pada sistem operasi desktop pastikan opsi “Add Python X.X to PATH” diaktifkan agar eksekusi dari command line lebih mudah. Proses instalasi yang benar mengurangi risiko konflik lingkungan yang sering muncul saat paket diinstal secara global.

Dengan menginstal paket dalam lingkungan terisolasi, Anda dapat menguji kode Anda di atas versi pustaka tertentu tanpa mempengaruhi proyek lain, sehingga setiap kolaborator dapat bekerja pada versi yang sama tanpa kesalahan “dependency hell”.

\subsection{Manajemen Dependensi: virtualenv dan conda}

Berbeda dengan instalasi global, virtualenv dan conda memisahkan semua paket ke dalam direktori khusus, sehingga tidak ada tumpang tindih versi yang mengacaukan sistem.

Manajemen dependensi merupakan dasar bagi isolasi proyek.

Analoginya seperti menyimpan resep masakan dalam buku catatan terpisah; setiap resep menggunakan bahan yang tepat dan tidak tercampur dengan resep lain.

**virtualenv** menyediakan lingkungan Python terpisah yang sederhana dan ringan—cocok untuk proyek yang hanya membutuhkan paket Python. Contoh perintah:

```bash

virtualenv nama_env

source nama_env/bin/activate   # Linux/macOS

.\nama_env\Scripts\activate    # Windows

```

**conda** menawarkan manajemen paket dan lingkungan lebih lengkap, mampu menginstal paket non‑Python (mis. library C/C++) dan sering lebih mudah saat mengelola paket ilmiah tergantung binary. Contoh perintah:

```bash

conda create --name nama_env

conda activate nama_env

```

Di bagian selanjutnya (134‑137) akan dijelaskan langkah-langkah praktis untuk membuat, mengaktifkan, dan memelihara lingkungan.

Praktik Membuat dan Mengaktifkan Lingkungan

Langkah berikutnya adalah memulai lingkungan: di terminal, jalankan ‘python -m venv env’ atau ‘conda create -n envname’, lalu aktifkan dengan ‘source env/bin/activate’ atau ‘conda activate envname’.

Langkah berikutnya adalah memulai lingkungan: di terminal, jalankan ‘python -m venv env’ atau ‘conda create -n envname’, lalu aktifkan dengan ‘source env/bin/activate’ atau ‘conda activate envname’.

1. Pilih satu dari dua metode (virtualenv atau conda).

2. Jalankan perintah yang sesuai dengan sistem operasi Anda.

3. Setelah lingkungan aktif, instalasi paket dapat dilakukan melalui `pip install` atau `conda install`.

4. Untuk keluar dari lingkungan, jalankan `deactivate` (virtualenv) atau `conda deactivate` (conda).

\subsection{Praktik Membuat dan Mengaktifkan Lingkungan}

Contoh perintah dasar untuk membuat dan mengaktifkan lingkungan dengan conda dan virtualenv:

```bash

# virtualenv

python -m venv myenv

source myenv/bin/activate   # Linux/macOS

.\myenv\Scripts\activate    # Windows

# conda

conda create --name myenv python=3.10

conda activate myenv

```

Bayangkan setiap proyek Data Science seperti sebuah rumah. Lingkungan virtual adalah kamar pribadi yang Anda dapat kunci; semua paket dan dependensi berada di dalam kamar tersebut, terisolasi dari kamar lain. Dengan begitu, perubahan pada satu proyek tidak memengaruhi proyek lain.

Langkah‑langkah di atas dapat dijalankan di terminal (Linux/macOS) atau command prompt (Windows). Pastikan Python sudah terinstal dan PATH sudah dikonfigurasi sebelum membuat lingkungan.

- Dengan virtualenv: buat lingkungan dengan perintah virtualenv env, kemudian aktifkan dengan source env/bin/activate (Linux/Mac) atau env\Scripts\activate (Windows).

Dengan conda: `conda create --name env` lalu aktifkan dengan `conda activate env`. Seperti membuka pintu ke kamar yang telah diatur, Anda dapat langsung masuk ke lingkungan yang sudah berisi semua paket yang diperlukan tanpa mengganggu kamar lain.

Seperti membuka pintu ke kamar yang telah diatur, Anda dapat langsung masuk ke lingkungan yang sudah berisi semua paket yang diperlukan tanpa mengganggu kamar lain.

Setelah lingkungan aktif, instal paket esensial menggunakan pip atau conda sesuai kebutuhan: pip install pandas numpy scikit-learn atau conda install pandas numpy scikit-learn.

Katakanlah Anda memasukkan buku-buku penting ke dalam kamar tersebut; dengan pip atau conda Anda memilih apa yang akan dipasang, sementara kamar tetap terisolasi sehingga tidak tercampur dengan barang-barang di kamar lain.

\subsection{Menjaga Konsistensi untuk Kolaborasi}

Seperti yang dibahas sebelumnya, menjaga konsistensi menjadi kunci kolaborasi yang sukses. Tanpa file spesifikasi, debugging memakan waktu berhari-hari. Agar tim memiliki lingkungan identik, gunakan file spesifikasi: requirements.txt untuk pip (pip freeze > requirements.txt) atau environment.yml untuk conda (conda env export > environment.yml). Dokumen ini memungkinkan replikasi lingkungan pada mesin lain dan mengurangi masalah “works on my machine”. Integrasikan pembuatan lingkungan ke dalam dokumentasi proyek dan skrip otomatisasi agar proses reproducibility menjadi bagian dari workflow tim.

Contoh praktis: seorang analis mengirimkan notebook kepada rekan tim, namun rekan tersebut menjalankan notebook di laptopnya dan menemukan error “module not found” karena versi pandas berbeda. Tanpa file spesifikasi, debugging memakan waktu berhari-hari.

#### Manajemen dependensi dan reproducibility

##### Memahami Urgensi Manajemen Dependensi dalam Proyek Data Science

Manajemen dependensi merupakan komponen penting yang memastikan proyek Data Science tetap stabil, terukur, dan dapat direproduksi. Pada tingkat praktis, manajemen dependensi mengatur versi pustaka, menyelesaikan konflik antar paket, dan memastikan lingkungan konsisten saat kode dijalankan ulang—baik penulis asli maupun rekan tim maupun pihak eksternal.

Bayangkan dua anggota tim yang masing-masing menginstal Scikit-Learn versi 0.23 dan 0.24. Salah satu menguji model, hasilnya berbeda, lalu rekan mencoba reproduksi dan tidak berhasil, menimbulkan ketidakpercayaan terhadap kode.

###### Konsep Reproduktifitas

Dengan memahami pentingnya manajemen dependensi, selanjutnya kita akan membahas apa yang dimaksud dengan reproduktibilitas. Rekprodutibilitas merujuk pada kemampuan membangun ulang lingkungan pengembangan sehingga hasil analisis yang sama dapat diperoleh kembali. Dalam konteks eksperimen dan verifikasi ilmiah, reproduktibilitas adalah prasyarat validitas: tanpa kemampuan ini, klaim hasil analisis menjadi sulit untuk diverifikasi. Oleh karena itu, dokumentasi dependensi dan metode pembuatan lingkungan menjadi bagian integral dari metodologi penelitian Data Science.

Sebuah studi kasus: seorang peneliti mengirimkan dataset dan kode, namun ketika kolaborator mencoba mengulang analisis, skrip gagal karena lingkungan virtual tidak terinstal

Sebuah studi kasus: seorang peneliti mengirimkan dataset dan kode, namun ketika kolaborator mencoba mengulang analisis, skrip gagal karena lingkungan virtual tidak terinstal. Akibatnya, publikasi tertunda.

###### Peran Manajemen Dependensi

Berdasarkan pemahaman tentang pentingnya reproduktibilitas yang telah dijelaskan sebelumnya, manajemen dependensi bertugas mencatat dan mengunci versi pustaka yang digunakan proyek, serta menyediakan mekanisme untuk mengembalikan atau mereplikasi lingkungan tersebut. Ini meliputi:

- Menentukan versi minimal dan versi tetap (pinned versions) untuk paket kritis.

- Menyusun catatan dependensi yang jelas sehingga anggota tim atau reviewer dapat menginstal ulang lingkungan tempat kode berjalan.

- Menggunakan alat yang mendeteksi konflik dan menyederhanakan proses resolusi dependensi.

###### Tantangan Umum

Tantangan yang sering muncul antara lain konflik versi ketika dua paket memerlukan versi berbeda dari pustaka yang sama dan perubahan kompatibilitas antar rilis paket. Masalah lain terletak pada perbedaan lingkungan sistem operasi yang menyebabkan perilaku berbeda pada paket biner.

Contoh: seorang engineer di Windows menguji model, kemudian rekan di Linux menemukan perilaku berbeda karena binary wheel yang berbeda, mengakibatkan bug sulit dilacak.

###### Solusi Efisien: Pipenv dan Poetry

Walaupun banyak alat modern kini menggabungkan manajemen dependensi dengan pembuatan lingkungan virtual, pada bagian ini kita akan fokus pada konsep dasar manajemen dependensi serta praktik konfigurasi yang sering digunakan.

###### Praktik Pembuatan File Konfigurasi

Gunakan file konfigurasi yang terstruktur:

Sebagai contoh:

- requirements.txt untuk workflow pip klasik (dapat dihasilkan dari freeze).

- requirements.txt untuk workflow pip klasik (dapat dihasilkan dari freeze) serta pyproject.toml dan file lock untuk merekam metadata proyek dan mengunci versi paket, sehingga lingkungan menjadi deterministik.

Poin ini merupakan tambahan tersendiri: Sertakan langkah instalasi dan perintah lock dalam dokumentasi proyek untuk memudahkan reproduksi.

Kesimpulan: manajemen dependensi yang baik, didukung oleh praktik file konfigurasi yang konsisten, mempercepat kolaborasi dan meningkatkan kepercayaan terhadap hasil analisis Data Science.

#### Jupyter Notebook, IDE, workflow dan dokumentasi

Dengan landasan tersebut, selanjutnya kita akan mempelajari alat yang memudahkan proses analisis: Jupyter Notebook.\subsection{Pengenalan Jupyter Notebook sebagai Alat Analisis Interaktif} Setiap sel berfungsi seperti lembar catatan: sel kode menulis instruksi komputasi, sementara sel markdown menyusun narasi, komentar, atau visualisasi dalam format teks biasa.

Jupyter Notebook menyerupai buku kerja laboratorium digital. Setiap *sel* berfungsi seperti lembar catatan: sel kode menulis instruksi komputasi, sementara sel markdown menyusun narasi, komentar, atau visualisasi dalam format teks biasa. Kernel, yang dapat dipilih sesuai bahasa pemrograman, berperan seperti mesin laboratorium yang memproses semua sel kode. Sel-sel ini memungkinkan proses *run* (jalankan) sekuensial sehingga hasilnya dapat dilacak dan direproduksi, mirip dengan mencatat langkah-langkah eksperimen di buku catatan fisik.

Jupyter Notebook adalah lingkungan interaktif berbasis web yang memungkinkan penggabungan kode eksekusi, visualisasi, dan narasi dalam satu dokumen. Di konteks pembelajaran dan proyek data science, Jupyter mendukung proses iteratif seperti pembersihan data, eksplorasi statistik, dan pembuatan visualisasi; praktik penggunaan yang terstruktur dan penjelasan komponen antarmuka akan dijabarkan dalam bagian workflow tentang penggunaan notebook secara terstruktur.

Sebagai lanjutan praktik pengelolaan lingkungan dan dependensi, Jupyter Notebook sering digunakan untuk eksplorasi data dan dokumentasi eksperimen. Aplikasi ini memfasilitasi proses iteratif dan interaktif—menjalankan potongan kode, menampilkan visualisasi, dan mencatat narasi analisis dalam satu dokumen. Rincian tentang elemen antarmuka serta cara mengorganisir notebook untuk reproducibility akan dijelaskan dalam bagian workflow. Selanjutnya, kita akan membahas elemen antarmuka Jupyter Notebook secara detail.  

Dalam notebook, sel kode berperan sebagai alat laboratorium yang mengeksekusi perintah, sementara sel markdown sebagai catatan observasi.  

Kernel, setara dengan mesin reaksi, harus tetap konsisten agar setiap sel menghasilkan output yang dapat diulangi.  

Analogi ini membantu memahami pentingnya memisahkan kode dengan dokumentasi, sehingga eksperimen dapat direplikasi secara akurat.

Dalam notebook, **sel kode** berperan sebagai *alat laboratorium* yang mengeksekusi perintah, sementara **sel markdown** berfungsi sebagai *catatan penjelasan* yang mempermudah pemahaman. Kernel, setara dengan *mesin* yang menjalankan kode, harus tetap konsisten agar setiap sel menghasilkan output yang dapat diulangi. Analogi ini membantu memahami pentingnya memisahkan kode dengan dokumentasi, sehingga eksperimen dapat direplikasi secara akurat.

Seperti yang telah diuraikan di bagian sebelumnya, memahami hubungan antara elemen antarmuka (mis. sel kode, sel markdown, dan kernel) penting agar eksperimen dapat direproduksi: simpan urutan eksekusi, catat dependensi, dan pilih kernel yang konsisten; panduan praktis untuk memastikan reproducibility akan dibahas dalam bagian workflow tentang dokumentasi dan tata kerja notebook.

Sebagai analogi, bayangkan setiap sel kode adalah *reagen* yang ditambahkan satu per satu ke dalam *botol reaksi*. Jika urutan atau *kernel* (mesin) berubah, hasil akhir tidak akan konsisten. Oleh karena itu, mencatat urutan eksekusi dan versi kernel serupa dengan mencatat prosedur laboratorium untuk replikasi.

Dengan memahami hubungan antara elemen antarmuka seperti yang telah dibahas sebelumnya, kita kini dapat melihat pentingnya membedakan fungsi Jupyter dengan IDE konvensional. Untuk memilih dan menerapkan workflow terstruktur, penting memahami perbedaan fungsi antara Jupyter dan IDE konvensional. Dibandingkan IDE tradisional, Jupyter unggul pada interaktivitas dan integrasi dokumentasi-visualisasi. Pengguna dapat segera melihat keluaran numeric atau grafik di samping kode yang menghasilkan keluaran tersebut, yang sangat mendukung proses eksplorasi. Namun, Jupyter bukanlah pengganti penuh IDE: untuk tugas yang membutuhkan debugging kompleks, refactoring besar, atau pengelolaan proyek perangkat lunak berskala, IDE tetap lebih kuat. Oleh karena itu, kombinasi Jupyter untuk prototyping dan IDE untuk pengembangan perangkat lunak merupakan pola kerja yang sering direkomendasikan. Perbedaan fungsi ini sebaiknya dijadikan panduan praktik—misalnya menggunakan Jupyter untuk eksperimen dan dokumentasi interaktif, lalu memindahkan kode yang matang ke repositori proyek dan dilanjutkan dalam IDE untuk pengujian dan pemeliharaan. Dengan demikian, penting menerapkan workflow terstruktur agar notebook tetap teratur, terdokumentasi, dan dapat dipakai oleh tim.

Menyamakan notebook dengan buku laboratorium membantu memvisualisasikan perbedaan ini: sel kode sebagai *reagen*, sel markdown sebagai *catatan observasi*, dan kernel sebagai *mesin reaksi*. IDE, di sisi lain, lebih mirip *lab manager* yang mengatur semua reagen, alat, dan protokol sekaligus.

Berikutnya, kita akan membahas workflow terstruktur dan dokumentasi dalam notebook.

\subsection{Workflow Terstruktur dan Dokumentasi dalam Notebook}

Agar notebook tetap teratur dan dapat digunakan oleh tim, terapkan workflow yang terstruktur: Pisahkan tahap: gunakan sel-sel terpisah untuk pra-pemrosesan, analisis eksploratori, pemodelan, dan evaluasi

Berikut contoh markdown cell yang merekam metadata di bagian awal notebook:

```markdown

# Metadata Notebook

- **Versi Pustaka**: pandas==1.5.3, numpy==1.23.5

- **Kernel**: Python 3.10 (conda)

- **Penulis**: Tim Data Science

- **Tanggal**: 2026-02-20

```

Jelaskan fungsi setiap sel dengan singkat: sel kode = perintah komputasi, sel markdown = narasi atau visualisasi

Berikut adalah langkah-langkah terperinci:

- Pisahkan tahap: gunakan sel-sel terpisah untuk pra-pemrosesan, analisis eksploratori, pemodelan, dan evaluasi.

- Sertakan metadata: catat versi pustaka dan kernel di bagian awal agar mudah direplikasi.

Contoh di atas menunjukkan cara menuliskannya.

- Jelaskan fungsi setiap sel dengan singkat: sel kode = perintah komputasi, sel markdown = narasi atau visualisasi.

Contoh:

```markdown

## Langkah 1: Memuat Dataset

Sel kode berikut akan memuat data dari CSV.

```

- Gunakan nama file dan penamaan sel yang deskriptif untuk memudahkan navigasi.

Contoh: `01_load_data.ipynb`, `02_clean_data.ipynb`.

Setup – sel kode menginstal paket dan mengatur kernel - Berikan contoh struktur notebook mirip buku laboratorium:

1. **Intro** – sel markdown menjelaskan tujuan dan konteks.

```markdown

# Analisis Penjualan 2025

Tujuan: Memahami tren penjualan per wilayah.

```

2. **Setup** – sel kode menginstal paket dan mengatur kernel.

```python

!pip install pandas==1.5.3 numpy==1.23.5

import pandas as pd

import numpy as np

```

3. **Data** – sel kode membaca data dan sel markdown mendeskripsikan struktur.

```python

df = pd.read_csv('data/penjualan.csv')

df.head()

```

```markdown

Data terdiri dari kolom: `tanggal`, `wilayah`, `penjualan`.

```

4. **Analysis** – rangkaian sel kode berturut-turut dengan sel markdown di antara mereka untuk menjelaskan langkah.

```python

df['bulan'] = pd.to_datetime(df['tanggal']).dt.month

```

```markdown

Tambahkan kolom bulan untuk analisis musiman.

```

5. **Kesimpulan** – sel markdown menyimpulkan temuan dan menandai output akhir.

```markdown

**Kesimpulan**: Penjualan tertinggi terjadi di wilayah A pada bulan Desember.

```

Dokumentasi kode pada notebook harus menggabungkan komentar singkat di sel kode dengan penjelasan detail di sel markdown. Praktik baik mencakup pembuatan fungsi untuk blok kode berulang agar logika menjadi modular dan lebih mudah diuji.

Contoh fungsi reusable:

```python

def load_data(path):

"""

Membaca file CSV dan mengembalikan DataFrame.

"""

import pandas as pd

df = pd.read_csv(path)

return df

# Penggunaan

data = load_data('data/penjualan.csv')

```

\subsection{Kolaborasi Menggunakan Jupyter Notebook}

Notebook mendukung kolaborasi melalui fitur berbagi, seperti layanan JupyterHub, Binder, atau platform repositori. Untuk kerja tim yang efektif:

Contoh link Binder:

```markdown

[![](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/username/repo/master)

```

Gunakan kontrol versi: simpan notebook di repository git, kombinasikan dengan konversi ke format yang lebih ramah diff (jika perlu).

Contoh commit:

```bash

git add 01_load_data.ipynb

git commit -m "Add data loading notebook with metadata header"

git push

```

- Berikan umpan balik: fitur komentar atau catatan review membantu evaluasi langkah analisis.

Contoh komentar di GitHub review:

```text

**Review**: Sel `load_data` perlu validasi `path` tidak kosong.

```

Atur hak akses dengan menggunakan server bersama atau layanan cloud untuk memastikan lingkungan yang konsisten bagi semua anggota.

Dengan strategi ini, Jupyter Notebook menjadi alat kuat untuk menggabungkan eksperimen interaktif, dokumentasi manusiawi, dan kolaborasi ilmiah yang terstruktur.

#### Kolaborasi kode: Git, GitHub, berbagi notebook

##### Mengapa Kolaborasi Penting dalam Proyek Data Science

Penggunaan Jupyter Notebook memperkuat kolaborasi dalam tim data science. Integrasi Git dan modular notebook meningkatkan komunikasi lintas fungsi serta memudahkan pembagian tanggung jawab, sehingga kolaborasi dapat memaksimalkan nilai bagi setiap anggota. Prinsip utama dalam setiap kegiatan adalah efisiensi, kualitas, dan pengelolaan risiko.

* **Efisiensi**: tercapai lewat pembagian tugas berdasarkan keahlian—pembersihan data, pemodelan, visualisasi, evaluasi—yang meminimalkan duplikasi kerja dan mempercepat iterasi.

* **Kualitas**: ditingkatkan melalui peer review, diversifikasi perspektif, dan praktik rekayasa data yang terstandarisasi, sehingga model dan analisis lebih akurat dan dapat dipertanggungjawabkan.

* **Manajemen Risiko**: dilakukan dengan menyebarkan pengetahuan dan tanggung jawab serta menerapkan praktik mitigasi seperti pemantauan data, verifikasi model, dan audit keamanan.

Untuk memastikan kolaborasi tidak sekadar “bekerja bersama”, tim harus menerapkan alat dan praktik yang meningkatkan kecepatan, kualitas, dan keamanan—misalnya sistem versioning data, pipeline otomatis, dan kebijakan keamanan informasi.

###### Efisiensi dalam Kolaborasi

Efisiensi didorong oleh pembagian tugas berdasarkan keahlian: pembersihan data, pemodelan, visualisasi, evaluasi—yang meminimalkan duplikasi kerja dan mempercepat iterasi. Kualitas menjadi fokus utama melalui standar konsisten yang dipelihara melalui Git, modular notebook, dan pipeline otomatis. Detail alat akan dijelaskan di bagian lain.

- Pembagian tugas jelas berdasarkan peran (mis. data engineering untuk pipeline, data science untuk pemodelan, MLOps untuk deployment).

- Automasi pipeline ETL/ELT untuk mengurangi pekerjaan manual dan mempercepat iterasi.

- Reuse kode dan modul bersama (shared libraries) untuk menghindari duplikasi usaha.

- Penggunaan container (Docker) dan lingkungan terisolasi untuk konsistensi eksekusi.

- Versi notebook dan eksperimen serta penggunaan CI/CD untuk pengujian dan deployment model.

- Orkestrasi tugas (mis. Airflow, Prefect) untuk menjaga alur kerja teratur dan dapat dipantau.

- **Sistem kontrol versi** (Git) untuk rekam jejak perubahan.

- **Notebook modular** – setiap fitur atau eksperimen berada di notebook terpisah.

- **Pipeline otomatis** untuk preprocessing dan training.

- **Pembagian tugas berdasarkan keahlian** (mis. data engineering untuk pipeline, data science untuk pemodelan, MLOps untuk deployment).

- **Stand‑up harian** dan **backlog grooming** agar semua orang mengetahui status terkini.

Setelah menetapkan stand‑up harian dan backlog grooming, langkah selanjutnya adalah kolaborasi aktif dan validasi cepat rekan kerja.

- **Kolaborasi aktif dan validasi cepat rekan kerja mempercepat penyelesaian masalah teknis.**

###### Kualitas dalam Kolaborasi

Kualitas diupayakan melalui peer review kode dan model untuk menemukan bug serta bias lebih awal, diversifikasi perspektif, dan praktik rekayasa data terstandarisasi, termasuk standar pengkodean, dokumentasi, dan komentar yang jelas, sehingga model dan analisis menjadi lebih akurat serta dapat dipertanggungjawabkan.

- **Git**: version control dan branching strategy untuk kolaborasi aman.

- **Modular Notebook**: reusable cells dan parameterization untuk kode yang bersih dan dapat diuji.

- **Pipeline Otomatis**: CI/CD yang menjalankan unit test, linting, dan deployment setiap push.

- **Transparansi**: Seluruh proses dan keputusan dibuka dan dapat diakses oleh semua anggota tim.

- **Pemilik Bersama**: Tanggung jawab disebarkan secara merata sehingga tidak ada titik kegagalan tunggal.

- **Peningkatan Berkelanjutan**: Feedback dan data dipakai secara rutin untuk memperbaiki alur kerja.

- **Berbagi Pengetahuan**: Dokumentasi dan pelatihan disebarkan secara sistematis agar semua orang memiliki akses ke informasi kunci.

- **Akuntabilitas**: Setiap kontribusi dilacak dan dievaluasi sehingga tanggung jawab jelas.

- Peer review kode dan model untuk menemukan bug dan bias lebih awal.

- Standar pengkodean, dokumentasi, dan komentar yang jelas.

- Pengujian unit untuk fungsi kritis dan validasi data untuk menghindari garbage‑in.

- Praktik rekayasa data terstandarisasi (data contracts, skema, dan pengecekan kualitas).

- Reproduksibilitas eksperimen dengan environment lockfile, seed, dan artefak yang terdokumentasi.

- Diversifikasi perspektif melalui sesi lintas‑tim untuk mengevaluasi asumsi dan hasil.

- **Review kode reguler** dengan checklist standar.

- **Pengujian unit pada fungsi-fungsi kritis preprocessing memastikan konsistensi data.**

- **Dokumentasi eksperimen yang konsisten, mencakup metrik, konfigurasi, dan seed, meningkatkan reproduktifitas.**

- **Kolaborasi data governance antara engineer dan domain expert memastikan integritas data.**

- **Umpan balik berkelanjutan** — mekanisme otomatis dan teratur yang menyediakan verifikasi cepat terhadap perubahan sehingga tim dapat mendeteksi dan memperbaiki masalah lebih awal.

Contoh: Menetapkan webhook GitHub yang mengirim notifikasi ke Slack setiap kali pipeline berjalan, sehingga semua anggota tim langsung mengetahui status dan potensi masalah.

###### Manajemen Risiko melalui Kolaborasi

Pengelolaan risiko dilakukan dengan menyebarkan pengetahuan, menata akses, dan menyiapkan prosedur mitigasi. Praktik mitigasi meliputi:

- **Branching Strategy** di Git (feature, develop, release, hotfix).

- **Environment Isolation** melalui Docker atau virtualenv.

- **Automated Tests**: unit, integration, dan end‑to‑end tests yang dijalankan di pipeline.

- **Code Review**: review pull request sebelum merge.

- Dokumentasi proses, runbook, dan playbook untuk penanganan insiden.

- Rotasi tugas dan paired programming untuk mengurangi single point of failure.

- Kontrol akses berbasis peran, enkripsi data, dan manajemen rahasia.

- Pemantauan model dan pipeline (drift detection, alerting) untuk deteksi dini kegagalan.

- Rencana rollback dan versi artefak untuk pemulihan cepat.

- Kepatuhan terhadap regulasi privasi dan audit trail untuk jejak keputusan.

Seiring proses verifikasi cepat ini, langkah berikutnya adalah membangun kepemilikan bersama, yang didukung oleh standar pengkodean, dokumentasi, dan komentar yang jelas.

Contoh: Mengadakan sesi review harian di mana setiap anggota mempresentasikan update, mengusulkan keputusan, dan menyepakati tindakan selanjutnya.

- **Kepemilikan bersama** — pembagian pengetahuan dan tanggung jawab untuk mengurangi ketergantungan pada individu tunggal dan memastikan kontinuitas operasional.

- **Transparansi reproduktif** — penyediaan artefak yang mudah diakses dan jelas sehingga pekerjaan dapat direproduksi, dievaluasi, dan dikembangkan oleh anggota tim lain.

Contoh: Menyimpan notebook Jupyter dan dataset di repo Git yang diberi tag versi, serta menambahkan README yang menjelaskan langkah-langkah reproduksi.

- **Kesadaran risiko bersama** — pendekatan terstruktur untuk mengidentifikasi, mengomunikasikan, dan memantau risiko secara kolaboratif, sehingga mitigasi menjadi bagian dari proses rutin.

Contoh: Membuat board Trello “Risiko” dengan kartu setiap risiko yang dilacak status mitigasinya, dan memanggil pertemuan review setiap minggu.

- **Backup terjadwal** dan **SOP pemulihan** yang dapat diakses semua anggota.

Contoh: Menjadwalkan backup harian ke bucket cloud dan memposting SOP pemulihan di Confluence, lengkap dengan diagram alur dan kontak darurat.

- **Incident log** bersama yang mendokumentasikan peristiwa kritis dan pembelajaran.

Contoh: Menggunakan Google Docs sebagai log insiden dengan kolom tanggal, deskripsi, root cause, dan tindakan korektif, serta menandai setiap entri dengan tag “review” untuk evaluasi bulanan.

Selanjutnya, agar kolaborasi tidak sekadar “bekerja bersama”, tim harus menerapkan alat dan praktik yang meningkatkan kecepatan, kualitas, dan keamanan. Langkah konkret meliputi:

- **CI/CD Pipeline**: otomatisasi build, test, dan deployment.

- **Secret Management**: penggunaan vault atau environment variables aman.

- **Security Scanning**: static code analysis dan dependency checks.

- Versi kontrol terpusat (Git) dan kebijakan branching yang disepakati.

- Infrastruktur sebagai kode dan containerization untuk konsistensi lingkungan.

- CI/CD untuk pengujian otomatis, validasi model, dan deployment teratur.

- Sistem pelacakan eksperimen dan metrik (experiment tracking) untuk reproducibility.

- Katalog data dan metadata (data catalog) untuk memudahkan penemuan dan governance.

- Template proyek, checklist code review, dan standar pengujian untuk mempercepat on-boarding dan memastikan mutu.

- Otentikasi, otorisasi, dan manajemen rahasia terpusat untuk keamanan data.

- Menggunakan **platform Git/GitHub** untuk kolaborasi kode dan review.

Sebagai lanjutan dari teknik akses dan manipulasi melalui indexing, penting juga untuk memastikan:

- Menjamin dokumentasi dan metadata yang lengkap untuk reproduksibilitas, audit, dan transfer pengetahuan.

- Menetapkan kebijakan pengendalian perubahan yang memastikan pengujian, review, dan pelacakan riwayat terkait data dan model.

Contoh: Menggunakan Git Flow dengan pull request untuk setiap perubahan kode, data, atau model, dan memaksa lintasan CI untuk menjalankan unit tests serta evaluasi metrik performa sebelum merge.

- Menyediakan mekanisme pemantauan dan pelaporan yang transparan untuk metrik kinerja, kualitas data, dan indikator risiko.

- Menetapkan prosedur operasional yang jelas, mencakup peran, tanggung jawab, dan mekanisme eskalasi insiden.

Keseluruhan, praktik kolaborasi yang terstruktur dan berkelanjutan menjadi landasan utama bagi kesuksesan proyek data science, memastikan sinergi tim, kualitas hasil, dan adaptabilitas terhadap perubahan.

Contoh konkret: Pada proyek pengembangan model deteksi penipuan di perusahaan fintech, tim lintas fungsi secara rutin memeriksa data, model, dan metrik. Ketika ditemukan bias terhadap kelompok tertentu, kolaborasi cepat memfasilitasi perbaikan data dan penyesuaian algoritma. Hasilnya, model yang dihasilkan bebas bias dan tidak menimbulkan kerugian reputasi.

## Pengolahan Data dengan NumPy, Pandas, & Pra-pemrosesan

### NumPy untuk komputasi numerik

- **Broadcasting** yang memungkinkan operasi antar array dengan ukuran berbeda secara efisien.

- **Operasi elemen‑demi‑elemen** dan **agregasi statistik** (mean, median, standar deviasi, dll.) yang dapat dieksekusi dengan sintaks ringkas.

- **Efisiensi komputasi**: vektor dan matriks diproses jauh lebih cepat dibanding loop Python murni.

- **Fleksibilitas ukuran**: array dapat memiliki dimensi dan ukuran yang berbeda, serta dapat diubah sesuai kebutuhan analisis.

- **Dukungan tipe data numerik**: integer, float, bilangan kompleks, dll., sehingga cocok untuk aplikasi ilmiah.

Kinerja tinggi NumPy dipengaruhi oleh pemahaman tipe data dan penggunaan memori yang optimal. Dengan menguasai konsep-konsep ini, Anda akan siap menghadapi tantangan analisis data skala besar dan pemodelan numerik.

#### Array, indexing, broadcasting

\section*{Bab 1 \quad NumPy: Fondasi Komputasi Numerik di Python}

Peer review kode dan model untuk menemukan bug serta bias lebih awal.

\subsection*{Teknik akses dan manipulasi melalui indexing}

Teknik akses dan manipulasi melalui indexing meliputi slicing, integer indexing, dan boolean indexing, yang memungkinkan pemilihan sub‑array, elemen individual, dan seleksi berdasarkan kondisi logis.

Berikut ini adalah tiga teknik utama untuk memanipulasi array: **slicing** (mengambil subset berurutan), **integer indexing** (mengambil elemen tertentu berdasarkan posisi), dan **boolean indexing** (mengambil elemen yang memenuhi kondisi logika). Contoh sederhana: arr[1:3] memilih elemen kedua dan ketiga pada array satu dimensi; arr[arr > 0] menghasilkan array baru berisi elemen positif saja. Dengan kombinasi teknik ini, kita dapat mengekstrak subset data dan menerapkan operasi numerik hanya pada bagian tersebut, misalnya normalisasi kolom tertentu atau penghitungan statistik pada rentang waktu tertentu.

\subsection*{Indexing: mengakses elemen pada array}

Indexing adalah cara utama untuk mengambil nilai atau sekelompok nilai dari suatu array. Dengan menggunakan indeks satu‑dimensi maupun multi‑dimensi, kita dapat menunjuk secara eksplisit lokasi elemen yang diinginkan. Operasi indexing bersifat *explicit*; ia langsung mengidentifikasi posisi dalam memori dan mengembalikan referensi ke data tersebut. Meskipun indexing dan broadcasting berbeda—indexing hanya mengekstrak nilai sementara broadcasting menyamakan ukuran array—keduanya sering digunakan bersamaan: setelah suatu array di‑index, hasilnya dapat berinteraksi dengan array lain melalui mekanisme broadcasting.

Konsep broadcasting memungkinkan operasi antar‑array yang memiliki dimensi atau ukuran berbeda dengan “menyelaraskan” dimensi yang kompatibel. NumPy secara implisit memperluas (broadcast) array berdimensi lebih kecil sehingga operasi elemen‑wise dapat dilakukan tanpa menyalin data secara eksplisit, sehingga hemat memori dan cepat. Broadcasting berfungsi setelah langkah indexing, jika diperlukan; misalnya, setelah mengekstrak sub‑array dengan indexing, sub‑array tersebut dapat berinteraksi dengan array lain yang memiliki ukuran berbeda melalui mekanisme broadcasting ini.

Praktik kolaborasi yang dapat meningkatkan efisiensi, kualitas, dan mengelola risiko meliputi:

- Penggunaan kontrol versi seperti Git untuk memfasilitasi kolaborasi dan rollback.

- Review kode (code review) secara rutin untuk menemukan bug dan memastikan standar.

- Penulisan unit test dan integrasi continuous testing.

- Dokumentasi API dan data.

- Standarisasi naming dan struktur proyek.

- Komunikasi terjadwal melalui stand‑up atau sprint review.

Sebagai ilustrasi praktis operasi aritmatika elemen-wise dengan broadcasting:

\begin{verbatim}

import numpy as np

##### arr1 berukuran 2x3

arr1 = np.array([[1,2,3],[4,5,6]])

##### arr2 berukuran 1x3

arr2 = np.array([[2,2,2]])

##### Penambahan dengan broadcasting

result = arr1 + arr2  # Seperti menambahkan dua set kartu, setiap kartu di posisi yang sama ditambahkan satu per satu.

Selanjutnya, kita cetak hasilnya:

Seperti menampilkan hasil perburuan ke teman, kita mencetaknya agar dapat dilihat.

print(result)

##### [6 7 8]]

\end{verbatim}

Dalam contoh tersebut, arr2 secara konseptual diperluas ke ukuran 2x3 sehingga penambahan dapat dilakukan elemen demi elemen. Seperti membentangkan kain berpatro, kita memperluas arr2 sehingga setiap elemen dapat dipasangkan secara pas.

\subsection*{Menempatkan dasar untuk bab-bab berikutnya}

Seperti menata pondasi rumah agar kokoh, subbagian ini menempatkan dasar untuk bab-bab berikutnya.

Pemahaman tentang array multidimensional, teknik indexing, dan broadcasting akan menjadi landasan praktis ketika kita bergerak ke topik-topik lanjut: manipulasi data skala besar, optimisasi numerik, dan implementasi algoritma machine learning sederhana. Selanjutnya, kita akan memperdalam fungsi linear algebra di NumPy, memanfaatkan transformasi Fourier, dan merancang pipeline preprocessing data yang memanfaatkan broadcasting, sehingga penguasaan NumPy menjadi tak terpisahkan dalam alur kerja Data Science sehari-hari.

Seperti bermain alat musik secara bersamaan, broadcasting memungkinkan kita menambahkan satu nada ke seluruh barisan instrumen sekaligus, sehingga proses penyesuaian data menjadi lebih cepat dan efisien.

#### Operasi vektor dan agregasi

Dengan dasar pemahaman array multidimensional, teknik indexing, dan broadcasting yang telah dibahas, kita melanjutkan ke topik operasi vektor dan agregasi. \subsection{Operasi Vektor dan Agregasi: Konsep dan Pentingnya dalam Alur Kerja Komputasi Numerik}

Setelah memahami struktur array dan teknik indexing, langkah berikutnya adalah mengenal operasi vektor dan fungsi agregasi yang menjadi inti pemrosesan numerik pada NumPy. Operasi vektor meliputi operasi elemen‑demi‑elemen (element‑wise) serta operasi berbasis fungsi matematika yang dapat dioperasikan pada seluruh array sekaligus. Pada NumPy, operasi vektor ini diimplementasikan dengan operator aritmetika (+, -, *, /) atau fungsi‑fungsi seperti \texttt{np.add}, \texttt{np.multiply}, dll., yang memungkinkan penulisan perhitungan secara deklaratif, singkat, dan efisien untuk data berskala besar. Fungsi agregasi kemudian menyediakan ringkasan statistik yang penting untuk analisis data awal dan pengecekan kualitas. Sebagai contoh, misalkan kita memiliki dua array, \texttt{penjualan} berisi penjualan bulanan dan \texttt{faktor} berisi faktor pertumbuhan. Kita dapat menghitung penjualan yang diperbarui dengan operasi elemen‑demi‑elemen (penjualan \texttt{*} faktor) dan kemudian menjumlahkannya menggunakan fungsi agregasi \texttt{np.sum()}. Penjelasan lebih lanjut tentang operasi elemen‑demi‑elemen dan contoh penerapannya akan dibahas pada subsubbagian berikutnya.

\subsubsection{Operasi Elemen-demi-Elemen pada Array NumPy}

Berikut ini kita akan membahas lebih detail mengenai operasi elemen‑demi‑elemen, termasuk contoh penerapan dan perbandingan dengan fungsi agregasi yang telah disebutkan sebelumnya.

Operasi elemen‑demi‑elemen menerapkan aritmetika pada setiap pasangan elemen dari dua array yang kompatibel dimensinya. Di NumPy, ini dapat dilakukan dengan operator (+, -, *, /) atau fungsi seperti \texttt{np.add}. Rincian lebih lanjut, termasuk contoh penggunaan, akan dibahas di bagian perhitungan dasar (295‑307). Untuk ilustrasi agregasi, fungsi \texttt{np.mean()}, \texttt{np.sum()}, dan \texttt{np.max()} sering digunakan setelah operasi elemen‑demi‑elemen, seperti menghitung rata‑rata penjualan setelah pembaruan faktor pertumbuhan.

Berikut ini contoh kode yang mengilustrasikan operasi elemen‑demi‑elemen yang disebutkan sebelumnya serta agregasi untuk memecahkan masalah analisis data umum:

\begin{verbatim}

# Penggunaan lingkungan virtual menghindari konflik versi paket yang sering terjadi ketika dua proyek berbeda memerlukan versi berbeda dari library yang sama.

import numpy as np

penjualan = np.array([1000, 1200, 1100, 1300])

faktor = np.array([1.05, 1.10, 1.02, 1.08])

penjualan_terupdate = penjualan * faktor           # Proses instalasi yang benar mengurangi risiko konflik lingkungan yang sering muncul saat paket diinstal secara global

total_penjualan = np.sum(penjualan_terupdate)      # agregasi sum

print("Total penjualan setelah update:", total_penjualan)

print(total_penjualan)            # Berbeda dengan instalasi global, virtualenv dan conda memisahkan semua paket ke direktori khusus, sehingga tidak ada tumpang tindih versi yang mengacaukan sistem.

# metrik agregat dalam analisis penjualan.

\end{verbatim}

Catatan penting: operasi elemen-demi-elemen ini mengasumsikan bentuk array yang sesuai atau mengikuti aturan broadcasting—jadi selalu periksa bentuk (\texttt{shape}) sebelum melakukan operasi.

Berikutnya, kita akan membahas fungsi-fungsi agregasi statistik dasar yang sering digunakan dalam analisis data.

\subsubsection{Fungsi Agregasi Statistik Dasar}

NumPy menyediakan fungsi agregasi statistik dasar untuk menghitung ringkasan statistik seperti jumlah, rata-rata, nilai minimum dan maksimum. Fungsi-fungsi ini dapat diaplikasikan pada seluruh array atau sepanjang sumbu tertentu.

\begin{verbatim}

Katakanlah Anda memasukkan buku-buku penting ke dalam kamar tersebut; dengan pip atau conda, Anda memilih apa yang akan dipasang, sementara kamar tetap terisolasi sehingga tidak tercampur dengan barang-barang di kamar lain

\end{verbatim}

# Sebuah studi kasus: seorang peneliti mengirimkan dataset dan kode, namun ketika kolaborator mencoba mengulang analisis, skrip gagal karena lingkungan virtual tidak terinstal

mean_a = np.mean(a)

sum_a  = np.sum(a)

Setiap sel berfungsi seperti lembar catatan: sel kode menulis instruksi komputasi, sementara sel markdown menyusun narasi, komentar, atau visualisasi dalam format teks biasa.\nSel-sel ini memungkinkan proses eksekusi secara sekuensial sehingga hasilnya dapat dilacak dan direproduksi, mirip dengan mencatat langkah-langkah eksperimen di buku catatan fisik.\nmin_a  = np.min(a)

# sel markdown sebagai catatan observasi, dan kernel sebagai mesin reaksi

print(mean_a, sum_a, min_a, max_a, np.sum(a, axis=0), np.sum(a, axis=1))  # 3.5 21 1 6 [5 7 9] [6 15]  (axis=0 menghitung jumlah tiap kolom, axis=1 menghitung jumlah tiap baris)

Menyamakan notebook dengan buku laboratorium membantu memvisualisasikan perbedaan ini: sel kode sebagai reagen, sel markdown sebagai catatan observasi, dan kernel sebagai mesin reaksi

Menggunakan parameter \texttt{axis} memungkinkan fungsi agregasi statistik dasar pada baris atau kolom untuk array 2D, berguna pada analisis dataset tabel.

\subsubsection{Contoh Praktis: Analisis Nilai Ujian}

Sebagai lanjutan, berikut contoh sederhana penerapan operasi vektor dan agregasi untuk dataset nilai ujian:

Dengan mengetahui rata‑rata, nilai tertinggi, dan nilai terendah, data scientist dapat menilai kualitas pembelajaran dan menentukan kebijakan peningkatan.

\begin{verbatim}

import numpy as np  # import library

nilai_ujian = np.array([78, 85, 92, 67, 88, 74])  # data ujian

rata2 = np.mean(nilai_ujian)  # rata-rata nilai

maks  = np.max(nilai_ujian)  # nilai maksimum, menunjukkan potensi performa tertinggi

# Sertakan metadata: catat versi pustaka dan kernel di bagian awal agar mudah direplika

# Pisahkan tahap: gunakan sel-sel terpisah untuk pra-pemrosesan, analisis eksploratori, pemodelan, dan evaluasi

minim = np.min(nilai_ujian)  # nilai minimum, mengidentifikasi area perbaikan

print("Rata-rata:", rata2)  # menampilkan rata‑rata sebagai indikator distribusi

# Jelaskan fungsi setiap sel dengan singkat: sel kode = perintah komputasi, sel markdown = narasi atau visualisasi

print("Nilai maksimum:", maks)

print("Nilai minimum:", minim)

\end{verbatim}

Dari hasil tersebut kita dapat segera menilai sebaran dan menentukan langkah prapemrosesan selanjutnya, mis. normalisasi atau penanganan outlier.

\subsubsection{Efisiensi NumPy dan Perbandingan dengan Metode Tradisional}

Seperti yang telah dibahas dalam subsubsection sebelumnya, kelebihan utama NumPy berasal dari eksekusi operasi vektor yang teroptimasi—bekerja pada buffer memori kontinu dan memanfaatkan instruksi tingkat rendah (mis. SIMD) sehingga jauh lebih cepat daripada loop Python murni untuk data besar. Selain itu, panggilan fungsi agregasi diimplementasikan dalam C, mengurangi overhead interpretasi. Untuk dataset skala besar, penggunaan operasi vektor dan agregasi NumPy bukan sekadar kenyamanan sintaks, melainkan kebutuhan performa.

Ringkasan: operasi elemen-demi-elemen dan fungsi agregasi adalah alat dasar namun kuat dalam analisis numerik. Menguasainya memungkinkan penulisan kode yang lebih ringkas, dapat dipelihara, dan berkinerja tinggi—kriteria penting dalam alur kerja data science.

#### Tipe data, memory usage, dan praktis performa

Seiring kita menelaah operasi dasar ini, selanjutnya kita akan memahami tipe data pada NumPy. Bayangkan tipe data seperti kardus dengan ukuran dan bentuk berbeda: kardus kecil (int8) dapat menampung nilai kecil tetapi cepat, sedangkan kardus besar (int64) menampung nilai sangat besar tetapi memakan ruang lebih banyak.

\section{Memahami Tipe Data pada NumPy}

Dalam praktik komputasi numerik yang efisien, pemahaman mengenai tipe data (dtype) pada NumPy merupakan aspek penting yang mempengaruhi cara data disimpan, diakses, dan diolah. Dengan menggunakan analogi kardus, kita dapat melihat bagaimana ukuran tipe mempengaruhi kapasitas memori dan kecepatan akses. Tipe data menentukan ukuran setiap elemen dalam array serta aturan representasi nilai (misalnya, integer bertanda, integer tak bertanda, atau bilangan floating). Pemilihan dtype yang sesuai bukan hanya menyangkut kebutuhan representasi nilai, tetapi juga efisiensi memori dan performa komputasi. Pada bagian berikut, akan dibahas tipe data bawaan dan kategori yang tersedia di NumPy.

Berikutnya, kita akan memperdalam pemahaman mengenai tipe data bawaan NumPy, mulai dari tipe integer, floating, hingga tipe khusus lainnya, seperti memilih kardus yang tepat untuk menyimpan barang. \subsection{Tipe Data Bawaan dan Kategorinya}

Setup – sel kode menginstal paket dan mengatur kernel

Dalam analogi kardus, setiap dtype mewakili ukuran kardus tertentu. NumPy menyediakan beragam dtype yang meliputi:

\begin{itemize}

\item Integer: int8, int16, int32, int64 (dan varian tak bertanda seperti uint8).

\item Floating-point: float16, float32, float64.

\item Boolean: bool_.

\item Tipe lain: kompleks (complex64, complex128) serta tipe objek untuk data non-numerik.

Data – sel kode membaca data dan sel markdown mendeskripsikan struktur

Pemahaman tentang kisaran nilai yang dapat direpresentasikan oleh setiap dtype membantu memilih tipe yang tepat untuk setiap konteks aplikasi.

\subsection{Dampak Pemilihan Tipe Data terhadap Penggunaan Memori}

Ukuran memori per elemen sebanding langsung dengan seleksi dtype. Misalnya, sebuah array dengan 1 juta elemen menggunakan int64 akan memakan delapan kali lebih banyak memori dibandingkan menggunakan int8. Oleh karena itu, ketika domain nilai telah diketahui (misalnya skor 0–100), memilih dtype yang lebih kecil—yang telah dibahas secara detail pada bagian sebelumnya (mis. int8, int16, uint8)—dapat menghasilkan penghematan memori signifikan tanpa mengorbankan integritas data. Contohnya, array 1 juta elemen int64 memakan 8 MB, sedangkan int8 hanya 1 MB, menghemat 87,5 % memori.

Berdasarkan pembahasan sebelumnya tentang ukuran memori per elemen, berikut ini kita akan membahas strategi optimasi penggunaan memori.

\subsection{Optimasi Penggunaan Memori}

Berikut beberapa strategi praktis untuk mengurangi footprint memori, yang langsung berhubungan dengan tipe data yang telah dipilih pada bagian sebelumnya (mis. int8, uint8, float32, dll). Sebagai contoh, memilih `int8` untuk skor 0–100 dapat menghemat 87,5 % memori dibandingkan `int64`.

\begin{enumerate}

\item Tentukan dtype saat membuat array, misalnya \texttt{np.array(data, dtype=np.int16)}—pilih tipe yang sesuai dengan rentang nilai yang telah Anda ketahui (mis. \texttt{int8} untuk nilai 0–100). Dengan memilih \texttt{int8} daripada \texttt{int16} pada data 1 000 000 elemen, memori dapat berkurang 50 % (dari 16 MB menjadi 8 MB).

\item Gunakan tipe tak bertanda (\texttt{uint8}, \texttt{uint16}) jika nilai tidak mungkin negatif, sehingga memanfaatkan ruang memori lebih efisien. Misalnya, mengganti \texttt{int16} dengan \texttt{uint16} pada data non-negatif dapat menghemat 50 % memori, karena setiap 16‑bit menyimpan dua nilai non‑negatif.

\item Pertimbangkan \texttt{float32} daripada \texttt{float64} bila presisi ganda tidak diperlukan, terutama pada dataset besar; ini konsisten dengan diskusi tipe floating point sebelumnya. Contohnya, array 1 000 000 elemen \texttt{float64} memakan 8 MB, sementara \texttt{float32} hanya 4 MB, menghemat 50 % memori.

\item Gunakan \texttt{numpy.empty()} atau \texttt{numpy.zeros()} dengan dtype yang ditentukan untuk menghindari konversi tak perlu, menjaga tipe data tetap konsisten dengan pilihan awal. Contoh: membuat array kosong \texttt{np.empty((1e6,), dtype=np.int8)} menghindari konversi dan menyimpan 1/8 memori dibandingkan membuat array \texttt{np.empty((1e6,), dtype=np.int64)} lalu mengkonversinya ke \texttt{int8}.

\end{enumerate}

\subsection{Performa Operasi Berdasarkan Tipe Data}

Berikut ini, kita akan membahas bagaimana tipe data mempengaruhi performa operasi. Secara umum, operasi pada tipe data yang lebih kecil cenderung lebih cepat dan lebih hemat memori karena memindahkan lebih sedikit data ke dalam memori dan cache. Karena data lebih ringkas, peluang cache miss berkurang, sehingga CPU dapat mengeksekusi instruksi lebih cepat. Namun, faktor arsitektur (mis. lebar register CPU, dukungan SIMD) dan implementasi pustaka memengaruhi sejauh mana keuntungan performa tersebut dapat dicapai. Profiling performa pada kasus nyata tetap diperlukan sebelum menetapkan dtype akhir.

\subsection{Praktik Terbaik Pengelolaan Memori pada Array NumPy}

Berikut rekomendasi praktis yang dapat langsung diterapkan:

\begin{itemize}

\item Selalu eksplisit menyebutkan dtype saat membuat array untuk mencegah konversi implisit, yang dapat menambah overhead CPU dan memori. Misalnya, gunakan \texttt{np.array(data, dtype=np.float32)} daripada membiarkan NumPy menebak dtype.

Alasan: Konversi implisit memerlukan operasi tambahan yang memperlambat eksekusi dan dapat mengakibatkan alokasi memori tambahan.

\item Gunakan \texttt{astype()} hanya bila diperlukan; operasi ini membuat salinan baru bila dtype berubah, sehingga memerlukan alokasi memori tambahan dan dapat menurunkan kecepatan eksekusi. Sebagai gantinya, tentukan dtype pada pembuatan array atau gunakan tipe yang sudah sesuai.

Alasan: Membuat salinan baru menambah beban memori dan waktu, sehingga mengurangi throughput.

\item Jika memori menjadi batasan, lakukan downcasting yang aman setelah memverifikasi rentang nilai. Downcasting ke tipe yang lebih kecil (mis. \texttt{np.int16} daripada \texttt{np.int32}) dapat menurunkan penggunaan memori hingga 75\% dan mempercepat transfer data antar CPU dan memori.

Alasan: Tipe data lebih kecil mengurangi ukuran data yang ditransfer antar bus, sehingga meningkatkan bandwidth dan mengurangi beban memori.

\item Untuk alokasi sementara, gunakan \texttt{numpy.empty()} dan isi secara in-place guna mengurangi alokasi berulang. Dengan menghindari alokasi memori dan inisialisasi tambahan, Anda dapat mengurangi overhead waktu dan fragmentasi memori.

Alasan: In-place writing meminimalkan alokasi dan fragmentasi, sehingga CPU lebih efisien.

\end{itemize}

\subsection{Contoh Singkat}

Sebagai lanjutan dari contoh singkat sebelumnya, berikut contoh konversi dtype secara eksplisit:

\begin{verbatim}

import numpy as np

data = np.array([10, 20, 30], dtype=np.int32)

##### Jika yakin nilai kecil, turunkan ke int8

data_small = data.astype(np.int8)

\end{verbatim}

Langkah ini mengilustrasikan cara sederhana menghemat memori. Namun, selalu periksa apakah rentang nilai dan operasi aritmetika berikutnya tetap valid setelah perubahan dtype. Jika dtype dipilih secara tidak tepat, nilai dapat terpotong atau overflow, yang dapat menghasilkan hasil perhitungan yang salah.

Dengan menerapkan prinsip-prinsip di atas, mahasiswa dapat merancang solusi komputasi yang lebih efisien baik dari segi memori maupun performa, sebuah keterampilan penting dalam pengolahan data skala besar.

#### Contoh implementasi perhitungan numerik dasar

Sebagai kelanjutan, mari kita lihat bagaimana prinsip-prinsip tersebut dapat diterapkan dalam perhitungan numerik dasar dengan NumPy.

\subsection{Perhitungan Numerik Dasar dengan NumPy}

Setelah memahami implikasi tipe data terhadap memori dan performa, langkah selanjutnya adalah mengaplikasikan array NumPy dalam perhitungan numerik dasar. Bagian ini memperkenalkan operasi aritmatika, fungsi matematika bawaan, statistik deskriptif, manipulasi array, operasi logika, penggabungan/pembagian array, dan mekanisme broadcasting. Penyajian berimbang antara teori singkat dan contoh kode bertujuan memberi kemampuan langsung kepada pembaca untuk bereksperimen.

Selanjutnya, kita akan mengilustrasikan operasi aritmatika dasar melalui contoh kode berikut.

\begin{verbatim}

import numpy as np

arr1 = np.array([1, 2, 3])

arr2 = np.array([4, 5, 6])

print(arr1 + arr2)   # [5 7 9]

\end{verbatim}

Operasi aritmatika elemen-per-elemen pada NumPy merupakan dasar penting untuk analisis data numerik. Setelah memahami implikasi tipe data terhadap memori dan performa, kita mulai mengaplikasikan array NumPy untuk perhitungan numerik dasar. Bagian ini menyoroti operasi aritmetika elemen-per-elemen — seperti penjumlahan, pengurangan, perkalian, pembagian, dan perpangkatan — serta fungsi matematika bawaan, statistik deskriptif, manipulasi array, operasi logika, penggabungan/pemisahan array, dan mekanisme broadcasting. Penjelasan singkat dipadukan dengan contoh kode agar pembaca dapat langsung bereksperimen. Berikut contoh operasi aritmatika dasar pada array.

Operasi aritmatika pada array memungkinkan transformasi data numerik secara efisien dan mendukung analisis statistik dasar. \subsubsection{Operasi Aritmatika pada Array}

Gunakan kontrol versi: simpan notebook di repository git, kombinasikan dengan konversi ke format yang lebih ramah diff (jika perlu). Berikut contoh sederhana operasi aritmatika pada array.

Contoh:

\begin{verbatim}

import numpy as np

arr1 = np.array([1, 2, 3])

arr2 = np.array([4, 5, 6])

print(arr1 + arr2)   # [5 7 9]

print(arr1 - arr2)   # [-3 -3 -3]

print(arr1 * arr2)   # [ 4 10 18]

print(arr1 / arr2)   # [0.25 0.4  0.5 ]

print(arr1 ** arr2)  # [   1   32  729]

\end{verbatim}

Perhatikan bahwa tipe data hasil operasi mengikuti aturan promosi tipe NumPy; bila diperlukan, konversi eksplisit dengan \texttt{astype()} membantu mengontrol presisi dan penggunaan memori. Secara umum, NumPy akan mempromosikan tipe yang lebih rendah ke tipe yang lebih tinggi (misalnya, integer ke float, float ke complex) agar hasilnya tidak kehilangan informasi. Hal ini penting ketika misalnya kita mengalikan array integer dengan array float—hasilnya otomatis menjadi float. Namun, bila kita memerlukan tipe tertentu (misalnya integer saja untuk efisiensi memori atau integer hasil bagi), kita dapat menggunakan \texttt{astype()} untuk mengkonversi secara eksplisit sebelum operasi atau setelahnya.

Melanjutkan pembahasan tentang tipe data hasil operasi, berikut ini fungsi matematika bawaan.

\subsubsection{Fungsi Matematika Bawaan}

Membahas fungsi-fungsi matematika dasar yang disediakan oleh NumPy, termasuk operasi trigonometri, eksponensial, logaritma, dan akar kuadrat, yang dapat diproses secara vectorized pada seluruh array.

NumPy menyediakan fungsi vektorized untuk operasi trigonometri, eksponensial, logaritma, dan akar. Fungsi-fungsi ini berjalan cepat karena diimplementasikan untuk bekerja pada seluruh array secara teroptimasi. Misalnya, fungsi `np.log` sering dipakai untuk menormalkan data yang skewed, sehingga distribusi menjadi lebih mendekati normal.

Berikut contoh penggunaannya:

Contoh:

\begin{verbatim}

arr = np.array([1.0, 2.0, 3.0])

print(np.sin(arr))   # [0.84147098 0.90929743 0.14112001]

print(np.cos(arr))   # [ 0.54030231 -0.41614684 -0.9899925 ]

print(np.exp(arr))   # [ 2.71828183  7.3890561  20.08553692]

print(np.log(arr))   # [0.         0.69314718 1.09861229]

print(np.sqrt(arr))  # [1.         1.41421356 1.73205081]

\end{verbatim}

\subsubsection{Statistik Deskriptif}

Pada bagian ini, kita membahas fungsi-fungsi statistik dasar yang sering dipakai dalam analisis data awal dengan menggunakan NumPy, seperti mean, median, std, var, min, max, dan sum.

Sebagai lanjutan dari pembahasan tentang statistik deskriptif, NumPy menyediakan fungsi ringkas untuk statistik dasar yang penting dalam analisis data awal: \texttt{mean}, \texttt{median} (via \texttt{numpy.median}), \texttt{std}, \texttt{var}, \texttt{min}, \texttt{max}, dan \texttt{sum}. \texttt{mean} memberi rata‑rata, berguna ketika ingin mengetahui pusat data. \texttt{median} menunjukkan nilai tengah, cocok untuk data dengan outlier. \texttt{std} menghitung deviasi standar, membantu menilai variasi. \texttt{var} menyajikan variansi, ukuran sebaran kuadrat. \texttt{min} dan \texttt{max} menampilkan nilai minimum dan maksimum, penting untuk batas data. \texttt{sum} menghitung total, berguna untuk agregasi. Fungsi‑fungsi ini menerima parameter \texttt{axis} untuk operasi pada dimensi tertentu. Perhatikan bahwa dengan menambahkan argumen \texttt{axis}, fungsi‑fungsi ini dapat menghitung statistik pada baris (axis=1) atau kolom (axis=0) array multi‑dimensi, sehingga sangat berguna untuk analisis matriks.

Contoh:

\begin{verbatim}

arr = np.array([1,2,3,4,5,6])

print(np.mean(arr))    # rata-rata = 3.5

print(np.median(arr))  # median = 3.5

print(np.std(arr))     # deviasi standar ~1.7078

print(np.var(arr))     # varian ~2.916666...

print(np.min(arr))     # nilai min = 1

print(np.max(arr))     # 6

print(np.sum(arr))     # 21

\end{verbatim}

\subsubsection{Manipulasi, Perbandingan, dan Logika}

Slicing dan indexing memungkinkan ekstraksi subset data untuk analisis lebih lanjut. NumPy juga mendukung operator perbandingan (\texttt{>}, \texttt{<}, \texttt{==}) dan operator logika bitwise untuk array boolean (\texttt{\&}, \texttt{|}, \texttt{\~})—ingat bahwa operator logika Python biasa (\texttt{and}, \texttt{or}) tidak berlaku elemen-per-elemen pada array.

Contoh singkat:

\begin{verbatim}

arr = np.array([10,20,30,40])

print(arr[1:3])   # [20 30]

print(arr[::2])   # [10 30]

print(arr > 25)   # [False False  True  True]

print((arr > 15) & (arr < 35))  # [False  True  True False]

\end{verbatim}

\subsubsection{Menggabungkan dan Membagi Array}

Penggabungan (concatenate, stack) dan pemisahan (split, hsplit, vsplit) memanipulasi struktur data dengan mengubah ukuran dan susunan elemen. Operasi ini bersifat eksplisit: kita secara manual menentukan bagaimana array digabungkan atau dibagi.

Fungsi \texttt{concatenate}, \texttt{stack}, \texttt{split}, \texttt{hsplit}, dan \texttt{vsplit} memang memudahkan rekonstruksi atau pemecahan dataset. Operasi ini *mengubah* bentuk array secara eksplisit, sehingga struktur yang baru dapat diproses lebih lanjut—misalnya dengan broadcasting. Sebaliknya, *broadcasting* tidak memodifikasi array apa pun; ia hanya menyesuaikan ukuran internalnya ketika melakukan operasi aritmatika. Dengan demikian, setelah Anda membuat sub‑array melalui \texttt{split}, Anda bisa menggunakan broadcasting untuk menyesuaikan ukuran sebelum menjumlahkan atau mengalikan. Pilih metode sesuai orientasi dimensi yang diinginkan (horizontal vs vertikal). Operasi ini mengubah bentuk array secara langsung, sekaligus mempersiapkan struktur yang kemudian dapat dipermudah oleh broadcasting. Misalnya, setelah \texttt{split} menghasilkan sub‑array dengan dimensi berbeda, kita dapat menggunakan broadcasting untuk menyesuaikan ukuran sebelum melakukan operasi aritmatika.

\subsubsection{Broadcasting}

Broadcasting memanipulasi ukuran array secara implisit saat melakukan operasi aritmatika, tanpa memodifikasi struktur aslinya.

Broadcasting merupakan mekanisme yang memungkinkan operasi antar array berdimensi berbeda tanpa perlu menyalin data. Ia tidak mengubah bentuk array yang terlibat; sebaliknya, selama evaluasi operasi, NumPy secara implisit menyesuaikan ukuran array sehingga dapat bertarung. Sebagai contoh, menjumlahkan vektor dan skalar atau menambahkan baris vektor ke setiap baris matriks. Untuk memanfaatkan broadcasting secara efektif, biasanya Anda menyiapkan array terlebih dahulu—misalnya dengan \texttt{concatenate} atau \texttt{split}—agar dimensi sudah cocok. Setelah itu, operasi aritmatika dapat dijalankan tanpa alokasi memori tambahan.

Berikut contoh sederhana:

Contoh:

\begin{verbatim}

arr1 = np.array([1,2,3])

arr2 = np.array([10])   # akan dibroadcast ke [10,10,10]

print(arr1 + arr2)      # [11 12 13]

\end{verbatim}

Penutup singkat: penguasaan operasi dasar ini membentuk fondasi analisis numerik yang lebih kompleks. Praktikkan contoh di atas dan eksplorasi parameter seperti \texttt{axis} serta pilihan tipe data untuk membangun kebiasaan pemrograman numerik yang efisien.

### Pandas, Pembersihan Data, Transformasi, EDA

Dengan landasan operasi dasar yang sudah dikuasai, kita siap melangkah ke tahap berikutnya. Setelah menguasai dasar‑dasar manipulasi data numerik dengan NumPy, kini saatnya kita beralih ke alat yang lebih canggih untuk analisis data tabular: Pandas. Dengan Pandas, kita dapat bekerja secara efisien dengan struktur data terorganisir seperti tabel, yang penting untuk pembersihan, penataan, dan eksplorasi data di dunia nyata.

- Gunakan Series bila hanya satu vektor data dengan indeks penting.

- Gunakan DataFrame bila diperlukan pengelolaan beberapa atribut per entitas atau operasi analitis yang melibatkan kolom dan baris. Analoginya, Series seperti satu kolom spreadsheet, sedangkan DataFrame adalah seluruh spreadsheet.

Setelah memahami perbedaan struktur, kita akan mempelajari teknik esensial: indexing dan seleksi data untuk mengakses data secara tepat, serta strategi mendeteksi dan menangani nilai hilang menggunakan fungsi‑fungsi Pandas.

#### Series/DataFrame, indexing, missing values

Berikutnya, kita akan memperkenalkan struktur data utama di Pandas.

Analoginya, Series seperti satu kolom di spreadsheet, sedangkan DataFrame seperti seluruh spreadsheet.

\section{Struktur Data Utama: Series dan DataFrame di Pandas}

Berdasarkan pemahaman tersebut, kita akan memanfaatkan Pandas. Setelah menguasai dasar‑dasar manipulasi data numerik dengan NumPy, saatnya beralih ke alat yang dirancang untuk analisis data tabular: Pandas. Pada bagian ini kita akan memperkenalkan dua objek fundamental—\texttt{Series} dan \texttt{DataFrame}—yang menjadi tulang punggung proses pembersihan, penataan, dan eksplorasi data. \texttt{Series} adalah array satu‑dimensi berasosiasi dengan indeks, cocok untuk satu vektor data di mana label indeks bermakna (misalnya deret waktu atau daftar atribut tunggal). Sebaliknya, \texttt{DataFrame} adalah struktur dua‑dimensi menyerupai tabel relasional: baris merepresentasikan entitas dan kolom merepresentasikan variabel, sehingga sangat berguna bila setiap entitas memiliki banyak atribut dan bila Anda melakukan operasi seperti pengelompokan, pivot, atau penggabungan.

Selain memahami perbedaan dan kapan memilih masing‑masing struktur, kita akan membahas alur kerja dasar: menentukan struktur yang tepat, mengakses data dengan teknik indexing dan seleksi, serta membersihkan nilai hilang. Untuk nilai hilang akan diperkenalkan metode seperti \texttt{.isna()}, \texttt{.dropna()}, \texttt{.fillna()} dan strategi imputasi sederhana agar analisis tetap akurat.

\subsection{Teknik Fundamental: Indexing dan Seleksi Data}

Indexing dan seleksi adalah operasi dasar yang harus dikuasai karena hampir setiap alur kerja pembersihan dan analisis bergantung padanya.

- Akses kolom pada \texttt{DataFrame}: \texttt{df['kolom']} mengembalikan sebuah \texttt{Series}. Ini cara paling umum.

- Pemilihan baris berdasarkan posisi: \texttt{df.iloc[i]} (posisi integer). Digunakan ketika urutan baris penting, misalnya memilih baris ke‑n dalam dataset. Potensi masalah: \texttt{.iloc} bekerja berdasarkan posisi, jadi bila indeks tidak bersusun atau memiliki nilai non‑integer, hasil tidak terduga; serta \texttt{.iloc} tidak menganggap label index, sehingga kesalahan dalam penggunaan indeks string akan memicu \texttt{IndexError}.

- Pemilihan berdasarkan label: \texttt{df.loc[label]} atau \texttt{df.loc[row_label, col_label]}. Digunakan untuk mengekstrak baris/kolom berdasarkan label index atau nama kolom. Potensi masalah: \texttt{.loc} menyertakan batas akhir (inclusive) sehingga jika tidak sadar bisa ambil lebih banyak baris; juga mengembalikan view atau copy tergantung situasi, sehingga perubahan tidak selalu memengaruhi \texttt{DataFrame} asli.

- Slicing dan boolean indexing: gunakan kondisi boolean untuk memilih subset, mis. \texttt{df[df['age'] > 30]}. Ini cocok untuk filter data berdasarkan kriteria. Potensi masalah: kondisi yang menghasilkan \texttt{NaN} akan diabaikan, dan penggunaan \texttt{.loc} dengan boolean array harus memiliki ukuran yang sama dengan index; bila tidak, akan memicu \texttt{ValueError}.

- Akses elemen tunggal: kombinasi \texttt{.loc} dan \texttt{.iloc}, mis. \texttt{df.loc[5, 'A']} atau \texttt{df.iloc[5,2]}.

Contoh ringkas (pseudo-code minimal untuk ilustrasi praktik):

Berikutnya, kita akan memperdalam teknik fundamental yang telah diperkenalkan dalam subbagian ini, yaitu indexing dan seleksi data. Teknik‑teknik ini menyiapkan fondasi bagi manipulasi DataFrame: memilih kolom, baris, atau elemen tertentu, serta membatasi data menggunakan kondisi. Pada bagian ini, kita akan mempelajari cara mengakses data berdasarkan posisi numerik maupun label, menggunakan slicing, indeks boolean, serta kombinasi \texttt{.loc} dan \texttt{.iloc} untuk operasi yang lebih spesifik. Semua contoh di bawah ini akan menunjukkan sintaks dasar dan praktik terbaik dalam pemilihan data di Pandas.

\begin{verbatim}

import pandas as pd

s = pd.Series([10, 20, 30], index=['a','b','c'])

df = pd.DataFrame({'A':[1,2,3], 'B':[4,5,6]})

##### akses

val = s['b']         # hasil 20

colA = df['A']       # Series

row2 = df.iloc[1]    # baris kedua

subset = df[df['A']>1]

\end{verbatim}

Perhatikan perbedaan semantik antara \texttt{[]} untuk kolom dan metode \texttt{.loc}/\texttt{.iloc} yang lebih eksplisit dan dapat menangani label non-unik atau pemilihan multi-dimensi.

\subsection{Identifikasi dan Penanganan Nilai yang Hilang (Missing Values)}

Setelah memahami perbedaan semantik antara penggunaan \texttt{[]}, \texttt{.loc}, dan \texttt{.iloc}, kita dapat melanjutkan ke topik penting berikutnya, yaitu identifikasi dan penanganan nilai yang hilang (missing values).

Nilai hilang sering muncul dalam dataset nyata dan dapat memengaruhi analisis statistik, model prediksi, maupun visualisasi. Oleh karena itu, penting untuk mengidentifikasi nilai hilang sejak dini dan menerapkan strategi penanganan yang sesuai. Pada bagian ini, kita akan membahas cara mendeteksi nilai hilang serta pendekatan penanganan umum, termasuk penghapusan, imputasi, dan interpolasi.

Nilai hilang adalah masalah umum dalam data nyata dan harus diidentifikasi lebih awal karena dapat memengaruhi statistik, model, dan visualisasi. Pilihan penanganan harus disesuaikan dengan karakter data dan tujuan analisis selanjutnya.

Selanjutnya, kita fokus pada proses deteksi nilai hilang.

Deteksi:

- df.isnull() atau df.isna() menghasilkan DataFrame boolean yang menunjukkan posisi nilai hilang.

- Agregasi deteksi: df.isnull().sum() memberikan jumlah nilai hilang per kolom.

Strategi penanganan:

- Penghapusan: df.dropna(axis=0) menghapus baris yang mengandung nilai hilang; axis=1 untuk kolom. Penghapusan dapat dipertimbangkan ketika dataset besar dan proporsi missing rendah, atau ketika baris/kolom tersebut tidak memiliki nilai penting bagi tujuan analisis. Namun, pada dataset kecil atau ketika nilai hilang berkorelasi dengan variabel target, sebaiknya hindari penghapusan karena dapat mengurangi informasi dan menurunkan performa model. Misalnya, gunakan `df.dropna()` ketika missing data kurang dari 5% dan tidak penting bagi analisis.

- Pengisian: df.fillna(value) mengisi nilai hilang dengan konstanta atau teknik lain (mis. mean, median). Contoh: df['A'].fillna(df['A'].mean(), inplace=True). Pilih mean atau median untuk variabel kontinu dengan distribusi simetris; gunakan mode untuk variabel kategorikal; untuk variabel skewed, pertimbangkan imputation berbasis percentiles. Pengisian ini cocok bila tujuan analisis adalah deskriptif atau prediktif dengan model yang toleran terhadap bias kecil. Gunakan `fillna` dengan mean ketika data terdistribusi normal.

- Interpolasi: df.interpolate() berguna untuk deret waktu, mengestimasi nilai yang hilang berdasarkan tetangga. Metode linier paling umum, tetapi untuk data nonlinier dapat menggunakan cubic atau time-based. Interpolasi harus dipakai bila data memiliki urutan kronologis dan missing terjadi secara sporadis; hindari jika missing bersifat acak atau data tidak teratur. Misalnya, gunakan `df.interpolate(method='linear')` untuk mengisi satu hari hilang pada seri waktu harian.

- Imputasi lanjutan: untuk skenario statistik atau machine learning, gunakan teknik imputasi seperti KNN-Imputer atau model prediktif yang tersedia di scikit-learn. Metode ini memanfaatkan informasi multivariat dan cocok untuk model supervised learning, tetapi memerlukan pemilihan parameter dan cross-validation. Gunakan saat proporsi missing tinggi dan ketika nilai yang hilang dapat memengaruhi prediksi akhir.

Metode kunci yang sering digunakan:

- \texttt{isnull()}, \texttt{notnull()}

- \texttt{dropna()}

- \texttt{fillna()}

Praktik terbaik:

- Selalu laporkan jumlah nilai hilang per kolom sebelum mengambil tindakan.

- Pilih strategi berdasarkan konteks: apakah nilai hilang bersifat acak (MCAR), tergantung pada variabel lain (MAR), atau sistematik (MNAR).

- Jika mengisi nilai, dokumentasikan metode pengisian agar eksperimen dapat direproduksi.

\subsection{Catatan Penutup}

Memahami kapan menggunakan \texttt{Series} versus \texttt{DataFrame}, menguasai indexing/seleksi, serta menyiapkan prosedur deteksi dan penanganan nilai hilang merupakan fondasi kuat untuk tahap pembersihan dan eksplorasi data selanjutnya. Langkah praktik yang sering menyusul adalah menyatukan berbagai sumber data menjadi satu kesatuan analitis—teknik penggabungan (\textit{merge}/join), penyusunan ulang (concat), serta pendekatan untuk data deret waktu akan dibahas pada bagian berikutnya, disertai penjelasan konseptual dan contoh penggunaan di Pandas.

Memahami kapan menggunakan \texttt{Series} versus \texttt{DataFrame}, menguasai indexing/seleksi, serta menyiapkan prosedur deteksi dan penanganan nilai hilang merupakan fondasi kuat untuk tahap pembersihan dan eksplorasi data selanjutnya. Selanjutnya, kita akan membahas operasi transformasi kolom, penggabungan (\textit{merge}) antar tabel, dan teknik grouping yang berguna untuk analisis fitur lebih lanjut.

\subsection{Menggabungkan dan Menata Data}

Setelah mengenal struktur Series dan DataFrame serta teknik dasar pembersihan, langkah berikutnya yang kerap ditemui dalam praktik adalah menyatukan berbagai sumber data menjadi satu kesatuan analitis. Penggabungan data seringkali menyorot atau memperburuk masalah nilai hilang yang sebelumnya tersembunyi. Pada bagian ini dibahas teknik penggabungan (merge/join), penyusunan ulang (concat), serta pendekatan untuk data deret waktu—semua disertai penjelasan konseptual dan contoh penggunaan di Pandas.

#### Merge/Join, concatenate, dan waktu kerja data

Selanjutnya, kita akan melanjutkan pembahasan dengan topik penggabungan dan penataan data. \section{Menggabungkan dan Menata Data}

Sebagai lanjutan dari pembahasan di atas, berikut kita rinci cara penggabungan data menggunakan fungsi \texttt{merge} dan metode \texttt{join}.

Penggabungan dengan \texttt{merge} dan \texttt{join}

Konsep dasar penggabungan adalah menyelaraskan baris antar tabel berdasarkan kunci (key) yang sama. Pada Pandas, \texttt{merge} menyediakan kontrol eksplisit terhadap jenis penggabungan: \emph{inner}, \emph{left}, \emph{right}, dan \emph{outer}. Secara singkat:

- \emph{inner}: hanya menyertakan baris yang memiliki kunci di kedua tabel, seolah‑seolah kita hanya menampilkan karyawan yang hadir di dua jadwal shift berbeda.

- \emph{left}: mempertahankan semua baris dari tabel kiri dan menambahkan kolom dari pasangan yang cocok, seperti menambahkan semua tamu dari undangan pertama dan menambahkan informasi tambahan dari undangan kedua bila ada.

- \emph{right}: mempertahankan semua baris dari tabel kanan dan menambahkan kolom dari pasangan yang cocok,

- \emph{right}: mempertahankan semua baris dari tabel kanan dan menambahkan kolom dari pasangan yang cocok, seolah‑seolah kita menambahkan semua tamu dari undangan kedua dan mengisi data dari undangan pertama bila ada.

- \emph{outer}: menyertakan semua baris dari kedua tabel, mengisi nilai yang hilang dengan NaN, seperti menampilkan semua anggota dari dua klub, menandai yang tidak ada di salah satu klub sebagai kosong.

Sintaks tipikal:

\begin{verbatim}

df_left = pd.DataFrame({'key': [1, 2, 3], 'A': ['a', 'b', 'c']})

df_right = pd.DataFrame({'key': [2, 3, 4], 'B': ['x', 'y', 'z']})

merged = pd.merge(df_left, df_right, how='left', on='key')

\end{verbatim}

Fungsi \texttt{join} pada DataFrame lebih natural digunakan saat ingin menggabungkan berdasarkan indeks atau ketika operasi sederhana (left/inner) sudah memadai. \texttt{join} secara otomatis mengacu pada indeks, sedangkan \texttt{merge} memungkinkan penggabungan dengan kolom kunci yang eksplisit. Pilih \texttt{join} bila struktur data Anda sudah terindex, dan pilih \texttt{merge} bila Anda perlu kontrol lebih lanjut atau kunci berbeda di setiap tabel. Output dari contoh \texttt{pd.merge} di atas menghasilkan DataFrame dengan kolom 'key', 'A', dan 'B', di mana baris dengan key 1 memiliki nilai NaN pada kolom B karena tidak ada pasangan di df_right.

\begin{verbatim}

df_left = pd.DataFrame({'A': ['a', 'b', 'c']}, index=[1, 2, 3])

df_right = pd.DataFrame({'B': ['x', 'y', 'z']}, index=[2, 3, 4])

joined = df_left.join(df_right, how='inner')

\end{verbatim}

Pilih \texttt{merge} ketika penggabungan kompleks diperlukan (mis. penggabungan multi-kolom atau pengaturan indikator), dan \texttt{join} ketika struktur indeks sudah rapi dan operasi lebih sederhana. Pada contoh di atas, \texttt{df_left.join(df_right, how='inner')} menghasilkan DataFrame dengan indeks 2 dan 3, serta kolom 'A' dan 'B', menghilangkan baris yang tidak cocok.

Setelah memahami kapan harus memakai \texttt{merge} atau \texttt{join}, kita akan melihat alternatif lain yaitu \texttt{concat}.

\subsection{Menyatukan Data dengan \texttt{concat}}

\texttt{concat} berguna untuk menumpuk (stack) DataFrame secara vertikal atau menyatukan kolom secara horizontal tanpa pencocokan kunci. Contoh vertikal (axis=0) menggabungkan baris dari beberapa file historis menjadi satu tabel berurutan; pada operasi ini indeks asli setiap DataFrame biasanya dipertahankan kecuali diatur \texttt{ignore_index=True}. Contoh horizontal (axis=1) menambahkan kolom baru ke setiap baris berdasarkan urutan yang sama; di sini indeks baris akan di‑align secara otomatis, dan bila indeks tidak cocok akan diisi dengan \texttt{NaN}. Perbedaan utama adalah bahwa pada \texttt{axis=0} penggabungan menambah baris, sedangkan pada \texttt{axis=1} penggabungan menambah kolom, sehingga perilaku penanganan indeks berbeda.

Visualisasi sederhana:

\begin{verbatim}

# Tabel A

id  nilai

0   1      10

1   2      20

# Tabel B

id  nilai

0   3      30

1   4      40

\end{verbatim}

Axis=0 (stacking rows):

\begin{verbatim}

pd.concat([A, B], axis=0)

# Hasil

id  nilai

0   1      10

1   2      20

0   3      30

1   4      40

\end{verbatim}

Axis=1 (adding columns):

\begin{verbatim}

pd.concat([A, B], axis=1)

# Hasil

id  nilai  id  nilai

0   1      10   3      30

1   2      20   4      40

\end{verbatim}

\begin{verbatim}

combined = pd.concat([df1, df2, df3], axis=0, ignore_index=True)

\end{verbatim}

Gunakan \texttt{ignore_index=True} bila indeks asli tidak relevan, terutama pada \texttt{axis=0} agar indeks baru diberi nomor berurutan. Untuk penggabungan horizontal (\texttt{axis=1}), \texttt{ignore_index} tidak mempengaruhi kolom, namun penanganan indeks baris tetap di‑align; bila baris tidak memiliki pasangan pada salah satu DataFrame akan muncul \texttt{NaN}. Parameter \texttt{join} dapat disesuaikan: \texttt{join='inner'} memfilter baris yang tidak cocok sehingga hanya indeks yang ada di semua DataFrame yang disimpan, sementara \texttt{join='outer'} (default) mengisi baris yang tidak memiliki pasangan dengan \texttt{NaN}. Penyesuaian ini penting untuk mengontrol hasil penggabungan baik vertikal maupun horizontal.

Perbedaan prinsip antara \texttt{merge}/\texttt{join} dan \texttt{concat} terletak pada cara mereka menggabungkan data: \texttt{merge}/\texttt{join} melakukan pencocokan baris berdasarkan nilai kunci pada kolom atau indeks, sementara \texttt{concat} hanya menyusun baris secara struktural tanpa mempertimbangkan kunci. Jadi, \texttt{merge}/\texttt{join} lebih cocok ketika data memiliki hubungan melalui kolom kunci, sedangkan \texttt{concat} lebih tepat untuk menyusun ulang data yang tidak memerlukan pencocokan kolom tertentu.

Sehubungan dengan penjelasan di atas tentang perbedaan merge/join dan concat, berikut adalah studi kasus penggabungan data penjualan dan pelanggan.

\subsection{Studi Kasus: Menggabungkan Data Penjualan dan Pelanggan}

Dalam praktik, dua tabel umum adalah data penjualan dan data pelanggan. Langkah ringkas:

\begin{enumerate}

\item Pastikan kolom kunci (mis. \texttt{id_pelanggan}) bertipe sama di kedua tabel.

\item Tentukan jenis penggabungan: bila ingin semua transaksi dan info pelanggan bila tersedia gunakan \texttt{left}. Hal ini memastikan semua baris dari tabel penjualan tetap ada, meskipun tidak ada data pelanggan yang cocok, sehingga analisis tidak kehilangan transaksi. Jika pelanggan tidak terdaftar, kolom data pelanggan akan bernilai NaN, yang dapat mempengaruhi analisis segmentasi pelanggan.

\end{enumerate}

Contoh:

\begin{verbatim}

merged = pd.merge(penjualan_df, pelanggan_df,

left_on='id_pelanggan', right_on='id', how='left')

\end{verbatim}

Hasilnya memudahkan analisis total penjualan per segmen pelanggan, deteksi transaksi tanpa informasi pelanggan, dan pembersihan lebih lanjut.

\section{Data Deret Waktu (Time Series)}

Deret waktu memerlukan perlakuan khusus karena urutan temporalnya. Pada bagian ini kita akan membahas operasi kunci yang sering digunakan saat bekerja dengan data waktu, antara lain: indeksasi waktu, resampling, dan agregasi bergerak (rolling). Pandas menyediakan utilitas yang memudahkan identifikasi, pemuatan, slicing, resampling, dan agregasi bergerak.

Sebagai lanjutan dari pembahasan tentang Data Deret Waktu, deret waktu memerlukan perlakuan khusus karena urutan temporalnya. Karena hubungan antar nilai tergantung pada posisi waktunya, analisis dan transformasi memerlukan pengelolaan interval yang tepat. Pandas menyediakan utilitas untuk identifikasi, pemuatan, slicing, resampling, dan agregasi bergerak.

Seperti yang telah dibahas sebelumnya, Pandas menawarkan berbagai utilitas untuk deret waktu. Karena data ini bergantung pada waktu, indeks berbasis tanggal/waktu menjadi kunci untuk operasi seperti resampling atau pergeseran.

\subsection{Indeksasi dan Pemotongan Berdasarkan Periode}

Mengonversi kolom tanggal menjadi tipe \texttt{DatetimeIndex} sangat menguntungkan karena:

- Pandas mengenali nilai-nilai sebagai waktu sehingga dapat memanfaatkan operasi berbasis waktu seperti *slicing*, *resampling*, dan *pengelompokan* secara otomatis.

- Index tersebut memudahkan pencarian dan filtering dengan format string yang intuitif (misalnya ``2021-01:2021-03``).

- Kompatibilitas dengan fungsi-fungsi khusus time series seperti \texttt{asfreq} atau \texttt{rolling} menjadi lebih efisien.

Konversi kolom tanggal menjadi tipe \texttt{DatetimeIndex} merupakan langkah awal:

Konversi kolom tanggal menjadi tipe \texttt{DatetimeIndex} merupakan langkah awal:

\begin{verbatim}

df['tanggal'] = pd.to_datetime(df['tanggal'])

df = df.set_index('tanggal')

\end{verbatim}

Setelah menjadi indeks waktu, pemotongan berbasis rentang tanggal mudah dilakukan:

\begin{verbatim}

df['2022-01-05':'2022-01-07']

\end{verbatim}

Output ini memilih baris yang tanggalnya berada di antara 5 sampai 7 Januari 2022, termasuk kedua batasnya.

Teknik ini penting untuk ekstraksi jendela analisis dan visualisasi subset temporal.

Dengan memahami pentingnya teknik ini, selanjutnya kita akan membahas:

\subsection{Resampling dan Agregasi Periodik}

Resampling mengubah frekuensi data (mis. harian ke mingguan atau bulanan) sambil menerapkan fungsi agregasi. Pilihan fungsi agregasi (mis. `sum` vs. `mean`) harus disesuaikan dengan tujuan analisis; misalnya, jika Anda ingin mengetahui total nilai yang terjadi dalam periode tertentu, gunakan `sum`, sedangkan jika Anda ingin mengetahui rata‑rata per periode, gunakan `mean`. Dengan begitu, hasil resampling akan mencerminkan fokus analisis yang tepat.

Sederhananya, resampling adalah seperti menyalin satu lembar catatan harian ke dalam buku mingguan: Anda memilih apa yang akan dikumpulkan (jumlah atau rata-rata) agar cerita yang dihasilkan sesuai tujuan.

\begin{verbatim}

weekly = df.resample('W').sum()  # 'W' indicates weekly resampling

monthly = df.resample('M').mean()  # 'M' indicates monthly resampling

\end{verbatim}

Pilih pengukuran agregasi sesuai konteks (sum untuk volume, mean untuk rata-rata).

Selanjutnya, mari kita lihat bagaimana agregasi bergerak dapat digunakan setelah memilih pengukuran agregasi yang tepat.

\subsection{Rolling Aggregation (Agregasi Bergerak)}

Rolling digunakan untuk menghitung statistik bergerak (mis. rata-rata bergerak); parameter `window` menentukan jumlah periode yang dihitung, berguna untuk meredam fluktuasi dan mengamati tren:

Window size menentukan seberapa banyak periode yang akan dipertimbangkan dalam perhitungan; semakin besar window, maka pergerakan yang sangat fluktuatif akan diratakan, memberi pandangan tren jangka menengah.

Perhitungan di awal urutan akan menghasilkan NaN karena tidak cukup data sebelumnya untuk mengisi jendela penuh.

\begin{verbatim}

rolling_mean = df['nilai'].rolling(window=3).mean()

\end{verbatim}

Nilai awal akan berisi NaN hingga ukuran `window` terpenuhi; ini merupakan hasil yang diharapkan, karena pada posisi awal tidak ada cukup data sebelumnya untuk menghitung rata‑rata; mean tidak terdefinisi sehingga Pandas menampilkan NaN. Interpretasikan nilai ini sesuai tujuan analisis.

Keseluruhan teknik ini—penggabungan tabel, penyusunan file historis, dan pengolahan deret waktu—membentuk alur kerja yang sering berulang dalam proyek data science. Pada bagian selanjutnya akan dibahas visualisasi deret waktu dan contoh pipeline praktis yang menggabungkan semua langkah ini.

#### GroupBy, agregasi, dan transformasi

Selanjutnya, kita akan membahas operasi GroupBy pada Pandas, yang merupakan bagian praktis dari alur kerja data science.

\section{Operasi GroupBy pada Pandas: Konsep Dasar dan Aplikasi}

Operasi GroupBy terdiri dari tiga tahap konseptual: pemisahan (split) dataset menjadi grup berdasarkan satu atau beberapa kunci, penerapan (apply) fungsi agregasi atau transformasi pada setiap grup, dan penggabungan (combine) hasil kembali menjadi struktur yang terkelola. Di Pandas, langkah ini diinisiasi melalui metode \texttt{groupby()} pada objek \texttt{DataFrame} atau \texttt{Series}. Pemilihan kunci pengelompokan dapat berupa satu kolom tunggal, daftar kolom, atau kombinasi antara kolom dan indeks. Berikutnya, kita akan mempelajari sintaks dan contoh penggunaan GroupBy secara praktis.

Visual analoginya dapat dipahami dengan membayangkan sebuah peti kunci. Pertama, Anda memisahkan kertas berwarna ke dalam kotak kecil berdasarkan warna (split). Kemudian, di setiap kotak kecil Anda menghitung jumlah kertas (apply). Akhirnya, Anda menggabungkan semua kotak kecil kembali ke dalam satu peti utama (combine). Analogi ini menekankan bahwa proses grupby adalah serangkaian tindakan pemisahan, aplikasi, dan penggabungan yang terstruktur.

\subsection{Pengelompokan Data: Sintaks dan Contoh}

Sebagai ilustrasi, misalkan terdapat DataFrame transaksi dengan kolom \texttt{produk}, \texttt{harga}, dan \texttt{jumlah}. Untuk menghitung total penjualan per produk dapat dilakukan secara langsung menggunakan metode \texttt{.sum()} atau \texttt{.agg()}. Contoh sederhana:

\begin{verbatim}

# Menghitung total penjualan per produk menggunakan sum()

total_penjualan = df.groupby('produk')['harga'].sum()

# Atau menggunakan agg()

total_penjualan = df.groupby('produk').agg({'harga':'sum'})

print(total_penjualan)

\end{verbatim}

# Setelah itu, hasil dari setiap grup digabung (combine) menjadi satu DataFrame.

total_per_produk = grp.apply(lambda g: (g['harga'] * g['jumlah']).sum())

# (Tidak ada blok akhir khusus; kode di atas sudah lengkap.)

Alternatif yang lebih ringkas memanfaatkan agregasi bawaan:

\begin{verbatim}

total_per_produk = df.assign(total=df['harga']*df['jumlah'])  # Membuat kolom 'total' sementara memudahkan perhitungan agregat per produk. \

.groupby('produk')['total'].sum()

\end{verbatim}

Hasil pengelompokan ini memudahkan analisis per-item tanpa harus memanipulasi keseluruhan dataset.

Dengan hasil pengelompokan tersebut, kita dapat melanjutkan ke fungsi agregasi umum.

\subsection{Fungsi Agregasi Umum}

Pandas menyediakan fungsi agregasi dasar seperti \texttt{mean()}, \texttt{sum()}, \texttt{count()}, \texttt{max()}, dan \texttt{min()}, yang dapat digunakan untuk merangkum nilai dalam setiap grup. Fungsi-fungsi ini dapat dipanggil langsung pada objek hasil \texttt{groupby} atau menggunakan \texttt{agg()} untuk mengeksekusi beberapa fungsi sekaligus.

Pandas menyediakan sejumlah fungsi agregasi yang sering digunakan untuk merangkum setiap grup:

- \texttt{mean()}: rata-rata nilai pada grup.

- \texttt{sum()}: jumlah total.

- \texttt{count()}: jumlah baris atau entri.

- \texttt{max()}, \texttt{min()}: nilai ekstrem.

Fungsi-fungsi ini dapat diterapkan langsung pada objek hasil \texttt{groupby} atau melalui \texttt{agg()}, sebuah alat yang sangat berguna untuk menerapkan berbagai fungsi sekaligus:

Anda juga dapat memasukkan fungsi kustom ke dalam \texttt{agg()}, sehingga sangat fleksibel.

\begin{verbatim}

summary = df.groupby('kelas')['nilai'].agg(['count','mean','min','max'])

\end{verbatim}

\subsection{Transformasi pada Setiap Grup}

Metode \texttt{transform()} memungkinkan penerapan fungsi yang mengembalikan objek dengan ukuran sama seperti input, sehingga hasilnya dapat digabungkan kembali ke DataFrame asal. Transform dapat juga digunakan untuk membuat fitur baru yang merefleksikan statistik per grup, seperti selisih nilai dengan rata-rata grup atau standar deviasi grup. Sebagai perbandingan, fungsi agregasi seperti \texttt{sum()}, \texttt{mean()}, dll., mengurangi ukuran data menjadi satu nilai per grup. Transformasi berguna ketika ingin menghitung statistik per grup tetapi tetap mempertahankan struktur baris asli, misalnya untuk normalisasi, pembuatan fitur baru, atau deteksi outlier berbasis grup.

Sebagai contoh, berikut adalah implementasi transform pada DataFrame:

\begin{verbatim}

df['relatif'] = df.groupby('kelas')['nilai'].transform(lambda x: x - x.mean())

Penghitungan selisih ini sering dipakai karena memberi ukuran sejauh mana setiap nilai menyimpang dari rata‑rata grup, yang membantu dalam normalisasi, pembuatan fitur, atau identifikasi outlier.

\end{verbatim}

Pendekatan ini berguna untuk normalisasi, pembuatan fitur baru, atau deteksi outlier berbasis grup. Perbedaannya dengan agregasi adalah bahwa transformasi tidak menghilangkan baris; ia hanya menambahkan atau mengganti kolom dengan nilai yang dihitung per grup.

\subsection{Menggabungkan Agregasi dan Transformasi}

Seringkali kita perlu melakukan dua langkah secara berurutan: pertama, menghitung nilai agregat per grup; kedua, menerapkan transformasi yang bergantung pada agregat tersebut. Pada contoh berikut kita akan mengolah data transaksi bank dengan kolom \texttt{tanggal}, \texttt{jenis\_transaksi}, dan \texttt{jumlah}. Kita akan menghitung total per (tanggal, jenis) terlebih dahulu, lalu menghitung persentase tiap jenis terhadap total harinya. Setelah itu, kita akan menampilkan implementasi gabungan keduanya, dengan penjelasan singkat tentang apa yang dicapai setiap baris kode.

Berikut adalah contoh kode yang menunjukkan bagaimana dua langkah tersebut dapat diimplementasikan secara eksplisit.

\begin{verbatim}

tot = df.groupby(['tanggal', 'jenis_transaksi'])['jumlah'].sum()

# Hitung total per pasangan (tanggal, jenis)

df['persentase'] = df.set_index(['tanggal', 'jenis_transaksi'])['jumlah'].div(tot, level=[0, 1]) * 100

daily_total = tot.groupby(level=0).transform('sum')

# Hitung total harian (jumlah semua jenis pada tiap tanggal)

pct = tot / daily_total

# Persentase tiap jenis transaksi dibandingkan dengan total harian

\end{verbatim}

Untuk menghemat baris kode, kita dapat memanfaatkan fungsi \texttt{transform} sehingga tidak perlu membuat dua buah variabel terpisah. Cara ini langsung menghitung total harian dan persentasenya dalam satu langkah, sekaligus menjelaskan apa yang dihitung oleh setiap transformasi.

\begin{verbatim}

daily_total = df.groupby(['tanggal'])['jumlah'].transform('sum')

# total harian per tanggal

pct = df['jumlah'] / daily_total

# persentase setiap transaksi terhadap total harinya

df['pct_per_jenis'] = df['jumlah'] / daily_total

\end{verbatim}

\subsection{Catatan Praktis}

Sebagai lanjutan dari catatan praktis, berikut langkah berikutnya: misalnya, menghitung rata-rata penjualan per kota.

- Pilih kunci pengelompokan yang mencerminkan pertanyaan analitis Anda.

- Pertimbangkan performa: kunci dengan cardinalitas tinggi atau tipe data kompleks dapat memperlambat proses, jadi evaluasi apakah kunci tersebut benar-benar diperlukan.

- Gunakan `agg()` untuk ringkasan multi-metode dan `transform()` saat hasil harus sejajar dengan baris asli, misalnya, `df.groupby('kota').agg({'penjualan':'sum', 'kualitas':'mean'})`

- Perhatikan bahwa fungsi agregasi yang berat (mis. `apply`) dapat memicu overhead; gunakan fungsi built‑in bila memungkinkan.

- Perhatikan performa pada dataset besar; pertimbangkan `categorical` dtype atau sampling bila diperlukan, misalnya, ubah kolom 'kota' menjadi dtype categorical agar memori berkurang.

- Pemilihan tipe data kunci dan fungsi transformasi juga mempengaruhi waktu eksekusi; gunakan tipe data yang efisien dan hindari operasi berat pada setiap baris.

Bagian ini memperkuat kemampuan analitik pada tingkat grup dan mempersiapkan pembaca untuk menggabungkan teknik grouping dengan metode lain seperti resampling time series atau pivoting untuk analisis lanjutan. Memilih kunci grouping yang tepat dan fungsi agregasi/transformation yang efisien dapat menghemat waktu proses dan meminimalkan penggunaan memori, contoh: `df.groupby('kota').resample('M').sum()`.

#### Eksplorasi data & visualisasi: deskriptif, korelasi, outlier

##### Memahami Statistik Deskriptif dan Hubungan Antar Variabel

Setelah memahami bagaimana teknik grouping dapat meningkatkan analisis, kita sekarang beralih ke pemahaman statistik deskriptif dan hubungan antar variabel. Memahami Statistik Deskriptif dan Hubungan Antar Variabel

Pada tahap awal analisis, kita perlu memahami karakteristik dasar setiap fitur serta hubungan antar fitur. Statistik deskriptif memberikan gambaran numerik singkat mengenai data. Beberapa ukuran penting yang sering digunakan adalah:

- Mean: rata-rata aritmetika.

- Median: nilai tengah setelah data diurutkan.

- Standar deviasi: ukuran dispersi di sekitar mean.

- Kuartil (Q1, Q2, Q3): membagi distribusi menjadi empat bagian.

Penjelasan ini digabungkan dengan contoh kode Python yang dapat langsung dijalankan dalam lingkungan praktikum.

###### Statistik Ringkasan Esensial

Berikutnya, kita uraikan beberapa ukuran penting tersebut:

- mean: rata-rata aritmetika. Nilainya membantu menilai skala dan bias, yang dapat mempengaruhi parameter model regresi.

- median: nilai tengah setelah data diurutkan. Menyediakan ukuran pusat yang tahan terhadap outlier, berguna untuk memahami distribusi saat memutuskan metode normalisasi. Median berguna ketika data miring karena tidak terpengaruh oleh nilai ekstrim.

- standar deviasi: ukuran dispersi di sekitar mean. Menunjukkan sebaran data dan membantu mengidentifikasi heteroscedasticity, yang berdampak pada validitas model linier. Standar deviasi membantu mengukur sebaran data dan penting untuk menilai asumsi normalitas model linier.

- kuartil (Q1, Q2, Q3): membagi distribusi menjadi empat bagian. Menunjukkan sebaran dan memungkinkan deteksi outlier melalui IQR, yang penting sebelum pemilihan algoritma klasifikasi. Kuartil membantu mendeteksi outlier melalui IQR dan penting sebelum pemilihan algoritma klasifikasi.

Contoh penerapan menggunakan Pandas: Kode berikut menghitung statistik dasar dan menilai implikasinya pada pemilihan model.

```python

import pandas as pd

###### Visualisasi Distribusi Data

data = {'Variabel1': [10, 12, 9, 15, 11],

'Variabel2': [100, 110, 95, 120, 105],

'Variabel3': [1.2, 1.5, 1.1, 1.8, 1.3]}

df = pd.DataFrame(data)

##### Deteksi Nilai Pencilan dengan Z-score

mean = df['Variabel2'].mean()

median = df['Variabel2'].median()

std = df['Variabel2'].std()

kuartil = df['Variabel2'].quantile([0.25, 0.5, 0.75])

print("Mean:", mean)

print("Median:", median)

print("Standar Deviasi:", std)

print("Kuartil:\n", kuartil)

# Interpretasi: Mean menunjukkan rata-rata nilai Variabel2, median adalah nilai tengah, std menggambarkan sebaran data, dan kuartil (25%, 50%, 75%) menunjukkan distribusi nilai dalam dataset.

```

Interpretasikan hasil untuk menentukan apakah distribusi simetris atau condong (skewness), serta apakah dispersi cukup besar untuk memerlukan transformasi.

##### Visualisasi Distribusi Data

Setelah menafsirkan hasil distribusi, kita dapat melanjutkan ke analisis hubungan antar fitur. Bagian ini berfokus pada matriks korelasi sebagai alat awal identifikasi pola antar fitur. Koefisien Pearson mengukur kekuatan dan arah hubungan linear antara dua variabel (nilai antara -1 dan 1). Matriks korelasi berguna sebelum membangun model prediktif. Pada heatmap, nilai yang mendekati +1 menunjukkan korelasi positif kuat, sedangkan nilai mendekati -1 menunjukkan korelasi negatif kuat; nilai di sekitar 0 berarti tidak ada hubungan linear. Warna pada heatmap menampilkan intensitas korelasi: warna merah terang menandakan korelasi positif kuat, warna biru terang menunjukkan korelasi negatif kuat, sementara abu‑abu menandakan hubungan nol. Nilai korelasi tinggi dapat mengindikasikan multikolinearitas yang harus diperhatikan saat memilih fitur.

Contoh perhitungan dan visualisasi korelasi:

Heatmap ini memudahkan identifikasi pasangan fitur dengan korelasi tinggi; fitur yang sangat berkorelasi dapat dipertimbangkan untuk dihilangkan atau digabungkan agar model tidak mengalami multikolinearitas.

Untuk menghitung matriks korelasi yang akan kita visualisasikan, jalankan kode berikut:

```python

import seaborn as sns

import matplotlib.pyplot as plt

# Visualisasikan matriks korelasi sebagai heatmap

plt.figure(figsize=(6,4))

sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=" .2f")  # Warna merah terang = korelasi +1, biru terang = korelasi -1, abu‑abu = 0

plt.title('Matriks Korelasi')

plt.show()

```

Perhatikan pasangan variabel dengan korelasi tinggi (positif atau negatif) karena dapat mengindikasikan multikolinearitas atau hubungan kuat yang relevan untuk analisis selanjutnya.

### Deteksi Nilai Pencilan dengan Z-score

Sebagai lanjutan, deteksi nilai pencilan (outlier) penting karena dapat memengaruhi statistik agregat dan kinerja model. Dalam analisis data, terdapat berbagai metode deteksi outlier: analisis statistik (z‑score, IQR), teknik visualisasi (boxplot, scatter plot), serta algoritma machine learning (DBSCAN, Isolation Forest). Tujuannya adalah mengidentifikasi titik data yang menyimpang secara signifikan sehingga dapat diperbaiki, dikeluarkan, atau dianalisis lebih lanjut. Salah satu metode statistik yang paling sederhana dan umum adalah menggunakan z‑score: Setelah outlier teridentifikasi, langkah selanjutnya bisa berupa menghapusnya, melakukan transformasi, atau mengisi nilai yang hilang.

- z = (x - mean) / std

- Sebagai aturan praktis, nilai dengan |z| > 2 atau 3 dapat dianggap outlier tergantung konteks.

Implementasi z-score:

```python

import numpy as np

mean = df['Variabel2'].mean()

std = df['Variabel2'].std()

z_score = (df['Variabel2'] - mean) / std

outlier = df[np.abs(z_score) > 2]

print("Outlier:\n", outlier)

```

Setelah mengidentifikasi outlier, keputusan selanjutnya meliputi verifikasi data sumber, transformasi, atau penghapusan tergantung tujuan analisis.

### Visualisasi Distribusi Data

Berdasarkan langkah yang telah dijelaskan sebelumnya, langkah berikutnya adalah memvisualisasikan distribusi data. Bagian ini menjelaskan histogram dan plot kepadatan (KDE) sebagai contoh utama visualisasi distribusi data. Histogram menampilkan frekuensi nilai dalam interval (bin), sementara KDE menggambarkan distribusi secara lebih halus. Bentuk histogram dan puncak KDE memberi petunjuk mengenai sebaran, termasuk ketidaksimetrian (skewness). Sebagai contoh, histogram yang panjang di sisi kanan menandakan skewness kanan, sedangkan puncak KDE yang tidak simetris menunjukkan pola serupa. Ketika data menunjukkan ketidaksimetrian, transformasi seperti log, sqrt, atau Box‑Cox sering dipakai untuk mendekati normalitas, yang meningkatkan performa model berbasis asumsinya. Selain histogram dan KDE, teknik visualisasi lain seperti boxplot, violin plot, dan scatter plot juga berguna untuk mengeksplorasi pola sebaran, outlier, dan hubungan antar fitur dalam data. Pada histogram, puncak yang lebih panjang di satu sisi menunjukkan skewness, sementara pada plot KDE, ketidaksimetrian puncak dapat langsung dilihat.

Contoh membuat histogram dan KDE:

```python

plt.figure(figsize=(6,4))

plt.hist(df['Variabel2'], bins=10, alpha=0.6, color='skyblue', edgecolor='black')

sns.kdeplot(df['Variabel2'], color='red')

plt.title('Histogram dan KDE Variabel2')

plt.xlabel('Nilai')

plt.ylabel('Frekuensi / Density')

plt.show()

```

Visualisasi ini membantu menentukan skewness, multimodalitas, dan kebutuhan transformasi (mis. log-transform).

## Pembelajaran Mesin, NLP, dan Deployment

### Pembelajaran Mesin Dasar: supervised & evaluasi

#### Konsep supervised vs unsupervised; pipeline

\section*{Bab 1: Perbedaan Fundamental antara Pembelajaran Mesin Supervised dan Unsupervised}

Pembelajaran mesin sering kali diibaratkan sebagai dua jenis pelajar: **supervised learning** mirip dengan pelajar yang belajar dari guru—dia diberi contoh (data berlabel) dan belajar menirukan pola untuk menghasilkan jawaban yang tepat. Sedangkan **unsupervised learning** seperti seorang penjelajah tanpa peta—dia menjelajahi data tanpa petunjuk label, mencoba menemukan struktur atau kelompok yang tersembunyi.

Sebelum memulai model, kita biasanya melakukan statistik deskriptif, deteksi outlier, dan analisis korelasi untuk mempersiapkan fondasi. Tujuan akhirnya tetap sama: biarkan komputer belajar pola dari data sehingga dapat membuat keputusan atau prediksi.

Di bab ini, kita akan membahas dua pendekatan utama: supervised learning dan unsupervised learning. Masing‑masing memuat alur kerja standar—persiapan data, pemilihan model, pelatihan, evaluasi, dan deployment. Memahami perbedaan antara keduanya penting agar kita dapat memilih metode yang tepat untuk masalah nyata. Walaupun konsepnya berbeda, kedua pendekatan biasanya diimplementasikan dalam kerangka kerja pipeline yang serupa.

Di tingkat konsep, algoritma yang sering dibahas meliputi regresi linear untuk prediksi nilai kontinu dan berbagai metode klasifikasi untuk prediksi label kategorik; penjelasan teknis dan contoh rinci akan disajikan pada bagian khusus.

Selanjutnya, kita akan memperluas pembahasan ke bidang pembelajaran tidak diawasi (unsupervised learning).

\subsection*{Konsep Unsupervised Learning}

Berbeda dengan supervised learning yang memanfaatkan data berlabel, unsupervised learning bekerja pada data yang tidak berlabel. Tujuan model adalah menemukan struktur, pola, atau representasi yang berguna di dalam data tanpa petunjuk eksplisit mengenai apa yang benar atau salah. Pendekatan ini sangat berguna ketika label sulit atau mahal diperoleh, namun kita tetap ingin mengekstrak wawasan berharga dari data. Dengan memahami prinsip dasar ini, kita dapat menentukan kapan tepatnya memilih unsupervised learning.

Berikut contoh aplikasi unsupervised learning yang sering digunakan:

Contoh aplikasi unsupervised learning meliputi:

- pengelompokan (clustering) pelanggan berdasarkan perilaku pembelian untuk segmentasi pemasaran,

- penemuan grup gen yang berkoeksperesi dalam biologi,

- reduksi dimensi untuk visualisasi dan kompresi fitur.

\subsubsection*{Ilustrasi algoritma: clustering dan reduksi dimensi}

Pada pembelajaran tidak terawasi, kedua teknik ini—clustering dan reduksi dimensi—merupakan contoh utama yang sering digunakan.

Gambaran singkat: pendekatan umum mencakup pengelompokan untuk menemukan grup serupa dalam data dan reduksi dimensi untuk menyederhanakan representasi sehingga memudahkan visualisasi serta pemrosesan. Penjelasan teknis tiap metode disajikan pada bagian yang membahas algoritma secara rinci.

Algoritma clustering, contohnya K‑means dan DBSCAN, mengelompokkan data ke dalam kelompok berdasarkan kesamaan tanpa memerlukan label. Sebagai contoh, perusahaan e‑commerce dapat menggunakan K‑means untuk mengelompokkan pelanggan berdasarkan pola pembelian, sehingga memfasilitasi penargetan iklan yang lebih personal. Teknik reduksi dimensi, seperti Principal Component Analysis (PCA), menyederhanakan data dengan meminimalkan dimensi sambil tetap mempertahankan informasi penting. Contohnya, PCA dapat digunakan untuk mengurangi ukuran gambar dalam aplikasi kompresi foto tanpa kehilangan kualitas visual yang signifikan. Kedua metode ini merupakan contoh pembelajaran tidak terawasi, sedangkan regresi linear dan klasifikasi termasuk dalam kategori pembelajaran terawasi.

\subsection*{Pipeline Pembelajaran Mesin: Dari Data hingga Prediksi}

Seperti yang telah dibahas di subbagian sebelumnya, penting untuk melihat bagaimana kedua pendekatan tersebut diterapkan secara praktis dalam pipeline pembelajaran mesin. Kedua metode ini dioperasikan dalam kerangka kerja yang serupa, yakni pipeline pembelajaran mesin. Pipeline ini merupakan rangkaian proses yang menghubungkan data mentah menuju keputusan prediktif, sehingga menjadi fondasi bagi setiap sistem prediksi. Ia mencakup pengumpulan data, pra‑pemrosesan (pembersihan, normalisasi, pemilihan fitur), pemilihan algoritma, pelatihan model, evaluasi, dan deployment. Misalnya, di bidang kesehatan, data rekam medis pasien dibersihkan dan dinormalisasi sebelum diproses oleh model clustering untuk mengidentifikasi kelompok penyakit yang belum dikenal; atau model supervised digunakan untuk memprediksi risiko penyakit. Perbedaan utama terletak pada tahap pelatihan dan evaluasi: pada supervised learning, model dilatih menggunakan label yang sudah ada dan dievaluasi dengan metrik prediksi label seperti akurasi atau F1, sementara pada unsupervised learning, pelatihan tidak memerlukan label dan evaluasi berfokus pada struktur internal data seperti koherensi klaster atau kedalaman rekonstruksi. Mengetahui setiap tahapan dalam pipeline memudahkan identifikasi titik‑titik kritis, meningkatkan konsistensi, dan memastikan reproduktifitas, sehingga memandu pemilihan metode yang paling tepat untuk proyek data science.

#### Regresi linear & regresi logistik

\subsection{Regresi Linear: Definisi Formal dan Interpretasi Koefisien}

Pada bagian ini kita akan memperkenalkan regresi linear sebagai metode statistik untuk memodelkan hubungan antara satu atau lebih variabel independen \(X\) dan variabel dependen kontinu \(Y\). Kami akan menyajikan definisi formal regresi linear serta menafsirkan koefisien \(\beta_0\) dan \(\beta_1\) yang muncul dalam persamaan.

Berikutnya, setelah membahas definisi formal dan interpretasi koefisien dalam subbagian sebelumnya, regresi linear adalah metode statistik untuk memodelkan hubungan antara satu atau lebih variabel independen \(X\) dan variabel dependen kontinu \(Y\). Bentuk paling sederhana, regresi linear sederhana, dirumuskan sebagai:

\[

Y = \beta_0 + \beta_1 X + \varepsilon,

\]

di mana \(\beta_0\) adalah intersep (nilai rata-rata \(Y\) saat \(X=0\)), \(\beta_1\) adalah koefisien regresi yang merepresentasikan perubahan rata-rata \(Y\) ketika \(X\) bertambah satu satuan, dan \(\varepsilon\) adalah komponen error atau residual yang menangkap variasi yang tidak dijelaskan oleh model.

Interpretasi koefisien bersifat kausal hanya jika asumsi-asumsi tertentu terpenuhi (misalnya tidak ada variabel pengganggu dan hubungan linear valid). Dalam praktik data science, koefisien sering diinterpretasikan sebagai ukuran pengaruh fitur terhadap target, namun kehati-hatian diperlukan: korelasi bukanlah kausalitas.

\subsubsection{Asumsi Dasar Regresi Linear}

Untuk estimasi dan inferensi yang dapat diandalkan, regresi linear klasik bergantung pada beberapa asumsi. Berikut penjelasan sederhana mengapa setiap asumsi penting:

- **Linieritas** – Hubungan antara \(X\) dan \(Y\) memang sekuat garis lurus. Jika tidak, model akan “melenceng” dan prediksi tidak akurat.

- **Independensi** – Setiap pengamatan tidak mempengaruhi satu sama lain. Jika data saling terkait, estimasi parameter menjadi tidak stabil.

- **Homoscedasticitas** – Besarnya kesalahan (error) sama di seluruh rentang \(X\). Kalau tidak, bagian data tertentu menjadi “lebih berisik” dan mempengaruhi keandalan.

- **Normalitas error** – Kesalahan terdistribusi normal. Ini penting agar tes statistik (seperti t‑test) memberi hasil yang dapat diandalkan.

- **Tidak ada multikolinearitas** – Variabel independen tidak saling sangat berkorelasi. Jika tidak, sulit menentukan pengaruh masing-masing variabel.

Jika salah satu asumsi tidak terpenuhi, koefisien dapat bias, varians tidak terukur, dan prediksi menjadi tidak akurat. Oleh karena itu, memvalidasi setiap asumsi menjadi kunci untuk menilai reliabilitas model secara praktis.

Mengingat pentingnya memvalidasi setiap asumsi, berikut ini contoh konkret dari salah satu asumsi utama:

- Linearitas hubungan antara prediktor dan respon. (Jika tidak linear, estimasi koefisien tidak valid, sehingga model tidak dapat dipercaya.)

- Independensi residual. (Keterhubungan residual dapat memicu bias dan kesalahan standar yang salah.) (Konsekuensi praktis: estimasi koefisien menjadi tidak BLUE dan uji hipotesis menjadi tidak dapat diandalkan.)

- Homoskedastisitas (varians residual konstan). (Heteroskedastisitas mengurangi efisiensi estimasi dan validitas uji statistik.) (Konsekuensi praktis: varians koefisien tidak akurat, sehingga interval kepercayaan dan uji t tidak dapat diandalkan.)

- Normalitas residual (untuk pengujian statistik). (Kegagalan normalitas memengaruhi keakuratan uji t dan F.) (Konsekuensi praktis: distribusi uji tidak sesuai, sehingga nilai p dan interval kepercayaan bisa salah.)

- Tidak adanya multikolinearitas tinggi antar prediktor. (Multikolinearitas dapat mengaburkan pengaruh prediktor dan meningkatkan varians estimasi.) (Konsekuensi praktis: koefisien menjadi tidak stabil, sulit menentukan kontribusi masing-masing variabel, dan kesalahan standar meningkat.)

Pelanggaran asumsi-asumsi ini memengaruhi kualitas prediksi dan validitas uji hipotesis, sehingga pemeriksaan diagnostik (mis. plot residual, QQ‑plot, Durbin‑Watson, VIF, dan Cook’s distance) menjadi bagian penting dari alur kerja. (Penting untuk mengidentifikasi dan memperbaiki pelanggaran guna memastikan keandalan model.) (Konsekuensi praktis: model menjadi kurang akurat dan keputusan berbasis model dapat salah.)

Seperti yang telah dibahas di atas, setelah memeriksa pelanggaran asumsi dan melakukan diagnosa, langkah berikutnya adalah menerapkan metode klasifikasi. \subsection{Regresi Logistik untuk Klasifikasi Biner}

Logit function mengubah probabilitas (yang terbatas antara 0 dan 1) menjadi nilai real (−∞, +∞), sehingga model dapat ditulis secara linier terhadap fitur. Dengan cara ini, koefisien dapat diestimasi menggunakan maksimum likelihood dan hasilnya dapat diinterpretasikan sebagai perubahan odds.

Regresi logistik adalah metode statistik yang digunakan untuk memodelkan probabilitas terjadinya suatu peristiwa biner, sehingga sangat cocok untuk masalah klasifikasi biner (misalnya 0/1). Pada bagian ini kita akan membahas konsep dasar, formulasi matematikanya, serta contoh penerapannya menggunakan scikit-learn.

Regresi logistik digunakan ketika target bersifat kategorik biner (mis. 0/1). Alih-alih memodelkan nilai kontinu, regresi logistik memodelkan probabilitas kejadian kelas positif melalui fungsi logit:

Sebagai contoh, fungsi logit dapat ditulis sebagai:

\[

\text{logit}(p) = \ln\frac{p}{1-p} = \beta_0 + \beta_1 X_1 + \dots + \beta_k X_k,

\]

di mana \(p = P(Y=1 \mid X)\). Koefisien \(\beta_j\) menunjukkan perubahan log-odds untuk unit perubahan pada \(X_j\); dengan mengambil eksponensial, \(e^{\beta_j}\) memberikan odds ratio yang lebih mudah diinterpretasikan.

\subsection{Penerapan Praktis dengan Python (scikit-learn)}

Seperti yang telah dijelaskan pada subbagian sebelumnya, berikut contoh alur praktis penerapan regresi linear dan regresi logistik menggunakan scikit‑learn. Kode di bawah ini memuat semua langkah: persiapan data, pemisahan set latih‑uji, pelatihan model, prediksi (termasuk probabilitas pada logistik), serta evaluasi kinerja.

```python

# 1. Impor pustaka utama

import numpy as np

import pandas as pd

from sklearn.model_selection import train_test_split

from sklearn.linear_model import LinearRegression, LogisticRegression

# Misalnya dataset bernama df

X = df.drop(columns=['target'])

y = df['target']

# 3. Bagi data menjadi set latih dan uji

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Inisialisasi model

model_lin = LinearRegression()

model_log = LogisticRegression(solver='lbfgs', max_iter=1000)

# 5. Latih model dengan method fit

model_lin.fit(X_train, y_train)

model_log.fit(X_train, y_train)

# Regresi linear: menghasilkan nilai numerik

y_pred_lin = model_lin.predict(X_test)

# Regresi logistik: dapat memakai probabilitas atau label langsung

y_pred_proba_log = model_log.predict_proba(X_test)[:, 1]  # probabilitas kelas 1

y_pred_log = model_log.predict(X_test)  # label berdasarkan ambang 0.5 secara default

# 7. Evaluasi kinerja (contoh)

from sklearn.metrics import mean_squared_error, accuracy_score

mse = mean_squared_error(y_test, y_pred_lin)

acc = accuracy_score(y_test, y_pred_log)

print(f"Mean Squared Error (Regresi Linear): {mse:.4f}")

print(f"Accuracy (Regresi Logistik): {acc:.4f}")

```

Dengan mengintegrasikan kode langsung ke dalam penjelasan, pembaca dapat melihat secara jelas bagaimana setiap langkah diimplementasikan dan apa outputnya.

Contoh singkat berikut menunjukkan alur langkah demi langkah dengan cuplikan kode; pembaca diharapkan menyesuaikan nama dataset/kolom sesuai konteks.

Berikutnya, kita mengimpor pustaka utama:

`import pandas as pd`

`import numpy as np`

`from sklearn.model_selection import train_test_split`

`from sklearn.linear_model import LinearRegression, LogisticRegression`

`from sklearn.metrics import mean_squared_error, r2_score, accuracy_score, roc_auc_score`

- Impor pustaka utama: numpy, pandas, scikit-learn (LinearRegression, LogisticRegression), serta metrik evaluasi.

- Persiapkan fitur (X) dan target (y). Contoh: jika data disimpan di DataFrame `df` dan kolom target bernama `'target'`:

`X = df.drop('target', axis=1)`

`y = df['target']`

Untuk regresi linear, pastikan `y` bersifat numerik kontinu; untuk regresi logistik, `y` harus berupa label biner (mis. 0/1).

- Bagi data menjadi set latih dan uji menggunakan `train_test_split`, misalnya:

`X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)`

- Inisialisasi model: untuk regresi linear gunakan `LinearRegression()`, dan untuk regresi logistik inisialisasi dengan solver yang sesuai, misalnya:

`model_lin = LinearRegression()`

`model_log = LogisticRegression(solver='lbfgs', max_iter=1000)`

- Latih model dengan method `fit(X_train, y_train)` dan lakukan prediksi serta evaluasi. Contoh alur lengkap:

Regresi linear:

`model_lin.fit(X_train, y_train)`

`y_pred_lin = model_lin.predict(X_test)`

Evaluasi contoh: `mse = mean_squared_error(y_test, y_pred_lin)` dan `r2 = r2_score(y_test, y_pred_lin)`

Regresi logistik:

`model_log.fit(X_train, y_train)`

Untuk memperoleh probabilitas kelas positif: `proba_pos = model_log.predict_proba(X_test)[:, 1]`

Konversi menjadi label dengan threshold 0.5: `y_pred_log = (proba_pos >= 0.5).astype(int)`

Atau langsung: `y_pred_log = model_log.predict(X_test)`

Evaluasi contoh: `acc = accuracy_score(y_test, y_pred_log)` dan `auc = roc_auc_score(y_test, proba_pos)`

- Lakukan prediksi: y_pred = model.predict(X_test) untuk regresi linear; untuk probabilitas pada logistik, gunakan model.predict_proba(X_test)[:,1] dan threshold untuk klasifikasi.

- Evaluasi: Penting membedakan metrik antara regresi linear dan klasifikasi. Analogi sederhana: mengukur “accuracy” pada regresi seperti menebak berat badan seseorang dan menghitung berapa kali tebakan tepat; meskipun semua tebakan hampir benar, “accuracy” tetap tinggi namun tidak memberi tahu seberapa dekat tebakan dengan nilai sebenarnya.

- Regresi linear: gunakan MSE, RMSE, atau R^2 (bukan accuracy_score). Analogi: “accuracy” pada regresi sama seperti menilai apakah seseorang berada di kota yang benar, tetapi tidak menunjukkan seberapa jauh jarak yang sebenarnya.

- Regresi logistik: gunakan akurasi, precision, recall, F1-score, dan ROC-AUC (hanya relevan untuk klasifikasi).

Catatan penting: Pastikan membedakan metrik antara regresi linear dan klasifikasi. Untuk regresi linear, gunakan MSE, RMSE, atau R^2, bukan accuracy_score. Accuracy hanya relevan untuk klasifikasi seperti regresi logistik, di mana precision, recall, F1-score, dan ROC-AUC dipakai. Analogi: Menilai “accuracy” pada regresi seperti menghitung berapa kali tebakan berat badan tepat; meskipun banyak tebakan benar, angka tersebut tidak menunjukkan seberapa jauh tebakan dari nilai sebenarnya, sehingga metrik lain lebih informatif. Memahami perbedaan ini memudahkan evaluasi model.

Melanjutkan catatan penting sebelumnya, mari kita bahas interpretasi hasil dan praktik baik.

\subsection{Interpretasi Hasil dan Praktik Baik}

Setelah model dilatih, langkah-langkah berikut disarankan:

- Periksa koefisien dan nilai p (jika diperlukan, gunakan statsmodels untuk inferensi statistik) untuk menilai signifikansi fitur.

- Analisis residual untuk regresi linear: plot residual vs. fitted, QQ-plot untuk normalitas.

- Untuk regresi logistik, periksa confusion matrix dan kurva ROC untuk memilih threshold yang sesuai berdasarkan trade-off antara sensitivitas dan spesifisitas.

- Lakukan regularisasi (Ridge, Lasso) bila terdapat multikolinearitas atau untuk mengendalikan overfitting.

- Validasi model menggunakan cross-validation untuk memperoleh estimasi performa yang lebih andal. Pastikan fitur telah discale, karena skala yang berbeda dapat memengaruhi algoritma seperti SVM dan interpretasi koefisien.

Dengan memahami baik aspek teoretis maupun langkah praktis implementasi, regresi linear dan regresi logistik menjadi alat dasar yang kuat dalam toolkit data scientist untuk memecahkan masalah prediksi kontinu maupun klasifikasi biner.

#### Pohon keputusan, Random Forest, Gradient Boosting

Berikutnya, kita akan melihat model lain yang juga sering digunakan dalam analisis data, yaitu pohon keputusan. \section{Pohon Keputusan: Struktur, Mekanisme Pemecahan Data, dan Analisis Kelebihan-Kekurangan}

Pohon keputusan (decision tree) adalah model prediktif berbasis struktur hierarkis yang merepresentasikan aturan keputusan. Pohon ini menelusuri serangkaian pertanyaan atribut data untuk memetakan setiap contoh ke kelas target, sehingga menghasilkan aturan if-then yang mudah diinterpretasikan. Komponen-komponen utama pohon adalah root, internal node, dan leaf node. Sebagai gambaran, root node dapat dianggap pintu masuk, internal node seperti lorong yang memisahkan jalur, dan leaf node seperti kamar akhir yang menampilkan keputusan.

Seperti yang telah dijelaskan sebelumnya, pohon keputusan memiliki beberapa komponen utama yang membentuk strukturnya.

\subsection{Komponen Struktur Pohon}

Pohon keputusan terdiri dari elemen-elemen berikut:

- Root node: titik awal yang merepresentasikan keseluruhan dataset sebelum pemisahan. Analogi: pintu masuk utama di sebuah gedung, tempat semua orang bertemu sebelum memilih jalur.

- Internal node: simpul yang mengevaluasi satu atribut dan memiliki cabang-cabang keluar sesuai nilai atribut (atau kisaran nilai). Analogi: ruang tengah di rumah yang memisahkan lorong ke kamar-kamar tergantung pilihan.

- Leaf node (terminal): simpul akhir yang memberikan prediksi kelas (atau nilai kontinu pada regresi). Analogi: kamar akhir di mana keputusan akhir dibicarakan.

Setiap jalur dari root ke leaf membentuk satu aturan if-then yang dapat diekstrak untuk interpretasi. Keterhubungan ini memungkinkan pemahaman jelas mengenai alasan setiap keputusan, sehingga membuat pohon keputusan transparan dibandingkan beberapa model lain yang bersifat “kotak hitam”.

Melanjutkan pembahasan tentang transparansi pohon keputusan, berikut ini proses pemecahan data:\n\\subsection{Cara Kerja: Proses Pemecahan Data}

Tujuannya adalah menemukan pertanyaan terbaik untuk membagi data. Proses pembentukan pohon melibatkan pemilihan atribut terbaik untuk memecah data pada setiap langkah, sehingga subset yang dihasilkan semakin homogen terhadap target. Proses ini dimulai dengan menilai setiap atribut menggunakan kriteria pemisahan, seperti Entropy atau Gini Index. Entropy menghitung ketidakpastian informasi dalam himpunan data; pemilihan atribut dengan nilai Entropy terendah (atau informasi gain tertinggi) memastikan bahwa setiap pemisahan meningkatkan kepastian mengenai kelas target. Gini Index, di sisi lain, mengukur probabilitas salah klasifikasi; atribut dengan nilai Gini paling rendah meminimalkan impuritas di node baru, sehingga juga meningkatkan kualitas pemisahan. Kedua kriteria ini membantu memaksimalkan informasi yang diperoleh atau meminimalkan ketidakbersihannya.

Tujuannya adalah menemukan pertanyaan terbaik untuk membagi data. 1. Evaluasi setiap atribut pada node saat ini menggunakan kriteria pemisahan (entropy atau Gini index) yang mengukur tingkat impuritas atau ketidakpastian informasi.

Tujuannya adalah menemukan pertanyaan terbaik untuk membagi data. 2. Pilih atribut dengan peningkatan kemurnian (purity) terbesar setelah pemisahan, diukur melalui informasi gain (berdasarkan Entropy) atau penurunan Gini.

Tujuannya adalah menemukan pertanyaan terbaik untuk membagi data. 3. Bagi data menjadi subset sesuai nilai atribut tersebut.

Tujuannya adalah menemukan pertanyaan terbaik untuk membagi data. 4. Ulangi langkah di setiap child node sampai kondisi berhenti terpenuhi (mis. kedalaman maksimum, jumlah sampel minimum, atau tidak ada peningkatan signifikan).

Tujuannya adalah menemukan pertanyaan terbaik untuk membagi data. Kriteria pemisahan yang umum dipakai untuk klasifikasi meliputi Entropy (dan pengukuran turunan seperti information gain) serta Gini index. Entropy menghitung ketidakpastian informasi dalam suatu himpunan; pemilihan atribut dengan informasi gain tertinggi memaksimalkan penurunan ketidakpastian, sehingga setiap pemisahan membawa data lebih dekat ke pemisahan kelas yang bersih. Gini mengukur probabilitas salah klasifikasi secara acak; memilih atribut dengan nilai Gini paling rendah meminimalkan impuritas node baru, sekaligus meningkatkan kepastian klasifikasi. Kedua kriteria ini digunakan pada langkah 1 untuk menilai atribut, sehingga pemilihan atribut yang optimal dapat memaksimalkan pemisahan kelas pada setiap node. Pilihan kriteria dapat mempengaruhi bentuk pohon tetapi biasanya memberikan hasil yang sebanding pada banyak dataset.

Berdasarkan kriteria pemisahan yang telah dibahas sebelumnya, kita dapat menilai kelebihan dan kekurangan dari pohon keputusan. \subsection{Kelebihan dan Kekurangan Pohon Keputusan}

Pohon keputusan merupakan metode pembelajaran mesin yang populer untuk klasifikasi dan regresi. Analisis berikut menyoroti kelebihan dan kekurangan utamanya.

Kelebihan utama:

- Interpretabilitas tinggi: aturan yang dihasilkan mudah dipahami oleh praktisi dan pemangku kepentingan.

- Tidak memerlukan normalisasi fitur dan dapat menangani fitur kategorikal langsung.

- Cepat dalam prediksi setelah pohon terlatih.

Kekurangan yang perlu diperhatikan:

- Rentan terhadap overfitting, terutama jika pohon dibiarkan tumbuh penuh tanpa regulasi; akibatnya akurasi pada data uji menurun. **Mitigasi**: Batasi kedalaman pohon atau terapkan pruning otomatis setelah pelatihan agar kompleksitas terkontrol.

- Ketidakstabilan: perubahan kecil pada data dapat menghasilkan struktur pohon yang sangat berbeda; hal ini dapat menyebabkan prediksi berubah-ubah ketika dataset diperbaharui. **Mitigasi**: Terapkan ensemble seperti bagging atau Random Forest yang membangun banyak pohon dengan sampel bootstrap dan merata‑rata prediksi, sehingga hasil lebih stabil.

- Bias terhadap atribut dengan banyak nilai (pemisahan berdasarkan banyak cabang bisa terlihat “informatif” padahal bukan). **Mitigasi**: Terapkan teknik pemilihan fitur atau batasi jumlah nilai unik sebelum membagi, misalnya dengan menghitung gain informasi dan hanya memilih pembagian dengan nilai terbaik.

Praktik mitigasi overfitting meliputi memangkas pohon (pruning), membatasi kedalaman, dan menetapkan jumlah minimum sampel untuk pembelahan. Dalam praktiknya, parameter seperti `max_depth`, `min_samples_split`, `min_samples_leaf`, `max_leaf_nodes`, dan `ccp_alpha` dapat diatur untuk menyeimbangkan akurasi dan kompleksitas.

\section{Ensemble: Random Forest dan Gradient Boosting}

Berikut, kita akan membahas secara lebih rinci dua pendekatan populer. Ensemble learning meningkatkan kinerja model dengan menggabungkan prediksi dari beberapa model dasar (base learners). Dua pendekatan populer adalah **Random Forest** dan **Gradient Boosting**, keduanya berbasis pohon keputusan. Random Forest memanfaatkan teknik bagging dengan membangun banyak pohon secara independen, sementara Gradient Boosting menerapkan boosting dengan menambahkan pohon secara sekuensial untuk memperbaiki kesalahan residual.

\subsection{Konsep Random Forest}

Random Forest merupakan ensemble bagging yang membangun banyak pohon keputusan secara independen pada sampel-sampel bootstrap dari data pelatihan. Pada setiap pembelahan, hanya subset acak dari fitur yang dipertimbangkan—ini mengurangi korelasi antar pohon dan meningkatkan keragaman ensemble. Prediksi akhir diperoleh melalui voting mayoritas (klasifikasi) atau rata-rata (regresi).

Banyak pohon berfungsi seperti *panel ahli*: setiap pohon memiliki pendapat sendiri, dan meskipun satu atau dua dapat salah, rata-rata seluruh pendapat biasanya lebih akurat—membuat model menjadi lebih tahan terhadap outlier dan kebisingan.

Parameter penting:

- n_estimators: jumlah pohon; semakin banyak meningkatkan stabilitas namun memperpanjang waktu pelatihan.

- max_features: jumlah fitur yang dipilih secara acak pada tiap spliter; memilih subset acak mengurangi korelasi antar pohon dan mengontrol overfitting.

- max_depth, min_samples_split: kontrol kompleksitas pohon individu; max_depth membatasi kedalaman pohon, menghindari overfitting; min_samples_split menentukan jumlah sampel minimum pada node untuk split.

\subsection{Gradient Boosting: Prinsip dan Mekanisme}

Seperti yang telah dijelaskan di subbagian sebelumnya, Gradient Boosting adalah metode ensemble yang membangun model secara bertahap. Bayangkan sebuah tim pelatih yang setiap anggotanya mencoba memperbaiki kesalahan yang tersisa dari rekan satuannya. Setiap pohon berikutnya dilatih untuk meminimalkan residu (kesalahan) yang masih tersisa pada prediksi gabungan, sehingga secara iteratif mengurangi error prediksi. Learning rate mengontrol seberapa kuat setiap pohon berkontribusi terhadap model akhir. Intinya:

Mulai dengan model sederhana (biasanya prediksi konstan) sebagai prediksi awal. Seperti tim yang memulai dengan strategi dasar sebelum berkolaborasi.

Iteratif tambahkan model baru yang dilatih pada residual (negatif gradien) untuk meminimalkan fungsi loss. Seperti anggota tim menyesuaikan kontribusinya berdasarkan feedback dari rekan. Learning rate menentukan seberapa besar bobot yang diberikan pada setiap model baru sehingga mempengaruhi kecepatan konvergensi.

Gabungkan model-model kecil untuk menghasilkan prediksi akhir. Seperti hasil akhir kerja tim yang bersatu.

Gradient boosting cenderung menghasilkan performa tinggi tetapi lebih sensitif terhadap hyperparameter (learning rate, jumlah estimator, kedalaman pohon) dan lebih rentan terhadap overfitting jika tidak diatur dengan baik, layaknya tim yang butuh koordinasi lebih cermat.

\subsection{Perbandingan Singkat}

Perbandingan ini akan dikaji lebih lanjut dalam bagian implementasi dan tuning hyperparameter.

Sebagai lanjutan dari subbagian sebelumnya, berikut analisis detail kinerja. Dalam perbandingan ini, kami juga meninjau aspek interpretabilitas, biaya komputasi, serta hasil performa yang sering ditemui pada kasus penggunaan praktis.

- Kinerja: Gradient boosting sering unggul pada kompetisi dan dataset kompleks karena kemampuan mengoptimalkan loss secara langsung. Dalam praktik, tuning hyperparameter seperti learning_rate, max_depth, dan n_estimators sangat memengaruhi hasil.

- Kompleksitas dan waktu latih: Gradient boosting biasanya lebih lambat dan memerlukan tuning lebih teliti dibandingkan Random Forest. Praktik implementasi sering memerlukan penyesuaian n_estimators dan learning_rate untuk menghindari overfitting, seolah‑olah tim memerlukan latihan lebih lama untuk menyempurnakan strategi. Di sisi interpretasi, Random Forest memungkinkan visualisasi fitur penting, sementara Gradient Boosting lebih sulit dipahami karena kombinasi model berlapis. Secara komputasional, Gradient Boosting lebih intensif, memerlukan memori lebih besar dan waktu pelatihan lebih lama. Namun pada dataset kompleks, Gradient Boosting cenderung memberikan akurasi lebih tinggi dibanding Random Forest.

- Kepraktisan: Random Forest lebih mudah di‑tune dan lebih robus terhadap parameter default. Namun, dalam aplikasi praktis, memilih jumlah estimators dan depth tetap penting untuk kinerja optimal, seperti memilih anggota tim yang tepat untuk setiap peran. Random Forest lebih mudah diinterpretasi karena pohon individu dapat dieksplorasi, sedangkan Gradient Boosting menuntut pemahaman tentang interaksi antar tahap. Dari segi biaya komputasi, Random Forest lebih ringan; Gradient Boosting memerlukan waktu dan memori lebih banyak. Untuk dataset kecil hingga menengah, Random Forest sering cukup baik, sedangkan pada dataset besar atau sangat berhubungan, Gradient Boosting biasanya unggul.

\subsection{Evaluasi Model Ensemble}

Evaluasi model ensemble mengikuti metrik standar klasifikasi: akurasi, precision, recall, F1-score, serta matriks kebingungan untuk analisis detail kesalahan. Namun, karena kompleksitas model ensemble, interpretasi hasilnya dapat lebih sulit dibandingkan dengan pohon keputusan tunggal, yang menjadi trade‑off antara kinerja dan keterjelasan. Selain itu, teknik seperti cross-validation, kurva ROC, dan AUC membantu menilai generalisasi model.

\subsection{Contoh Implementasi Singkat (skema)}

Berikutnya, kita akan melihat contoh kode praktis yang menggambarkan semua langkah yang telah dibahas di atas. Untuk praktik, pembaca akan menggunakan scikit-learn: membagi data, membangun RandomForestClassifier dengan n_estimators yang sesuai, dan menilai performa pada data uji. Berikut contoh kode lengkap yang mencakup praktis tuning: Jika kita mengganti RandomForestClassifier dengan GradientBoostingClassifier, perhatikan bahwa tuning learning_rate dan n_estimators menjadi lebih krusial, dan waktu pelatihan akan meningkat.

GridSearchCV melakukan pencarian grid hyperparameter secara sistematis dengan cross‑validation, sehingga membantu memilih kombinasi terbaik. Parameter scoring='accuracy' menilai setiap kombinasi menggunakan akurasi, yaitu perbandingan antara prediksi benar dan total prediksi.

```python

from sklearn.model_selection import train_test_split, GridSearchCV

from sklearn.ensemble import RandomForestClassifier

# Misalkan X dan y sudah tersedia

X_train, X_test, y_train, y_test = train_test_split(

X, y, test_size=0.2, random_state=42

)

# Parameter grid untuk grid search

param_grid = {

'n_estimators': [100, 200, 300],

'max_depth': [None, 10, 20],

'min_samples_split': [2, 5, 10]

}

rf = RandomForestClassifier(random_state=42)

grid = GridSearchCV(rf, param_grid, cv=5, scoring='accuracy')

grid.fit(X_train, y_train)

print("Best parameters:", grid.best_params_)

print("Akurasi pada data uji:", grid.score(X_test, y_test))

```

Serupa, GradientBoostingClassifier atau implementasi seperti XGBoost/LightGBM dapat dieksperimenkan dengan grid search untuk menemukan konfigurasi optimal, misalnya:

```python

from sklearn.ensemble import GradientBoostingClassifier

# atau

import xgboost as xgb

```

Pada bab selanjutnya akan disajikan contoh kode lengkap beserta studi kasus dan langkah‑langkah tuning hyperparameter secara praktis dalam lingkungan Python. Selanjutnya, kita akan masuk ke pembahasan Gradient Boosting sebagai metode lanjutan dalam pengembangan model.

#### SVM, evaluasi model, cross-validation

##### Support Vector Machine (SVM): Prinsip, Formulasi, dan Implementasi

Support Vector Machine (SVM) adalah metode klasifikasi yang mencari garis atau bidang pemisah terbaik. Bayangkan Anda menaruh dua sekumpulan bola berwarna di lantai; SVM mencari garis yang memisahkannya dengan ruang kosong terbesar di kedua sisi. Garis itu disebut hyperplane, dan ruang kosongnya disebut margin. Dengan cara ini, SVM mampu membedakan dua kelas pada data yang memiliki dimensi sedang hingga tinggi.

###### Prinsip Dasar SVM

Prinsip utama SVM adalah menemukan hyperplane yang memisahkan kelas dengan margin terlebar. Bayangkan dua barisan batu di jalan; batu-batu yang paling dekat dengan jalan adalah batu penahan (*support vectors*). Mereka menentukan letak jalan terbaik sehingga jarak antara jalan dan batu di kedua sisi paling jauh. Dengan memaksimalkan margin, SVM berupaya meminimalkan kesalahan ketika mengklasifikasikan data baru yang belum pernah dilihat.

###### Formulasi Matematis Singkat

Misalkan dataset pelatihan {(x_i, y_i)} dengan x_i ∈ ℝ^d dan y_i ∈ {+1, −1}. Bentuk primal SVM linier dapat ditulis sebagai optimisasi:

minimize: (1/2) ||w||^2

subject to: y_i (w^T x_i + b) ≥ 1, ∀i.

Jika data tidak terpisah sempurna, kita menambahkan variabel slack ξ_i dan parameter C yang mengontrol trade‑off antara margin lebar dan penalti kesalahan klasifikasi:

SVM mencoba meminimalkan ukuran vektor parameter w sekaligus meminimalkan jumlah kesalahan klasifikasi. Nilai C berfungsi sebagai penyeimbang antara keduanya: semakin tinggi C, semakin keras model menekan kesalahan.

Syaratnya ialah setiap contoh i harus berada di sisi yang benar dari margin (y_i (w^T x_i + b) ≥ 1 – ξ_i) dan tidak boleh ada pelanggaran negatif (ξ_i ≥ 0). Nilai ξ_i menunjukkan seberapa jauh contoh tersebut melanggar margin.

Ketika pemisahan linier tidak memadai, kita memakai *kernel trick*. Teknik ini “memutar” ruang data sehingga dua kelompok yang sebelumnya tidak dapat dipisahkan menjadi terpisah oleh garis lurus di ruang yang lebih tinggi. Dengan cara ini, SVM menghasilkan batas non‑linier di ruang asli. Kernel yang sering dipakai, seperti Radial Basis Function (RBF) dan polynomial, memungkinkan model menyesuaikan kelengkungan margin sesuai karakter data.

###### Implementasi Praktis dengan Scikit-learn

Scikit‑learn menyediakan antarmuka SVM yang mudah dipakai. Bagian ini menjelaskan langkah‑langkah praktis untuk menggunakan SVM, mulai dari memuat dataset, membagi data, membangun model, hingga evaluasi metrik. Pemilihan kernel dan hyperparameter sangat memengaruhi kinerja; untuk mengoptimalkannya, langkah selanjutnya biasanya menggunakan pencarian hyperparameter yang dipadukan dengan validasi silang.

1. Muat dataset (contoh: Iris).

2. Bagi menjadi data pelatihan dan pengujian.

3. Bangun objek SVM dengan kernel yang sesuai (linear, rbf, poly). Perhatikan bahwa pemilihan kernel serta nilai hyperparameter seperti C, gamma, dan degree akan memengaruhi kinerja, dan biasanya ditentukan melalui pencarian hyperparameter.

4. Latih model dan evaluasi metrik.

Contoh kode (struktur): muat data, split, buat clf = svm.SVC(kernel='rbf', C=1.0, gamma='scale'), latih clf.fit(X_train, y_train), lalu prediksi dan hitung metrik. Sebagai contoh, pada dataset 2D, kernel linear akan menghasilkan hyperplane lurus, sementara kernel RBF menghasilkan hyperplane melengkung yang dapat memisahkan kelas dengan lebih fleksibel.

Pemilihan kernel dan hyperparameter (C, gamma untuk RBF, degree untuk polynomial) signifikan terhadap kinerja. Oleh karena itu, teknik pencarian hyperparameter seperti grid search atau random search sering diterapkan bersamaan dengan validasi silang. Validasi silang (cross‑validation) memungkinkan kita menilai stabilitas model dan memilih kombinasi hyperparameter terbaik secara sistematis.

###### Evaluasi Model: Klasifikasi dan Regresi

Untuk tugas klasifikasi, metrik yang relevan meliputi akurasi, presisi, recall, dan F1‑score. Evaluasi harus melihat distribusi kelas dan tujuan aplikasi: pada dataset tidak seimbang, metrik selain akurasi menjadi lebih membantu. Untuk regresi (SVR) gunakan MSE dan R² sebagai ukuran performa. Selain metrik, penting juga memvalidasi model melalui cross‑validation agar estimasi performa lebih andal. Praktik ini menjamin bahwa nilai metrik yang didapat benar-benar mencerminkan kemampuan model dalam memprediksi data yang belum pernah dilihat, serta membantu mengidentifikasi bias yang mungkin timbul akibat fitur yang tidak terstandarisasi atau ukuran dataset yang tidak merata.

###### Validasi Silang dan K-Fold Cross-Validation

Sejalan dengan pembahasan metrik di atas, langkah berikutnya adalah mengevaluasi model melalui validasi silang, yang menilai kemampuan generalisasi secara lebih andal dibanding pembagian tunggal train/test. Misalnya, pikirkan proses seleksi buku: bila kita hanya mencoba satu set uji saja, itu seperti menilai buku hanya oleh satu pembaca; sedangkan K‑fold CV seperti meminta beberapa pembaca dan meminjam buku kembali, sehingga hasil lebih dapat diandalkan. Validasi silang menilai kemampuan generalisasi secara lebih andal dibanding pembagian tunggal train/test. K‑fold cross‑validation (mis. k=5 atau k=10) membagi data menjadi k subset; model dilatih k kali dengan setiap subset bergantian sebagai uji. Pada SVM, cross‑validation juga berguna untuk memilih hyperparameter (C, gamma, kernel). Implementasinya di scikit‑learn biasanya menggunakan cross_val_score atau GridSearchCV yang menggabungkan pencarian parameter dengan cross‑validation. Proses ini menghasilkan nilai metrik (akurasi, F1‑score, MSE, R²) yang dapat dibandingkan dengan metrik standar yang dibahas pada bagian sebelumnya, sehingga setiap perubahan hyperparameter dapat langsung dilihat dampaknya pada kinerja model.

###### Praktik Rekomendasi dan Catatan

- Normalisasi fitur (mis. StandardScaler) sering penting sebelum melatih SVM agar skala fitur tidak memengaruhi margin. Normalisasi ini mempengaruhi perhitungan jarak dalam cross‑validation sehingga estimasi metrik menjadi lebih representatif, sekaligus membantu hyperparameter tuning agar tidak terbiasakan pada satu fitur dengan rentang nilai tinggi. Karena SVM mengandalkan jarak antar titik, skala yang tidak seimbang dapat menyebabkan fitur dengan rentang nilai tinggi mendominasi margin. Misalnya, memikirkan buku yang dinilai: jika satu pembaca lebih suka buku dengan genre tertentu, hasilnya bisa bias; cross‑validation membantu menyeimbangkan pendapat banyak pembaca sehingga penilaian lebih objektif.

- Untuk dataset besar (banyak sampel), SVM dengan kernel non‑linier dapat menjadi mahal komputasinya; pertimbangkan linear SVM atau metode approximasi. Metode tersebut juga mempermudah pelaksanaan cross‑validation karena waktu komputasi yang lebih rendah, sekaligus mengurangi risiko overfitting pada subset kecil yang digunakan di setiap fold. Sebagai analogi, menguji satu buku sekali saja dapat mempercepat proses, namun tidak memberi gambaran yang akurat; meminta beberapa pembaca memberi kepercayaan lebih terhadap kualitas buku.

- Visualisasi support vectors pada kasus 2D membantu pemahaman: plot titik data, hyperplane, dan highlight support vectors. Visualisasi ini juga berguna untuk memverifikasi apakah model yang dioptimasi melalui cross‑validation memanfaatkan data dengan benar, serta memberikan wawasan visual tentang bagaimana margin dan support vectors berkontribusi terhadap metrik performa yang diukur. Bayangkan memplot buku ke dalam kotak warna: jika hanya memeriksa satu titik, kita tidak tahu pola keseluruhan, tetapi memplot semua titik memberi gambaran lebih jelas.

Dengan pemahaman prinsip, formulasi, dan praktik evaluasi di atas, mahasiswa diharapkan mampu menerapkan SVM pada tugas klasifikasi/regresi serta menginterpretasikan hasilnya secara kritis dalam konteks problem yang dihadapi. Analoginya, seperti seorang penulis yang telah menguji cerita melalui beberapa pembaca sebelum menerbitkannya, sehingga publikasi akhir lebih dapat diandalkan.

### Unsupervised, Time Series, NLP, dan MLOps

Bayangkan sebuah pasar di mana penjual ingin mengelompokkan buah‑buah tanpa label. Proses ini mirip dengan *clustering*, di mana mesin mengelompokkan data berdasarkan kemiripan. Sebaliknya, jika Anda memiliki foto besar dan ingin mengubahnya menjadi thumbnail tanpa kehilangan makna penting, itu serupa dengan *reduksi dimensi*, yaitu memampatkan fitur‑fitur menjadi lebih sedikit namun tetap mempertahankan esensinya.

Sebagai lanjutan dari pemahaman dan aplikasi SVM yang telah dibahas, kita akan memperluas cakupan ke teknik data science yang tidak bergantung pada label. Dalam bab ini, kita akan mempelajari beragam teknik data science yang tidak bergantung pada label, serta cara mengimplementasikannya di dunia nyata. Mulai dari pembelajaran tanpa pengawasan—di mana mesin mengekstrak pola dan struktur intrinsik dari data melalui *clustering* seperti K‑Means dan DBSCAN, serta reduksi dimensi linier seperti PCA—hingga analisis deret waktu yang memanfaatkan model ARIMA dan Prophet untuk memprediksi tren dan siklus. Selanjutnya, kita akan menyelami Natural Language Processing (NLP) yang mengubah teks menjadi representasi numerik sehingga dapat diproses oleh model. Akhirnya, kita akan membahas Machine Learning Operations (MLOps), menguraikan langkah‑langkah membangun antarmuka, mengemas, dan meluncurkan model ke produksi sambil menjaga kualitas dan kepercayaan melalui tata kelola model.

#### Algoritma unsupervised dan reduksi dimensi: K-means, DBSCAN, PCA

Pendahuluan: Algoritma Unsupervised Learning dan Reduksi Dimensi

Di bawah ini akan dibahas secara terperinci algoritma K‑Means, DBSCAN, dan PCA sebagai contoh clustering dan reduksi dimensi.

Misalkan Anda menata kotak perhiasan: clustering menempatkan permata yang serupa ke dalam kotak yang sama, sedangkan reduksi dimensi memotong bagian yang tidak perlu sehingga kotak menjadi lebih kecil tapi tetap memuat esensi.

Sebagai lanjutan dari pendahuluan di atas, Unsupervised learning memusatkan perhatian pada eksplorasi struktur data tanpa label. Di dalam praktikum dan penelitian data science, teknik ini sangat berguna untuk menemukan pola laten, mengelompokkan sampel yang serupa, serta mereduksi kompleksitas representasi fitur. Pada bagian ini, kita akan membahas dua aspek utama: clustering – sebagai metode pengelompokan – dan reduksi dimensi – sebagai metode penyederhanaan representasi data. Contohnya, K‑Means dan DBSCAN adalah algoritma clustering, sedangkan PCA adalah contoh reduksi dimensi.

Konsep Clustering

Contoh algoritma clustering yang akan dibahas di sini adalah K‑Means dan DBSCAN.

Clustering bertujuan membagi dataset menjadi subset homogen berdasarkan kemiripan. Hasilnya sering dipakai untuk segmentasi pelanggan, identifikasi perilaku, atau pra‑pemrosesan sebelum supervised learning. Pemilihan algoritma bergantung pada bentuk cluster, tingkat noise, dan asumsi jumlah cluster. Misalnya, K‑Means cocok untuk cluster berbentuk silinder, sedangkan DBSCAN dapat menangani noise dan cluster berbentuk apapun. Sebelum melakukan clustering, reduksi dimensi dengan PCA dapat dipakai untuk menurunkan dimensionalitas fitur. Metode elbow mirip mencari titik bengkok pada grafik, seperti memotong batang kayu pada titik ketika tidak ada lagi kemiringan yang signifikan.

Sebagai contoh, berikut akan dibahas algoritma K‑Means.

K‑Means

Algoritma K‑Means merupakan salah satu metode clustering yang paling populer, bekerja dengan meminimalkan jarak kuadrat antara data dan pusat cluster terkecil.

Berikutnya, kita akan membahas secara detail tentang K‑Means, sebagaimana yang telah diperkenalkan sebelumnya.

K-Means adalah metode partisi yang efektif untuk cluster berbentuk bulat dan relatif seimbang. Langkah dasar K-Means:

1. Inisialisasi K centroid.

2. Assign setiap titik ke centroid terdekat (mis. jarak Euclidean).

3. Update centroid sebagai rata-rata titik dalam tiap cluster.

4. Ulangi langkah 2–3 hingga konvergensi (centroid stabil atau perubahan kecil).

Kelebihan K‑Means: sederhana dan cepat untuk dataset besar. Keterbatasan: sensitif terhadap inisialisasi dan tidak cocok untuk cluster dengan bentuk non‑konveks atau data yang mengandung banyak noise. Untuk mengurangi sensitivitas inisialisasi, praktik umum adalah menggunakan K‑Means++ atau menjalankan K‑Means beberapa kali dan memilih hasil terbaik menurut inersia (sum of squared distances). Untuk menentukan nilai K yang optimal, sering digunakan metode elbow atau silhouette score. Metode elbow mirip mencari titik bengkok pada grafik, seperti memotong batang kayu pada titik ketika tidak ada lagi kemiringan yang signifikan. Silhouette score bisa dianggap seperti menilai seberapa nyaman seseorang dalam sebuah grup: nilai tinggi jika berada di pusat grup, rendah jika berada di pinggir.

Sebagai lanjutan dari pembahasan K‑Means, berikutnya kita akan melihat algoritma klastering yang tidak memerlukan jumlah cluster tetap, yaitu DBSCAN.

Algoritma DBSCAN

DBSCAN adalah metode berbasis kepadatan yang dapat menemukan cluster dengan bentuk arbitrer serta mengidentifikasi noise. Dua parameter utama DBSCAN adalah:

Keunggulan utamanya adalah tidak memerlukan penentuan jumlah cluster di awal, berbeda dengan K-Means.

- eps (ε): radius neighborhood, yaitu jarak maksimum antara dua titik agar dapat saling mempengaruhi

Bayangkan eps seperti jari-jari lampu senter; hanya benda yang berada dalam jari-jari lampu yang dapat "terlihat" dan berinteraksi satu sama lain. Jika jarak terlalu kecil, lampu senter tidak akan menyalakan area yang cukup luas untuk memunculkan kelompok; jika terlalu besar, lampu akan menyalakan area yang terlalu luas sehingga membingungkan pemisahan kelompok.

- min_samples: jumlah minimum titik (termasuk titik inti) yang harus ada di dalam radius eps agar titik tersebut dianggap core point

Analogi min_samples mirip dengan kehadiran minimal tamu di sebuah pesta. Jika hanya dua orang saja yang hadir, pesta tersebut belum cukup ramai untuk dianggap resmi. Begitu juga, titik hanya menjadi inti (core point) jika di dalam jari-jari lampu senter (eps) ada cukup titik—dalam hal ini setidaknya min_samples titik—yang membuatnya "terbuka" dan dapat membentuk kelompok.

Prinsip kerjanya: sebuah titik core terbentuk ketika ia memiliki setidaknya min_samples titik, termasuk dirinya sendiri, di dalam radius eps. Titik‑titik di sekitar core yang berada dalam radius eps kemudian ditambahkan ke cluster. Titik yang tidak memenuhi syarat core maupun tidak berada dalam radius eps dari core dianggap sebagai noise. Kelebihan DBSCAN termasuk kemampuan menangani cluster non‑konveks dan tidak memerlukan jumlah cluster di muka. Hal ini berbeda dengan K-Means yang harus mengetahui jumlah cluster sebelumnya. Namun, pemilihan eps yang tepat dapat menjadi tantangan, terutama pada data berdimensi tinggi.

Secara visual, bayangkan kita berada di tengah kota dan menaruh satu lampu senter dengan jari-jari tertentu (eps). Tiga orang (min_samples) harus berada di dalam cahaya lampu itu agar mereka dapat dikenali sebagai “pusat” suatu komunitas. Semua orang lain di dalam lampu akan dianggap bagian dari komunitas tersebut; orang di luar lampu dianggap tidak terhubung atau “noise”.

Konsep Reduksi Dimensi

Reduksi dimensi bertujuan menurunkan jumlah fitur sambil mempertahankan informasi penting. Tujuannya: mempermudah visualisasi (mis. proyeksi ke 2D/3D), mempercepat pelatihan model, dan mengurangi risiko overfitting. Teknik dibagi menjadi linier (mis. PCA) dan non‑linier (mis. t‑SNE, UMAP).

Berikutnya, kita akan menjelaskan tujuan dan teknik reduksi dimensi secara lebih detail. Reduksi dimensi bertujuan menurunkan jumlah fitur sambil mempertahankan informasi penting. Tujuan praktisnya meliputi: mempermudah visualisasi (mis. proyeksi ke 2D/3D), mempercepat pelatihan model, dan mengurangi risiko overfitting. Teknik reduksi dibedakan menjadi metode linier (mis. PCA) dan non‑linier (mis. t‑SNE, UMAP).

Principal Component Analysis (PCA) adalah metode linier yang bertujuan memampatkan data seperti mengompresi foto: menyimpan semua detail penting sambil menghilangkan redundansi. PCA menemukan kombinasi variabel yang paling banyak mengekspresikan variansi data, sehingga informasi penting tetap utuh.

Seiring dengan penjelasan sebelumnya, PCA mencari komponen ortogonal yang mengurutkan variasi data dari terbesar ke terkecil. Secara intuitif, komponen utama pertama menangkap arah dengan variansi terbesar; komponen-komponen berikutnya menangkap variansi yang tersisa dengan syarat ortogonalitas. Seperti yang telah dijelaskan di bagian sebelumnya, tujuan PCA adalah mempertahankan sebagian besar informasi dalam bentuk yang lebih sederhana.

1. Standarisasi fitur (mean centering dan skala).

2. Hitung matriks kovarians.

3. Ambil eigenvalues dan eigenvectors.

4. Pilih k komponen utama berdasarkan proporsi variansi kumulatif. Misalnya, jika memilih k sehingga proporsi variansi kumulatif mencapai 90% atau 95%, maka k tersebut dipilih; keputusan ini langsung terkait dengan berapa banyak informasi variansi yang ingin dipertahankan.

Manfaat Praktis: pengurangan dimensi yang mempertahankan sebagian besar variansi memungkinkan visualisasi dan pemrosesan lebih efisien. Dalam aplikasi seperti pengenalan wajah atau kompresi citra, PCA sering digunakan sebagai tahap ekstraksi fitur awal.

Penerapan PCA dan Clustering dengan Python

Penerapan PCA dan Clustering dengan Python

Pada bagian ini kita akan mempraktekkan penggunaan scikit-learn untuk melakukan PCA dan clustering. Kita akan meninjau tahapan mulai dari persiapan data, reduksi dimensi, pelaksanaan clustering, hingga evaluasi hasil. Alur kerja tipikal:

- Preprocessing: imputasi nilai hilang, normalisasi atau standardisasi. K-Means dan algoritma berbasis jarak lainnya memerlukan data yang sudah diskalakan, sehingga standardisasi (z‑score) atau normalisasi (min–max) sangat dianjurkan. Standardisasi diperlukan karena algoritma berbasis jarak, seperti K‑Means, sangat peka terhadap skala fitur.

- Reduksi dimensi (opsional): gunakan PCA untuk menurunkan dimensi sebelum clustering. PCA membantu mengurangi dimensi sambil mempertahankan variansi utama, mempercepat komputasi, dan menghindari overfitting.

- Clustering: jalankan KMeans atau DBSCAN pada data asli atau hasil proyeksi PCA. Pastikan data sudah diskalakan, terutama untuk KMeans. KMeans memanfaatkan centroid sehingga skala seragam penting, sedangkan DBSCAN bergantung pada radius jarak dan juga dipengaruhi skala fitur.

- Evaluasi: gunakan metrik internal (silhouette score, Davies–Bouldin) atau evaluasi domain‑specific. Metrik internal memberikan indikasi kohesi dan separasi cluster tanpa label, penting untuk data unlabeled.

Ringkasan

Clustering dan reduksi dimensi adalah alat penting dalam unsupervised learning. Pemilihan metode yang tepat bergantung pada tujuan analisis, struktur data, dan keterbatasan komputasi. K‑Means berguna untuk struktur yang terpisah dan seragam, DBSCAN untuk bentuk cluster kompleks dan data ber‑noise, sedangkan PCA efektif untuk mereduksi dimensi sambil mempertahankan variansi utama. Kombinasi reduksi dimensi diikuti clustering sering menghasilkan pemahaman yang lebih baik terhadap pola laten dalam data. Perlu diingat bahwa skala fitur memengaruhi hasil PCA dan algoritma clustering seperti K‑Means; oleh karena itu, lakukan standardisasi sebelum mereduksi dimensi atau menerapkan clustering.

#### Pembelajaran dari deret waktu: tren, musiman, ARIMA/Prophet, evaluasi peramalan

##### Memahami Dasar Deret Waktu

Deret waktu adalah kumpulan observasi yang diambil secara sekuensial pada interval waktu tertentu. Sebagai contoh, data suhu harian di kota Jakarta selama satu tahun bisa menjadi deret waktu yang memperlihatkan pola musim, tren kenaikan suhu, dan fluktuasi harian. Analisis deret waktu menuntut perhatian khusus terhadap urutan temporal dan korelasi antar titik waktu, karena asumsi independensi yang sering dipakai pada data tabular umum tidak berlaku. Karakteristik unik deret waktu—seperti urutan, dependensi temporal, dan non‑stasioneritas—menuntut teknik analisis yang mampu menangkap struktur waktu. Proses analisis biasanya dimulai dengan pemahaman komponen dasar: tren, musiman, siklus, dan residual.

###### Definisi dan karakteristik unik

Beberapa sifat mendasar deret waktu yang perlu dipahami sebelum memulai pemodelan:

- Urutan waktu: setiap observasi memiliki posisi temporal yang mempengaruhi interpretasi dan teknik analisis.

- Dependensi temporal: nilai pada waktu t sering bergantung pada nilai pada waktu t−1, t−2, dan seterusnya (autokorelasi), sehingga metode harus mempertimbangkan keterkaitan ini.

- Non‑stasioneritas: banyak deret nyata menunjukkan perubahan rata‑rata atau varians sepanjang waktu. Karena sebagian besar model deret waktu mengasumsikan stasioneritas, ketidastasioneritas biasanya diatasi dengan transformasi, termasuk differencing, untuk membuat data menjadi stasioner dan model dapat bekerja dengan baik.

##### Komponen Utama Deret Waktu

Setelah memahami sifat‑sifat dasar deret waktu, analisis biasanya melibatkan pemisahan komponennya. Misalnya, pada data suhu harian, tren dapat terlihat sebagai peningkatan suhu rata‑rata sepanjang musim panas, musiman muncul sebagai pola bulanan di mana suhu lebih tinggi di akhir bulan, siklus dapat berupa fluktuasi jangka panjang akibat pergeseran musim, dan residual menampung variasi acak tersisa setelah komponennya dikeluarkan. Proses pemisahan ini memudahkan pemahaman dan pemodelan setiap pola yang membentuk data: tren (pergeseran jangka panjang), musiman (pola periodik tetap), siklus (fluktuasi jangka panjang tidak selalu periodik), dan residual (variasi acak tersisa setelah komponennya dikeluarkan).

- Tren (trend): pergeseran jangka panjang yang menandai arah kenaikan atau penurunan dalam data. Contoh: Penjualan mobil di Indonesia meningkat 5% per tahun selama 10 tahun terakhir, menunjukkan tren naik.

- Musiman (seasonality): pola periodik yang berulang pada interval tetap, seperti harian, mingguan, atau tahunan. Contoh: Penjualan es krim meningkat setiap musim panas (Juli-Agustus) tiap tahun di kota Jakarta, menampilkan pola musiman tahunan.

- Siklus (cycle): fluktuasi jangka panjang yang tidak selalu periodik secara tetap dan sering terkait dengan siklus ekonomi. Contoh: Siklus bisnis AS terlihat pada data GDP dengan periode sekitar 8‑10 tahun, mencerminkan fase kontraksi dan ekspansi.

Residual (error): variasi acak yang tersisa setelah komponen tren, musiman, dan siklus dihilangkan.

Memahami dan memisahkan komponen-komponen ini mempermudah interpretasi dan memilih model yang sesuai.

##### Identifikasi dan Analisis Tren

Untuk mendeteksi tren digunakan kombinasi visualisasi dan metode statistik. Plot deret waktu sederhana sering kali cukup untuk melihat kecenderungan umum; teknik smoothing (mis. moving average) membantu memperjelas tren. Selain itu, plot dekomposisi (mis. plot trend-musiman) dapat memisahkan komponen trend, musiman, dan noise secara visual. Untuk pemodelan, regresi linier dapat menangkap tren linier, sedangkan model non‑linear atau basis splines cocok untuk tren yang lebih kompleks. Penting pula melakukan uji stasioneritas (mis. Augmented Dickey‑Fuller) sebelum menerapkan beberapa model yang mengasumsikan stasioneritas.

##### Analisis Komponen Musiman

Musiman diidentifikasi menggunakan autokorelasi (ACF) dan periodogram/spektral untuk menemukan frekuensi dominan. Pada ACF, puncak yang kuat pada lag tertentu menunjukkan kemungkinan periode musiman, sementara pada PACF, nilai signifikan membantu memperjelas periode tersebut. Periodogram menampilkan puncak pada frekuensi dominan, yang dapat diterjemahkan menjadi periode musiman dengan membalikkan frekuensi. Visualisasi seperti seasonal plot atau decomposition plot (additive/multiplicative) memudahkan pengamatan pola berulang; plot musiman menampilkan data yang disusun berdasarkan periode, sehingga pola berulang pada interval tertentu dapat dilihat langsung. Setelah teridentifikasi, komponen musiman dapat dihilangkan (deseasonalize) atau dimodelkan secara eksplisit oleh model peramalan.

##### Model ARIMA: Pengantar untuk Peramalan

Model ARIMA (Autoregressive Integrated Moving Average) menggabungkan tiga unsur utama: AR (menggunakan nilai masa lalu), I (differencing untuk mencapai stasioneritas), dan MA (menggunakan kesalahan masa lalu). ARIMA memodelkan pola berdasarkan nilai masa lalu dan kesalahan. Bagian ini bertujuan memberi gambaran singkat tentang ruang lingkup ARIMA dalam peramalan deret waktu, serta memaparkan proses umum penerapannya:

1. Menentukan kebutuhan differencing (d) melalui uji stasioneritas. Tools otomatis seperti `auto.arima()` (R) atau `pmdarima.auto_arima()` (Python) dapat membantu memilih nilai d secara otomatis.

2. Mengidentifikasi orde AR (p) dan MA (q) dari ACF dan PACF. Library seperti `pmdarima` atau `statsmodels.tsa.stattools` menyediakan fungsi untuk memperkirakan p dan q secara otomatis berdasarkan ACF/PACF.

3. Estimasi parameter dan validasi residual (harus menyerupai white noise).

ARIMA efektif untuk deret yang relatif stasioner setelah differencing dan tidak memiliki komponen musiman kompleks; varian SARIMA menambah komponen musiman untuk menangani pola periodik.

##### Model Prophet untuk Peramalan Praktis

Prophet merupakan kerangka pemodelan yang dirancang khusus untuk memudahkan peramalan pada data deret waktu dengan musiman kompleks serta pengaruh hari libur. Prophet memecah deret waktu menjadi tren, musiman, dan hari libur. Beberapa keuntungan utamanya meliputi:

- Pemodelan musiman multipel (harian, mingguan, tahunan).

- Penanganan hari libur dan kejadian khusus sebagai komponen tambahan.

- Antarmuka yang ramah pengguna sehingga cepat diterapkan oleh praktisi.

Prophet menggunakan representasi aditif komponen-komponen tren, musiman, dan efek libur, serta menyediakan tools untuk tuning dan diagnostik. Model aditif ini berarti setiap komponen (tren, musiman, efek libur) dijumlahkan untuk membentuk prediksi akhir, sehingga memudahkan pemisahan dan penyesuaian tiap komponen secara independen.

##### Evaluasi Kinerja Model Peramalan

Kinerja model dievaluasi menggunakan metrik‑metrik yang mencerminkan kesalahan prediksi. Metrik ini tidak hanya menunjukkan seberapa akurat model memprediksi nilai target, tetapi juga memberi petunjuk tentang area yang memerlukan perbaikan. Selain itu, analisis residual—selisih antara nilai aktual dan prediksi—adalah langkah penting untuk mendeteksi bias, heteroskedastisitas, atau pola tersembunyi yang belum terungkap oleh metrik numerik. Perlu juga diperhatikan bahwa nilai metrik ini dapat bervariasi tergantung pada horizon peramalan; forecast yang lebih jauh seringkali menghasilkan kesalahan lebih besar, sehingga evaluasi harus mempertimbangkan periode waktu spesifik.

- Mean Absolute Error (MAE): rata-rata selisih absolut prediksi dan aktual; interpretasi langsung dalam satuan data. Nilai MAE yang baik biasanya dekat dengan nol, menandakan prediksi sangat akurat. Nilai MAE yang tinggi menunjukkan prediksi jauh dari aktual, mengindikasikan model perlu perbaikan. Untuk horizon peramalan tertentu, MAE dapat meningkat seiring berjalannya waktu.

- Mean Squared Error (MSE): rata-rata kuadrat kesalahan; memberikan penalti lebih berat untuk error besar. Nilai MSE yang baik mendekati nol menunjukkan kesalahan kecil; nilai tinggi menandakan prediksi tidak akurat. Nilai MSE biasanya meningkat ketika horizon peramalan ditingkatkan, karena ketidakpastian memanjang.

- Root Mean Squared Error (RMSE): akar dari MSE; sering dipakai karena berada pada skala yang sama dengan data asli. Nilai RMSE yang kecil menunjukkan kesalahan prediksi minimal; nilai tinggi menandakan model tidak dapat memprediksi dengan akurasi baik. Seperti MSE, RMSE cenderung bertambah seiring horizon yang lebih panjang.

Selain metrik numerik, analisis residual dan plot prediksi vs aktual penting untuk mengecek bias model, heteroskedastisitas, atau pola yang belum ditangkap. Perhatikan bahwa efek horizon peramalan dapat mempengaruhi pola residual, sehingga plot tersebut harus dievaluasi pada berbagai periode prediksi.

##### Implementasi Praktis dengan Python

Rangka kerja praktis umum mencakup library seperti pandas untuk manipulasi deret waktu, numpy untuk perhitungan numerik, matplotlib/seaborn untuk visualisasi, statsmodels untuk ARIMA/SARIMA, dan prophet untuk pemodelan yang mudah. Implementasi praktis ini terdiri dari tahapan: 1) Pra-pemrosesan, 2) Eksplorasi, 3) Pemodelan, 4) Evaluasi, dan 5) Iterasi. Alur kerja tipikal:

1. Pra-pemrosesan: penyesuaian frekuensi, penanganan missing value, transformasi (log, differencing).

2. Eksplorasi: plot deret, ACF/PACF, dekomposisi.

3. Pemodelan: fit ARIMA/SARIMA atau prophet.

4. Evaluasi: hitung MAE/MSE/RMSE dan analisis residual.

5. Iterasi: tuning parameter atau menambahkan komponen eksternal (mis. hari libur).

Contoh kode lengkap disertakan pada lampiran praktik (mengikuti format LaTeX) untuk panduan implementasi langkah demi langkah menggunakan Python.

#### NLP dasar: pra-pemrosesan teks, bag-of-words, TF-IDF, analisis sentimen sederhana

##### Pengantar Natural Language Processing (NLP) dalam Data Science

Analogi sederhananya: bayangkan teks sebagai campuran bahan kue yang belum dipisah‑pisah. Jika kita langsung memanggil oven tanpa memisahkan tepung, telur, dan gula, hasilnya tidak konsisten dan sulit diprediksi. Demikian pula, teks mentah mengandung kebisingan yang mengganggu analisis, sehingga perlu dipersiapkan terlebih dahulu.

Setelah membahas komponen dan pemodelan deret waktu, kita beralih ke domain data tidak terstruktur: teks. Natural Language Processing (NLP) adalah cabang kecerdasan buatan yang memfasilitasi interaksi antara komputer dan bahasa manusia. Dalam konteks mata kuliah Data Science, NLP berfungsi untuk mengekstrak informasi, pola, dan wawasan dari korpus teks besar yang biasa muncul dalam aplikasi bisnis, riset sosial, maupun analitik produk. Alur NLP dimulai dengan pra‑pemrosesan teks, lalu berlanjut ke representasi fitur sebelum dimasukkan ke model. Pengurutan langkah pra‑pemrosesan—tokenisasi, penghapusan stop words, kemudian stemming/lemmatization—memastikan bahwa setiap token sudah dipecah, dibersihkan, dan disederhanakan secara morfologis, yang meningkatkan kualitas fitur.

Analogi sederhananya: bayangkan proses NLP seperti menyiapkan resep kue. Kita mulai dengan memisahkan bahan, lalu mengukur, dan akhirnya mencampurnya sesuai urutan yang tepat agar kue matang sempurna.

Section ini mengkombinasikan landasan teori singkat dengan praktik implementasi sederhana menggunakan Python, sehingga mahasiswa dapat memahami alur kerja NLP secara komprehensif: dari pra‑pemrosesan, tokenisasi, normalisasi, hingga pembuatan representasi fitur yang siap digunakan dalam model. Urutan langkah-langkah ini (tokenisasi → stop word removal → stemming/lemmatization) dipilih karena meminimalkan kebisingan sebelum reduksi dimensi dan menjaga konteks morfologis.

###### Alur Kerja Pra-pemrosesan Teks

Analogi sederhananya: bayangkan teks mentah seperti kue yang belum dimasak, masih berisi bahan yang belum disortir. Tanpa penyaringan awal, rasa kue akan tidak konsisten.

Pra‑pemrosesan adalah tahap wajib sebelum pemodelan karena teks mentah mengandung kebisingan dan variasi bentuk yang mengganggu analisis. Langkah‑langkah inti meliputi: Pengurutan tokenisasi → penghapusan stop words → stemming/lemmatisasi dipilih karena meminimalkan kebisingan sebelum reduksi dimensi dan menjaga konteks morfologis.

Analogi sederhananya: tokenisasi mirip memisahkan adonan kue menjadi bagian‑bagian kecil sehingga setiap bagian dapat diproses secara terpisah.

- Tokenisasi: memecah teks menjadi unit (token) seperti kata atau karakter, biasanya dilaksanakan setelah normalisasi huruf dan sebelum penghapusan stop words. Tokenisasi menjadi dasar penghitungan frekuensi dan pembuatan fitur. Tokenisasi dilakukan terlebih dahulu karena tanpa token yang jelas, proses selanjutnya tidak dapat dijalankan.

Contoh: kalimat “Saya belajar NLP” menjadi token `['Saya', 'belajar', 'NLP']`.

Analogi sederhananya: menghapus stop words setara dengan melepas air berlebih dari adonan agar kue tidak basah.

- Penghapusan stop words: mengurangi dimensi dengan mengeluarkan kata‑kata umum yang minim nilai informatif (mis. kata hubung dan partikel). Proses ini dilakukan setelah tokenisasi agar token yang tersisa memiliki makna lebih kuat. Menghapus stop words sebelum tokenisasi akan mengakibatkan hilangnya konteks token yang mungkin berguna dalam analisis.

Contoh: dari “Saya belajar NLP” setelah tokenisasi menjadi `['Saya', 'belajar', 'NLP']`, menghapus stop words “Saya” menghasilkan `['belajar', 'NLP']`.

Analogi sederhananya: stemming dan lemmatisasi seperti memotong potongan kue menjadi bentuk standar, sehingga semua potongan memiliki ukuran dan rasa yang seragam.

- Stemming dan lemmatisasi: mereduksi varian kata ke bentuk dasar; stemming lebih agresif (berbasis aturan) sementara lemmatisasi mempertimbangkan morfologi dan konteks sehingga umumnya lebih akurat. Tahapan ini diikuti setelah penghapusan stop words agar proses morfologis tidak terpengaruh oleh kata‑kata tak informatif yang masih tersisa.

Contoh: kata “berlari” di-stemming menjadi `berlar`, sedangkan lemmatisasi menghasilkan `lari`.

Analogi sederhananya: proses normalisasi huruf, penghapusan tanda baca, dan penanganan angka mirip menghaluskan adonan sebelum dicetak ke loyang.

Praktik singkat (konsep): di Python, library seperti NLTK atau spaCy menyediakan fungsi normalisasi huruf (lowercasing), penghapusan tanda baca, dan penanganan angka sebagai langkah awal; diikuti tokenisasi, penghapusan stop words, dan modul stemming/lemmatisasi. Urutan ini memastikan token yang diolah bersih, relevan, dan telah disederhanakan secara morfologis sebelum digunakan dalam model.

Contoh: “Hello, World! 2023” di-normalisasi menjadi `hello world 2023`, lalu diproses lebih lanjut.

###### Representasi Teks untuk Model

Analogi sederhananya: setelah kue matang, kita memotongnya menjadi potongan-potongan kecil yang dapat dimakan secara terukur. Begitu juga, setelah teks dibersihkan, kita perlu mengubahnya menjadi format numerik agar algoritma machine learning dapat memprosesnya.

Setelah teks dibersihkan, tahap selanjutnya adalah merepresentasikannya dalam format numerik agar algoritma machine learning dapat memprosesnya. Representasi ini memetakan setiap dokumen menjadi vektor fitur. Dua metode paling umum yang sering digunakan di pengantar NLP adalah Bag‑of‑Words (BoW) dan Term Frequency–Inverse Document Frequency (TF‑IDF). BoW mengubah dokumen menjadi vektor berdimensi kosakata yang berisi frekuensi kemunculan kata, sedangkan TF‑IDF menyeimbangkan frekuensi kata dengan seberapa sering kata tersebut muncul di seluruh korpus, sehingga kata yang sangat umum mendapatkan bobot rendah.

Contoh: kalimat “kucing makan ikan” dalam BoW dengan kosakata {kucing, makan, ikan} diwakili sebagai vektor `[1,1,1]`.

Analogi sederhananya: Bag‑of‑Words setara dengan menghitung berapa kali setiap bahan kue muncul dalam resep, tanpa memperhatikan urutan atau konteksnya.

- Bag-of-Words (BoW): merepresentasikan dokumen sebagai vektor yang berisi frekuensi setiap kata dalam kosakata, sehingga setiap posisi vektor menunjukkan berapa kali kata tertentu muncul. Metode ini sederhana, cepat, dan sering digunakan sebagai baseline.

Contoh: untuk kalimat “kucing makan ikan” dengan kosakata {kucing, makan, ikan, gajah}, vektornya menjadi `[1,1,1,0]`.

TF‑IDF biasanya lebih disukai ketika kita ingin menyoroti kata penting yang jarang muncul di banyak dokumen.

- TF-IDF (Term Frequency–Inverse Document Frequency): sama seperti BoW namun setiap frekuensi kata dibobotkan dengan faktor inversi dokumen, sehingga kata yang muncul di banyak dokumen mendapat bobot rendah dan kata unik mendapat bobot tinggi. Perbedaannya, TF‑IDF menyesuaikan frekuensi kata dengan seberapa umum kata tersebut di seluruh korpus.

Karena hal tersebut, TF‑IDF sering dipilih untuk menekankan kata‑kata yang unik dalam teks.

Kedua teknik ini dapat diimplementasikan dengan scikit-learn (CountVectorizer untuk BoW, TfidfVectorizer untuk TF-IDF). Pilihan teknik berdampak pada performa model; TF-IDF sering lebih efektif untuk tugas klasifikasi teks karena mengurangi pengaruh kata umum.

Namun, bila kecepatan dan kesederhanaan lebih penting, BoW tetap menjadi opsi yang baik.

###### Analisis Sentimen Sederhana

Analisis sentimen adalah contoh aplikasi NLP yang sering diajarkan. Tujuannya adalah mengklasifikasikan teks ke dalam kategori sentimen positif, negatif, atau netral. Untuk tugas pengantar, pipeline tipikal meliputi langkah‑langkah berikut: 1) pra‑pemrosesan teks; 2) ekstraksi fitur dengan BoW atau TF‑IDF; 3) pelatihan model klasifikasi (mis. Naive Bayes atau Support Vector Machine); dan 4) evaluasi menggunakan metrik relevan (akurasi, precision, recall, F1‑score).

Contoh sederhana: kalimat “I love this product” akan menghasilkan vektor BoW [1,0,0,1] jika kosakata vektor berisi ['love','product','hate','bad'], sedangkan kalimat negatif “This product is bad” menjadi [0,1,1,0].

1. Pra-pemrosesan teks (sebelumnya).

2. Ekstraksi fitur dengan BoW atau TF-IDF.

3. Pelatihan model klasifikasi (mis. Naive Bayes atau Support Vector Machine).

4. Evaluasi menggunakan metrik yang relevan (akurasi, precision, recall, F1-score).

Catatan praktis: kualitas data latih, pemilihan fitur, dan pra‑pemrosesan yang tepat sangat menentukan hasil. Teknik lanjutan seperti word embeddings (Word2Vec, fastText) atau model berbasis transformer dapat dipelajari pada bab selanjutnya untuk meningkatkan akurasi pada tugas‑tugas kompleks.

Secara umum, para praktisi sering memulai dengan BoW dan beralih ke TF‑IDF bila ingin menonjolkan kata unik.

Ringkasan singkat: memahami dasar pra-pemrosesan, representasi teks, dan pipeline klasifikasi memberikan landasan yang kuat untuk penerapan NLP dalam proyek Data Science praktis. Pada bagian berikutnya akan disajikan contoh kode Python terstruktur yang menerapkan pipeline ini pada dataset sederhana.

#### Penerapan MLOps: membuat API dengan Flask/FastAPI, Docker, deploy & governance

##### Mengoperasionalkan Model Machine Learning (MLOps)

Setelah model dikembangkan dan dievaluasi secara memadai, langkah selanjutnya adalah mengoperasionalkannya sehingga dapat memberikan nilai tambah dalam konteks produksi. Bagian ini memperkenalkan prinsip‑prinsip MLOps—praktik yang memadukan rekayasa perangkat lunak (software engineering) dan machine learning untuk memastikan model dapat dikelola, diuji, dan dijalankan secara andal di lingkungan nyata. MLOps dapat dibayangkan seperti orkestrasi sebuah pertunjukan musik: setiap alat (model, data, infrastruktur) harus terkoordinasi dan siap beraksi ketika penonton (pengguna) menontonnya. Selanjutnya, kami akan menjabarkan inti‑inti MLOps yang menjadi landasan operasionalisasi model.

###### Konsep Utama MLOps

MLOps mencakup otomasi pipeline (CI/CD), versioning dataset dan model, monitoring performa, serta mekanisme rollback ketika terjadi degradasi. Tujuan utamanya adalah:

- Reproducibility: memastikan eksperimen dapat direplikasi dengan konfigurasi yang sama. Seperti resep kopi yang disimpan dalam buku masak, eksperimen bisa diikuti ulang oleh siapa pun. Hal ini biasanya dicapai dengan versioning kode dan dataset (misalnya Git, DVC) serta penyimpanan environment container (Docker) sehingga lingkungan dapat diputar ulang identik.

- Portability: model dan lingkungan dapat dipindah antar mesin/kluster tanpa perbedaan perilaku. Anggaplah model seperti kotak kirim barang: jika Anda menggunakan kotak standar (container), barang dapat dikirim ke mana pun tanpa rusak. Implementasinya melibatkan penggunaan container, dependency manager, dan konfigurasi environment yang terstandarisasi seperti Conda atau Poetry, serta penyebaran melalui orchestrator seperti Kubernetes.

- Observability: metrik dan log tersedia untuk pemantauan performa model di produksi. Seperti dashboard kendaraan yang menampilkan kecepatan, bahan bakar, dan alarm, sistem observasi memberi tahu tim bila ada masalah. Praktiknya meliputi integrasi dengan monitoring tools (Prometheus, Grafana) dan logging centralized (ELK, Loki), serta penyediaan alert berdasarkan ambang metrik.

- Governance: kepatuhan, audit trail, dan manajemen risiko model. Sistem ini sering diterapkan melalui metadata store, role‑based access control, dan proses review model (model card) sebelum deployment.

Praktik‑praktik ini membentuk dasar operasionalisasi model sehingga tim mampu mengelola siklus hidup model secara berkelanjutan.

##### Membangun Antarmuka Interaktif: API Model dengan Flask dan FastAPI

Untuk menyajikan model ML sebagai layanan, kita membangun API yang menerima input, melakukan inferensi, dan mengembalikan output. API memungkinkan model diakses melalui jaringan, memudahkan integrasi dengan aplikasi lain, serta memfasilitasi skala produksi. Dua framework Python yang umum dipakai adalah Flask, yang sederhana dan mudah dipahami untuk prototipe atau layanan kecil, dan FastAPI, yang mendukung async, validasi otomatis, serta dokumentasi interaktif OpenAPI, sehingga lebih cocok untuk layanan yang menuntut performa tinggi dan standar API yang ketat. Di lingkungan produksi, penting untuk mengimplementasikan mekanisme error handling yang konsisten dan memastikan keamanan API melalui otentikasi, otorisasi, dan pembatasan akses.

- Flask: framework web minimalis yang mudah dipahami, ideal untuk prototipe cepat atau layanan sederhana yang hanya memerlukan endpoint sinkron.

- FastAPI: framework modern yang mendukung async, validasi input otomatis via Pydantic, serta dokumentasi interaktif OpenAPI, sehingga lebih cocok untuk layanan yang menuntut performa tinggi dan standar API yang ketat.

Secara konseptual, langkah pembuatan API meliputi:

1. Serialisasi model (mis. joblib, pickle, atau format ONNX). Menyimpan model ke dalam file agar dapat dimuat kembali tanpa pelatihan ulang.

2. Menulis endpoint untuk menerima JSON atau file. Membuat titik masuk API agar klien dapat mengirim data input.

3. Validasi input dan pra-pemrosesan yang konsisten dengan pipeline pelatihan. Menjamin data sesuai format dan kualitas yang dipakai model.

4. Mengembalikan response yang terstruktur (prediksi, probabilitas, metadata). Memberikan hasil yang mudah dipahami klien dan dapat diproses selanjutnya.

5. Menangani error, logging, dan menerapkan keamanan (mis. JWT, rate limiting, dan pengamanan endpoint) untuk memastikan API aman dan dapat diandalkan.

Contoh arsitektur sederhana: client -> load balancer -> container API -> model -> response. Menambahkan endpoint health-check dan metrics untuk integrasi monitoring membantu memantau kinerja dan kesehatan sistem.

##### Menjamin Konsistensi: Pengemasan dengan Docker

Docker seperti kontainer pelabuhan standar yang memuat seluruh lingkungan aplikasi—termasuk interpreter Python, library, dan model—ke dalam satu container, sehingga eksekusi tetap konsisten di setiap fase: pengembangan, pengujian, dan produksi. Praktik-praktik berikut penting untuk memaksimalkan konsistensi tersebut:

Tulis Dockerfile yang ringkas: gunakan base image resmi Python, pasang dependensi dari `requirements.txt`, salin artefak model, dan definisikan CMD untuk menjalankan server API. Seperti menyiapkan kontainer pelabuhan yang berisi semua barang, container ini akan berperilaku identik di semua lingkungan.

Gunakan multi‑stage build bila perlu untuk mengurangi ukuran image, sehingga distribusi dan deployment menjadi lebih cepat tanpa mengorbankan konsistensi lingkungan. Seperti memuat barang ke dalam kontainer kecil terlebih dahulu lalu memindahkannya ke kontainer utama, sehingga hanya komponen penting yang tersisa.

Tentukan variabel lingkungan untuk konfigurasi (misal lokasi model, mode debug) agar perubahan dapat diatur tanpa memodifikasi image, menjaga konsistensi deployment. Seperti memberi label pada kontainer pelabuhan yang menunjukkan isi dan tujuan, variabel lingkungan memudahkan penyesuaian tanpa mengubah kontainer.

Simpan image ke registry (Docker Hub, Artifact Registry) agar dapat di‑pull secara konsisten di lingkungan staging dan production. Seperti menyimpan kontainer pelabuhan di pelabuhan registry, image tersebut dapat diambil kapan saja untuk deployment.

Docker mempermudah replikasi lingkungan dan integrasi ke pipeline deployment otomatis, sehingga setiap rilis berjalan di container yang identik dengan lingkungan produksi. Seperti mengirim kontainer pelabuhan yang sama ke tujuan berbeda, setiap deployment mendapatkan lingkungan yang sama.

##### Deployment ke Lingkungan Produksi

Deployment ke lingkungan produksi melibatkan pemilihan infrastruktur yang tepat, baik on‑premise, virtual machine, maupun layanan cloud terkelola. Pilihan umum yang perlu dipertimbangkan meliputi:

- Container orchestration: Kubernetes untuk skala besar, dengan fitur autoscaling dan service discovery. **Manfaat utama**: skalabilitas otomatis dan pengelolaan layanan yang efisien, sehingga aplikasi dapat tumbuh tanpa intervensi manual.

- Platform managed: AWS SageMaker, Google Cloud AI Platform, atau Azure ML untuk penyederhanaan deployment end‑to‑end. **Manfaat utama**: mengurangi beban operasional dengan layanan yang sudah terkelola sepenuhnya, memungkinkan fokus pada model daripada infrastruktur.

Langkah operasional meliputi setup CI/CD untuk build image, menjalankan test otomatis, serta strategi deployment (blue‑green, canary) untuk mengurangi risiko saat rilis. **Manfaat CI/CD**: otomatisasi proses build dan test meningkatkan kecepatan dan konsistensi rilis. **Blue‑green**: menyediakan zero downtime dan rollback cepat jika terjadi masalah. **Canary**: memungkinkan peluncuran bertahap, memonitor performa dan mengurangi risiko pada user akhir.

Secara singkat, on‑premise menawarkan kontrol penuh dan biaya operasional tetap tinggi, cocok untuk beban kerja berkelanjutan; virtual machine di cloud menyediakan fleksibilitas lebih tinggi dengan biaya berbasis penggunaan, tetapi masih memerlukan manajemen infrastruktur; layanan cloud terkelola (misalnya SageMaker, AI Platform, Azure ML) memberikan skalabilitas otomatis, biaya berjenjang, dan overhead manajemen minimum, ideal bagi tim yang fokus pada model.

##### Tata Kelola Model (Model Governance)

Tata Kelola Model (Model Governance) merupakan fondasi penting dalam MLOps, memastikan setiap model yang dikembangkan, diuji, dan di-deploy memenuhi standar teknik, keamanan, dan etika. Dengan menerapkan Tata Kelola Model, organisasi dapat membangun kepercayaan pada sistem ML melalui transparansi, akuntabilitas, dan kepatuhan regulasi. Proses ini mencakup identifikasi, pengelolaan risiko, serta pengawasan berkelanjutan, sehingga model dapat dipercaya dan sesuai regulasi.

- Versioning model dan metadata (hyperparameter, data latih, metrik evaluasi) yang terdokumentasi dengan baik. Ini memberi visibilitas penuh terhadap perubahan, memungkinkan audit dan rekonstruksi keputusan, sehingga membangun kepercayaan.

- Validasi dan sertifikasi sebelum rilis (unit test, integrasi test, fairness checks) yang menjamin kualitas dan kepercayaan pengguna. Proses ini memastikan model berperilaku sesuai ekspektasi dan bebas bias, yang kunci untuk kredibilitas.

- Pemantauan pasca-deployment: drift detection (data dan concept drift), pengukuran metrik bisnis, dan alerting yang memelihara keandalan dan kepercayaan. Dengan deteksi dini, masalah dapat diatasi sebelum memengaruhi keputusan, menjaga kepercayaan pengguna.

- Dokumentasi dan audit trail untuk kepatuhan regulasi yang membuktikan akuntabilitas dan membangun kepercayaan. Catatan lengkap memudahkan verifikasi dan audit, meningkatkan transparansi.

Dengan menerapkan praktik MLOps, organisasi dapat menjembatani gap antara penelitian dan produksi, memastikan model tetap andal, dapat diaudit, dan memberikan manfaat bisnis yang berkelanjutan.

## Menatap ke Depan: Memperluas Wawasan dan Kemampuan

Bagian ini membuka perjalanan menatap ke depan, menggabungkan fondasi yang telah dibangun dari konsep proyek, siklus hidup CRISP‑DM, hingga peran penting NumPy. Dengan menelusuri landasan komputasi numerik, pembaca diperkenankan menyiapkan pijakan yang kokoh untuk menerapkan strategi analisis data pada konteks nyata. Selanjutnya, mahasiswa dapat memulai proyek kecil dengan dataset publik, menerapkan pipeline CRISP‑DM, dan mengeksplorasi modul-modul NumPy untuk perhitungan dasar seperti array creation, reshaping, dan operasi matematika sederhana.

Selanjutnya, kita terjun ke dalam transformasi data menggunakan Pandas dan teknik EDA, sekaligus melanjutkan ke pembelajaran mesin terawasi. Bagian ini menegaskan bagaimana persiapan data yang terstruktur dengan baik menjadi batu loncatan bagi pembangunan dan evaluasi model prediktif, menelurkan jembatan antara teori CRISP‑DM dan praktik konkret. Mahasiswa disarankan melakukan analisis eksplorasi menggunakan Pandas, memvisualisasikan dataset dengan Seaborn, serta membangun model regresi linear sederhana menggunakan scikit-learn untuk memperoleh pengalaman praktis.

Di titik ini, konsep yang telah dipelajari diadaptasi untuk tantangan spesifik seperti unsupervised learning, analisis deret waktu, NLP, dan MLOps. Penekanan pada adaptasi metodologi memperkuat kesinambungan transformasi data hingga penerapan model, membentuk alur logis yang siap diuji di dunia nyata. Untuk memperdalam, mahasiswa dapat mengembangkan proyek clustering menggunakan K‑Means, mempraktekkan forecasting time series dengan ARIMA, eksperimen NLP melalui tokenisasi dan embedding, serta mempelajari pipeline MLOps melalui Docker dan MLflow.

Menekankan siklus berkelanjutan, bagian ini menyoroti pentingnya pendekatan berjenjang dalam analisis data dan pembelajaran mesin. Keterampilan praktis yang dikembangkan disatukan dengan iterasi berkelanjutan, menandai alur kerja yang akan dipelajari secara lebih mendalam pada bab selanjutnya. Mahasiswa dapat melatih iterasi ini melalui hackathon, proyek open‑source, atau kompetisi Kaggle, sekaligus mendokumentasikan setiap iterasi untuk evaluasi dan perbaikan berkelanjutan.

Penguasaan keterampilan yang terakumulasi mengarah pada keputusan yang lebih baik. Dengan memanfaatkan data mentah menjadi tindakan bernilai, pembaca memahami bagaimana setiap komponen—dari persiapan hingga deployment—berkontribusi pada hasil yang bermakna. Setelah menguasai pipeline, mahasiswa dapat mendeploy model ke platform cloud (AWS, GCP, Azure) dan menilai performa serta keandalan produksi untuk memperoleh pengalaman di lingkungan produksi.

Akhirnya, buku ini menegaskan bahwa masa depan analisis data dan pembelajaran mesin memerlukan pembelajaran berkelanjutan. Dengan fondasi yang kuat, dorongan untuk praktik, eksperimen, dan eksplorasi data, pembaca didorong untuk melanjutkan pengembangan diri, menerapkan ilmu yang didapat, dan terus mengikuti evolusi bidang ini. Terapkan pengetahuan ini dengan membuat proyek portfolio, kontribusi open source, atau mengikuti kursus lanjutan di bidang machine learning, deep learning, reinforcement learning, dan AI ethics. Ikuti jurnal dan komunitas online untuk tetap update, dan jadilah bagian aktif dari komunitas data science global.

