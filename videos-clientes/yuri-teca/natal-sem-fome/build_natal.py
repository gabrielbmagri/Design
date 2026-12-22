#!/usr/bin/env python3
"""Reels Natal sem Fome — gera index.html, sfx.wav e musica.wav. uso: build_natal.py <natal/> <projeto-hf>"""
import json, os, subprocess, sys
import numpy as np
N, HERE = sys.argv[1], sys.argv[2]
SRCDIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/user/Design/reels")
import musica as M
SR = M.SR
base = json.load(open(f"{N}/base.json")); VDUR = base["dur"]
SH = {s["i"]: s["start"] for s in base["shots"]}
END = VDUR - 0.35            # entra o cartão final
DUR = round(END + 5.5, 2)

PHRASES = [  # id, a, b, [(texto, estilo)] ; estilo: s (sans), e (itálico dourado), br (quebra), sm (sans pequeno)
    ("f1", SH[1] + 0.2, SH[3] - 0.1, [("domingo, ", "s"), ("20 de dezembro", "e")]),
    ("f2", SH[3] + 0.25, SH[5] - 0.15, [("levamos ", "s"), ("alimentos", "e"), ("br", ""), ("para as mesas", "s")]),
    ("f3", SH[5] + 0.3, SH[7] - 0.15, [("e, acima de tudo,", "s"), ("br", ""), ("carinho", "e")]),
    ("f4", SH[8] + 0.2, SH[10] + 1.6, [("brinquedos", "e"), ("br", ""), ("para as crianças", "s")]),
    ("f5", SH[11] + 0.15, SH[12] - 0.1, [("alegria", "e"), (" e ", "s"), ("esperança", "e")]),
    ("f6", SH[12] + 0.35, END - 0.1, [("gratidão ao Fábio, idealizador do projeto,", "sm"), ("br", ""), ("e a todos que fazem parte dessa caminhada", "sm")]),
]
PHOTOS = [  # id, arquivo, a, b, x, y, w, h, rot, de onde
    ("p1", "04_IMG_1210.jpg", SH[3] + 0.9, SH[4] + 0.2, 590, 300, 400, 711, 5, "r"),
    ("p2", "02_IMG_1199.jpg", SH[7] + 0.5, SH[8] + 0.3, 70, 250, 450, 600, -5, "l"),
    ("p3", "13_IMG_1290.jpg", SH[11] + 0.4, SH[12] + 0.1, 560, 240, 450, 600, 4, "r"),
    ("p4", "01_IMG_1198.jpg", SH[12] + 1.2, END + 0.2, 300, 230, 480, 640, -3, "b"),
]
LEAK_AT = [SH[3], SH[6], SH[9], SH[12]]          # viradas com luz quente
PUNCH_AT = [SH[i] for i in (1, 2, 4, 5, 7, 8, 10, 11)]

# ---------------------------------------------------------------- SFX
sfx = np.zeros(int(SR * (DUR + 2))); rng = np.random.default_rng(5)
def put(t, x, v): M.add(sfx, int(max(0, t) * SR), x * v)
def swish(d=0.42, up=True):
    n = int(SR * d); t = np.arange(n) / SR; nz = rng.standard_normal(n); out = np.zeros(n); y = 0
    for i in range(n):
        a = 0.03 + 0.45 * ((t[i] / d) if up else (1 - t[i] / d)) ** 2
        y += a * (nz[i] - y); out[i] = y
    out -= np.convolve(out, np.ones(24) / 24, "same")
    return out * np.sin(np.pi * t / d) ** 2 * 1.6
def bells(n_=6, d=1.4):   # guizos suaves (sininhos)
    n = int(SR * d); out = np.zeros(n)
    for k in range(n_):
        t0 = int(SR * (k * 0.045 + rng.uniform(0, 0.02))); m = n - t0; t = np.arange(m) / SR
        f = rng.uniform(2600, 4200)
        out[t0:] += (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.76 * t)) * np.exp(-t * rng.uniform(9, 16)) * 0.25
    return out
def chime(base=523.25):
    n = int(SR * 2.4); t = np.arange(n) / SR
    return sum(a * np.sin(2 * np.pi * base * r * t) * np.exp(-t * d) for r, a, d in
               [(1, .5, 1.5), (1.26, .38, 1.7), (1.5, .32, 1.9), (2, .22, 2.3), (3, .1, 3)]) * (1 - np.exp(-t * 300))
def shimmer():
    n = int(SR * 0.9); t = np.arange(n) / SR
    s = sum(a * np.sin(2 * np.pi * f * t + p) * np.exp(-t * (5 + 3 * k))
            for k, (f, a, p) in enumerate([(1568, 1, 0), (2093, .7, 1), (2637, .5, 2), (3136, .35, .5), (4186, .25, 1.4)]))
    return s * 0.28 * (1 - np.exp(-t * 400))
def thump():
    n = int(SR * 0.9); t = np.arange(n) / SR; f = 70 + 50 * np.exp(-t * 10)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5) * (1 - np.exp(-t * 250))
def typing(t0, n, step, v=0.11):
    for i in range(n): put(t0 + i * step + rng.uniform(-0.005, 0.005), M.tecla(rng), v)

# ---------------------------------------------------------------- HTML
def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;")
def letters(txt): return "".join(f'<span class="ch">{esc(c) if c != " " else "&nbsp;"}</span>' for c in txt)
def words(txt): return "".join(f"<span>{esc(c) if c != ' ' else '&nbsp;'}</span>" for c in txt)
js, h_ph, h_pc, h_lk = [], [], [], []
js.append(f"title(0, {SH[1]});")
put(0.05, chime(392.0), 0.32); put(0.1, bells(8), 0.30); put(0.0, thump(), 0.35)
for i in range(2): put(0.25 + i * 0.32, swish(0.3), 0.18); put(0.5 + i * 0.32, bells(3, 0.6), 0.16)
put(SH[1] - 0.45, swish(0.4, False), 0.2)

for pid, a, b, parts in PHRASES:
    lines, cur = [], []
    for txt, st in parts:
        if txt == "br": lines.append(cur); cur = []
        else: cur.append((txt, st))
    lines.append(cur)
    html = '<span class="dot"></span>' + "".join(
        '<span class="ln">' + "".join(f'<span class="{"s sm" if st == "sm" else st}">{letters(t)}</span>' for t, st in ln) + "</span>" for ln in lines)
    h_ph.append(f'<div id="{pid}" class="ph">{html}</div>')
    nch = sum(len(t.replace(" ", "")) for t, st in parts if t != "br")
    step = 0.038 if nch < 30 else 0.021
    js.append(f'phrase("#{pid}", {a:.3f}, {b:.3f}, {step});')
    put(a, bells(2, 0.5), 0.10); typing(a + 0.15, nch, step, 0.11 if step > 0.03 else 0.08)
for pid, f, a, b, x, y, w, hgt, rot, fr in PHOTOS:
    h_pc.append(f'<div id="{pid}" class="pc" style="left:{x}px;top:{y}px;width:{w}px;height:{hgt}px"><div class="im" style="background-image:url(assets/fotos/{f})"></div></div>')
    js.append(f'photo("#{pid}", {a:.3f}, {b:.3f}, {rot}, "{fr}");')
    put(a - 0.05, swish(0.45), 0.22); put(a + 0.35, shimmer(), 0.22); put(a + 0.3, bells(3, 0.7), 0.14)
    put(b - 0.35, swish(0.32, False), 0.10)
for k, t in enumerate(LEAK_AT):
    h_lk.append(f'<div id="lk{k}" class="leak"></div>')
    js.append(f'cut({t:.3f}, "drift", "#lk{k}");')
    put(t - 0.25, swish(0.5), 0.2)
for t in PUNCH_AT:
    js.append(f'cut({t:.3f}, "punch", null);'); put(t - 0.08, swish(0.25, False), 0.08)
FN = "Feliz Natal"
FB_TXT = [("a todas as famílias, um Natal de muita", "s"), ("br", ""), ("paz, amor, felicidade e bênçãos", "e")]
fb, cur = [], []
for t_, st in FB_TXT:
    if t_ == "br": fb.append("<br>")
    else: fb.append(f'<span class="{st}">{letters(t_)}</span>')
js.append(f"fim({END:.3f}, {DUR});")
put(END + 0.5, chime(523.25), 0.36); put(END + 0.55, bells(7), 0.25); put(END + 0.5, thump(), 0.25)
typing(END + 1.35, sum(len(t.replace(' ', '')) for t, s in FB_TXT if t != "br"), 0.026, 0.07)
put(END + 3.05, bells(3, 0.8), 0.14)

sfx = sfx[: int(SR * DUR)]; fade = int(SR * 1.0); sfx[-fade:] *= np.linspace(1, 0, fade)
os.makedirs(f"{HERE}/assets/sfx", exist_ok=True)
M.save_raw(f"{HERE}/assets/sfx/sfx.wav", sfx)

# música: Jingle Bells Calm, bem baixinha, fade-out com o preto
mus = f"{N}/mus/Jingle%20Bells%20Calm.mp3"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mus, "-t", str(DUR), "-af",
                f"afade=t=in:d=0.6,afade=t=out:st={DUR - 2.2}:d=2.2,loudnorm=I=-21:TP=-3:LRA=11", "-ar", "44100", "-ac", "2",
                f"{HERE}/assets/musica.wav"], check=True)

tpl = open(f"{SRCDIR}/natal.tpl").read()
out = (tpl.replace("{{DUR}}", str(DUR)).replace("{{VDUR}}", str(VDUR))
       .replace("{{T1}}", words("Campanha")).replace("{{T2}}", words("Natal")).replace("{{T3}}", words("sem")).replace("{{T4}}", words("Fome"))
       .replace("{{PHRASES}}", "\n".join(h_ph)).replace("{{PHOTOS}}", "\n".join(h_pc)).replace("{{LEAKS}}", "\n".join(h_lk))
       .replace("{{FN}}", words(FN)).replace("{{FB}}", "".join(fb)).replace("{{JS}}", "\n      ".join(js)))
open(f"{HERE}/index.html", "w").write(out)
print("ok DUR", DUR, "END", END)
