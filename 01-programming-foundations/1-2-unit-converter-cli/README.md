# Modul 1.2 — Unit Converter CLI

> **Fase 1 — Fondasi Pemrograman** · **Minggu 2** · **Lingkungan:** Lokal (Python 3.12 di D:)

**Ringkasan singkat:** Menerapkan variabel, tipe data, percabangan, perulangan, dan dekomposisi fungsi yang bersih untuk aplikasi konversi satuan multi-kategori di terminal.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Mendukung minimal 4 kategori konversi: panjang, berat/massa, suhu, dan waktu.
- [ ] Menu interaktif berbasis loop hingga pengguna memilih keluar.
- [ ] Setiap rumus konversi dipisah ke fungsi murni dengan docstring dan type hint.
- [ ] Skrip self-check berbasis `assert` untuk menguji kasus normal dan kasus batas (termasuk suhu negatif).

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\01-programming-foundations\1-2-unit-converter-cli"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
python src/converter.py
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
1-2-unit-converter-cli/
├── README.md
├── requirements.txt       # _[buat saat mulai modul]_
├── src/
│   └── .gitkeep
├── tests/
│   └── .gitkeep
└── labs/
    └── .gitkeep
```

---

## Hasil & Metrik

| Metrik | Target Wajib | Hasil Aktual | Status |
|---|---|---|---|
| Jumlah kategori konversi | ≥ 4 kategori (panjang, massa, suhu, waktu) | _[isi setelah selesai]_ | ⬜ |
| Skrip self-check `assert` | 100% assertion lulus tanpa error | _[isi setelah selesai]_ | ⬜ |
| Akurasi numerik | Selisih hasil ≤ 1e-6 terhadap nilai referensi | _[isi setelah selesai]_ | ⬜ |
| Kualitas fungsi | Setiap fungsi punya satu tanggung jawab & docstring | _[isi setelah selesai]_ | ⬜ |

_[isi setelah selesai: sertakan ringkasan pengamatan, tabel perbandingan, atau link grafik di sini]_

---

## Testing

```powershell
python tests/test_converter.py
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

- Think Python (Allen Downey) — Bab 1–6
- Automate the Boring Stuff with Python — Bab 1–3
- MIT 6.100L — Functions & Decomposition
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
