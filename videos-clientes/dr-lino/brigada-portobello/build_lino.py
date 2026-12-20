#!/usr/bin/env python3
"""Reels Dr. Lino — Brigada Portobello. Gera index.html + assets/sfx/sfx.wav.
uso: python3 build_lino.py words.json cortes.json <projdir>"""
import json, os, sys
import numpy as np
SRCDIR = os.path.dirname(os.path.abspath(__file__))
WORDS, CORTES, HERE = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, "/home/user/Design/reels")
import musica as M
SR = M.SR
C = json.load(open(CORTES)); SEGS = C["segs"]; VDUR = C["dur"]
DUR = 47.2
END = 43.85          # início do esmaecimento final
CUTS = [s["f"] for s in SEGS[1:]]

def F(t):  # tempo do vídeo bruto -> tempo final (None se cortado)
    for s in SEGS:
        if s["a"] - 0.05 <= t < s["b"] + 0.05:
            return round(s["f"] + max(0, t - s["a"]), 3)
    return None

FIX = {"Olá": "Olá,", "pessoal,": "pessoal!", "2027,": "2027,"}
EM = {"2026", "Brigada.", "diabetes,", "hipertensão,", "AVC,", "traumas,", "insetos,", "importante", "2027", "avançando",
      "cura", "tratamento", "prevenção", "saúde", "hotel,", "condomínio.", "feliz", "paz"}
raw = json.load(open(WORDS)); raw = raw.get("words", raw) if isinstance(raw, dict) else raw
words = []
for w in raw:
    st = max(w["start"], SEGS[0]["a"] + 0.08)
    s = F(st); e = F(min(w["end"], st + 0.9))
    if s is None: continue
    if e is None or e < s: e = s + 0.3
    t = w["text"].strip()
    words.append({"t": FIX.get(t, t), "s": s, "e": e, "em": t in EM})
GLUE = {("na", "Brigada."), ("feliz", "2027,"), ("de", "insetos,"), ("e", "paz"), ("muita", "saúde"), ("paz", "para"), ("para", "vocês.")}
chunks, cur = [], []
for i, w in enumerate(words):
    cur.append(w)
    nxt = words[i + 1] if i + 1 < len(words) else None
    txt = " ".join(x["t"] for x in cur)
    glue = nxt is not None and (w["t"], nxt["t"]) in GLUE
    if nxt is None or (not glue and (nxt["s"] - w["e"] > 0.45 or w["t"][-1] in ".!" or (w["t"][-1] == "," and len(cur) >= 3) or len(cur) >= 6 or len(txt) > 24)):
        chunks.append(cur); cur = []
caps = []
for k, c in enumerate(chunks):
    s = c[0]["s"]; e = chunks[k + 1][0]["s"] if k + 1 < len(chunks) else END + 0.3
    caps.append((s, min(e, c[-1]["e"] + 1.0, END + 0.3), c))

# ---------------------------------------------------------------- plano (tempos finais)
KW = [  # id, a, b, camada, linhas[(texto, estilo)], rise
    ("k1", 0.0, 4.75, "behind", [("2026|o ano do início", "row")], 0),
    ("d1", F(11.60), F(12.22), "front", [("DIABETES", "sans-m")], 0),
    ("d2", F(12.22), F(13.10), "front", [("hipertensão", "script-l")], 0),
    ("d3", F(15.08), F(15.80), "front", [("AVC", "sans-xl")], 0),
    ("d4", F(16.52), F(18.40), "front", [("traumas", "script-l")], 0),
    ("d5", F(20.12), F(22.08), "front", [("picadas de", "script-m"), ("INSETOS", "sans-m")], 0),
    ("k2", F(26.90), F(29.80), "behind", [("2027|avançando", "row")], 300),
    ("k3", F(32.50), F(34.40), "front", [("cura e", "script-m"), ("TRATAMENTO", "sans-m")], 0),
    ("k4", F(36.80), F(39.50), "behind", [("PREVENÇÃO", "sans-m"), ("é saúde", "script under")], 300),
    ("k5", F(45.50), 42.95, "behind", [("feliz|2027", "rowr")], 280),
    ("k6", 42.95, END + 0.25, "front", [("saúde e paz", "script-l")], 0),
]
BADGES = [("bp1", F(6.70), F(9.70)), ("bp2", F(39.70), F(44.30))]
CAR0, CAR1 = F(8.00), F(22.40)          # carrossel: "Foram atendidas" -> "diversos"
NCARD, CD = 4, 5.6
CARDS = [(CAR0 + i * (CAR1 - CAR0 - CD) / (NCARD - 1), "camp1" if i % 2 == 0 else "camp2") for i in range(NCARD)]

# ---------------------------------------------------------------- SFX
sfx = np.zeros(int(SR * (DUR + 2)))
rng = np.random.default_rng(11)
def put(t, x, v): M.add(sfx, int(t * SR), x * v)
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
    sw = swish(0.5, True); out = np.zeros(n); out[:len(sw)] += sw * 0.35
    return out + s * 0.28 * (1 - np.exp(-t * 400))
def tap():
    n = int(SR * 0.18); t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * 1180 * t) * 0.5 + np.sin(2 * np.pi * 2360 * t) * 0.2) * np.exp(-t * 38)
    k = M.tecla(rng); x[:len(k)] += k * 0.4
    return x
def pop():
    n = int(SR * 0.22); t = np.arange(n) / SR
    f = 380 + 900 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 22) * (1 - np.exp(-t * 900))
def boom():
    n = int(SR * 1.2); t = np.arange(n) / SR
    f = 55 + 40 * np.exp(-t * 8)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3.2) * (1 - np.exp(-t * 200))
def chime():
    n = int(SR * 2.2); t = np.arange(n) / SR
    return sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in
               [(523.25, .5, 1.6), (659.25, .4, 1.8), (783.99, .35, 2.0), (1046.5, .25, 2.4), (1567.98, .12, 3)]) * (1 - np.exp(-t * 300))
def typing(t0, n, step):
    for i in range(n): put(t0 + i * step + rng.uniform(-0.006, 0.006), M.tecla(rng), 0.15)

# ---------------------------------------------------------------- HTML
def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;")
def letters(txt): return "".join(f'<span class="ch">{esc(c) if c != " " else "&nbsp;"}</span>' for c in txt)
STY = {"sans-xl": ("sans", 176), "sans-m": ("sans", 124), "script under": ("script under", 104),
       "script-m": ("script", 96), "script-l": ("script", 150)}
TOP = 150   # topo do bloco das palavras (área livre acima da cabeça)
h_kw, js = [], []
for kid, a, b, layer, lines, rise in KW:
    def row(t, st):
        if st == "row":
            x, y = t.split("|")
            return f'<div class="kl"><span class="sans" style="font-size:150px">{letters(x)}</span><span class="script" style="font-size:96px;margin-left:18px">{letters(y)}</span></div>'
        if st == "rowr":
            x, y = t.split("|")
            return f'<div class="kl"><span class="script" style="font-size:110px;margin-right:16px">{letters(x)}</span><span class="sans" style="font-size:150px">{letters(y)}</span></div>'
        return f'<div class="kl {STY[st][0]}" style="font-size:{STY[st][1]}px">{letters(t)}</div>'
    rows = "".join(row(t, st) for t, st in lines)
    h_kw.append((layer, f'<div id="{kid}" class="kw" style="top:{TOP}px">{rows}</div>'))
    js.append(f'kw("#{kid}", {a}, {b}, "{layer}", {rise}, {1 if a == 0 else 0});')
    t = a + 0.05
    for i, (txt, st) in enumerate(lines):
        nch = len(txt.replace(" ", "").replace("|", ""))
        if a == 0: nch = len(txt.split("|")[1].replace(" ", ""))
        typing(t, nch, 0.034)
        t += 0.1 + nch * 0.034
    if kid.startswith("d"): put(a, pop(), 0.30)
    if kid in ("k2", "k5"): put(a, shimmer(), 0.40); put(a + 0.05, boom(), 0.32)
    if kid == "k4": put(a, boom(), 0.35)
    if b < END: put(b - 0.28, swish(0.3, False), 0.10)
put(0.15, shimmer(), 0.35); put(0.1, boom(), 0.3)

h_badge = []
for bid, a, b in BADGES:
    h_badge.append(f'<div id="{bid}" class="badge" style="top:{TOP + 15}px"><div class="bimg"></div></div>')
    js.append(f'badge("#{bid}", {a}, {b}, 0, 330);')
    put(a, swish(0.45), 0.3); put(a + 0.45, shimmer(), 0.38); put(a + 0.5, tap(), 0.2)
    put(b - 0.35, swish(0.32, False), 0.14)

h_car = []
for i, (t0, img) in enumerate(CARDS):
    h_car.append(f'<div id="cc{i}" class="cc"><div class="cimg" style="background-image:url(assets/fotos/{img}.png)"></div></div>')
    js.append(f'card("#cc{i}", {round(t0, 3)}, {CD});')
    put(t0 + 0.3, swish(0.7), 0.26); put(t0 + CD / 2 - 0.1, swish(0.5, False), 0.14)

js.append(f'pill({F(1.40)}, {F(6.4)});'); put(F(1.40), tap(), 0.25); typing(F(1.40) + 0.1, 7, 0.03)

import unicodedata
def norm(x): return unicodedata.normalize("NFKD", x.lower().strip(",.!?")).encode("ascii", "ignore").decode()
KWTOK = [(a - 0.6, b + 0.3, {norm(t) for txt, _ in lines for t in txt.replace("|", " ").split()} - {"de", "e", "o", "do", "e", "na"}) for _, a, b, _, lines, _ in KW]
def em_destaque(w):
    return any(a <= w["s"] <= b and norm(w["t"]) in toks for a, b, toks in KWTOK)
removidas = []
caps2 = []
STOP = {"o", "a", "de", "do", "da", "das", "dos", "e", "no", "na", "um", "com", "foi", "que", "para", "muita"}
for s0, e0, c in caps:
    rm = [em_destaque(w) for w in c]
    for _ in range(2):   # conectivos colados numa palavra em destaque também saem
        rm = [r or (norm(w["t"]) in STOP and ((i > 0 and rm[i - 1]) or (i + 1 < len(c) and rm[i + 1]))) for i, (w, r) in enumerate(zip(c, rm))]
    c2 = [w for w, r in zip(c, rm) if not r]
    while len(c2) > 1 and norm(c2[-1]["t"]) in STOP and c2[-1]["t"][-1] not in ",.!":
        c2.pop()   # não termina a linha num conectivo solto ("sucesso na")
    removidas += [w["t"] for w, r in zip(c, rm) if r]
    if any(norm(w["t"]) not in STOP for w in c2) and (len(c2) >= 2 or not any(rm)):
        caps2.append((c2[0]["s"], e0, c2))
caps = caps2
print("fora da legenda (já em destaque):", removidas)
h_cap = []
for k, (s, e, c) in enumerate(caps):
    ws = " ".join(f'<span class="cw{" em" if w["em"] else ""}" data-s="{w["s"]}">{esc(w["t"])}</span>' for w in c)
    h_cap.append(f'<div class="cap" id="c{k}" data-s="{s}" data-e="{round(e, 3)}">{ws}</div>')

# escurece o céu atrás das palavras do topo
iv = []
for _, a, b, *_ in KW + [(x[0], x[1], x[2]) for x in BADGES]:
    pass
spans = sorted([(a, b) for _, a, b, *_ in KW] + [(a, b) for _, a, b in BADGES])
for a, b in spans:
    if iv and a - iv[-1][1] < 0.5: iv[-1][1] = max(iv[-1][1], b)
    else: iv.append([a, b])
for a, b in iv:
    if a < END: js.append(f'dim({max(a, 0.0)}, {min(b, END + 0.3)});')

js.append(f'cam({json.dumps(CUTS)}, {VDUR});')
for c in CUTS: put(c - 0.06, swish(0.22, False), 0.06)   # whoosh macio no corte (sem "tic")
js.append(f'fim({END}, {DUR});')
put(END + 0.45, chime(), 0.42); put(END + 0.5, shimmer(), 0.3); put(END + 0.42, boom(), 0.25)

sfx = sfx[: int(SR * DUR)]
fade = int(SR * 0.6); sfx[-fade:] *= np.linspace(1, 0, fade)
M.save_raw(os.path.join(HERE, "assets/sfx/sfx.wav"), sfx)

grade = open(os.path.join(SRCDIR, "grade.attr")).read().strip()
tpl = open(os.path.join(SRCDIR, "lino.tpl")).read()
out = (tpl.replace("{{GRADE}}", grade).replace("{{DUR}}", str(DUR)).replace("{{VDUR}}", str(VDUR))
       .replace("{{CAROUSEL}}", "\n".join(h_car)).replace("{{BADGES}}", "\n".join(h_badge))
       .replace("{{KW_BEHIND}}", "\n".join(x for l, x in h_kw if l == "behind"))
       .replace("{{KW_FRONT}}", "\n".join(x for l, x in h_kw if l == "front"))
       .replace("{{CAPS}}", "\n".join(h_cap)).replace("{{JS}}", "\n      ".join(js)))
open(os.path.join(HERE, "index.html"), "w").write(out)
print("ok", len(caps), "legendas;", [(k[0], k[1], k[2]) for k in KW], BADGES, [round(c[0], 2) for c in CARDS])
