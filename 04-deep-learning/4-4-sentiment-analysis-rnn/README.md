# Modul 4.4 — Indonesian Sentiment Analysis (RNN/LSTM)

> **Fase 4 — Deep Learning & Arsitektur Modern** · **Minggu 19** · **Lingkungan:** Google Colab / Kaggle (GPU T4 gratis)

**Ringkasan singkat:** Membangun classifier sentimen teks Bahasa Indonesia pada dataset SmSA (IndoNLU) menggunakan LSTM/GRU di PyTorch dan membandingkannya secara adil dengan baseline TF-IDF + Logistic Regression.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Pipeline preprocessing & tokenisasi Bahasa Indonesia, vocabulary builder, padding, dan `pack_padded_sequence`.
- [ ] Baseline klasik: TF-IDF + Logistic Regression dengan split train/val/test yang identik.
- [ ] Model neural: Embedding + Bidirectional LSTM/GRU + Dropout + gradient clipping.
- [ ] Analisis error pada kalimat sarkasme, negasi, dan bahasa gaul/singkatan.

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\04-deep-learning\4-4-sentiment-analysis-rnn"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
python src/train_lstm.py --epochs 15  # jalankan di Colab GPU T4
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
4-4-sentiment-analysis-rnn/
├── README.md
├── requirements.txt       # _[buat saat mulai modul]_
├── src/
│   └── .gitkeep
├── tests/
│   └── .gitkeep
├── labs/
│   └── .gitkeep
├── notebooks/
│   └── .gitkeep
└── data/
    └── .gitkeep
```

---

## Hasil & Metrik

| Metrik | Target Wajib | Hasil Aktual | Status |
|---|---|---|---|
| Dataset | SmSA (IndoNLU) 3 kelas: positive, neutral, negative | _[isi setelah selesai]_ | ⬜ |
| Macro-F1 vs baseline | Macro-F1 LSTM/GRU dilaporkan berdampingan dengan TF-IDF+LogReg (kalahkan baseline atau jelaskan penyebabnya dengan bukti) | _[isi setelah selesai]_ | ⬜ |
| Analisis error | ≥ 10 contoh salah prediksi dikategorikan | _[isi setelah selesai]_ | ⬜ |

_[isi setelah selesai: sertakan ringkasan pengamatan, tabel perbandingan, atau link grafik di sini]_

---

## Testing

```powershell
pytest -v
```

_[isi setelah selesai: tempel ringkasan output tes / coverage terakhir]_

---

## Apa yang Saya Pelajari

- _[isi setelah selesai: 3–5 poin konsep paling penting yang baru benar-benar dipahami saat membangun proyek ini]_

---

## Tantangan & Solusi

| Tantangan / Bug | Penyebab Akar | Solusi yang Diterapkan |
|---|---|---|
| _[isi setelah selesai]_ | _[isi setelah selesai]_ | _[isi setelah selesai]_ |

---

## Referensi

- Stanford CS224n — Word Vectors, RNNs, LSTM/GRU
- IndoNLU Benchmark (SmSA dataset di Hugging Face Datasets)
- Andrej Karpathy — The Unreasonable Effectiveness of RNNs
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
