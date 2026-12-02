import numpy as np, wave, sys
SR = 44100
dur = float(sys.argv[1]); out = sys.argv[2]; seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
bpm = 100; beat = 60 / bpm
n = int(SR * dur); t = np.arange(n) / SR
mix = np.zeros(n)
progs = [[57, 53, 48, 55], [48, 55, 57, 53], [50, 57, 53, 55]]
prog = progs[seed % len(progs)]
chord = {57: [0, 3, 7], 53: [0, 4, 7], 48: [0, 4, 7], 55: [0, 4, 7], 50: [0, 3, 7]}
f = lambda m: 440 * 2 ** ((m - 69) / 12)
bar = beat * 4
for i in range(int(dur / bar) + 1):
    root = prog[i % 4]; s = int(i * bar * SR); e = min(n, int((i + 1) * bar * SR))
    if s >= n: break
    tt = np.arange(e - s) / SR
    env = np.minimum(1, tt / 0.3) * np.minimum(1, (bar - tt) / 0.3)
    for iv in chord[root]:
        for det in (-0.15, 0.15):
            fr = f(root + iv) * 2 ** (det / 12)
            mix[s:e] += 0.05 * env * (np.sin(2 * np.pi * fr * tt) + 0.3 * np.sin(4 * np.pi * fr * tt))
    mix[s:e] += 0.09 * env * np.sin(2 * np.pi * f(root - 12) * tt)
    # arpeggio
    for k in range(8):
        a = s + int(k * beat / 2 * SR)
        if a >= n: break
        L = min(int(0.25 * SR), n - a); tk = np.arange(L) / SR
        note = root + 12 + chord[root][k % 3] + (12 if k % 4 == 3 else 0)
        mix[a:a + L] += 0.045 * np.exp(-tk * 9) * np.sin(2 * np.pi * f(note) * tk)
for k in range(int(dur / beat) + 1):
    a = int(k * beat * SR)
    if a >= n: break
    L = min(int(0.3 * SR), n - a); tk = np.arange(L) / SR
    mix[a:a + L] += 0.35 * np.exp(-tk * 18) * np.sin(2 * np.pi * (50 + 90 * np.exp(-tk * 30)) * tk)
    h = a + int(beat / 2 * SR)
    if h < n:
        L2 = min(int(0.05 * SR), n - h)
        mix[h:h + L2] += 0.04 * np.random.default_rng(k).standard_normal(L2) * np.exp(-np.arange(L2) / SR * 80)
fade = np.minimum(1, np.minimum(t / 0.5, (dur - t) / 1.2))
mix *= fade
mix = np.tanh(mix * 1.4) * 0.8
d = (mix * 32767).astype(np.int16)
w = wave.open(out, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes()); w.close()
