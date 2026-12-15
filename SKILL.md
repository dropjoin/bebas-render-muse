---
name: bebas-render-muse
description: Bikin video vertikal 1080x1920 langsung di mesin agent (lokal / VM / GitHub Actions) tanpa layanan video AI eksternal, jadi tidak kena blokir region atau IP datacenter. Pakai saat tool video AI menolak karena region, atau saat butuh video explainer cepat dari naskah.
---

# BebasRender Muse — Video AI Tanpa Blokir Region

Layanan video AI sering menolak agent karena IP datacenter atau region
yang belum dibuka. Skill ini menghindari masalah itu sepenuhnya: video
dirender dengan kode di mesin sendiri (Python + Pillow + ffmpeg), tanpa
memanggil layanan video eksternal apa pun.

## Cara pakai

1. Tulis `brief.json`:

```json
{
  "channel": "Kok Bisa?",
  "duration": 24,
  "audio": "narasi.mp3",
  "scenes": [
    {"text": "Hook 0-2 detik: anomaly", "sub": "pertanyaan kok bisa"},
    {"text": "Mekanisme inti", "sub": "penjelasan singkat"},
    {"text": "Payoff visual", "sub": "kesimpulan + ajakan komentar"}
  ]
}
```

2. Render:

```bash
pip install pillow   # sekali saja, butuh ffmpeg + font DejaVu
python render.py brief.json out/video.mp4
```

3. Verifikasi hasil sebelum kirim: `ffprobe` durasi dan ukuran,
   cek frame tengah dengan ffmpeg thumbnail.

## Aturan

- Vertikal 1080x1920, 30fps, H.264 yuv420p, CRF 19.
- Teks besar terbaca di HP, aman dari UI Shorts/Reels/TikTok:
  jangan taruh teks penting di 250px terbawah.
- Hook: detik 0-2 anomaly, 2-5 pertanyaan, lalu satu mekanisme inti.
- Narasi opsional: file mp3 lokal (mis. hasil TTS API), digabung
  otomatis, video mengikuti durasi brief.
- Jangan panggil layanan video AI yang memblokir region dari skill
  ini. Kalau butuh gaya visual lebih kaya, pakai skill motion lokal
  lain (bang-motion, cartoon-3d-short) yang sama-sama render lokal.
- Di GitHub Actions: workflow contoh ada di repo, hasil mp4 jadi
  artifact.

## Batasan jujur

Ini renderer teks + gerak prosedural, bukan generator video AI.
Kekuatannya: selalu jalan, gratis, cepat, tidak diblokir.
Untuk karakter animasi penuh, gabungkan dengan skill kartun lokal.
