# Modul 2.5 — To-Do REST API (FastAPI + SQLite)

> **Fase 2 — Inti Ilmu Komputer (Core CS)** · **Minggu 10** · **Lingkungan:** Lokal (Python 3.12 + FastAPI + Uvicorn di D:)

**Ringkasan singkat:** Membangun backend REST API dengan FastAPI dan SQLite yang menerapkan semantik HTTP yang benar, validasi skema Pydantic, dokumentasi OpenAPI, dan pengujian otomatis menggunakan `TestClient`.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Endpoint CRUD lengkap untuk resource tugas (`POST`, `GET`, `GET /{id}`, `PATCH /{id}`, `DELETE /{id}`) beserta filter status dan pagination.
- [ ] Validasi input/output dengan Pydantic v2 dan status code HTTP tepat (`200`, `201`, `204`, `400`, `404`, `422`).
- [ ] Penyimpanan persisten di SQLite dengan query berparameter (aman dari SQL injection).
- [ ] Logging terstruktur, endpoint `/health`, dan dokumentasi interaktif Swagger/OpenAPI (`/docs`).

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\02-core-cs\2-5-todo-rest-api"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
uvicorn src.main:app --reload
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
2-5-todo-rest-api/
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
| CRUD lengkap | Semua endpoint berfungsi end-to-end dengan SQLite | _[isi setelah selesai]_ | ⬜ |
| Ketepatan status code | Diverifikasi untuk kasus sukses dan error (`404`, `422`) | _[isi setelah selesai]_ | ⬜ |
| Test coverage (`TestClient`) | ≥ 80% pada `src/` | _[isi setelah selesai]_ | ⬜ |
| Dokumentasi OpenAPI | Schema `/docs` rapi dengan deskripsi & contoh payload | _[isi setelah selesai]_ | ⬜ |

_[isi setelah selesai: sertakan ringkasan pengamatan, tabel perbandingan, atau link grafik di sini]_

---

## Testing

```powershell
pytest --cov=src --cov-report=term-missing -v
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

- OSTEP (Operating Systems: Three Easy Pieces) — pengantar proses, thread, memori
- Kurose & Ross — Computer Networking (HTTP, DNS, TCP/IP)
- Dokumentasi resmi FastAPI — Tutorial & Testing
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
