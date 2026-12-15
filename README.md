![BebasRender Muse](banner.png)

# BebasRender Muse — Video AI Tanpa Blokir Region

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](render.py)
[![Format: 1080x1920](https://img.shields.io/badge/Video-1080x1920%20vertikal-green.svg)](examples/brief.json)

Skill buat AI agent bikin video vertikal langsung di mesin sendiri,
tanpa layanan video AI eksternal. **Tidak kena blokir region, tidak
kena blokir IP datacenter, gratis, selalu jalan.**

Tool video AI sering menolak agent karena IP-nya IP server atau
regionnya belum dibuka. Di sini videonya dirender pakai kode
(Python + Pillow + ffmpeg), jadi jalan di mana saja: laptop, VM agent,
atau GitHub Actions.

## Fitur

- Vertikal **1080x1920**, 30fps, H.264, siap Shorts / Reels / TikTok
- Scene per scene: teks besar + subteks, fade dan gerak halus
- Narasi opsional: gabung file mp3 lokal (mis. hasil TTS) otomatis
- Progress bar dan nama channel bawaan
- Satu file `render.py`, tanpa dependensi berat

## Cepat mulai

```bash
pip install pillow
python render.py examples/brief.json out/video.mp4
```

Butuh ffmpeg dan font DejaVu.

## Format brief

```json
{
  "channel": "Kok Bisa?",
  "duration": 24,
  "audio": "narasi.mp3",
  "scenes": [
    {"text": "Kenapa nasi di magic com cepat basi?", "sub": "Padahal baru masak pagi ini"},
    {"text": "Bakteri Bacillus cereus tahan panas", "sub": "Sporanya tidak mati saat dimasak"},
    {"text": "Mode hangat itu zona nyaman bakteri", "sub": "Suhu 40-60 derajat, bakteri berkembang cepat"}
  ]
}
```

`audio` opsional. Contoh lengkap ada di `examples/brief.json`.

## Sebagai skill agent

Salin folder ini ke folder skills agent kamu, lalu minta:

> Buat video vertikal 24 detik tentang kenapa es batu nempel di
> lidah, pakai skill bebas-render-muse.

Aturan lengkap buat agent ada di `SKILL.md`.

## GitHub Actions

Workflow di `.github/workflows/render.yml`: jalankan manual dari tab
Actions, hasil `video.mp4` tersedia sebagai artifact. Render jalan di
mesin GitHub, jadi tetap bebas blokir region.

## Batasan jujur

Ini renderer teks + gerak prosedural, bukan generator video AI.
Kekuatannya: selalu jalan, gratis, cepat. Buat karakter animasi
penuh, gabungkan dengan skill kartun lokal lain.

## Lisensi

MIT, bebas dipakai dan dimodifikasi.
