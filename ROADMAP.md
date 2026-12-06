# ROADMAP — Kurikulum Coding & AI Terstandarisasi (6 Bulan / 26 Minggu)

> Peta jalan belajar **dari nol hingga AI Engineer Junior** berbasis standar **ACM/IEEE CS2023**, struktur **OSSU**, serta silabus **Stanford CS229, CS231n, dan CS224n**. Setiap fase berurutan dengan prasyarat ketat, dibarengi jalur matematika paralel mulai Minggu 6 dan praktik langsung setiap hari.

- **Dokumen rincian modul, lab, proyek & ujian:** [SYLLABUS_DETAIL.md](SYLLABUS_DETAIL.md)
- **Ringkasan keputusan desain:** [docs/curriculum-design.md](docs/curriculum-design.md)
- **Halaman utama & progress tracker:** [README.md](README.md)

---

## Ringkasan Kurikulum

Kurikulum ini memadatkan fondasi inti sarjana Ilmu Komputer yang paling relevan untuk Artificial Intelligence ke dalam **±850 jam belajar terarah** (26 minggu × ±33 jam/minggu). Kamu akan menulis 24 proyek mini modular (termasuk struktur data, matriks, gradient descent, logistic regression, neural network NumPy, mini-GPT, RAG, dan agent ReAct **dari nol**) ditambah 1 proyek capstone end-to-end yang di-deploy ke publik.

```mermaid
flowchart LR
    F1["Fase 1: Fondasi Pemrograman (W1-5)"] --> F2["Fase 2: Inti CS (W6-10)"]
    F2 --> F3["Fase 3: Matematika & ML Klasik (W11-15)"]
    F3 --> F4["Fase 4: Deep Learning (W16-20)"]
    F4 --> F5["Fase 5: AI Engineering (W21-24)"]
    F5 --> F6["Fase 6: Capstone & Portofolio (W25-26)"]
    M1["Logika & Problem Solving 45m/hari"] -.-> F1
    M2["Math Track Pra-ML 45m/hari"] -.-> F2
    M4["Math Track Deep Learning 45m/hari"] -.-> F4
    M5["Statistika Evaluasi AI 45m/hari"] -.-> F5
```

---

## Profil & Asumsi Pembelajar

| Parameter | Nilai Terkunci |
|---|---|
| **Tingkat awal** | Pemula nol (belum pernah coding) |
| **Target akhir** | **AI Engineer Junior** dengan fondasi Computer Science yang kuat |
| **Durasi total** | **26 minggu (6 bulan)** · ±850 jam belajar aktif |
| **Pendekatan** | **Pendekatan B** — Fase berurutan ketat + jalur matematika paralel mulai Minggu 6 + praktik langsung setiap hari |
| **Komitmen waktu** | **6 hari belajar/minggu** (±5,5 jam/hari = ±33 jam/minggu) + **1 hari libur penuh (Minggu)** |
| **Standar kelulusan modul** | Semua fitur & metrik proyek tercapai + Coding Lab tanpa auto-complete AI + Ujian Mandiri **≥ 80%** |
| **Lingkungan utama** | Antigravity IDE + Python 3.12 + Git & GitHub + layanan cloud gratis (Colab/Kaggle, Codespaces, Gemini/Groq API) |

---

## Ritme Harian & Mingguan

**Prinsip inti:** setiap teori **langsung dipraktikkan hari itu juga**, dan setiap konsep matematika **ditulis sebagai kode Python/NumPy**.

### Jadwal Senin–Jumat (±5,5 jam/hari)

| Urutan | Blok Belajar | Durasi | Cara Menjalankan |
|---|---|---|---|
| 1 | **Teori + Praktik Langsung** | 1,5 jam | Pola **25 menit teori → 15 menit praktik kecil** (2 siklus + jeda singkat). Coba langsung contoh di terminal/skrip. |
| 2 | **Jalur Logika / Matematika lewat Kode** | 45 menit | 20 menit intuisi (video/bacaan) → 25 menit tulis kode + `assert`. Lihat isi per periode di bawah. |
| 3 | **Coding Lab (Tanpa Auto-Complete AI)** | 1,5 jam | **Matikan auto-complete AI.** Tulis fungsi dari nol; hanya boleh membaca dokumentasi resmi. |
| 4 | **Proyek Portofolio Modul** | 1,5 jam | Bangun fitur proyek, tulis test, ukur metrik, rapikan kode & README. |
| 5 | **Review & Commit GitHub** | 15 menit | Catat ringkasan pelajaran hari ini, update checklist, `git commit` + `git push`. |

### Jadwal Akhir Pekan

- **Sabtu (±5,5 jam):** Finalisasi proyek modul & dokumentasi `README.md` (±2 jam) → **Ujian Mandiri** tertutup tanpa membuka kunci jawaban (±1,5 jam) → Koreksi & perbaiki bagian yang lemah (±1,5 jam) → Review mingguan & persiapan minggu depan (±30 menit).
- **Minggu (0 jam — LIBUR WAJIB):** Istirahat penuh dari layar coding. Otak membutuhkan jeda untuk konsolidasi memori jangka panjang.

### Isi Blok 45 Menit per Periode

| Periode | Fokus Blok 45 Menit | Contoh Output Kode |
|---|---|---|
| **W1–W5** | Logika & Problem Solving | Pseudocode, flowchart, menerjemahkan teka-teki logika ke fungsi Python |
| **W6–W10** | Matematika Pra-ML ([math-track](02-core-cs/math-track/README.md)) | W6 solver linear; W7 plot fungsi & `log₂`; W8 sigma & `nCr`; W9 vektor Python murni; W10 matriks 2×2 & turunan numerik |
| **W11–W15** | Melebur ke modul utama Fase 3 | Penurunan rumus aljabar linear, gradien & probabilitas + verifikasi NumPy |
| **W16–W20** | Matematika Deep Learning ([math-track](04-deep-learning/math-track/README.md)) | Backprop manual, Jacobian/VJP, softmax stabil, entropi/KL, scaling `1/√d_k` |
| **W21–W24** | Statistika Evaluasi AI ([math-track](05-ai-engineering/math-track/README.md)) | Stratified sampling, Wilson CI, paired bootstrap, McNemar & Cohen's kappa |

---

## Strategi Lingkungan Belajar (RAM 4 GB + Cloud Gratis)

Profil perangkat saat perancangan: **ASUS VivoBook X415JA** · Windows 11 Home · Intel Core i5-1035G1 (4 core / 8 thread) · **RAM 4 GB** (sisa ±0,5 GB saat idle + IDE) · Intel UHD Graphics (tanpa NVIDIA/CUDA) · SSD `C:` sisa ±21 GB, `D:` sisa ±99 GB · Python 3.12.10, Node.js, dan `winget` sudah terpasang; Git, Docker, dan WSL belum terpasang.

| Fase | Dijalankan Lokal (`D:\LEARN CODING & AI`) | Dijalankan di Cloud Gratis |
|---|---|---|
| **1. Fondasi Pemrograman** | Python 3.12, Git & Git Bash, `pytest`, `ruff` | **GitHub Codespaces** (latihan Linux/Bash asli di W5) + **GitHub Actions** |
| **2. Inti CS** | Struktur data, algoritma, `matplotlib`, SQLite, FastAPI | — (ringan, nyaman lokal) |
| **3. Matematika & ML Klasik** | NumPy, pandas, scikit-learn (dataset < 50 MB) | **Google Colab** (opsional bila dataset/grid search besar) |
| **4. Deep Learning** | MLP NumPy (W16) & penulisan kode/test ringan | **Google Colab / Kaggle** (GPU T4 gratis) untuk PyTorch, CNN, LSTM, mini-GPT + **HF Spaces** (demo Gradio) |
| **5. AI Engineering** | Penulisan kode API, RAG (`faiss-cpu` kecil), agent | **Gemini API / Groq** (LLM & embedding free tier; tanpa LLM lokal) + **GitHub Codespaces** (build & run Docker) + **HF Spaces / Render** (deploy) |
| **6. Capstone** | Pengembangan & unit test | Kombinasi layanan cloud gratis sesuai arsitektur |

### Aturan Hemat RAM & Penyimpanan Drive `D:`

1. **Simpan semua proyek dan `.venv` di drive `D:`** (`D:\LEARN CODING & AI\...`). Jangan biarkan cache/dataset menumpuk di `C:` yang hanya tersisa ±21 GB.
2. **Tutup aplikasi & tab browser yang tidak dipakai** saat menjalankan IDE + Python. Aktifkan fitur *Memory Saver / Sleeping Tabs* di browser.
3. **Jangan pasang Docker Desktop atau WSL2 pada RAM 4 GB** karena memakan 2–4 GB RAM di latar belakang. Gunakan GitHub Codespaces (kuota gratis bulanan) saat butuh Linux atau Docker.
4. **Arahkan cache `pip` ke `D:`** (opsional jika `C:` menipis): jalankan `$env:PIP_CACHE_DIR="D:\.pip-cache"` atau `pip install --no-cache-dir`.
5. **Hapus `.venv` proyek lama** setelah modul lulus dan `requirements.txt` sudah tercatat rapi di Git.

> [!TIP]
> **Rekomendasi upgrade perangkat paling berdampak:** Sistem mendeteksi 2 slot RAM dengan baru 1 keping terisi (`4 GB DDR4-3200 SO-DIMM`). Menambah 1 keping **8 GB DDR4-3200 SO-DIMM** (total 12 GB, estimasi Rp 300–450 ribu) akan membuat laptop jauh lebih lega untuk WSL2, Docker lokal, dan browser. **Pastikan dulu slot kosongnya di toko/service center ASUS resmi sebelum membeli.**

---

## Fase 1: Fondasi Pemrograman & Rekayasa Perangkat Lunak Dasar

- **Folder:** [01-programming-foundations/](01-programming-foundations/README.md)
- **Durasi:** Minggu 1–5 · **±165 jam** (5 modul)
- **Prasyarat masuk:** Tidak ada (mulai dari nol).

### Learning Outcomes
Setelah menyelesaikan Fase 1, kamu:
1. **Mampu** mengonfigurasi lingkungan pengembangan Python 3.12, Git, Git Bash, dan GitHub secara mandiri serta menonaktifkan auto-complete AI saat latihan.
2. **Mampu** menjelaskan secara konseptual bagaimana CPU, memori, sistem berkas, dan interpreter Python mengeksekusi sebuah program.
3. **Mampu** menerjemahkan masalah nyata menjadi algoritma dengan variabel, percabangan, perulangan, dan dekomposisi fungsi yang bersih.
4. **Mampu** memilih struktur data bawaan Python (`list`, `tuple`, `dict`, `set`) secara tepat serta membaca/menulis file CSV dan JSON dengan penanganan *exception*.
5. **Mampu** melacak dan memperbaiki bug secara sistematis menggunakan pembacaan *traceback*, `pdb`, dan debugger IDE.
6. **Mampu** membangun proyek modular berbasis OOP dalam virtual environment terisolasi dengan unit test (`pytest`, coverage ≥ 80%) dan linting (`ruff`).
7. **Mampu** mengoperasikan shell Linux dasar, menulis skrip Bash sederhana, serta berkolaborasi dengan Git branching, Pull Request, dan GitHub Actions CI.

### Pemetaan Standar Kurikulum
- **ACM/IEEE CS2023 Knowledge Areas:** `SDF` (Software Development Fundamentals), `SE` (Software Engineering — testing, version control, CI), `SEP` (Society, Ethics, and the Profession — atribusi & praktik kode bertanggung jawab).
- **Padanan OSSU:** *Intro to CS (Python)* — MIT 6.100L / CS50P + *The Missing Semester of Your CS Education*.

### Daftar Modul
| ID | Minggu | Judul | Proyek Portofolio |
|---|---|---|---|
| 1.1 | W1 | Setup, Cara Kerja Komputer & Program Pertama | [1-1-number-guessing-cli](01-programming-foundations/1-1-number-guessing-cli/README.md) |
| 1.2 | W2 | Python Dasar: Variabel, Tipe, Kondisi, Loop, Fungsi | [1-2-unit-converter-cli](01-programming-foundations/1-2-unit-converter-cli/README.md) |
| 1.3 | W3 | Struktur Data Bawaan, File I/O, Exception & Debugging | [1-3-expense-tracker-cli](01-programming-foundations/1-3-expense-tracker-cli/README.md) |
| 1.4 | W4 | Modul/Paket, OOP, venv/pip, pytest & ruff | [1-4-library-system-oop](01-programming-foundations/1-4-library-system-oop/README.md) |
| 1.5 | W5 | Linux/CLI, Shell Scripting, Git Lanjut & GitHub Actions | [1-5-log-analyzer-cli](01-programming-foundations/1-5-log-analyzer-cli/README.md) |

### Syarat Lulus Fase 1
- [ ] Git terpasang, akun GitHub aktif, seluruh proyek `1.1`–`1.5` sudah di-push ke GitHub.
- [ ] Semua metrik wajib proyek `1.1`–`1.5` terpenuhi (termasuk `pytest-cov` ≥ 80% di 1.4 dan 100k baris log < 5 detik di 1.5).
- [ ] Seluruh Coding Lab diselesaikan tanpa auto-complete AI.
- [ ] Skor Ujian Mandiri Modul 1.1–1.5 masing-masing **≥ 80%**.
- [ ] Minimal 1 Pull Request di-merge dari feature branch dengan GitHub Actions CI hijau.

### Referensi Belajar (Gratis / Terbuka)
- **CS50P** — *Harvard CS50's Introduction to Programming with Python* (video & problem set gratis)
- **MIT 6.100L** — *Introduction to CS and Programming Using Python* (MIT OpenCourseWare)
- **Automate the Boring Stuff with Python** — Al Sweigart (edisi web gratis)
- **Think Python (3rd ed.)** — Allen B. Downey (edisi web gratis)
- **The Missing Semester of Your CS Education** — MIT (kuliah shell, Git, debugging)
- **Pro Git Book** — Scott Chacon & Ben Straub (git-scm.com, gratis)

> [!TIP]
> **Jika RAM sudah 12 GB:** Pasang WSL2 (Ubuntu) agar seluruh latihan Linux/Bash di Modul 1.5 bisa dijalankan secara lokal tanpa bergantung pada kuota GitHub Codespaces.

---

## Fase 2: Inti Ilmu Komputer (Core CS)

- **Folder:** [02-core-cs/](02-core-cs/README.md) · **Jalur Paralel:** [math-track/](02-core-cs/math-track/README.md)
- **Durasi:** Minggu 6–10 · **±165 jam** (5 modul + pemanasan matematika W6–W10)
- **Prasyarat masuk:** Lulus 100% syarat Fase 1.

### Learning Outcomes
Setelah menyelesaikan Fase 2, kamu:
1. **Mampu** menganalisis kompleksitas waktu dan ruang algoritma menggunakan notasi asimtotik Big-O serta memverifikasinya secara empiris.
2. **Mampu** menerapkan konsep matematika diskrit dasar (logika proposisional, himpunan, induksi, rekursi, teori graf, kombinatorika) dalam pemecahan masalah komputasi.
3. **Mampu** mengimplementasikan struktur data fundamental dari nol: dynamic array, linked list, stack, queue, hash table, BST, dan min-heap.
4. **Mampu** memilih dan mengimplementasikan algoritma sorting, binary search, BFS/DFS, Dijkstra, greedy, dan dynamic programming sesuai karakteristik masalah.
5. **Mampu** merancang skema basis data relasional ternormalisasi (3NF), menulis query SQL analitis (JOIN, CTE, window functions), mengelola transaksi ACID, dan mengoptimasi query memakai index.
6. **Mampu** menjelaskan konsep inti sistem operasi (proses, thread, memori, filesystem) serta perjalanan paket jaringan (DNS, TCP/IP, HTTP/HTTPS).
7. **Mampu** membangun dan menguji layanan REST API berbasis FastAPI + SQLite sesuai semantik HTTP dan standar OpenAPI.

### Pemetaan Standar Kurikulum
- **ACM/IEEE CS2023 Knowledge Areas:** `AL` (Algorithmic Foundations), `MSF` (Mathematical and Statistical Foundations — diskrit), `DM` (Data Management — SQL & normalisasi), `OS` (Operating Systems), `NC` (Networking and Communication), `PDC` (Parallel and Distributed Computing — pengantar proses/thread & konkurensi).
- **Padanan OSSU:** *Core Theory* (MIT 6.006, MIT 6.042J) + *CS50x* + *Core Systems* (OSTEP, Networking) + *Core Applications* (Databases).

### Daftar Modul
| ID | Minggu | Judul | Proyek Portofolio |
|---|---|---|---|
| 2.1 | W6 | Big-O, Matematika Diskrit & Struktur Data Linear | [2-1-data-structures-from-scratch](02-core-cs/2-1-data-structures-from-scratch/README.md) |
| 2.2 | W7 | Hashing, Tree (BST, Heap), Sorting & Searching | [2-2-sorting-benchmark](02-core-cs/2-2-sorting-benchmark/README.md) |
| 2.3 | W8 | Graph (BFS/DFS, Dijkstra), Greedy & Dynamic Programming | [2-3-route-finder](02-core-cs/2-3-route-finder/README.md) |
| 2.4 | W9 | Basis Data Relasional, Normalisasi, SQL & Transaksi | [2-4-bookstore-database](02-core-cs/2-4-bookstore-database/README.md) |
| 2.5 | W10 | Dasar OS, Jaringan (TCP/IP, HTTP), REST & FastAPI | [2-5-todo-rest-api](02-core-cs/2-5-todo-rest-api/README.md) |

### Syarat Lulus Fase 2
- [ ] Seluruh 5 proyek (`2.1`–`2.5`) lulus seluruh target metrik (termasuk kecocokan Dijkstra dengan `networkx` dan FastAPI `TestClient` coverage ≥ 80%).
- [ ] Seluruh 5 skrip jalur matematika pra-ML (`w06`–`w10`) di `02-core-cs/math-track/` selesai dan lulus `assert`.
- [ ] Skor Ujian Mandiri Modul 2.1–2.5 masing-masing **≥ 80%**.
- [ ] Bukti `EXPLAIN QUERY PLAN` sebelum dan sesudah index terdokumentasi di proyek 2.4.

### Referensi Belajar
- **CS50x** — *Harvard CS50's Introduction to Computer Science* (terutama memori, struktur data, SQL, HTTP)
- **Grokking Algorithms** — Aditya Bhargava (pengantar visual terbaik untuk pemula)
- **MIT 6.006** — *Introduction to Algorithms* (MIT OpenCourseWare)
- **CLRS** — *Introduction to Algorithms* (Cormen, Leiserson, Rivest, Stein — sebagai buku rujukan mendalam)
- **MIT 6.042J** — *Mathematics for Computer Science* (buku PDF & kuliah gratis)
- **SQLBolt** (latihan SQL interaktif) + **CMU 15-445** *Intro to Database Systems* (kuliah pengantar gratis)
- **OSTEP** — *Operating Systems: Three Easy Pieces* (Remzi & Andrea Arpaci-Dusseau, gratis)
- **Computer Networking: A Top-Down Approach** — Kurose & Ross (bab HTTP, DNS, TCP/IP)
- **Dokumentasi resmi FastAPI** (fastapi.tiangolo.com)

> [!TIP]
> **Jika RAM sudah 12 GB:** Kamu dapat menambahkan database PostgreSQL lokal (via installer/Docker) sebagai perbandingan dengan SQLite pada Modul 2.4, dan mempraktikkan `htop`/`strace`/`ps` secara langsung di WSL2 pada Modul 2.5.

---

## Fase 3: Matematika untuk AI & Machine Learning Klasik

- **Folder:** [03-math-and-classical-ml/](03-math-and-classical-ml/README.md)
- **Durasi:** Minggu 11–15 · **±165 jam** (5 modul; jalur matematika melebur ke modul utama)
- **Prasyarat masuk:** Lulus 100% syarat Fase 2 & jalur matematika W6–W10.

### Learning Outcomes
Setelah menyelesaikan Fase 3, kamu:
1. **Mampu** mengoperasikan vektor, matriks, perkalian matriks, invers, dan menafsirkan transformasi linear serta eigenvector secara geometris dan numerik dengan NumPy.
2. **Mampu** menghitung turunan parsial, gradien, dan aturan rantai (*chain rule*), serta mengimplementasikan Gradient Descent dari nol beserta verifikasi gradien numerik.
3. **Mampu** menerapkan teorema Bayes, distribusi probabilitas, ekspektasi/varians, Central Limit Theorem, Maximum Likelihood Estimation (MLE), dan uji hipotesis pada data nyata.
4. **Mampu** melakukan pembersihan data dan Exploratory Data Analysis (EDA) menggunakan `pandas` dengan visualisasi dan interval kepercayaan yang bertanggung jawab.
5. **Mampu** membangun model *supervised learning* (linear/logistic regression dari nol, kNN, tree, random forest, gradient boosting, SVM intuitif) dan mendiagnosis *bias-variance trade-off* serta efek regularisasi.
6. **Mampu** merancang pipeline evaluasi `scikit-learn` menggunakan `StratifiedKFold` yang sepenuhnya bebas *data leakage*.
7. **Mampu** menerapkan *unsupervised learning* (K-Means, PCA) dan *feature engineering* (scaling, encoding, transformasi) untuk menemukan pola bermakna pada data tanpa label.

### Pemetaan Standar Kurikulum
- **ACM/IEEE CS2023 Knowledge Areas:** `MSF` (Aljabar Linear, Kalkulus, Probabilitas & Statistika), `AI` (Artificial Intelligence — Fundamental Machine Learning), `DM` (Pengolahan data tabular & EDA).
- **Padanan Akademik:** **Stanford CS229 (Machine Learning)** — regresi, klasifikasi, regularisasi, bias-variance, K-Means, PCA + *OSSU Core Math*.

### Daftar Modul
| ID | Minggu | Judul | Proyek Portofolio |
|---|---|---|---|
| 3.1 | W11 | Aljabar Linear Terapan dengan NumPy | [3-1-linear-algebra-from-scratch](03-math-and-classical-ml/3-1-linear-algebra-from-scratch/README.md) |
| 3.2 | W12 | Kalkulus Multivariabel & Optimasi (Gradient Descent) | [3-2-gradient-descent-lab](03-math-and-classical-ml/3-2-gradient-descent-lab/README.md) |
| 3.3 | W13 | Probabilitas, Statistika Inferensial & EDA (`pandas`) | [3-3-eda-statistical-report](03-math-and-classical-ml/3-3-eda-statistical-report/README.md) |
| 3.4 | W14 | Supervised Learning, Bias-Variance & Validasi Model | [3-4-supervised-ml-pipeline](03-math-and-classical-ml/3-4-supervised-ml-pipeline/README.md) |
| 3.5 | W15 | Unsupervised Learning (K-Means, PCA) & Feature Engineering | [3-5-customer-segmentation](03-math-and-classical-ml/3-5-customer-segmentation/README.md) |

### Syarat Lulus Fase 3
- [ ] Seluruh 5 proyek (`3.1`–`3.5`) lulus seluruh target metrik (termasuk `Matrix` toleransi `1e-9` vs NumPy, GD selisih `≤ 1e-3`, dan LogReg dari nol selisih `≤ 2%` dari sklearn).
- [ ] Skor Ujian Mandiri Modul 3.1–3.5 masing-masing **≥ 80%**.
- [ ] Seluruh eksperimen klasifikasi di 3.4 menggunakan `sklearn.pipeline.Pipeline` tanpa data leakage.
- [ ] Tidak ada file dataset mentah besar (`data/raw/`) yang ter-commit ke Git.

### Referensi Belajar
- **3Blue1Brown** — *Essence of Linear Algebra* & *Essence of Calculus* (YouTube, gratis)
- **Mathematics for Machine Learning** — Marc Peter Deisenroth, A. Aldo Faisal, Cheng Soon Ong (PDF resmi gratis di mml-book.github.io)
- **Khan Academy** — Linear Algebra, Multivariable Calculus, Statistics & Probability (gratis)
- **StatQuest with Josh Starmer** — video intuisi statistika & ML (YouTube, gratis)
- **Seeing Theory** — Brown University (visualisasi interaktif probabilitas & statistika, gratis)
- **ISLP** — *An Introduction to Statistical Learning with Applications in Python* (PDF resmi gratis di statlearning.com)
- **Andrew Ng — Machine Learning Specialization** (audit gratis di Coursera / kuliah klasik Stanford)
- **Catatan Kuliah Stanford CS229** (cs229.stanford.edu, gratis)
- **Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow** — Aurélien Géron (fokus bagian Scikit-Learn)
- **Scikit-learn User Guide** (scikit-learn.org, dokumentasi resmi)

> [!TIP]
> **Jika RAM sudah 12 GB:** Pencarian hyperparameter (`GridSearchCV`/`RandomizedSearchCV`) dengan `n_jobs=-1` dan eksplorasi dataset ratusan MB di `pandas` dapat dijalankan mulus secara lokal tanpa berpindah ke Google Colab.

---

## Fase 4: Deep Learning & Arsitektur Modern

- **Folder:** [04-deep-learning/](04-deep-learning/README.md) · **Jalur Paralel:** [math-track/](04-deep-learning/math-track/README.md)
- **Durasi:** Minggu 16–20 · **±165 jam** (5 modul + math-track DL W16–W20)
- **Prasyarat masuk:** Lulus 100% syarat Fase 3.

### Learning Outcomes
Setelah menyelesaikan Fase 4, kamu:
1. **Mampu** membangun mesin autograd skalar dan Multi-Layer Perceptron (MLP) murni dengan NumPy, termasuk backpropagation dan numerical gradient checking.
2. **Mampu** menulis training pipeline PyTorch yang modular, reproducible (seed deterministik), mendukung checkpointing, GPU cloud (`cuda`), `BatchNorm`, `Dropout`, dan optimizer `Adam`.
3. **Mampu** menjelaskan dan melatih Convolutional Neural Network (konvolusi, pooling, residual connection/ResNet), data augmentation, dan transfer learning untuk klasifikasi citra.
4. **Mampu** membangun dan mengevaluasi model sekuens (tokenisasi, embedding, RNN/LSTM/GRU) pada teks Bahasa Indonesia serta membandingkannya secara adil melawan baseline klasik.
5. **Mampu** mengimplementasikan mekanisme *scaled dot-product self-attention*, *multi-head attention*, *causal masking*, dan arsitektur Transformer decoder (mini-GPT) dari nol.
6. **Mampu** mendiagnosis masalah pelatihan jaringan saraf (overfitting, vanishing/exploding gradient, numerical instability) dari kurva loss dan distribusi gradien.
7. **Mampu** mempublikasikan demo interaktif model deep learning di Hugging Face Spaces menggunakan Gradio.

### Pemetaan Standar Kurikulum
- **ACM/IEEE CS2023 Knowledge Areas:** `AI` (Deep Learning, Computer Vision, Natural Language Processing), `MSF` (Kalkulus matriks, teori informasi), `PDC` (Pemanfaatan akselerasi GPU/tensor).
- **Padanan Akademik:** **Stanford CS231n** (CNN & Vision) + **Stanford CS224n** (NLP, RNN & Transformers) + **Karpathy Zero to Hero**.

### Daftar Modul
| ID | Minggu | Judul | Proyek Portofolio |
|---|---|---|---|
| 4.1 | W16 | Neural Network dari Nol dengan NumPy & Autograd Mini | [4-1-numpy-neural-network](04-deep-learning/4-1-numpy-neural-network/README.md) |
| 4.2 | W17 | PyTorch Fundamentals & Reproducible Training Pipeline | [4-2-pytorch-training-pipeline](04-deep-learning/4-2-pytorch-training-pipeline/README.md) |
| 4.3 | W18 | CNN, Computer Vision & Transfer Learning (CS231n) | [4-3-image-classifier-cnn](04-deep-learning/4-3-image-classifier-cnn/README.md) |
| 4.4 | W19 | Sequence Models: Tokenisasi, Embedding & RNN/LSTM | [4-4-sentiment-analysis-rnn](04-deep-learning/4-4-sentiment-analysis-rnn/README.md) |
| 4.5 | W20 | Attention & Transformer — Mini-GPT (CS224n) | [4-5-mini-gpt-from-scratch](04-deep-learning/4-5-mini-gpt-from-scratch/README.md) |

### Syarat Lulus Fase 4
- [ ] Seluruh 5 proyek (`4.1`–`4.5`) lulus target metrik (MNIST NumPy ≥ 95% & grad check `< 1e-5`, Fashion-MNIST ≥ 89%, CNN ≥ 85% + demo Gradio live, SmSA macro-F1 vs baseline, Mini-GPT val loss < bigram + visualisasi attention).
- [ ] Seluruh 5 skrip jalur matematika DL (`w16`–`w20`) di `04-deep-learning/math-track/` selesai.
- [ ] Skor Ujian Mandiri Modul 4.1–4.5 masing-masing **≥ 80%**.
- [ ] Bobot model besar (`*.pt`, `*.pth`, `*.ckpt`) tidak di-commit ke Git.

### Referensi Belajar
- **Andrej Karpathy — Neural Networks: Zero to Hero** (YouTube, gratis — wajib untuk `micrograd`, `makemore`, dan `nanoGPT`)
- **Dive into Deep Learning (`d2l.ai`)** — Zhang, Lipton, Li, Smola (buku interaktif PyTorch gratis)
- **Catatan Kuliah Stanford CS231n** (cs231n.github.io, gratis)
- **Kuliah & Catatan Stanford CS224n** (web.stanford.edu/class/cs224n, gratis)
- **fast.ai — Practical Deep Learning for Coders** (course.fast.ai, gratis)
- **Tutorial Resmi PyTorch** (pytorch.org/tutorials, gratis)
- **The Illustrated Transformer** — Jay Alammar (blog visual gratis)
- **Attention Is All You Need** — Vaswani et al. (2017, arXiv:1706.03762)
- **Deep Learning** — Ian Goodfellow, Yoshua Bengio, Aaron Courville (deeplearningbook.org, gratis — rujukan teoretis)

> [!TIP]
> **Jika RAM sudah 12 GB:** Kamu bisa menguji forward/backward pass mini dan membuka notebook Jupyter secara lokal di laptop sebelum menjalankan training penuh di GPU T4 Colab/Kaggle. (Training utama tetap di cloud karena laptop tidak memiliki GPU NVIDIA.)

---

## Fase 5: AI Engineering & Sistem Produksi

- **Folder:** [05-ai-engineering/](05-ai-engineering/README.md) · **Jalur Paralel:** [math-track/](05-ai-engineering/math-track/README.md)
- **Durasi:** Minggu 21–24 · **±132 jam** (4 modul + statistika evaluasi W21–W24)
- **Prasyarat masuk:** Lulus 100% syarat Fase 4.

### Learning Outcomes
Setelah menyelesaikan Fase 5, kamu:
1. **Mampu** merancang prompt yang terstruktur, mengatur parameter sampling (`temperature`, `top-p`), dan menghasilkan output JSON tervalidasi Pydantic dengan retry serta pemantauan biaya/latensi lewat API LLM gratis (Gemini/Groq).
2. **Mampu** menentukan secara objektif kapan cukup memakai *prompting*, kapan butuh *RAG*, dan kapan memerlukan *fine-tuning* (termasuk intuisi LoRA).
3. **Mampu** membangun sistem Retrieval-Augmented Generation (RAG) dari nol mencakup chunking, vector search (FAISS), hybrid BM25, reranking ringan, sitasi sumber, dan *abstention*.
4. **Mampu** membangun *tool-using AI agent* dengan loop ReAct dan *function calling* dari nol tanpa framework, dilengkapi batas langkah, guardrail keamanan, trace logging, dan memahami peran Model Context Protocol (MCP).
5. **Mampu** mengevaluasi sistem AI secara ilmiah menggunakan dataset evaluasi, metrik retrieval/ekstraksi, LLM-as-judge (faithfulness), interval kepercayaan, dan uji signifikansi.
6. **Mampu** mengoptimasi inferensi layanan AI (response caching, streaming SSE, pemahaman kuantisasi) serta mengemasnya ke dalam FastAPI + container Docker (via Codespaces), GitHub Actions CI, dan deployment publik gratis.
7. **Mampu** menerapkan kebersihan keamanan dasar (manajemen `.env`, pencegahan kebocoran API key, mitigasi *prompt injection* dasar).

### Pemetaan Standar Kurikulum
- **ACM/IEEE CS2023 Knowledge Areas:** `AI` (Foundation Models, Agents, Evaluation), `SE` (Deployment, CI/CD, Observability, Testing), `NC` (HTTP streaming, API services), `SEP` (Keamanan, privasi, halusinasi & reliabilitas AI).
- **Padanan Praktik Industri:** Kurikulum modern AI Engineering (*Chip Huyen*, *Made With ML*, *Full Stack Deep Learning*).

### Daftar Modul
| ID | Minggu | Judul | Proyek Portofolio |
|---|---|---|---|
| 5.1 | W21 | LLM Engineering, Prompting & Structured Output | [5-1-llm-structured-extractor](05-ai-engineering/5-1-llm-structured-extractor/README.md) |
| 5.2 | W22 | Retrieval-Augmented Generation (RAG) & Hybrid Search | [5-2-rag-document-qa](05-ai-engineering/5-2-rag-document-qa/README.md) |
| 5.3 | W23 | AI Agents, Tool Use & ReAct dari Nol | [5-3-tool-using-agent](05-ai-engineering/5-3-tool-using-agent/README.md) |
| 5.4 | W24 | Evaluasi AI, Optimasi Inferensi, FastAPI, Docker & Deploy | [5-4-production-ai-service](05-ai-engineering/5-4-production-ai-service/README.md) |

### Syarat Lulus Fase 5
- [ ] Seluruh 4 proyek (`5.1`–`5.4`) lulus target metrik (ekstraksi ≥ 90%, RAG recall@5 ≥ 0,8, agent ≥ 3 tool + eval 20 tugas, produksi Docker + CI eval + p95 latency + URL publik).
- [ ] Seluruh 4 skrip statistika evaluasi (`w21`–`w24`) di `05-ai-engineering/math-track/` selesai.
- [ ] Skor Ujian Mandiri Modul 5.1–5.4 masing-masing **≥ 80%**.
- [ ] Nol API key / file `.env` pernah ter-commit ke repositori Git.

### Referensi Belajar
- **AI Engineering** — Chip Huyen (O'Reilly, 2025 — acuan utama arsitektur LLM, RAG, agents, eval)
- **Designing Machine Learning Systems** — Chip Huyen (O'Reilly — sistem produksi, data, monitoring)
- **Hugging Face LLM Course** & **Hugging Face Agents Course** (huggingface.co/learn, gratis)
- **Dokumentasi Resmi Gemini API** (ai.google.dev/gemini-api/docs — structured output, function calling, embeddings)
- **Anthropic — "Building effective agents"** (anthropic.com/engineering/building-effective-agents, gratis)
- **Made With ML** — Goku Mohandas (madewithml.com, MLOps & testing gratis)
- **Dokumentasi Resmi Docker — Get Started** (docs.docker.com/get-started, gratis)
- **Full Stack Deep Learning** (fullstackdeeplearning.com, kuliah LLM bootcamp & produksi gratis)

> [!TIP]
> **Jika RAM sudah 12 GB:** Build dan debugging `Dockerfile` / `docker compose` di Modul 5.4 dapat dilakukan langsung di laptop via Docker Desktop + WSL2, serta kamu dapat mencoba model embedding CPU ringan secara lokal.

---

## Fase 6: Capstone & Poles Portofolio

- **Folder:** [06-capstone/](06-capstone/README.md)
- **Durasi:** Minggu 25–26 · **±66 jam** (sekaligus berfungsi sebagai *buffer* / cadangan waktu jika ada modul sebelumnya yang tertunda)
- **Prasyarat masuk:** Lulus 100% syarat Fase 1–5.

### Learning Outcomes
Setelah menyelesaikan Fase 6, kamu:
1. **Mampu** merumuskan spesifikasi masalah nyata, memilih arsitektur AI secara proporsional, dan mendokumentasikan *trade-off* desainnya.
2. **Mampu** mengintegrasikan fondasi software engineering, database/API, pemodelan data/ML, AI engineering (RAG/Agent), evaluasi terukur, dan deployment Docker ke dalam satu produk utuh.
3. **Mampu** memvalidasi kualitas sistem menggunakan eval suite ≥ 40 kasus uji disertai interval kepercayaan dan pengukuran `p95` latency.
4. **Mampu** mempresentasikan proyek melalui README berbasis metrik, diagram arsitektur, dan demo singkat yang mudah dipahami rekruter teknis maupun non-teknis.
5. **Mampu** mempertahankan keputusan teknis proyek dalam simulasi wawancara posisi AI Engineer junior.

### Pemetaan Standar Kurikulum
- **ACM/IEEE CS2023 Knowledge Areas:** `SE` (Capstone project & system design), `AI` (Integrasi sistem AI end-to-end), `SEP` (Komunikasi profesional, etika, keandalan produk).

### Syarat Lulus Fase 6 (Kelulusan Kurikulum)
- [ ] Proyek Capstone mencapai skor rubrik **≥ 80 / 100** (lihat [06-capstone/README.md](06-capstone/README.md)).
- [ ] Demo publik aktif, eval suite otomatis lulus di CI, dan `docs/architecture.md` lengkap.
- [ ] Checklist poles portofolio (GitHub profile, pin 6 repo, CV 1 halaman, LinkedIn, simulasi wawancara) selesai 100%.

### Referensi Belajar
- **AI Engineering** — Chip Huyen (bab *Architecture & User Feedback*)
- **Made With ML** — standar dokumentasi & reproducibility repositori
- **Tech Interview Handbook** (techinterviewhandbook.org, gratis — poles CV & latihan wawancara)

> [!TIP]
> **Jika RAM sudah 12 GB:** Kamu dapat menguji tumpukan multi-container (`docker compose`) secara lokal sebelum mempublikasikan capstone ke Hugging Face Spaces atau Render.

---

## Tabel Ringkas 26 Minggu

| Minggu | Fase | Modul / Fokus | Blok 45 Menit | Proyek Output |
|---|---|---|---|---|
| W1 | Fase 1 | 1.1 Setup, Cara Kerja Komputer & Git | Logika: flowchart & pseudocode | `1-1-number-guessing-cli` |
| W2 | Fase 1 | 1.2 Python Dasar & Fungsi | Logika: pola loop & kondisi | `1-2-unit-converter-cli` |
| W3 | Fase 1 | 1.3 Struktur Data, File I/O & Debugging | Logika: trace tabel & kasus batas | `1-3-expense-tracker-cli` |
| W4 | Fase 1 | 1.4 Modul, OOP, venv, pytest & ruff | Logika: dekomposisi masalah | `1-4-library-system-oop` |
| W5 | Fase 1 | 1.5 Linux/CLI, Git Lanjut & CI | Logika: parsing teks & regex dasar | `1-5-log-analyzer-cli` |
| W6 | Fase 2 | 2.1 Big-O, Diskrit & Linear DS | Math: aljabar & linear solver | `2-1-data-structures-from-scratch` |
| W7 | Fase 2 | 2.2 Hashing, Tree, Sorting & Searching | Math: fungsi, eksponen & `log₂` | `2-2-sorting-benchmark` |
| W8 | Fase 2 | 2.3 Graph, Dijkstra, Greedy & DP | Math: sigma, deret & `nCr` | `2-3-route-finder` |
| W9 | Fase 2 | 2.4 Basis Data Relasional & SQL | Math: vektor 2D/3D & jarak | `2-4-bookstore-database` |
| W10 | Fase 2 | 2.5 OS, Jaringan, HTTP & FastAPI | Math: matriks 2×2 & kemiringan | `2-5-todo-rest-api` |
| W11 | Fase 3 | 3.1 Aljabar Linear & NumPy | *(melebur ke modul 3.1)* | `3-1-linear-algebra-from-scratch` |
| W12 | Fase 3 | 3.2 Kalkulus & Gradient Descent | *(melebur ke modul 3.2)* | `3-2-gradient-descent-lab` |
| W13 | Fase 3 | 3.3 Probabilitas, Statistika & EDA | *(melebur ke modul 3.3)* | `3-3-eda-statistical-report` |
| W14 | Fase 3 | 3.4 Supervised ML (CS229) | *(melebur ke modul 3.4)* | `3-4-supervised-ml-pipeline` |
| W15 | Fase 3 | 3.5 Unsupervised ML & Feature Eng. | *(melebur ke modul 3.5)* | `3-5-customer-segmentation` |
| W16 | Fase 4 | 4.1 Neural Network dari Nol (NumPy) | Math DL: backprop manual | `4-1-numpy-neural-network` |
| W17 | Fase 4 | 4.2 PyTorch Training Pipeline | Math DL: Jacobian & VJP | `4-2-pytorch-training-pipeline` |
| W18 | Fase 4 | 4.3 CNN & Transfer Learning (CS231n) | Math DL: softmax stabil & conv | `4-3-image-classifier-cnn` |
| W19 | Fase 4 | 4.4 Sequence Models: RNN/LSTM | Math DL: entropi, CE & KL | `4-4-sentiment-analysis-rnn` |
| W20 | Fase 4 | 4.5 Attention & Mini-GPT (CS224n) | Math DL: scaling `1/√d_k` | `4-5-mini-gpt-from-scratch` |
| W21 | Fase 5 | 5.1 LLM Engineering & Structured Out | Stats: sampling & ukuran sampel | `5-1-llm-structured-extractor` |
| W22 | Fase 5 | 5.2 RAG & Hybrid Search | Stats: Wilson CI & metrik ranking | `5-2-rag-document-qa` |
| W23 | Fase 5 | 5.3 AI Agents & ReAct dari Nol | Stats: paired bootstrap test | `5-3-tool-using-agent` |
| W24 | Fase 5 | 5.4 Eval, Optimasi, Docker & Deploy | Stats: McNemar, kappa & `p95` | `5-4-production-ai-service` |
| W25 | Fase 6 | Capstone: Desain, MVP & Eval | *(cadangan waktu bila perlu)* | `06-capstone` (MVP) |
| W26 | Fase 6 | Capstone: Deploy, Demo & Poles Karier | *(poles CV, LinkedIn, pin repo)* | `06-capstone` (Final) |

---

## Lanjutan Setelah 6 Bulan

Topik penting standar CS2023/OSSU dan AI lanjut yang sengaja **tidak dimasukkan** agar durasi 6 bulan tetap realistis dan mendalam:

1. **Bahasa Sistem & Arsitektur Komputer:** C / Rust, *Nand2Tetris*, manajemen memori manual, *cache locality* (CMU 15-213).
2. **Compiler & Bahasa Pemrograman:** *Crafting Interpreters* (Robert Nystrom), teori otomata.
3. **Sistem Terdistribusi & Cloud MLOps:** *Designing Data-Intensive Applications* (Kleppmann), Kubernetes, message queue, MLflow/Weights & Biases, feature store.
4. **Keamanan Siber Mendalam:** kriptografi, OWASP Top 10, *red-teaming* LLM tingkat lanjut.
5. **Grafika Komputer & Game/Simulasi:** aljabar linear 3D lanjut, shader, CUDA programming dasar.
6. **Frontend / Mobile Engineering:** React/TypeScript atau Flutter jika ingin bergeser ke *Full-Stack AI Developer*.
7. **Fine-Tuning & Hosting LLM Lokal/GPU:** QLoRA, DPO/RLHF, `vLLM`/`llama.cpp` (disarankan memakai GPU cloud sewa seperti RunPod/Modal atau setelah upgrade perangkat).

---

## Aturan Anti-Burnout

Belajar ±33 jam/minggu dari nol selama 6 bulan adalah maraton, bukan sprint 1 minggu. Patuhi aturan berikut:

1. **Minggu adalah hari libur mutlak.** Jangan membuka IDE atau "sedikit memperbaiki bug" pada hari Minggu.
2. **Kenali 4 tanda kelelahan dini:**
   - Membaca paragraf yang sama > 3 kali tanpa masuk akal.
   - Emosi cepat naik karena bug sepele.
   - Tidur < 6,5 jam selama 3 malam berturut-turut.
   - Mulai menyalin jawaban AI ke Coding Lab karena merasa terburu-buru.
3. **Protokol pemulihan cepat:** Jika 2 tanda muncul bersamaan, kurangi beban menjadi **mode ringan (2 jam/hari: 1 jam review + 1 jam kode santai)** selama 2–3 hari. Jangan berhenti total, tetapi jangan memaksakan 5,5 jam.
4. **Aturan tidur & gerak:** Jeda 5–10 menit setiap 45–50 menit layar (berdiri, minum air, lihat jauh).
5. **Gunakan cadangan waktu di Minggu 25–26:** Jika satu modul benar-benar berat (umumnya 2.3 Graph/DP, 3.2 Gradient Descent, atau 4.1 NumPy NN), boleh menambah 2–3 hari ekstra dan mengambilnya dari jatah *buffer* Minggu 25–26. **Pemahaman yang lulus ≥ 80% selalu lebih penting daripada mengejar tanggal kalender.**
