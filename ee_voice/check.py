import json, re, difflib, numpy as np, subprocess
from faster_whisper import WhisperModel
m = WhisperModel("small.en", device="cpu", compute_type="int8"); items = json.load(open("e01v/items.json"))
norm = lambda s: re.sub(r"[^a-z0-9 ]", " ", s.lower()).split()
bad = []
for i, it in enumerate(items):
    a = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f"e01v/rvc/{i:03d}.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
    txt = " ".join(s.text for s in m.transcribe(np.frombuffer(a, np.float32), language="en", beam_size=1)[0])
    r = difflib.SequenceMatcher(None, norm(it["text"]), norm(txt)).ratio()
    if r < 0.8: bad.append((i, round(r, 2), it["text"], txt.strip()))
json.dump(bad, open("e01v/check.json", "w"), indent=1); print(len(bad), "flagged")
for b in bad: print(b)
