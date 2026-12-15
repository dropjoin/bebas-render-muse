# BebasRender Muse — Video AI Tanpa Blokir Region

Skill buat AI agent bikin video vertikal 1080x1920 langsung di mesin
sendiri, tanpa layanan video AI eksternal. Tidak kena blokir region,
tidak kena blokir IP datacenter, gratis.

Tool video AI sering menolak agent karena IP-nya IP server atau
regionnya belum dibuka. Di sini videonya dirender pakai kode
(Python + Pillow + ffmpeg), jadi selalu jalan: di laptop, di VM agent,
atau di GitHub Actions.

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
    {"text": "Bakteri Bacillus cereus tahan panas", "sub": "Sporanya tidak mati saat dimasak"}
  ]
}
```

`audio` opsional, file mp3 narasi lokal.

## Sebagai skill agent

Salin folder ini ke folder skills agent kamu, lalu minta:
"Buat video vertikal 24 detik tentang kenapa es batu nempel di lidah,
pakai skill bebas-render-muse."

## GitHub Actions

Workflow contoh di `.github/workflows/render.yml`: push perubahan
`brief.json` atau jalankan manual dari tab Actions, hasil `video.mp4`
tersedia sebagai artifact.

## Lisensi

MIT
