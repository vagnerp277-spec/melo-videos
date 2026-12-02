"""Produz um Reels narrado: gera a voz, ajusta as cenas à fala, renderiza, mistura voz + trilha e comprime.
Uso: python3 produzir_narrado.py spec.json "texto da narração" saida.mp4 [seed_musica]
Requer ELEVENLABS_API_KEY (veja COMO_PRODUZIR.md)."""
import json, os, subprocess, sys, tempfile, urllib.request

VOICE_ID = "xqSMFF02zcDQweiy5lwT"
here = os.path.dirname(os.path.abspath(__file__))
spec_path, texto, out = sys.argv[1], sys.argv[2], sys.argv[3]
seed = sys.argv[4] if len(sys.argv) > 4 else "0"
tmp = tempfile.mkdtemp()

def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).strip())

# 1. voz
voz = os.path.join(tmp, "voz.mp3")
req = urllib.request.Request(
    f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}?output_format=mp3_44100_128",
    data=json.dumps({"text": texto, "model_id": "eleven_multilingual_v2",
                     "voice_settings": {"stability": 0.32, "similarity_boost": 0.85, "style": 0.45, "use_speaker_boost": True, "speed": 1.12}}).encode(),
    headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"}, method="POST")
with urllib.request.urlopen(req, timeout=120) as r, open(voz, "wb") as f:
    f.write(r.read())
dv = dur(voz)

# 2. ajusta cenas: total = fala + 0,3s de entrada + 1,2s de respiro final
spec = json.load(open(spec_path))
orig = sum(s["dur"] for s in spec["scenes"])
alvo = max(orig * 0.85, dv + 1.5)
k = alvo / orig
for s in spec["scenes"]:
    s["dur"] = round(s["dur"] * k, 2)
spec2 = os.path.join(tmp, "spec.json")
json.dump(spec, open(spec2, "w"), ensure_ascii=False)

# 3. renderiza (sem som) e trilha
mudo = os.path.join(tmp, "mudo.mp4")
subprocess.check_call(["python3", os.path.join(here, "render.py"), spec2, mudo], stdout=subprocess.DEVNULL)
total = dur(mudo)
trilha = os.path.join(tmp, "trilha.wav")
subprocess.check_call(["python3", os.path.join(here, "music.py"), f"{total:.2f}", trilha, seed])

# 4. mistura e comprime
tmpout = out.replace(".mp4", ".tmp.mp4")
subprocess.check_call([
    "ffmpeg", "-y", "-loglevel", "error", "-i", mudo, "-i", trilha, "-i", voz,
    "-filter_complex", "[1:a]volume=0.22[m];[2:a]adelay=300|300,volume=1.6[n];[m][n]amix=inputs=2:duration=first:normalize=0[a]",
    "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-b:v", "950k", "-maxrate", "1100k", "-bufsize", "2000k",
    "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", tmpout])
os.replace(tmpout, out)
print(out, f"voz {dv:.1f}s, video {total:.1f}s")
