"""Shared helpers for Eldor Explains style samples (code-drawn data look)."""
import math, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
from kokoro_onnx import Kokoro

W, H, FPS, SR = 1920, 1080, 30, 24000
PAPER, INK, GREEN, GOLD, RED = (247, 245, 240), (17, 20, 24), (15, 123, 90), (227, 179, 65), (214, 69, 69)
GREY, LAND, LAND2 = (150, 148, 140), (226, 222, 212), (205, 200, 188)
FD = "/home/claude/explainer-engine/fonts/"
_fc = {}
def font(name, size):
    k = (name, max(1, int(size)))
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + name, max(1, int(size)))
    return _fc[k]
TITLE, TAG, CAP = "Fraunces-Black.ttf", "Outfit-Black.ttf", "Inter-ExtraBold.ttf"

def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def ease_io(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def pop(x):
    x = max(0.0, min(1.0, x))
    return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2 if x < 1 else 1.0
def step12(t): return math.floor(t * 12) / 12          # 12 fps stutter for graphic overlays

def text_center(d, xy, s, f, fill):
    b = d.textbbox((0, 0), s, font=f)
    d.text((xy[0] - (b[2] - b[0]) / 2 - b[0], xy[1] - (b[3] - b[1]) / 2 - b[1]), s, font=f, fill=fill)

def tag(img, x, y, s, size, bg, fg, scale=1.0, anchor="l"):
    if scale <= 0.02: return
    f = font(TAG, max(8, size * scale)); d0 = ImageDraw.Draw(img)
    b = d0.textbbox((0, 0), s, font=f); w, h = b[2] - b[0], b[3] - b[1]
    pad = int(18 * scale); x0 = x - (w / 2 + pad if anchor == "c" else 0)
    d0.rectangle([x0, y - h / 2 - pad, x0 + w + 2 * pad, y + h / 2 + pad], fill=bg)
    d0.text((x0 + pad - b[0], y - h / 2 - b[1]), s, font=f, fill=fg)

MASCOT = Image.open("/home/claude/explainer-engine/brand/eldor-explains/char/A_analyst_cut.png").convert("RGBA")
_mc = {}
def mascot(img, x, y, h, flip=False):
    k = (int(h), flip)
    if k not in _mc:
        m = MASCOT.resize((int(MASCOT.width * h / MASCOT.height), int(h)))
        _mc[k] = m.transpose(Image.FLIP_LEFT_RIGHT) if flip else m
    img.alpha_composite(_mc[k], (int(x), int(y)))

def logo(d):
    d.rounded_rectangle([40, 36, 400, 96], radius=30, fill=INK)
    d.ellipse([52, 44, 96, 88], fill=GREEN); text_center(d, (74, 66), "$", font(TAG, 30), GOLD)
    d.text((110, 46), "Eldor Explains", font=font(TITLE, 34), fill=PAPER)

def voice(lines, pre=0.6, gap=0.45, tail=2.2):
    k = Kokoro("/home/claude/tts/kokoro-v1.0.onnx", "/home/claude/tts/voices-v1.0.bin")
    v = k.get_voice_style("am_adam") * 0.7 + k.get_voice_style("am_onyx") * 0.3
    parts, spans, t = [np.zeros(int(SR * pre), np.float32)], [], pre
    for line in lines:
        a, _ = k.create(line, voice=v, speed=0.95, lang="en-us"); a = a.astype(np.float32)
        spans.append((t, t + len(a) / SR)); t += len(a) / SR
        parts += [a, np.zeros(int(SR * gap), np.float32)]; t += gap
    parts.append(np.zeros(int(SR * tail), np.float32))
    w = np.concatenate(parts)
    return w, spans, len(w) / SR

def caption_chunks(spans, texts):
    out = []
    for (s, e), text in zip(spans, texts):
        words = text.split(); groups = [words[i:i + 4] for i in range(0, len(words), 4)]
        tot = sum(len(" ".join(g)) for g in groups); tt = s
        for g in groups:
            dd = (e - s) * len(" ".join(g)) / tot; out.append((tt, tt + dd + 0.25, " ".join(g))); tt += dd
    return out

def draw_caption(d, t, chunks, keys):
    for s, e, txt in chunks:
        if s <= t < e:
            f = font(CAP, 50); words = txt.split()
            widths = [d.textbbox((0, 0), w + " ", font=f)[2] for w in words]; x = W / 2 - sum(widths) / 2
            d.rectangle([x - 24, 968, x + sum(widths) + 12, 1046], fill=INK)
            for w, wd in zip(words, widths):
                d.text((x, 980), w, font=f, fill=GOLD if w.strip(".,?") in keys else PAPER); x += wd
            return

class Sfx:
    def __init__(self, dur): self.a = np.zeros(int(SR * (dur + 2)), np.float32)
    def add(self, t0, sig):
        i = max(0, int(t0 * SR)); n = min(len(sig), len(self.a) - i); self.a[i:i + n] += sig[:n]
    @staticmethod
    def tone(f0, f1, dur, amp, decay=6.0):
        n = int(SR * dur); tt = np.arange(n) / SR; f = np.linspace(f0, f1, n)
        return (amp * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-decay * tt)).astype(np.float32)
    @staticmethod
    def whoosh(dur=0.35, amp=0.12):
        n = int(SR * dur); noise = np.random.randn(n).astype(np.float32)
        return (np.convolve(noise, np.ones(30) / 30, "same") * np.sin(np.linspace(0, np.pi, n)) ** 2 * amp).astype(np.float32)
    def pop(self, t): self.add(t, self.tone(700, 1100, 0.12, 0.12, 18))
    def ding(self, t): self.add(t, self.tone(1320, 1760, 0.25, 0.15, 8))
    def thud(self, t): self.add(t, self.tone(160, 60, 0.35, 0.3, 9))
    def swoosh(self, t): self.add(t, self.whoosh())

def render(name, dur, draw_frame, voice_wav, sfx, music="curious"):
    base = f"/home/claude/tts/{name}"
    sf.write(base + "_v.wav", voice_wav, SR); sf.write(base + "_s.wav", sfx.a[: int(SR * dur)], SR)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", base + "_vid.mp4"], stdin=subprocess.PIPE)
    for fi in range(int(dur * FPS)):
        img = Image.new("RGBA", (W, H), PAPER + (255,)); draw_frame(img, ImageDraw.Draw(img), fi / FPS)
        ff.stdin.write(img.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()
    m = f"/home/claude/explainer-engine/assets/music/{music}.mp3"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", base + "_vid.mp4", "-i", base + "_v.wav", "-i", base + "_s.wav", "-i", m, "-filter_complex",
                    f"[1:a]aformat=sample_rates=44100:channel_layouts=stereo,asplit[v1][v2];[3:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=0.35,atrim=0:{dur}[mus];"
                    "[mus][v2]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[duck];[2:a]aformat=sample_rates=44100:channel_layouts=stereo[sf];"
                    "[v1][duck][sf]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", f"/home/claude/tts/out/{name}.mp4"], check=True)
