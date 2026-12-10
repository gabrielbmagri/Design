#!/usr/bin/env python3
"""Gera index.html (HyperFrames) + assets/sfx/sfx.wav a partir de um único plano.
Reels Yuri — "demandas atendidas" (rua, antes/depois em cards de vidro 3D)."""
import json, os, sys, wave
import numpy as np

HERE = sys.argv[2]  # pasta do projeto HyperFrames
SRCDIR = os.path.dirname(os.path.abspath(__file__))
WORDS = sys.argv[1]  # words.json (tempo do áudio sincronizado, começa no vídeo bruto)
sys.path.insert(0, "/home/user/Design/reels")
import musica as M

SR = M.SR
SRC0 = 1.5          # início do trecho usado (s no vídeo bruto)
CUT_A, CUT_B = 7.62, 9.38   # corte do "éééé" (tempo relativo ao SRC0)
SHIFT = CUT_B - CUT_A
DUR = 52.64

def F(t):  # tempo relativo ao SRC0 -> tempo final
    return t if t < CUT_A else t - SHIFT

FIX = {"Fala": "Fala,", "Intúlio": "entulho", "Intúlios": "entulhos", "Pasteu,": "Pasteur,",
       "Filippinho": "Felipinho", "Raves": "Ravis", "aí": "aí"}

# ---------------------------------------------------------------- legendas
raw = json.load(open(WORDS))
raw = raw.get("words", raw) if isinstance(raw, dict) else raw
words = []
for w in raw:
    s, e = w["start"] - SRC0, w["end"] - SRC0
    if CUT_A <= s < CUT_B:
        continue
    words.append({"t": FIX.get(w["text"].strip(), w["text"].strip()), "s": round(F(s), 3), "e": round(F(min(e, s + 0.9)), 3)})
GLUE = {("Dudu", "Reina"), ("Carlos", "Chagas"), ("Felipinho", "Ravis"), ("Bairro", "da"), ("da", "Luz"), ("72", "horas"),
        ("Senador", "Pompeu"), ("Afrânio", "Peixoto"), ("Dom", "Pedro"), ("Pedro", "II"), ("Rua", "Pasteur"), ("de", "entulho"), ("de", "72")}
for w in words:
    if w["t"] == "demandas" and w["s"] < 8:
        w["t"] = "demandas,"
chunks, cur = [], []
for i, w in enumerate(words):
    cur.append(w)
    nxt = words[i + 1] if i + 1 < len(words) else None
    txt = " ".join(x["t"] for x in cur)
    glue = nxt is not None and (w["t"], nxt["t"].strip(",.")) in GLUE
    brk_e = nxt is not None and nxt["t"] in ("e", "então") and len(cur) >= 2
    if nxt is None or (not glue and (nxt["s"] - w["e"] > 0.3 or w["t"][-1] in ",." or len(cur) >= 4 or len(txt) > 20 or brk_e)):
        chunks.append(cur); cur = []
caps = []
for k, c in enumerate(chunks):
    s = c[0]["s"]; e = chunks[k + 1][0]["s"] if k + 1 < len(chunks) else DUR - 0.5
    e = min(e, c[-1]["e"] + 0.7)
    caps.append((s, e, c))

# ---------------------------------------------------------------- plano visual
KW = [  # (id, inicio, fim, camada, linhas[(texto, estilo)])
    ("k1", 4.75, 7.25, "behind", [("BAIRRO", "sans"), ("da Luz", "script under")]),
    ("k2", 10.15, 12.25, "front", [("retirada de", "script-s"), ("ENTULHO", "sans-f")]),
    ("k3", 22.55, 24.95, "behind", [("em menos de|72|horas", "row3")]),
    ("k4", 24.95, 27.15, "front", [("pedido", "script-f"), ("ATENDIDO", "sans-f")]),
    ("k5", 45.95, 48.6, "front", [("DEMANDAS", "sans-f"), ("atendidas", "script under-f")]),
    ("k6", 50.85, DUR, "behind", [("muito", "script-s"), ("TRABALHO", "sans")]),
]
PILLS = [  # (inicio, fim, nome, papel)
    (12.45, 13.5, "Rua Carlos Chagas", ""), (13.5, 14.95, "Rua Senador Pompeu", ""),
    (14.95, 16.68, "Rua Afrânio Peixoto", ""), (16.68, 17.48, "Rua Pasteur", ""), (17.48, 18.85, "Rua Dom Pedro II", ""),
    (34.25, 35.9, "Dudu Reina", "prefeito"), (35.9, 39.3, "Felipinho Ravis", "deputado estadual"),
    (40.05, 44.6, "João & Gabriel", "gabinete do prefeito"),
]
L = dict(x=58, y=430, ry=24)     # card à esquerda
R = dict(x=552, y=430, ry=-24)   # card à direita
BEFORE = [(12.3 + 1.0 * i, i + 1, L if i % 2 == 0 else R) for i in range(6)]
REVEAL = [(27.2 + 3.1 * k, k + 1, [R, L, R, L, R, L][k], ["side", "bottom", "head", "side", "bottom", "head"][k]) for k in range(6)]

# ---------------------------------------------------------------- SFX (uma trilha só)
sfx = np.zeros(int(SR * (DUR + 1)))
rng = np.random.default_rng(7)

def put(t, x, v):
    M.add(sfx, int(t * SR), x * v)

def swish(d=0.42, up=True):
    n = int(SR * d); t = np.arange(n) / SR
    nz = rng.standard_normal(n); out = np.zeros(n); y = 0
    for i in range(n):
        a = 0.03 + 0.45 * ((t[i] / d) if up else (1 - t[i] / d)) ** 2
        y += a * (nz[i] - y); out[i] = y
    out -= np.convolve(out, np.ones(24) / 24, "same")
    return out * np.sin(np.pi * t / d) ** 2 * 1.6

def shimmer():
    n = int(SR * 0.9); t = np.arange(n) / SR
    s = sum(a * np.sin(2 * np.pi * f * t + p) * np.exp(-t * (5 + 3 * k))
            for k, (f, a, p) in enumerate([(1568, 1, 0), (2093, .7, 1), (2637, .5, 2), (3136, .35, .5), (4186, .25, 1.4)]))
    sweep = swish(0.5, True)
    out = np.zeros(n); out[:len(sweep)] += sweep * 0.35
    return out + s * 0.28 * (1 - np.exp(-t * 400))

def tap():  # toque de vidro/iOS
    n = int(SR * 0.18); t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * 1180 * t) * 0.5 + np.sin(2 * np.pi * 2360 * t) * 0.2) * np.exp(-t * 38)
    k = M.tecla(rng); x[:len(k)] += k * 0.4
    return x

def boom():
    n = int(SR * 1.2); t = np.arange(n) / SR
    f = 55 + 40 * np.exp(-t * 8)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3.2) * (1 - np.exp(-t * 200))

def typing(t0, n, step):
    for i in range(n):
        put(t0 + i * step + rng.uniform(-0.006, 0.006), M.tecla(rng), 0.16)

# ---------------------------------------------------------------- HTML
def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")

def letters(txt):
    return "".join(f'<span class="ch">{esc(c) if c != " " else "&nbsp;"}</span>' for c in txt)

h_kw, js = [], []
STY = {"sans": ("sans", 132), "huge": ("sans huge", 330), "script": ("script", 132), "script-s": ("script", 84),
       "script under": ("script under", 124), "script-over": ("script over", 150),
       "sans-f": ("sans", 118), "script-f": ("script", 112), "script under-f": ("script under", 108)}
for kid, a, b, layer, lines in KW:
    rows = []
    for j, (txt, st) in enumerate(lines):
        if st == "row3":
            a1, b1, c1 = txt.split("|")
            rows.append(f'<div class="kl huge" style="margin-top:26px"><span class="script" style="font-size:86px;margin-right:16px">{letters(a1)}</span>'
                        f'<span class="sans" style="font-size:206px">{letters(b1)}</span>'
                        f'<span class="script" style="font-size:124px;margin-left:14px">{letters(c1)}</span></div>')
            continue
        if st == "combo":
            a1, b1 = txt.split("|")
            rows.append(f'<div class="kl huge"><span class="sans" style="font-size:236px">{letters(a1)}</span>'
                        f'<span class="script" style="font-size:150px;margin-left:18px">{letters(b1)}</span></div>')
            continue
        cls, fs = STY[st]
        rows.append(f'<div class="kl {cls}" style="font-size:{fs}px">{letters(txt)}</div>')
    h_kw.append((layer, f'<div id="{kid}" class="kw kw-{layer}" data-layout-allow-overlap>{"".join(rows)}</div>'))
    js.append(f'kw("#{kid}", {a}, {b}, "{layer}");')
    t = a + (0.05 if layer == "front" else 0.12)
    for txt, st in lines:
        nchar = len(txt.replace(" ", "").replace("|", ""))
        step = 0.035 if st not in ("huge", "combo", "row3") else 0.05
        typing(t, nchar, step); t += 0.12 + len(txt) * 0.035
    if kid == "k3":
        put(F(25.10) - 0.02, boom(), 0.5)
    put(b - 0.28, swish(0.3, False), 0.12)

h_pill = []
for i, (a, b, nome, papel) in enumerate(PILLS):
    role = f'<span class="role">{esc(papel)}</span>' if papel else ""
    pin = '<span class="pin"></span>' if not papel else '<span class="dot"></span>'
    h_pill.append(f'<div id="p{i}" class="pill">{pin}<span class="nm">{letters(nome)}</span>{role}</div>')
    js.append(f'pill("#p{i}", {a}, {b}, {1 if (i == 0 or i == 5) else 0}, {1 if (i == 4 or i == 7) else 0});')
    put(a, tap(), 0.22)
    typing(a + 0.08, len(nome.replace(" ", "")), 0.028)

def card(cid, i, pose, after=True):
    af = f'<img class="ph af" src="assets/fotos/p{i}d.jpg"><div class="edge"></div><div class="lab ld">DEPOIS</div>' if after else ""
    return (f'<div id="{cid}" class="card" style="left:{pose["x"]}px;top:{pose["y"]}px">'
            f'<img class="ph bf" src="assets/fotos/p{i}a.jpg">{af}<div class="sheen"></div>'
            f'<div class="lab la">ANTES</div></div>')

h_cards = [card("hc", 1, L)]
js.append('hook();'); put(0.55, shimmer(), 0.45); put(1.72, swish(0.4, False), 0.3)
for t, i, pose in BEFORE:
    h_cards.append(card(f"b{i}", i, pose, after=False))
    js.append(f'before("#b{i}", {t}, {pose["ry"]}, {i});')
    put(t - 0.08, swish(0.38), 0.32)
put(18.9 - 0.05, swish(0.5, False), 0.34)
for t, i, pose, kind in REVEAL:
    h_cards.append(card(f"r{i}", i, pose))
    js.append(f'reveal("#r{i}", {t}, {pose["ry"]}, "{kind}");')
    put(t - 0.05, swish(0.42), 0.3)
    put(t + 1.0, shimmer(), 0.42)
    put(t + 2.78, swish(0.34, False), 0.16)
# leque final (6 "depois" atrás da cabeça)
fan = "".join(f'<div class="mini" id="m{i}"><img src="assets/fotos/p{i}d.jpg"></div>' for i in range(1, 7))
js.append('fan(45.9, 48.55);')
for i in range(6):
    put(45.95 + 0.09 * i, tap(), 0.12)

# legendas
h_cap = []
for k, (s, e, c) in enumerate(caps):
    ws = "".join(f'<span class="cw" data-s="{w["s"]}">{esc(w["t"])}</span> ' for w in c)
    h_cap.append(f'<div class="cap" id="c{k}" data-s="{s}" data-e="{e}"><span class="cb">{ws.strip()}</span></div>')

# escurece o céu atrás das palavras (intervalos fundidos)
iv = []
for _, a, b, _, _ in KW:
    if iv and a - iv[-1][1] < 0.3: iv[-1][1] = b
    else: iv.append([a, b])
for a, b in iv:
    js.append(f'dim({a}, {b});')
# zoom de câmera: corte (jump cut com soco), 72h (soco), empurrões lentos
js.append(f'cam({DUR});')

M.save_raw(os.path.join(HERE, "assets/sfx/sfx.wav"), sfx[: int(SR * DUR)])

behind = "\n".join(x for l, x in h_kw if l == "behind")
front = "\n".join(x for l, x in h_kw if l == "front")
tpl = open(os.path.join(SRCDIR, "template.tpl")).read()
out = (tpl.replace("{{DUR}}", str(DUR)).replace("{{CUTA}}", str(CUT_A)).replace("{{MS2}}", str(round(SRC0 + CUT_B - SRC0, 3)))
       .replace("{{B_MS}}", str(CUT_B)).replace("{{B_DUR}}", str(round(DUR - CUT_A, 3)))
       .replace("{{CARDS}}", "\n".join(h_cards)).replace("{{FAN}}", fan)
       .replace("{{KW_BEHIND}}", behind).replace("{{KW_FRONT}}", front)
       .replace("{{PILLS}}", "\n".join(h_pill)).replace("{{CAPS}}", "\n".join(h_cap))
       .replace("{{JS}}", "\n      ".join(js)))
open(os.path.join(HERE, "index.html"), "w").write(out)
print("ok", len(caps), "legendas,", len(js), "ações")
