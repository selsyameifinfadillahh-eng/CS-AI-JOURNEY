
# Computer Science & AI Engineering Portfolio (6-Month Track)

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)
![PyTorch](<https://img.shields.io/badge/PyTorch-Deep%20Learning-EE4C2C?style=flat-square&logo=pytorch&logoColor=white>)
![scikit-learn](<https://img.shields.io/badge/scikit--learn-Classical%20ML-F7931E?style=flat-square&logo=scikitlearn&logoColor=white>)
![FastAPI](<https://img.shields.io/badge/FastAPI-REST%20API-009688?style=flat-square&logo=fastapi&logoColor=white>)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?style=flat-square&logo=docker&logoColor=white)
![Status](<https://img.shields.io/badge/Status-In%20Progress-yellow?style=flat-square>)

Repositori kurikulum sekaligus portofolio GitHub perjalanan belajar **dari nol hingga AI Engineer Junior dalam 26 minggu (±850 jam)**. Disusun mengacu pada standar **ACM/IEEE CS2023**, struktur **OSSU**, serta silabus **Stanford CS229, CS231n, dan CS224n**, dengan fokus membangun komponen inti **dari nol** sebelum menggunakan framework produksi.

- 🗺️ **Peta jalan & referensi:** [ROADMAP.md](ROADMAP.md)
- 📚 **Rincian modul, lab, proyek & ujian mandiri:** [SYLLABUS_DETAIL.md](SYLLABUS_DETAIL.md)
- 📐 **Dokumen keputusan desain:** [docs/curriculum-design.md](docs/curriculum-design.md)

---

## Tentang Saya

Halo! Saya **[M. Farhan Pattah] berlatar belakang S1-Farmasi dan tertarik dengan dunia AI**, sedang membangun fondasi **Computer Science** dan **Artificial Intelligence Engineering** secara terstruktur, praktis, dan dapat diaudit lewat kode nyata di repositori ini.

- **Target peran:** AI Engineer Junior
- **Prinsip belajar:** setiap teori langsung dipraktikkan hari yang sama, matematika ditulis sebagai kode Python/NumPy, **Coding Lab dikerjakan tanpa auto-complete AI**, dan setiap modul harus lulus proyek + Ujian Mandiri **≥ 80%**.
- **Jadwal:** 6 hari belajar/minggu (±5,5 jam/hari) + 1 hari libur penuh (Minggu).

---

## Ringkasan Kurikulum

5 fase berurutan dengan prasyarat ketat + 1 fase Capstone (sekaligus cadangan waktu), dibarengi **jalur logika & matematika paralel (45 menit/hari)** mulai Minggu 6:

```mermaid
flowchart LR
    F1["Fase 1: Pemrograman (W1-5)"] --> F2["Fase 2: Core CS (W6-10)"]
    F2 --> F3["Fase 3: Math & ML (W11-15)"]
    F3 --> F4["Fase 4: Deep Learning (W16-20)"]
    F4 --> F5["Fase 5: AI Engineering (W21-24)"]
    F5 --> F6["Fase 6: Capstone (W25-26)"]
```

| Fase                                | Minggu   | Estimasi  | Acuan Utama                                                        | Folder                                                             |
| ----------------------------------- | -------- | --------- | ------------------------------------------------------------------ | ------------------------------------------------------------------ |
| **1. Fondasi Pemrograman**    | W1–W5   | ±165 jam | CS2023 (`SDF`, `SE`), CS50P, MIT 6.100L, Missing Semester      | [01-programming-foundations/](01-programming-foundations/README.md) |
| **2. Inti Ilmu Komputer**     | W6–W10  | ±165 jam | CS2023 (`AL`, `MSF`, `DM`, `OS`, `NC`), MIT 6.006, OSTEP | [02-core-cs/](02-core-cs/README.md)                                 |
| **3. Matematika & ML Klasik** | W11–W15 | ±165 jam | Stanford CS229, ISLP, 3Blue1Brown, MML Book                        | [03-math-and-classical-ml/](03-math-and-classical-ml/README.md)     |
| **4. Deep Learning**          | W16–W20 | ±165 jam | Stanford CS231n & CS224n, Karpathy Zero to Hero, d2l.ai            | [04-deep-learning/](04-deep-learning/README.md)                     |
| **5. AI Engineering**         | W21–W24 | ±132 jam | Chip Huyen *AI Engineering*, HF Courses, Made With ML            | [05-ai-engineering/](05-ai-engineering/README.md)                   |
| **6. Capstone & Portofolio**  | W25–W26 | ±66 jam  | Produk AI end-to-end + eval CI + deploy publik                     | [06-capstone/](06-capstone/README.md)                               |

---

## Progress Tracker

> **Total:** `2 / 25` selesai (24 modul + 1 capstone). Centang `[x]` hanya jika **seluruh metrik proyek tercapai** dan **Ujian Mandiri ≥ 80%**.

### Fase 1 — Fondasi Pemrograman (W1–W5)

- [X] **Modul 1.1** (W1) — Setup, Cara Kerja Komputer & Program Pertama (`1-1-number-guessing-cli`)
- [X] **Modul 1.2** (W2) — Python Dasar: Variabel, Tipe, Kondisi, Loop & Fungsi (`1-2-unit-converter-cli`)
- [ ] **Modul 1.3** (W3) — Struktur Data Bawaan, File I/O, Exception & Debugging (`1-3-expense-tracker-cli`)
- [ ] **Modul 1.4** (W4) — Modul/Paket, OOP, venv/pip, pytest & ruff (`1-4-library-system-oop`)
- [ ] **Modul 1.5** (W5) — Linux/CLI, Shell Scripting, Git Lanjut & GitHub Actions (`1-5-log-analyzer-cli`)
- [ ] _Syarat lulus Fase 1:_ semua modul 1.1–1.5 ≥ 80%, ≥ 1 PR di-merge, CI hijau

### Fase 2 — Inti Ilmu Komputer / Core CS (W6–W10)

- [ ] **Modul 2.1** (W6) — Big-O, Matematika Diskrit & Struktur Data Linear (`2-1-data-structures-from-scratch`)
- [ ] **Modul 2.2** (W7) — Hashing, Tree (BST, Heap), Sorting & Searching (`2-2-sorting-benchmark`)
- [ ] **Modul 2.3** (W8) — Graph (BFS/DFS, Dijkstra), Greedy & Dynamic Programming (`2-3-route-finder`)
- [ ] **Modul 2.4** (W9) — Basis Data Relasional, Normalisasi, SQL & Transaksi (`2-4-bookstore-database`)
- [ ] **Modul 2.5** (W10) — Dasar OS, Jaringan (TCP/IP, HTTP), REST & FastAPI (`2-5-todo-rest-api`)
- [ ] _Syarat lulus Fase 2:_ semua modul 2.1–2.5 ≥ 80% + [math-track W6–W10](02-core-cs/math-track/README.md) selesai

### Fase 3 — Matematika & Machine Learning Klasik (W11–W15)

- [ ] **Modul 3.1** (W11) — Aljabar Linear Terapan dengan NumPy (`3-1-linear-algebra-from-scratch`)
- [ ] **Modul 3.2** (W12) — Kalkulus Multivariabel & Gradient Descent (`3-2-gradient-descent-lab`)
- [ ] **Modul 3.3** (W13) — Probabilitas, Statistika Inferensial & EDA (`3-3-eda-statistical-report`)
- [ ] **Modul 3.4** (W14) — Supervised Learning & Pipeline Anti-Leakage (`3-4-supervised-ml-pipeline`)
- [ ] **Modul 3.5** (W15) — Unsupervised Learning (K-Means, PCA) & Feature Eng. (`3-5-customer-segmentation`)
- [ ] _Syarat lulus Fase 3:_ semua modul 3.1–3.5 ≥ 80%, nol *data leakage* & nol `data/raw/` ter-commit

### Fase 4 — Deep Learning & Arsitektur Modern (W16–W20)

- [ ] **Modul 4.1** (W16) — Neural Network dari Nol dengan NumPy & Autograd (`4-1-numpy-neural-network`)
- [ ] **Modul 4.2** (W17) — PyTorch & Reproducible Training Pipeline (`4-2-pytorch-training-pipeline`)
- [ ] **Modul 4.3** (W18) — CNN, Computer Vision & Transfer Learning (`4-3-image-classifier-cnn`)
- [ ] **Modul 4.4** (W19) — Sequence Models: Tokenisasi, Embedding & RNN/LSTM (`4-4-sentiment-analysis-rnn`)
- [ ] **Modul 4.5** (W20) — Attention & Transformer: Mini-GPT dari Nol (`4-5-mini-gpt-from-scratch`)
- [ ] _Syarat lulus Fase 4:_ semua modul 4.1–4.5 ≥ 80% + [math-track W16–W20](04-deep-learning/math-track/README.md) selesai + demo Gradio live

### Fase 5 — AI Engineering & Sistem Produksi (W21–W24)

- [ ] **Modul 5.1** (W21) — LLM Engineering, Prompting & Structured Output (`5-1-llm-structured-extractor`)
- [ ] **Modul 5.2** (W22) — RAG, FAISS, Hybrid BM25 & Sitasi (`5-2-rag-document-qa`)
- [ ] **Modul 5.3** (W23) — AI Agents, Tool Use & ReAct dari Nol (`5-3-tool-using-agent`)
- [ ] **Modul 5.4** (W24) — Eval CI, Optimasi, FastAPI, Docker & Deploy (`5-4-production-ai-service`)
- [ ] _Syarat lulus Fase 5:_ semua modul 5.1–5.4 ≥ 80% + [math-track W21–W24](05-ai-engineering/math-track/README.md) selesai + URL publik aktif + nol `.env` ter-commit

### Fase 6 — Capstone & Poles Portofolio (W25–W26)

- [ ] **Capstone** (W25–W26) — Produk AI End-to-End (`06-capstone`)
- [ ] _Syarat lulus Fase 6:_ skor rubrik capstone ≥ 80/100 + checklist GitHub, CV & LinkedIn selesai

---

## Indeks Proyek Portofolio

| No | Proyek                                                                                               | Fase | Skill Utama                             | Target Metrik Utama                                | Status |
| -- | ---------------------------------------------------------------------------------------------------- | ---- | --------------------------------------- | -------------------------------------------------- | ------ |
| 1  | [1-1-number-guessing-cli](01-programming-foundations/1-1-number-guessing-cli/README.md)               | F1   | Python, CLI, Git/GitHub                 | Validasi input aman, ≥ 5 commit, ter-push         | ✅     |
| 2  | [1-2-unit-converter-cli](01-programming-foundations/1-2-unit-converter-cli/README.md)                 | F1   | Fungsi, kontrol alur, `assert`        | ≥ 4 kategori, 100% self-check lulus               | ✅     |
| 3  | [1-3-expense-tracker-cli](01-programming-foundations/1-3-expense-tracker-cli/README.md)               | F1   | JSON/CSV, exception, `pdb`            | Persisten, tahan file korup, ≥ 10 uji manual      | ⬜     |
| 4  | [1-4-library-system-oop](01-programming-foundations/1-4-library-system-oop/README.md)                 | F1   | OOP, `venv`, `pytest`, `ruff`     | Coverage ≥ 80%, `ruff` 0 error                  | ⬜     |
| 5  | [1-5-log-analyzer-cli](01-programming-foundations/1-5-log-analyzer-cli/README.md)                     | F1   | Linux/Bash, `argparse`, PR, CI        | 100k baris < 5 dtk, CI hijau, ≥ 1 PR merged       | ⬜     |
| 6  | [2-1-data-structures-from-scratch](02-core-cs/2-1-data-structures-from-scratch/README.md)             | F2   | Big-O, Array, Linked List, Stack/Queue  | Semua operasi dites, plot cocok Big-O              | ⬜     |
| 7  | [2-2-sorting-benchmark](02-core-cs/2-2-sorting-benchmark/README.md)                                   | F2   | Hashing, BST, Heap, Sorting             | 6 algoritma, benchmark `n=10²–10⁵` + plot     | ⬜     |
| 8  | [2-3-route-finder](02-core-cs/2-3-route-finder/README.md)                                             | F2   | Graph, BFS/DFS, Dijkstra, DP            | 100% cocok `networkx`, `pytest` lulus          | ⬜     |
| 9  | [2-4-bookstore-database](02-core-cs/2-4-bookstore-database/README.md)                                 | F2   | 3NF, SQL, Window, Index, ACID           | ≥ 5 tabel 3NF, 15 query, `EXPLAIN` index        | ⬜     |
| 10 | [2-5-todo-rest-api](02-core-cs/2-5-todo-rest-api/README.md)                                           | F2   | OS, HTTP, REST, FastAPI                 | CRUD lengkap, `TestClient` cov ≥ 80%            | ⬜     |
| 11 | [3-1-linear-algebra-from-scratch](03-math-and-classical-ml/3-1-linear-algebra-from-scratch/README.md) | F3   | Aljabar Linear, NumPy                   | `Matrix` cocok NumPy (`≤ 1e-9`), plot 2D      | ⬜     |
| 12 | [3-2-gradient-descent-lab](03-math-and-classical-ml/3-2-gradient-descent-lab/README.md)               | F3   | Kalkulus, Gradien, Optimasi             | Konvergen closed-form (`≤ 1e-3`), 3 plot LR     | ⬜     |
| 13 | [3-3-eda-statistical-report](03-math-and-classical-ml/3-3-eda-statistical-report/README.md)           | F3   | Probabilitas, Uji Hipotesis, `pandas` | ≥ 3 hipotesis, CI 95%, ≥ 6 visualisasi           | ⬜     |
| 14 | [3-4-supervised-ml-pipeline](03-math-and-classical-ml/3-4-supervised-ml-pipeline/README.md)           | F3   | CS229, LogReg scratch, sklearn          | Scratch `≤ 2%` sklearn, 5-fold `Pipeline`     | ⬜     |
| 15 | [3-5-customer-segmentation](03-math-and-classical-ml/3-5-customer-segmentation/README.md)             | F3   | K-Means, PCA, Feature Eng.              | Silhouette score, PCA variance, persona            | ⬜     |
| 16 | [4-1-numpy-neural-network](04-deep-learning/4-1-numpy-neural-network/README.md)                       | F4   | Backprop, Autograd, MLP NumPy           | MNIST test **≥ 95%**, grad check `< 1e-5` | ⬜     |
| 17 | [4-2-pytorch-training-pipeline](04-deep-learning/4-2-pytorch-training-pipeline/README.md)             | F4   | PyTorch, DataLoader, Adam, BN           | Fashion-MNIST **≥ 89%**, reproducible       | ⬜     |
| 18 | [4-3-image-classifier-cnn](04-deep-learning/4-3-image-classifier-cnn/README.md)                       | F4   | CS231n, CNN, ResNet, Gradio             | Test **≥ 85%**, confusion matrix, HF demo   | ⬜     |
| 19 | [4-4-sentiment-analysis-rnn](04-deep-learning/4-4-sentiment-analysis-rnn/README.md)                   | F4   | NLP, Embedding, BiLSTM/GRU              | SmSA macro-F1 vs baseline TF-IDF+LogReg            | ⬜     |
| 20 | [4-5-mini-gpt-from-scratch](04-deep-learning/4-5-mini-gpt-from-scratch/README.md)                     | F4   | CS224n, Attention, Transformer          | Val loss < bigram (teks ID), heatmap attn          | ⬜     |
| 21 | [5-1-llm-structured-extractor](05-ai-engineering/5-1-llm-structured-extractor/README.md)              | F5   | Gemini/Groq API, Pydantic v2            | Per-field **≥ 90%** (30 dok), 100% valid    | ⬜     |
| 22 | [5-2-rag-document-qa](05-ai-engineering/5-2-rag-document-qa/README.md)                                | F5   | RAG, FAISS, BM25, RRF, Sitasi           | `Recall@5` **≥ 0,80** (30 QA), abstention | ⬜     |
| 23 | [5-3-tool-using-agent](05-ai-engineering/5-3-tool-using-agent/README.md)                              | F5   | ReAct scratch, Tools, Guardrail         | ≥ 3 tool, `max_steps`, trace, 20 tugas          | ⬜     |
| 24 | [5-4-production-ai-service](05-ai-engineering/5-4-production-ai-service/README.md)                    | F5   | Eval CI, Cache, SSE, Docker             | Dockerized, eval CI, `p95`, URL publik           | ⬜     |
| 25 | [06-capstone](06-capstone/README.md)                                                                  | F6   | Full-stack AI Engineering               | Produk end-to-end, rubrik **≥ 80/100**      | ⬜     |

---

## Struktur Repositori

```text
LEARN CODING & AI/
├── .gitignore
├── README.md                      # Halaman portofolio & progress tracker
├── ROADMAP.md                     # Peta jalan 26 minggu & referensi standar
├── SYLLABUS_DETAIL.md             # Rincian 24 modul: teori, lab, proyek, ujian
├── docs/
│   └── curriculum-design.md       # Ringkasan keputusan desain kurikulum
├── 01-programming-foundations/    # Fase 1 (W1–W5) · 5 proyek
├── 02-core-cs/                    # Fase 2 (W6–W10) · 5 proyek + math-track/
├── 03-math-and-classical-ml/      # Fase 3 (W11–W15) · 5 proyek
├── 04-deep-learning/              # Fase 4 (W16–W20) · 5 proyek + math-track/
├── 05-ai-engineering/             # Fase 5 (W21–W24) · 4 proyek + math-track/
└── 06-capstone/                   # Fase 6 (W25–W26) · Proyek puncak
```

Setiap folder proyek mengikuti kerangka standar: `README.md`, `src/`, `tests/`, `labs/` (ditambah `notebooks/` dan `data/` untuk Fase 3–4 dan Modul 5.2).

---

## Lingkungan & Tools

Dirancang agar berjalan penuh pada **laptop RAM 4 GB tanpa GPU NVIDIA** (seluruh proyek & `.venv` disimpan di **drive `D:`**):

- **Lokal (`D:\LEARN CODING & AI`):** Antigravity IDE, Python 3.12, Git & Git Bash, SQLite, `pytest`, `ruff`, NumPy, `pandas`, `scikit-learn`, `matplotlib`, FastAPI.
- **Cloud gratis:**
  - **GitHub Codespaces** — latihan Linux/Bash (W5) dan build/test **Docker** (W24, W26).
  - **Google Colab / Kaggle** — GPU T4 gratis untuk training PyTorch, CNN, LSTM, & Mini-GPT (W17–W20).
  - **Gemini API / Groq (free tier)** — LLM & embedding untuk Fase 5–6 (tanpa hosting LLM lokal).
  - **Hugging Face Spaces / Render** — hosting gratis untuk demo Gradio & API Docker.

> [!TIP]
> **Opsi upgrade RAM:** Jika laptop ditambah 1 keping **8 GB DDR4-3200 SO-DIMM** (total 12 GB, cek ketersediaan slot kosong ke service center terlebih dahulu), WSL2 dan Docker dapat dijalankan langsung secara lokal.

---

## Mulai dari Sini (Modul 1.1)

Sebelum menulis proyek pertama, selesaikan setup Git & GitHub berikut melalui **Windows PowerShell**:

1. **Pasang Git:**

   ```powershell
   winget install --id Git.Git -e
   ```

   Setelah selesai, **tutup lalu buka kembali terminal** agar perintah `git` terbaca, lalu cek:

   ```powershell
   git --version
   ```
2. **Buat akun GitHub gratis** di `https://github.com`, lalu buat repositori baru (misal `learn-coding-and-ai`, **kosong tanpa centang** README/`.gitignore`).
3. **Konfigurasi identitas Git & inisialisasi repositori:**

   ```powershell
   git config --global user.name "Nama Kamu"
   git config --global user.email "email-github-kamu@example.com"

   cd "D:\LEARN CODING & AI"
   git init -b main
   git add .
   git commit -m "chore: initialize 6-month CS & AI curriculum portfolio"
   ```
4. **Hubungkan ke GitHub dan push pertama:**

   ```powershell
   git remote add origin https://github.com/<username-kamu>/learn-coding-and-ai.git
   git push -u origin main
   ```
5. **Matikan auto-complete AI** saat mengerjakan Coding Lab, lalu buka [SYLLABUS_DETAIL.md — Modul 1.1](SYLLABUS_DETAIL.md#modul-11--setup-cara-kerja-komputer--program-pertama-minggu-1)!

---

## Kontak

- **GitHub:** `https://github.com/[username-kamu]`
- **LinkedIn:** `https://linkedin.com/in/[profil-kamu]`
- **Email:** `[email-kamu@example.com]`
