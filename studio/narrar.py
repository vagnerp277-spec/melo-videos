"""Gera narração com a voz clonada do Vagner (ElevenLabs) e mistura no vídeo.
Uso: python3 narrar.py video_sem_voz.mp4 "texto da narração" saida.mp4
Requer a variável de ambiente ELEVENLABS_API_KEY e acesso a api.elevenlabs.io.
- Voz: "Vagner MELO" (voice_id abaixo). Modelo multilíngue (português).
- A trilha original do vídeo fica baixa (20%) por baixo da voz.
- Se a narração for mais longa que o vídeo, o último quadro é estendido.
"""
import json, os, subprocess, sys, urllib.request

VOICE_ID = "xqSMFF02zcDQweiy5lwT"
MODEL = "eleven_multilingual_v2"

video, texto, out = sys.argv[1], sys.argv[2], sys.argv[3]
key = os.environ.get("ELEVENLABS_API_KEY")
if not key:
    sys.exit("ELEVENLABS_API_KEY ausente")

req = urllib.request.Request(
    f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}?output_format=mp3_44100_128",
    data=json.dumps({"text": texto, "model_id": MODEL,
                     "voice_settings": {"stability": 0.32, "similarity_boost": 0.85, "style": 0.45, "use_speaker_boost": True, "speed": 1.12}}).encode(),
    headers={"xi-api-key": key, "Content-Type": "application/json", "Accept": "audio/mpeg"}, method="POST")
voz = out.replace(".mp4", "_voz.mp3")
with urllib.request.urlopen(req, timeout=120) as r, open(voz, "wb") as f:
    f.write(r.read())

def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).strip())

dv, da = dur(video), dur(voz) + 0.6
total = max(dv, da)
tmp = out.replace(".mp4", ".tmp.mp4")
subprocess.check_call([
    "ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", voz,
    "-filter_complex",
    f"[0:v]tpad=stop_mode=clone:stop_duration={max(0, total - dv):.2f}[v];"
    f"[0:a]volume=0.2,apad[m];[1:a]adelay=300|300,volume=1.6,apad[n];[m][n]amix=inputs=2:duration=longest:normalize=0,atrim=0:{total:.2f}[a]",
    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-b:v", "950k", "-maxrate", "1100k", "-bufsize", "2000k",
    "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", tmp])
os.replace(tmp, out)
print(out, f"{total:.1f}s")
