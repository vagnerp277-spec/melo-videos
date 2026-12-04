"""Gera a narração (voz do Vagner) com marcação de tempo por cena.
Cada fala pode começar com uma tag de emoção do eleven_v3 (ex.: "[surprised] Em dez anos?..."). Uso: python3 voz.py roteiro.json PASTA_SAIDA   (lê a chave de ELEVENLABS_API_KEY)
Saída: PASTA/voz.mp3 e PASTA/tempos.json {starts:[início de cada cena em s], end}"""
import json,os,sys,base64,urllib.request
VOICE="xqSMFF02zcDQweiy5lwT"
segs=json.load(open(sys.argv[1])); out=sys.argv[2]; texto=" ".join(segs)
req=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128",
 data=json.dumps({"text":texto,"model_id":"eleven_v3","voice_settings":{"stability":0.5,"similarity_boost":0.85}}).encode(),
 headers={"xi-api-key":os.environ["ELEVENLABS_API_KEY"],"Content-Type":"application/json"},method="POST")
d=json.load(urllib.request.urlopen(req,timeout=180))
open(os.path.join(out,'voz.mp3'),'wb').write(base64.b64decode(d['audio_base64']))
st=d['alignment']['character_start_times_seconds']; en=d['alignment']['character_end_times_seconds']
import re
ch="".join(d["alignment"]["characters"]); starts=[];pos=0
for s in segs:
    core=re.sub(r"^\[[^\]]*\]\s*","",s)[:20]; i=ch.find(core,pos); starts.append(st[i]); pos=i+1
json.dump({"starts":starts,"end":en[-1]},open(os.path.join(out,'tempos.json'),'w')); print(starts,en[-1])
