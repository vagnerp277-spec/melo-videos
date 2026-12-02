"""Renderiza um carrossel (spec JSON) em JPEGs 1080x1350.
Uso: python3 render_carrossel.py spec.json pasta_saida prefixo
spec = {"slides":[{"html":"...", "center":true}, ...]}"""
import json, os, sys
from playwright.sync_api import sync_playwright

spec_path, outdir, prefix = sys.argv[1], sys.argv[2], sys.argv[3]
spec = json.load(open(spec_path))
here = os.path.dirname(os.path.abspath(__file__))
os.makedirs(outdir, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 1080, "height": 1350})
    pg.goto("file://" + os.path.join(here, "carrossel.html"))
    n = len(spec["slides"])
    for i, s in enumerate(spec["slides"]):
        pg.evaluate("([s,i,n])=>show(s,i,n)", [s, i, n])
        pg.wait_for_timeout(150)
        out = os.path.join(outdir, f"{prefix}_{i+1:02d}.jpg")
        pg.screenshot(path=out, type="jpeg", quality=90)
        print(out)
    b.close()
