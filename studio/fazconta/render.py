"""Renderiza a animação sincronizada com a voz e mistura voz + trilha.
Uso: python3 render.py anim_TEMA.html PASTA(com voz.mp3 e tempos.json) saida.mp4 [seed]  |  prévia: --frames 2,10,20"""
import asyncio,json,subprocess,sys,os
from playwright.async_api import async_playwright
html,pasta,out=os.path.abspath(sys.argv[1]),sys.argv[2],sys.argv[3]
frames=[float(x) for x in sys.argv[sys.argv.index('--frames')+1].split(',')] if '--frames' in sys.argv else None
seed=sys.argv[4] if len(sys.argv)>4 and not sys.argv[4].startswith('--') else '0'
tm=json.load(open(os.path.join(pasta,'tempos.json'))); off=0.3
starts=[s+off for s in tm['starts']]; total=tm['end']+off+1.6
mudo=os.path.join(pasta,'mudo.mp4')
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file://'+html); await pg.wait_for_timeout(1500)
        await pg.evaluate(f'setTimes({json.dumps(starts)},{total})')
        if frames:
            for t in frames:
                await pg.evaluate(f'render({t})'); await pg.screenshot(path=os.path.join(pasta,f'prev_{t}.jpg'),type='jpeg',quality=85)
            return
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',mudo],stdin=subprocess.PIPE)
        for k in range(int(total*30)):
            await pg.evaluate(f'render({k/30})'); ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
        ff.stdin.close(); ff.wait(); await b.close()
asyncio.run(m())
if frames: sys.exit()
here=os.path.dirname(os.path.abspath(__file__)); tr=os.path.join(pasta,'trilha.wav')
subprocess.check_call(['python3',os.path.join(here,'..','music.py'),f'{total:.2f}',tr,seed])
tmp=out.replace('.mp4','.tmp.mp4')
subprocess.check_call(['ffmpeg','-y','-loglevel','error','-i',mudo,'-i',tr,'-i',os.path.join(pasta,'voz.mp3'),'-filter_complex','[1:a]volume=0.22[m];[2:a]adelay=300|300,volume=1.6[n];[m][n]amix=inputs=2:duration=first:normalize=0[a]','-map','0:v','-map','[a]','-c:v','libx264','-b:v','1100k','-maxrate','1300k','-bufsize','2400k','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',tmp])
os.replace(tmp,out); print(out,f'{total:.1f}s')
