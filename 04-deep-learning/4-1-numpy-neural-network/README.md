# Modul 4.1 — NumPy Neural Network from Scratch

> **Fase 4 — Deep Learning & Arsitektur Modern** · **Minggu 16** · **Lingkungan:** Lokal (CPU cukup untuk MLP NumPy di MNIST) atau Google Colab

**Ringkasan singkat:** Membangun Multi-Layer Perceptron (MLP) dan mesin autograd skalar mini (ala micrograd) murni dengan NumPy/Python untuk memahami backpropagation sampai ke setiap perkalian matriks.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Mesin autograd skalar mini (`Value`) yang mendukung `+`, `*`, `pow`, `tanh`/`relu`, dan `.backward()`.
- [ ] MLP NumPy modular: layer `Linear` (inisialisasi He/Xavier), `ReLU`, `Softmax + CrossEntropy` stabil numerik, dan optimizer SGD/Momentum.
- [ ] Skrip numerical gradient checking (finite difference) untuk memverifikasi setiap layer.
- [ ] Pelatihan pada MNIST, kurva train/val loss & accuracy, serta galeri contoh prediksi salah.

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\04-deep-learning\4-1-numpy-neural-network"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
python src/train_mnist.py --epochs 15 --batch-size 64
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
4-1-numpy-neural-network/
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
| Akurasi test MNIST | ≥ 95% murni dengan NumPy (tanpa PyTorch/TensorFlow) | _[isi setelah selesai]_ | ⬜ |
| Gradient check | Relative error < `1e-5` pada semua parameter | _[isi setelah selesai]_ | ⬜ |
| Visualisasi | Plot loss/akurasi & analisis 10 digit salah klasifikasi | _[isi setelah selesai]_ | ⬜ |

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

- Andrej Karpathy — Neural Networks: Zero to Hero (micrograd)
- Stanford CS231n — Backpropagation & Neural Networks Notes
- Dive into Deep Learning (d2l.ai) — Bab 4–5
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
