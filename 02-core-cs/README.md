# Fase 2 — Inti Ilmu Komputer (Core CS)

> **Durasi:** Minggu 6–10 (±165 jam) · **Prasyarat masuk:** Lulus Fase 1 · **Target:** Memahami struktur data, algoritma, kompleksitas Big-O, matematika diskrit terapan, basis data relasional/SQL, serta dasar OS, jaringan, dan HTTP REST API.

## Tujuan Fase

Mengubah kemampuan "bisa menulis skrip Python" menjadi pemahaman ilmu komputer inti: memilih struktur data yang efisien, menganalisis performa dengan Big-O, merancang skema SQL yang ternormalisasi dan cepat, serta memahami cara program berjalan di atas sistem operasi dan berkomunikasi lewat jaringan HTTP.

Mulai Minggu 6, **Jalur Matematika Paralel (45 menit/hari)** resmi berjalan — lihat [math-track/README.md](math-track/README.md).

> [!TIP]
> **Jika RAM sudah 12 GB:** Kamu dapat menambahkan eksperimen PostgreSQL lokal di samping SQLite pada Modul 2.4 dan menjalankan monitor proses Linux nyata melalui WSL2 pada Modul 2.5.

## Daftar Modul & Proyek

| ID | Minggu | Judul Modul | Proyek Portofolio | Status |
|---|---|---|---|---|
| 2.1 | W6 | Big-O, Matematika Diskrit & Struktur Data Linear | [2-1-data-structures-from-scratch](2-1-data-structures-from-scratch/README.md) | ⬜ |
| 2.2 | W7 | Hashing, Tree (BST, Heap), Sorting & Searching | [2-2-sorting-benchmark](2-2-sorting-benchmark/README.md) | ⬜ |
| 2.3 | W8 | Graph (BFS/DFS, Dijkstra), Greedy & Dynamic Programming | [2-3-route-finder](2-3-route-finder/README.md) | ⬜ |
| 2.4 | W9 | Basis Data Relasional, Normalisasi, SQL & Transaksi | [2-4-bookstore-database](2-4-bookstore-database/README.md) | ⬜ |
| 2.5 | W10 | Dasar OS, Jaringan (TCP/IP, HTTP), REST & FastAPI | [2-5-todo-rest-api](2-5-todo-rest-api/README.md) | ⬜ |

- **Jalur Paralel:** [Jalur Matematika Pra-ML (Minggu 6–10)](math-track/README.md)

## Checklist Syarat Lulus Fase 2

Semua butir di bawah **wajib** terpenuhi sebelum lanjut ke [Fase 3 — Matematika & ML Klasik](../03-math-and-classical-ml/README.md):

- [ ] Seluruh 5 proyek (`2.1`–`2.5`) selesai dan memenuhi target metrik di `README.md` masing-masing.
- [ ] Seluruh latihan mingguan di [math-track/](math-track/README.md) (W6–W10) selesai ditulis sebagai kode Python.
- [ ] Skor Ujian Mandiri Modul 2.1–2.5 masing-masing **≥ 80%**.
- [ ] Mampu menentukan kompleksitas waktu & ruang Big-O dari fungsi Python sederhana tanpa menebak.
- [ ] Mampu membaca `EXPLAIN QUERY PLAN` di SQLite dan membuktikan pengaruh index.
- [ ] REST API FastAPI berjalan lokal dengan `TestClient` coverage ≥ 80% dan dokumentasi `/docs` rapi.

## Tautan Terkait

- [ROADMAP.md — Fase 2](../ROADMAP.md#fase-2-inti-ilmu-komputer-core-cs)
- [SYLLABUS_DETAIL.md — Fase 2](../SYLLABUS_DETAIL.md#fase-2--inti-ilmu-komputer-core-cs)
- [Kembali ke README Utama](../README.md)
