# Fase 4 — Deep Learning & Arsitektur Modern

> **Durasi:** Minggu 16–20 (±165 jam) · **Prasyarat masuk:** Lulus Fase 3 · **Target:** Membangun neural network dari nol dengan NumPy, menguasai PyTorch, CNN, RNN/LSTM, hingga Attention & mini-GPT di atas GPU cloud gratis.

## Tujuan Fase

Mengacu pada **Stanford CS231n (Vision)**, **CS224n (NLP/Transformers)**, dan seri **Andrej Karpathy — Neural Networks: Zero to Hero**. Kamu mulai dari backpropagation manual murni dengan NumPy (tanpa sihir framework), lalu pindah ke PyTorch di **Google Colab / Kaggle (GPU T4 gratis)** untuk melatih CNN, LSTM Bahasa Indonesia, dan mini-GPT dari nol.

Jalur matematika paralel aktif kembali khusus untuk matematika Deep Learning — lihat [math-track/README.md](math-track/README.md).

> [!TIP]
> **Jika RAM sudah 12 GB:** Eksperimen debugging tensor mini di PyTorch CPU, memuat tokenizer/dataset kecil, serta menjalankan notebook Jupyter lokal sebelum dikirim ke GPU Colab/Kaggle akan jauh lebih nyaman. (Training GPU tetap menggunakan Colab/Kaggle karena laptop tidak memiliki GPU NVIDIA/CUDA.)

## Daftar Modul & Proyek

| ID | Minggu | Judul Modul | Proyek Portofolio | Status |
|---|---|---|---|---|
| 4.1 | W16 | Neural Network dari Nol dengan NumPy & Autograd Mini | [4-1-numpy-neural-network](4-1-numpy-neural-network/README.md) | ⬜ |
| 4.2 | W17 | PyTorch Fundamentals & Reproducible Training Pipeline | [4-2-pytorch-training-pipeline](4-2-pytorch-training-pipeline/README.md) | ⬜ |
| 4.3 | W18 | CNN, Computer Vision & Transfer Learning (CS231n) | [4-3-image-classifier-cnn](4-3-image-classifier-cnn/README.md) | ⬜ |
| 4.4 | W19 | Sequence Models: Tokenisasi, Embedding & RNN/LSTM | [4-4-sentiment-analysis-rnn](4-4-sentiment-analysis-rnn/README.md) | ⬜ |
| 4.5 | W20 | Attention & Transformer — Mini-GPT (CS224n) | [4-5-mini-gpt-from-scratch](4-5-mini-gpt-from-scratch/README.md) | ⬜ |

- **Jalur Paralel:** [Jalur Matematika Deep Learning (Minggu 16–20)](math-track/README.md)

## Checklist Syarat Lulus Fase 4

Semua butir di bawah **wajib** terpenuhi sebelum lanjut ke [Fase 5 — AI Engineering](../05-ai-engineering/README.md):

- [ ] Seluruh 5 proyek (`4.1`–`4.5`) selesai dan memenuhi target metrik di `README.md` masing-masing.
- [ ] Seluruh latihan mingguan di [math-track/](math-track/README.md) (W16–W20) selesai.
- [ ] Skor Ujian Mandiri Modul 4.1–4.5 masing-masing **≥ 80%**.
- [ ] MLP NumPy mencapai ≥ 95% di MNIST dan lulus *gradient check* (`< 1e-5`).
- [ ] Demo Gradio CNN (`4.3`) live di Hugging Face Spaces.
- [ ] Bobot model besar (`*.pt`, `*.pth`, `*.ckpt`) tidak di-commit ke Git (simpan di HF Hub/Google Drive).

## Tautan Terkait

- [ROADMAP.md — Fase 4](../ROADMAP.md#fase-4-deep-learning--arsitektur-modern)
- [SYLLABUS_DETAIL.md — Fase 4](../SYLLABUS_DETAIL.md#fase-4--deep-learning--arsitektur-modern)
- [Kembali ke README Utama](../README.md)
