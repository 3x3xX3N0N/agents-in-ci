import os, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
from kokoro_onnx import Kokoro
from script import SCENES

K = os.environ.get("KOKORO_DIR", "kokoro") + "/"  # needs kokoro-v1.0.onnx + voices-v1.0.bin
VOICE, SPEED = "am_michael", 0.95
W, H = 1920, 1080
BG, FG, ACC, DIM = (13, 17, 23), (230, 237, 243), (63, 185, 80), (139, 148, 158)
SANS, SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/local/share/fonts/JetBrainsMono/JetBrainsMono-Regular.ttf"
f = lambda p, s: ImageFont.truetype(p, s)
os.makedirs("build", exist_ok=True)

def slide(i, kind, title, lines):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 10], fill=ACC)
    d.text((W - 60, H - 50), f"{i+1}/{len(SCENES)}", font=f(SANS, 26), fill=DIM, anchor="rs")
    if kind == "title":
        d.text((W/2, 400), title, font=f(SANSB, 96), fill=FG, anchor="mm")
        for j, l in enumerate(lines):
            d.text((W/2, 540 + j*70), l, font=f(SANS, 44), fill=ACC if j == 0 else DIM, anchor="mm")
    else:
        d.text((120, 90), title, font=f(SANSB, 64), fill=FG)
        d.line([120, 185, 520, 185], fill=ACC, width=5)
        if kind == "flow":
            n = len(lines); bw, bh, x = 1100, 80, (W-1100)/2; gap = (820 - n*bh)/max(n-1, 1)
            for j, l in enumerate(lines):
                y = 230 + j*(bh+gap)
                d.rounded_rectangle([x, y, x+bw, y+bh], 16, outline=ACC, width=4, fill=(22, 27, 34))
                d.text((W/2, y+bh/2), l, font=f(SANSB, 38), fill=FG, anchor="mm")
                if j < n-1: d.text((W/2, y+bh+gap/2), "↓", font=f(SANSB, 36), fill=ACC, anchor="mm")
        elif kind == "code":
            d.rounded_rectangle([110, 220, W-110, H-90], 18, fill=(22, 27, 34), outline=(48, 54, 61), width=2)
            sz = 38 if len(lines) <= 12 else 33
            for j, l in enumerate(lines):
                col = DIM if l.strip().startswith("#") or j == 0 else FG
                d.text((160, 255 + j*int(sz*1.42)), l, font=f(MONO, sz), fill=ACC if j == 0 else col)
        else:
            for j, l in enumerate(lines):
                font = f(MONO, 44) if "  " in l.strip() else f(SANS, 50)
                d.text((140, 250 + j*82), l, font=font, fill=DIM if l.startswith("  ") or l.startswith("\"") or l.startswith("   ") else FG)
    p = f"build/s{i:02d}.png"; im.save(p); return p

kok = Kokoro(K + "kokoro-v1.0.onnx", K + "voices-v1.0.bin")
segs, t, srt, chapters = [], 0.0, [], []
def ts(x, sep=","): h, r = divmod(x, 3600); m, s = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{int(s):02d}{sep}{int((s%1)*1000):03d}"
for i, (kind, title, lines, text) in enumerate(SCENES):
    png = slide(i, kind, title, lines)
    audio, sr = kok.create(text, voice=VOICE, speed=SPEED, lang="en-us")
    pad = np.zeros(int(sr*0.6), dtype=np.float32)
    audio = np.concatenate([pad, audio.astype(np.float32), pad])
    wav = f"build/a{i:02d}.wav"; sf.write(wav, audio, sr)
    dur = len(audio)/sr
    mp4 = f"build/v{i:02d}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", png, "-i", wav, "-vf", "fade=in:0:12,format=yuv420p",
                    "-c:v", "libx264", "-tune", "stillimage", "-r", "30", "-c:a", "aac", "-ar", "48000", "-b:a", "192k", "-t", f"{dur:.3f}", mp4], check=True)
    segs.append(mp4)
    srt.append(f"{i+1}\n{ts(t)} --> {ts(t+dur)}\n{text}\n")
    m, s = divmod(int(t), 60); chapters.append(f"{m}:{s:02d} {title}")
    t += dur; print(i, title, round(dur, 1), flush=True)

open("build/list.txt", "w").write("".join(f"file '{os.path.basename(s)}'\n" for s in segs))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "build/list.txt", "-c:v", "copy",
                "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "final.mp4"], check=True)
open("captions.srt", "w").write("\n".join(srt)); open("chapters.txt", "w").write("\n".join(chapters) + "\n")
print("TOTAL", round(t, 1))
