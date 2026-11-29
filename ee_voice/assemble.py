# Join converted sentences: 0.3 s between sentences, 0.6 s at a new section; write timings for captions.
import sys, json, numpy as np, soundfile as sf, subprocess
items = json.load(open("e01v/items.json")); last = int(sys.argv[2]) if len(sys.argv) > 2 else len(items) - 1
out, parts, spans, t, sr = sys.argv[1], [], [], 0.0, None
for i in range(last + 1):
    a, sr = sf.read(f"e01v/rvc/{i:03d}.wav"); a = a if a.ndim == 1 else a.mean(1)
    k = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, k[0] - int(.03 * sr)): k[-1] + int(.06 * sr)]   # trim edges
    if i: g = 0.6 if items[i]["sec"] != items[i - 1]["sec"] else 0.3; parts.append(np.zeros(int(g * sr))); t += g
    parts.append(a); spans.append([round(t, 3), round(t + len(a) / sr, 3), items[i]["text"]]); t += len(a) / sr
sf.write("e01v/joined.wav", np.concatenate(parts), sr)
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "e01v/joined.wav", "-af",
  "highpass=f=70,afftdn=nf=-30:nr=6,equalizer=f=180:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=1.2:g=2.5,"
  "aexciter=amount=1.5:drive=6:blend=0:freq=4500:ceil=16000,highshelf=f=8000:g=3,loudnorm=I=-16:TP=-1.5", "-ar", "48000", out], check=True)
json.dump(spans, open(out + ".sentences.json", "w"), indent=0); print("ok", round(t, 1), "s")
