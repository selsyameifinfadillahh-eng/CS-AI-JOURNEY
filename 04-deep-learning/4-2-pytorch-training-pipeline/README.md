# Modul 4.2 — PyTorch Training Pipeline (Fashion-MNIST)

> **Fase 4 — Deep Learning & Arsitektur Modern** · **Minggu 17** · **Lingkungan:** Google Colab / Kaggle (GPU T4 gratis); kode sumber disinkronkan di D:

**Ringkasan singkat:** Membangun template training pipeline PyTorch yang rapi, reproducible, dan siap dipakai ulang dengan memanfaatkan GPU T4 gratis di Google Colab/Kaggle.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Abstraksi `Dataset`/`DataLoader`, model `nn.Module` (dengan `BatchNorm` dan `Dropout`), serta optimizer `Adam` + learning rate scheduler.
- [ ] Pengaturan seed deterministik untuk Python, NumPy, dan PyTorch agar eksperimen reproducible.
- [ ] Mekanisme checkpointing (menyimpan `best_model.pt` berdasarkan validation loss) dan early stopping.
- [ ] Pencatatan metrik per epoch dan generator grafik learning curve train vs validation.

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\04-deep-learning\4-2-pytorch-training-pipeline"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
python src/train.py --epochs 20 --seed 42  # jalankan di Colab GPU T4
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
4-2-pytorch-training-pipeline/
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
| Akurasi test Fashion-MNIST | ≥ 89% | _[isi setelah selesai]_ | ⬜ |
| Reproducibility | Fungsi `set_seed()` terdokumentasi dan diuji pada 2 run | _[isi setelah selesai]_ | ⬜ |
| Checkpointing | Model terbaik dapat dimuat ulang untuk inferensi (file `.pt` tidak di-commit) | _[isi setelah selesai]_ | ⬜ |
| Learning curve | Grafik loss & akurasi train/val tersimpan di README | _[isi setelah selesai]_ | ⬜ |

_[isi setelah selesai: sertakan ringkasan pengamatan, tabel perbandingan, atau link grafik di sini]_

---

## Testing

```powershell
pytest -v  # uji shape forward pass & fungsi utilitas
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

- Dokumentasi resmi PyTorch — Learn the Basics & Autograd
- Dive into Deep Learning (d2l.ai) — PyTorch implementation
- fast.ai — Practical Deep Learning for Coders
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
