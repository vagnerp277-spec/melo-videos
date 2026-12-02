import json, subprocess, sys, os
from playwright.sync_api import sync_playwright

spec_path, out, mode = sys.argv[1], sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else "full")
spec = json.load(open(spec_path))
FPS = 30
here = os.path.dirname(os.path.abspath(__file__))

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--font-render-hinting=none"])
    pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto("file://" + os.path.join(here, "engine.html"))
    pg.evaluate("s=>build(s)", spec)
    pg.wait_for_timeout(300)
    total = pg.evaluate("TOTAL") + 0.8
    if mode == "frames":
        for t in [float(x) for x in sys.argv[4].split(",")]:
            pg.evaluate(f"setTime({t})")
            pg.screenshot(path=f"{out}_{t:.1f}.jpg", type="jpeg", quality=85)
    else:
        n = int(total * FPS)
        tmp = out.replace(".mp4", ".tmp.mp4")
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                               "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
        for i in range(n):
            pg.evaluate(f"setTime({i / FPS})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
        ff.stdin.close()
        assert ff.wait() == 0
        os.replace(tmp, out)
    print("total", total)
    b.close()
