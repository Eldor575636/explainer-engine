# Convert every Chatterbox sentence to Eldor's voice with the RVC model, model loaded once; skips done files.
import sys, os, glob, time
sys.path.insert(0, "/home/claude/tts/rvc/applio"); os.chdir("/home/claude/tts/rvc/applio")
budget = float(sys.argv[1]) if len(sys.argv) > 1 else 520
from rvc.infer.infer import VoiceConverter
vc = VoiceConverter(); t0 = time.time(); n = 0
for src in sorted(glob.glob("/home/claude/tts/e01v/cb/*.wav")):
    dst = src.replace("/cb/", "/rvc/")
    if os.path.exists(dst): continue
    if time.time() - t0 > budget or n >= 5: break
    vc.convert_audio(audio_input_path=src, audio_output_path=dst, model_path="/home/claude/tts/rvc/eldor.pth", index_path="",
        pitch=0, f0_method="rmvpe", index_rate=0, volume_envelope=1, protect=0.33, hop_length=128, split_audio=True,
        f0_autotune=False, f0_autotune_strength=1, filter_radius=3, embedder_model="contentvec", embedder_model_custom=None,
        clean_audio=False, clean_strength=0.5, export_format="WAV", resample_sr=0, sid=0); n += 1; import gc; gc.collect()
print("rvc done", n, round(time.time() - t0), flush=True)
