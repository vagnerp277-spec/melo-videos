"""Produz um Reels 3D narrado com a voz do Vagner, com legenda animada (karaokê).
Uso:
  python3 produzir_3d.py spec.json saida.mp4 [seed_musica]       -> vídeo final
  python3 produzir_3d.py spec.json previa --frames 2,9,20,33      -> só quadros de prévia (previa_T.jpg)
Spec: {"segs":[{"obj": nome em PROPS (props.js), "html": título da cena, "fala": trecho da narração,
                "cta": opcional, "disc": opcional (aviso legal, use no último)}]}
Cada cena começa quando a fala dela começa. A voz é gerada uma vez e guardada em <saida>_voz.mp3/_words.json
(se já existirem, são reaproveitadas: apague para gerar de novo).
Requer ELEVENLABS_API_KEY (veja COMO_PRODUZIR.md), google-chrome e playwright."""
import base64, functools, http.server, json, os, subprocess, sys, tempfile, threading, urllib.request

VOICE_ID = "xqSMFF02zcDQweiy5lwT"
VOICE = {"stability": 0.32, "similarity_boost": 0.85, "style": 0.45, "use_speaker_boost": True, "speed": 1.12}
here = os.path.dirname(os.path.abspath(__file__))
spec_path, out = sys.argv[1], sys.argv[2]
frames = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else None
seed = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "0"
spec = json.load(open(spec_path))
base = out[:-4] if out.endswith(".mp4") else out
voz, wpath = base + "_voz.mp3", base + "_words.json"

# 1. voz com marcação de tempo por palavra
falas = [s["fala"].strip() for s in spec["segs"]]
texto = " ".join(falas)
if not (os.path.exists(voz) and os.path.exists(wpath)):
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}/with-timestamps?output_format=mp3_44100_128",
        data=json.dumps({"text": texto, "model_id": "eleven_multilingual_v2", "voice_settings": VOICE}).encode(),
        headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"}, method="POST")
    j = json.load(urllib.request.urlopen(req, timeout=180))
    open(voz, "wb").write(base64.b64decode(j["audio_base64"]))
    a = j["alignment"]; W = []; cur = ""; st = pe = 0
    for c, b, e in zip(a["characters"], a["character_start_times_seconds"], a["character_end_times_seconds"]):
        if c.isspace():
            if cur: W.append({"w": cur, "s": st, "e": pe}); cur = ""
        else:
            if not cur: st = b
            cur += c; pe = e
    if cur: W.append({"w": cur, "s": st, "e": pe})
    json.dump(W, open(wpath, "w"), ensure_ascii=False)
W = json.load(open(wpath))

# 2. tempo de cada cena = início da 1ª palavra da fala dela
idx = 0
for i, s in enumerate(spec["segs"]):
    s["t"] = 0 if i == 0 else round(max(0, W[min(idx, len(W) - 1)]["s"] - 0.1), 2)
    idx += len(falas[i].split())
spec["total"] = round(W[-1]["e"] + 1.6, 2)

# 3. render (Three.js no Chrome headless, WebGL por software)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=here))
threading.Thread(target=srv.serve_forever, daemon=True).start()
port = srv.server_address[1]
from playwright.sync_api import sync_playwright
tmp = tempfile.mkdtemp()
mudo = os.path.join(tmp, "mudo.mp4")
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome",
                          args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    pg = b.new_page(viewport={"width": 1080, "height": 1920})
    erros = []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/motor.html"); pg.wait_for_function("window.ready===true", timeout=60000)
    pg.evaluate("([s,w])=>setup(s,w)", [spec, W])
    if erros: sys.exit("Erro na cena: " + "; ".join(erros))
    if frames:
        for t in [float(x) for x in frames.split(",")]:
            pg.evaluate(f"setTime({t})"); pg.screenshot(path=f"{base}_{t:.1f}.jpg", type="jpeg", quality=85)
        print("prévias:", base + "_*.jpg", "| cenas:", [s["t"] for s in spec["segs"]], "| total", spec["total"])
        b.close(); srv.shutdown(); sys.exit(0)
    fps = 30; n = int(spec["total"] * fps)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg", "-i", "-",
                           "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", mudo], stdin=subprocess.PIPE)
    for i in range(n):
        pg.evaluate(f"setTime({i / fps})"); ff.stdin.write(pg.screenshot(type="jpeg", quality=90))
        if i % 300 == 0: print(i, "/", n, flush=True)
    ff.stdin.close(); assert ff.wait() == 0
    b.close()
srv.shutdown()

# 4. trilha + voz, comprime (~950 kbps)
T = spec["total"]
trilha = os.path.join(tmp, "trilha.wav")
subprocess.check_call(["python3", os.path.join(here, "..", "music.py"), f"{T:.2f}", trilha, seed], stdout=subprocess.DEVNULL)
tmpout = out.replace(".mp4", ".tmp.mp4")
subprocess.check_call([
    "ffmpeg", "-y", "-loglevel", "error", "-i", mudo, "-i", voz, "-i", trilha, "-filter_complex",
    f"[1:a]volume=1.6[v];[2:a]volume=0.22[m];[v][m]amix=inputs=2:duration=longest:normalize=0,afade=t=out:st={T - 1:.2f}:d=1[a]",
    "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-b:v", "950k", "-maxrate", "1200k", "-bufsize", "2000k", "-preset", "veryfast",
    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-t", f"{T:.2f}", "-movflags", "+faststart", tmpout])
os.replace(tmpout, out)
print(out, f"{T:.1f}s")
