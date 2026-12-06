# Fase 3 — Matematika untuk AI & Machine Learning Klasik

> **Durasi:** Minggu 11–15 (±165 jam) · **Prasyarat masuk:** Lulus Fase 2 & jalur matematika W6–W10 · **Target:** Menguasai matematika inti ML (aljabar linear, kalkulus gradien, probabilitas/statistika) dan mampu membangun pipeline ML klasik bebas data leakage.

## Tujuan Fase

Mengubah intuisi matematika menjadi alat kerja nyata di atas NumPy, pandas, dan scikit-learn. Mengacu pada struktur silabus **Stanford CS229** dan *An Introduction to Statistical Learning*, kamu akan membangun operasi matriks, gradient descent, logistic regression, dan k-means dari nol sebelum memakai pustaka standar.

> [!NOTE]
> Pada Fase 3, blok matematika 45 menit melebur langsung menjadi bagian dari modul utama (Minggu 11–13 berfokus penuh pada matematika terapan). Gunakan waktu ekstra tersebut untuk memperbanyak latihan soal numerik dan penurunan rumus dengan tangan + verifikasi Python.

> [!TIP]
> **Jika RAM sudah 12 GB:** Eksperimen `GridSearchCV`/`RandomizedSearchCV` dengan dataset tabular menengah (100–500 MB) dapat dijalankan lokal dengan `n_jobs=-1` tanpa perlu berpindah ke Google Colab.

## Daftar Modul & Proyek

| ID | Minggu | Judul Modul | Proyek Portofolio | Status |
|---|---|---|---|---|
| 3.1 | W11 | Aljabar Linear Terapan dengan NumPy | [3-1-linear-algebra-from-scratch](3-1-linear-algebra-from-scratch/README.md) | ⬜ |
| 3.2 | W12 | Kalkulus Multivariabel & Optimasi (Gradient Descent) | [3-2-gradient-descent-lab](3-2-gradient-descent-lab/README.md) | ⬜ |
| 3.3 | W13 | Probabilitas, Statistika Inferensial & EDA (`pandas`) | [3-3-eda-statistical-report](3-3-eda-statistical-report/README.md) | ⬜ |
| 3.4 | W14 | Supervised Learning, Bias-Variance & Validasi Model | [3-4-supervised-ml-pipeline](3-4-supervised-ml-pipeline/README.md) | ⬜ |
| 3.5 | W15 | Unsupervised Learning (K-Means, PCA) & Feature Engineering | [3-5-customer-segmentation](3-5-customer-segmentation/README.md) | ⬜ |

## Checklist Syarat Lulus Fase 3

Semua butir di bawah **wajib** terpenuhi sebelum lanjut ke [Fase 4 — Deep Learning](../04-deep-learning/README.md):

- [ ] Seluruh 5 proyek (`3.1`–`3.5`) selesai dan memenuhi target metrik di `README.md` masing-masing.
- [ ] Skor Ujian Mandiri Modul 3.1–3.5 masing-masing **≥ 80%**.
- [ ] Kelas `Matrix` Python murni terverifikasi terhadap NumPy (toleransi `1e-9`).
- [ ] Gradient Descent dan Logistic Regression dari nol berhasil diimplementasikan dan dibandingkan dengan referensi.
- [ ] Mampu menjelaskan dan mencegah *data leakage* memakai `sklearn.pipeline.Pipeline`.
- [ ] Dataset besar (`data/raw/`) tidak ikut ter-commit ke Git.

## Tautan Terkait

- [ROADMAP.md — Fase 3](../ROADMAP.md#fase-3-matematika-untuk-ai--machine-learning-klasik)
- [SYLLABUS_DETAIL.md — Fase 3](../SYLLABUS_DETAIL.md#fase-3--matematika-untuk-ai--machine-learning-klasik)
- [Kembali ke README Utama](../README.md)
