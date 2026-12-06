# Modul 2.3 — Route Finder (Graph & Shortest Path)

> **Fase 2 — Inti Ilmu Komputer (Core CS)** · **Minggu 8** · **Lingkungan:** Lokal (Python 3.12 di D:)

**Ringkasan singkat:** Membangun mesin pencarian rute pada graf berbobot menggunakan BFS, DFS, dan algoritma Dijkstra dari nol, lalu memvalidasinya terhadap `networkx`.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Representasi graf adjacency list (berarah dan tak berarah) yang dapat dimuat dari file JSON/CSV peta kota atau stasiun.
- [ ] Implementasi BFS (jalur paling sedikit hop), DFS (deteksi siklus & konektivitas), dan Dijkstra (jalur terpendek berbobot non-negatif dengan priority queue `heapq`).
- [ ] Rekonstruksi rute lengkap beserta total jarak/biaya dan penanganan node tak terjangkau.
- [ ] Suite validasi yang membandingkan jarak & validitas jalur Dijkstra buatan sendiri dengan `networkx.dijkstra_path_length`.

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\02-core-cs\2-3-route-finder"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
python src/cli.py --graph data_map.json --start A --goal F
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
2-3-route-finder/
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
| Kecocokan dengan `networkx` | 100% cocok pada seluruh kasus uji (graf kecil, graf acak, node terputus) | _[isi setelah selesai]_ | ⬜ |
| Unit test `pytest` | 100% lulus termasuk validasi bobot negatif | _[isi setelah selesai]_ | ⬜ |
| Demo rute | Minimal 1 contoh peta nyata/mini (misal rute antar stasiun/kota di Indonesia) | _[isi setelah selesai]_ | ⬜ |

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

- Grokking Algorithms — Bab 6–9 (BFS, Dijkstra, Greedy, DP)
- MIT 6.006 — Graph Search, Shortest Paths, Dynamic Programming
- Dokumentasi `networkx` (khusus sebagai oracle pengujian)
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
