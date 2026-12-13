"""Plano B quando a chave do ElevenLabs não está disponível: gera tempos estimados (sem voz)
para os pipelines 3D e "Faz a conta comigo", no mesmo formato que a voz real geraria.
Ritmo de leitura ~2,6 palavras/s (a legenda na tela substitui a fala).
Uso:
  python3 sem_voz.py 3d spec_3d.json /tmp/x.mp4      -> cria /tmp/x_voz.mp3 (silêncio) e /tmp/x_words.json
  python3 sem_voz.py fazconta roteiro.json PASTA      -> cria PASTA/voz.mp3 (silêncio) e PASTA/tempos.json
Depois rode produzir_3d.py / fazconta/render.py normalmente. Quando a chave voltar, apague esses
arquivos e rode de novo para ter a versão com a voz do Vagner."""
import json, os, re, subprocess, sys

WPS = 2.6  # aprox.
modo, src, out = sys.argv[1], sys.argv[2], sys.argv[3]

def silencio(path, secs):
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
                           "-t", f"{secs:.2f}", "-c:a", "libmp3lame", "-b:a", "64k", path])

def palavras(falas):
    W, t = [], 0.2
    for f in falas:
        for w in f.split():
            d = max(0.18, len(w) / 20 + 0.12)
            if w[-1] in ".!?…": d += 0.35
            elif w[-1] in ",:;": d += 0.15
            W.append({"w": w, "s": round(t, 2), "e": round(t + d - 0.05, 2)}); t += d
        t += 0.3
    return W

if modo == "3d":
    spec = json.load(open(src))
    W = palavras([s["fala"].strip() for s in spec["segs"]])
    base = out[:-4] if out.endswith(".mp4") else out
    json.dump(W, open(base + "_words.json", "w"), ensure_ascii=False)
    silencio(base + "_voz.mp3", W[-1]["e"] + 2)
    print("ok", W[-1]["e"])
else:
    segs = [re.sub(r"^\[[^\]]*\]\s*", "", s) for s in json.load(open(src))]
    W = palavras(segs); starts = []; i = 0
    for s in segs:
        starts.append(W[i]["s"]); i += len(s.split())
    os.makedirs(out, exist_ok=True)
    json.dump({"starts": starts, "end": W[-1]["e"]}, open(os.path.join(out, "tempos.json"), "w"))
    silencio(os.path.join(out, "voz.mp3"), W[-1]["e"] + 2)
    print(starts, W[-1]["e"])
