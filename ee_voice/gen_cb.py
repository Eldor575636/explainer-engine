# Generate each sentence with Chatterbox (expressive), skipping ones already done. Stops before a time budget.
import sys, os, time, json, torch, torchaudio as ta, numpy as np
np.seterr(all="ignore"); torch.set_num_threads(2); torch.set_grad_enabled(False)
budget = float(sys.argv[1]) if len(sys.argv) > 1 else 520
lines = [l.strip() for l in open("/home/claude/explainer-engine/projects/ep06-gold/en/script.txt") if l.strip()]
items = []; sec = 0
for l in lines:
    if l.startswith("##"): sec += 1; continue
    items.append({"sec": sec, "text": l})
json.dump(items, open("e01v/items.json", "w"), indent=0)
todo = [i for i in range(len(items)) if not os.path.exists(f"e01v/cb/{i:03d}.wav")]
print("todo", len(todo), "of", len(items), flush=True)
if not todo: sys.exit()
t0 = time.time()
from chatterbox.tts import ChatterboxTTS
m = ChatterboxTTS.from_pretrained(device="cpu")
for i in todo:
    if time.time() - t0 > budget: break
    torch.manual_seed(1000 + i)
    w = m.generate(items[i]["text"], audio_prompt_path="ref/me_en_enhanced.wav", exaggeration=0.7, cfg_weight=0.35)
    ta.save(f"e01v/cb/{i:03d}.wav", w, m.sr); print(i, round(time.time() - t0), flush=True)
