"""Gera a narração (voz do Vagner) com marcação de tempo por cena.
Uso: python3 voz.py roteiro.json PASTA_SAIDA   (lê a chave de ELEVENLABS_API_KEY)
Saída: PASTA/voz.mp3 e PASTA/tempos.json {starts:[início de cada cena em s], end}"""
import json,os,sys,base64,urllib.request
VOICE="xqSMFF02zcDQweiy5lwT"
segs=json.load(open(sys.argv[1])); out=sys.argv[2]; texto=" ".join(segs)
req=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128",
 data=json.dumps({"text":texto,"model_id":"eleven_multilingual_v2","voice_settings":{"stability":0.32,"similarity_boost":0.85,"style":0.45,"use_speaker_boost":True,"speed":1.12}}).encode(),
 headers={"xi-api-key":os.environ["ELEVENLABS_API_KEY"],"Content-Type":"application/json"},method="POST")
d=json.load(urllib.request.urlopen(req,timeout=180))
open(os.path.join(out,'voz.mp3'),'wb').write(base64.b64decode(d['audio_base64']))
st=d['alignment']['character_start_times_seconds']; en=d['alignment']['character_end_times_seconds']
starts=[];pos=0
for s in segs: starts.append(st[pos]); pos+=len(s)+1
json.dump({"starts":starts,"end":en[-1]},open(os.path.join(out,'tempos.json'),'w')); print(starts,en[-1])
