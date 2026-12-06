# Modul 5.3 — Tool-Using Agent (ReAct from Scratch)

> **Fase 5 — AI Engineering & Sistem Produksi** · **Minggu 23** · **Lingkungan:** Lokal (Python 3.12 di D:) + API Gemini / Groq (free tier)

**Ringkasan singkat:** Membangun AI agent dengan loop ReAct dan function calling dari nol tanpa framework orkestrasi, lengkap dengan batas langkah, guardrail keamanan, memori percakapan, dan pencatatan trace.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Loop ReAct eksplisit (`Thought -> Tool Call -> Observation -> Final Answer`) dengan batas `max_steps`.
- [ ] Minimal 3 tool nyata dengan skema parameter tervalidasi (misal kalkulator aman AST, pencarian dokumen lokal/SQLite, fetch data publik/catatan).
- [ ] Guardrail: validasi argumen tool, timeout, penanganan error tool tanpa menghentikan loop, dan daftar operasi yang dilarang.
- [ ] Trace logger JSONL (setiap langkah, argumen, durasi, token) + benchmark pada 20 tugas beragam.

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\05-ai-engineering\5-3-tool-using-agent"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
python src/agent.py --task "Hitung total pengeluaran kategori makan bulan lalu"
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
5-3-tool-using-agent/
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
| Jumlah tool | ≥ 3 tool nyata tervalidasi skema | _[isi setelah selesai]_ | ⬜ |
| Batas langkah & guardrail | `max_steps` aktif dan mencegah infinite loop | _[isi setelah selesai]_ | ⬜ |
| Trace logging | Setiap run menghasilkan log trace JSONL yang dapat diaudit | _[isi setelah selesai]_ | ⬜ |
| Success rate | Dilaporkan pada 20 tugas uji (mudah, multi-langkah, dan gagal/out-of-scope) | _[isi setelah selesai]_ | ⬜ |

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

- Anthropic Engineering — Building Effective Agents
- Hugging Face Agents Course
- Model Context Protocol (MCP) — pengenalan spesifikasi resmi
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
