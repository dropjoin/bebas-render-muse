#!/usr/bin/env python3
"""Render video vertikal 1080x1920 dari brief.json, lokal / GitHub Actions.
Tanpa layanan video AI eksternal, jadi tidak kena blokir region."""
import json, math, os, subprocess, sys, textwrap
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
        for w in words:
            t = (cur + " " + w).strip()
            if draw.textlength(t, font=fnt) <= max_w:
                cur = t
            else:
                lines.append(cur); cur = w
        lines.append(cur)
    return lines

def frame(brief, t, total):
    img = Image.new("RGB", (W, H), (10, 18, 38))
    d = ImageDraw.Draw(img, "RGBA")
    # latar: lingkaran cahaya bergerak pelan
    for i in range(5):
        cx = W/2 + math.sin(t*0.4 + i*1.3) * 320
        cy = 420 + i*260 + math.cos(t*0.3 + i) * 60
        r = 260 - i*28
        d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(30, 90, 200, 26))
    scenes = brief["scenes"]
    per = total / len(scenes)
    idx = min(int(t // per), len(scenes)-1)
    local = (t - idx*per) / per
    scene = scenes[idx]
    fade = min(1.0, local*6, (1-local)*6 + 0.15)
    # judul kecil di atas
    d.text((W/2, 150), brief.get("channel", "Kok Bisa?"),
           font=font(FONT_B, 54), fill=(255, 210, 60), anchor="mm")
    # teks utama tengah, muncul naik pelan
    y = 820 - int(40 * min(1, local*3))
    fnt = font(FONT_B, 84)
    lines = wrap(d, scene["text"], fnt, W-160)
    for ln in lines:
        d.text((W/2, y), ln, font=fnt,
               fill=(255, 255, 255, int(255*fade)), anchor="mm",
               stroke_width=2, stroke_fill=(0, 0, 0, int(160*fade)))
        y += 108
    if scene.get("sub"):
        f2 = font(FONT_R, 48)
        for ln in wrap(d, scene["sub"], f2, W-200):
            d.text((W/2, y+30), ln, font=f2,
                   fill=(180, 210, 255, int(255*fade)), anchor="mm")
            y += 64
    # progress bar bawah
    d.rectangle([60, H-90, W-60, H-74], fill=(255, 255, 255, 50))
    d.rectangle([60, H-90, 60 + (W-120)*(t/total), H-74], fill=(255, 210, 60))
    return img

def main():
    brief_path = sys.argv[1] if len(sys.argv) > 1 else "brief.json"
    out = sys.argv[2] if len(sys.argv) > 2 else "out/video.mp4"
    brief = json.load(open(brief_path, encoding="utf-8"))
    total = float(brief.get("duration", 30))
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    audio = brief.get("audio")
    if audio and os.path.exists(audio):
        cmd += ["-i", audio, "-shortest"]
    cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19",
            "-preset", "medium"]
    if audio and os.path.exists(audio):
        cmd += ["-c:a", "aac", "-b:a", "160k"]
    cmd += [out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for i in range(int(total*FPS)):
        proc.stdin.write(frame(brief, i/FPS, total).tobytes())
    proc.stdin.close(); proc.wait()
    if proc.returncode != 0:
        sys.exit("ffmpeg gagal")
    print(f"OK {out}")

if __name__ == "__main__":
    main()
