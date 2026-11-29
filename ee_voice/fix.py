import sys, torch, torchaudio as ta, numpy as np
np.seterr(all="ignore"); torch.set_num_threads(2); torch.set_grad_enabled(False)
from chatterbox.tts import ChatterboxTTS
m = ChatterboxTTS.from_pretrained(device="cpu")
fix = {55: "It was Poland, with one hundred and two tonnes in twenty twenty-five alone.",
       89: "In his twenty eleven letter to shareholders, he did a calculation."}
for i, t in fix.items():
    torch.manual_seed(7 + i); w = m.generate(t, audio_prompt_path="ref/me_en_enhanced.wav", exaggeration=0.7, cfg_weight=0.35)
    ta.save(f"e01v/cb/{i:03d}.wav", w, m.sr); print("ok", i)
