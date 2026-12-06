# Desain Kurikulum Coding & AI 6 Bulan

> **Status:** Disetujui · **Tanggal:** 2026-12-06 · **Lokasi repositori:** `D:\LEARN CODING & AI`

## 1. Tujuan & Alasan

Dokumen ini merangkum keputusan desain untuk repositori kurikulum sekaligus portofolio GitHub yang membawa pembelajar **pemula nol** hingga siap ke level **AI Engineer junior** dalam **26 minggu (6 bulan)**. Kurikulum memadatkan fondasi inti standar sarjana Ilmu Komputer (**ACM/IEEE CS2023** dan **OSSU**) serta jalur akademik AI (**Stanford CS229, CS231n, CS224n**) ke dalam format praktis berbasis proyek agar pembelajar memahami cara kerja sistem secara mendalam—bukan sekadar menyalin kode framework.

## 2. Goals, Non-Goals, dan Anti-Goals

- **Goals:**
  - Membangun pemahaman fundamental pemrograman, struktur data & algoritma, basis data SQL, OS/jaringan/HTTP, matematika ML, deep learning dari nol, hingga AI engineering produksi.
  - Menghasilkan **24 proyek mini modular + 1 proyek capstone end-to-end** dengan metrik terukur, test otomatis, dan dokumentasi profesional di GitHub.
  - Menjaga beban belajar manusiawi dengan ritme terstruktur dan 1 hari libur penuh setiap minggu.
  - Dapat dijalankan penuh pada laptop berspesifikasi RAM 4 GB tanpa GPU NVIDIA dengan memanfaatkan layanan cloud gratis.
- **Non-Goals (dipindahkan ke jalur "Lanjutan Setelah 6 Bulan"):**
  - Menyamai seluruh cakupan 4 tahun S1 Ilmu Komputer (seperti *compiler construction*, keamanan siber mendalam, grafika komputer, sistem terdistribusi skala besar).
  - Pengembangan frontend web kompleks atau aplikasi mobile.
  - Pelatihan atau hosting LLM besar secara lokal.
  - Pemasangan Git dan pembuatan akun GitHub saat inisialisasi repo (keduanya menjadi tugas belajar Modul 1.1).
- **Anti-Goals (kegagalan meski proyek terlihat jalan):**
  - **Hafal framework tanpa paham:** langsung memanggil pustaka/agen otomatis tanpa memahami apa yang terjadi di balik layar (diatasi dengan implementasi dari nol dan Coding Lab tanpa auto-complete AI).
  - **Burnout:** belajar 7 hari tanpa jeda atau menumpuk teori terlalu lama tanpa praktik (diatasi dengan libur wajib hari Minggu, praktik harian, dan minggu cadangan W25–26).
  - **Tutorial hell:** hanya menonton video tanpa menulis kode dan tanpa bukti portofolio.

## 3. Batasan (Perangkat & Waktu)

| Aspek | Kondisi Aktual | Dampak ke Desain |
|---|---|---|
| **Tingkat awal** | Pemula nol (belum pernah coding) | Fase 1 dimulai dari setup Git/GitHub, cara kerja komputer, dan logika dasar. |
| **Durasi & waktu** | 26 minggu; 6 hari belajar/minggu, ±5,5 jam/hari (±33 jam/minggu, ±850 jam total) | Fokus pada inti CS2023 yang menopang AI; hari Minggu wajib libur penuh. |
| **Laptop** | ASUS VivoBook X415JA, Windows 11 Home, Intel Core i5-1035G1 (4C/8T) | CPU memadai untuk Fase 1–3 lokal. |
| **RAM** | **4 GB total** (±0,5 GB bebas saat idle + IDE) | Docker Desktop & WSL2 tidak dijalankan lokal; hindari dataset besar di memori. |
| **GPU** | Intel UHD Graphics (tanpa NVIDIA/CUDA) | Training PyTorch, CNN, RNN, dan Transformer dipindah ke GPU T4 gratis di Google Colab/Kaggle. |
| **Penyimpanan** | SSD 238 GB (`C:` sisa ±21 GB, `D:` sisa ±99 GB) | Seluruh proyek, data kecil, dan virtual environment wajib disimpan di drive `D:`. |
| **Tools awal** | Python 3.12.10, Node.js, dan `winget` sudah terpasang; Git, Docker, WSL belum | Git dipasang di Modul 1.1 (`winget install --id Git.Git -e`); Linux & Docker pakai GitHub Codespaces. |

> **Catatan upgrade opsional:** Sistem melaporkan 2 slot RAM dengan 1 keping 4 GB DDR4-3200 SO-DIMM terpasang. Menambah 1 keping 8 GB (total 12 GB, setelah verifikasi slot ke service center) memungkinkan WSL2 dan Docker berjalan lokal. Setiap fase menyertakan callout penyesuaian bila RAM sudah 12 GB.

## 4. Pendekatan yang Dipertimbangkan & Pilihan Final

| Pendekatan | Deskripsi | Trade-off | Keputusan |
|---|---|---|---|
| **A. Urut ketat murni** | Matematika baru dimulai di Minggu 11 (Fase 3). | Paling sederhana, tetapi Fase 3 menjadi terlalu padat dan berisiko tinggi membuat pemula menyerah. | Ditolak |
| **B. Urut ketat + jalur matematika paralel + praktik langsung** | Prasyarat antar-fase tetap ketat. Mulai Minggu 6 ada blok 45 menit/hari pemanasan matematika lewat kode. Setiap teori langsung dipraktikkan hari itu juga. | Perlu disiplin membagi blok harian, tetapi kurva belajar jauh lebih mulus dan pemahaman lebih melekat. | **Dipilih** |
| **C. Proyek AI dulu, teori menyusul** | Langsung membuat aplikasi LLM sederhana lalu mundur ke fondasi. | Cepat terlihat hasil di awal, tetapi bertentangan dengan tujuan memahami sistem secara mendalam. | Ditolak |

## 5. Struktur Jadwal & Ritme Harian

- **Blok harian (Senin–Jumat, ±5,5 jam):**
  1. **Teori + praktik langsung (1,5 jam):** siklus 25 menit teori diikuti 15 menit praktik kecil untuk konsep yang sama.
  2. **Jalur logika / matematika lewat kode (45 menit):** W1–5 logika & problem solving; W6–10 pra-ML; W11–15 melebur ke modul utama Fase 3; W16–20 matematika DL; W21–24 statistika evaluasi.
  3. **Coding Lab (1,5 jam):** menulis kode dari nol dengan auto-complete AI dimatikan.
  4. **Proyek portofolio (1,5 jam):** membangun proyek modul sesuai spesifikasi & metrik.
  5. **Review + commit (15 menit):** merangkum catatan, memperbarui checklist, commit ke GitHub.
- **Sabtu (±5,5 jam):** Ujian Mandiri (ambang lulus ≥ 80%), finalisasi proyek & README, review mingguan.
- **Minggu:** libur penuh (wajib).

| Fase | Minggu | Estimasi Jam | Lingkungan Utama |
|---|---|---|---|
| 1. Fondasi Pemrograman | W1–W5 | ±165 jam | Lokal (`D:`) + Git Bash + Codespaces (W5) |
| 2. Inti Ilmu Komputer (Core CS) | W6–W10 | ±165 jam | Lokal (`D:`) + SQLite + FastAPI |
| 3. Matematika & ML Klasik | W11–W15 | ±165 jam | Lokal (`D:`, dataset kecil) / Google Colab |
| 4. Deep Learning & Arsitektur Modern | W16–W20 | ±165 jam | NumPy lokal (W16) + Google Colab/Kaggle GPU T4 |
| 5. AI Engineering & Sistem Produksi | W21–W24 | ±132 jam | Lokal + Gemini/Groq API + Codespaces (Docker) |
| 6. Capstone & Cadangan Waktu | W25–W26 | ±66 jam | Gabungan lokal + cloud gratis (HF Spaces / Render) |

## 6. Strategi Lingkungan 4 GB + Cloud Gratis

- Tutup tab browser yang tidak dipakai saat coding; aktifkan tab sleep/memory saver di browser.
- Simpan seluruh virtual environment (`.venv`) di dalam folder proyek di `D:`, hapus `.venv` proyek lama setelah lulus jika perlu menghemat ruang.
- Jangan men-commit `data/raw/`, `.env`, atau bobot model (`*.pt`, `*.pth`, `*.ckpt`)—sudah diblokir di `.gitignore`.
- Gunakan API free tier (Gemini API / Groq) untuk LLM dan embedding pada Fase 5–6; tidak ada inferensi LLM lokal.

## 7. Standar Kelulusan

- **Lulus Modul:** seluruh fitur wajib proyek selesai, seluruh target metrik tercapai, Coding Lab dikerjakan tanpa auto-complete AI, dan skor Ujian Mandiri **≥ 80%**.
- **Lulus Fase:** semua modul dalam fase lulus, tugas jalur paralel (jika ada) tuntas, dan checklist syarat lulus fase di `README.md` fase tercentang seluruhnya.
