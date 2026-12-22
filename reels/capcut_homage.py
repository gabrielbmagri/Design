#!/usr/bin/env python3
"""Recria o modelo do CapCut "Homage X No Batidão" (21,7 s) com o material do cliente.

Uso:  python3 capcut_homage.py config.json

A linha do tempo segue EXATAMENTE os cortes do modelo original (medidos quadro a quadro na
prévia), para a música original encaixar quando ele inserir o áudio no app (começando do 0).
Sai SEM áudio.

config.json:
  quadros: {"a": "pasta/com/00001.jpg...", ...}   (30 fps, 1296x2304 = 1,2x a tela)
  fotos:   {"p1": ["foto.jpg", cx, cy], ...}        (cx, cy = centro do assunto, 0..1)
  planos:  {"S1": ["d", ini, vel, z0, z1], ...}     (fonte, início na fonte, velocidade, zoom)
  saida, grade (filtro ffmpeg de cor)

Efeitos do modelo: abertura preta com revelação em faixa que desce (com flash a cada batida),
transição de chicote (desfoque de movimento) nos cortes de 4 tempos, telas divididas com
blocos deslizando, glitch de listras horizontais, rabiscos de luz com faíscas em volta do
assunto, flashes brancos com glitch, cortes secos a cada tempo no final e esmaecer para cinza
e preto.
"""
import json, os, subprocess, sys
import cv2
import numpy as np

W, H, FPS, DUR = 1080, 1920, 30, 21.7
cfg = json.load(open(sys.argv[1]))
os.chdir(os.path.dirname(os.path.abspath(sys.argv[1])))
rng = np.random.default_rng(7)


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


# ------------------------------------------------------------ fontes
QD = {k: (d, len(os.listdir(d))) for k, d in cfg["quadros"].items()}
FOTOS = {}
for k, (f, cx, cy) in cfg["fotos"].items():
    im = cv2.imread(f)
    h, w = im.shape[:2]
    sc = max(W * 1.2 / w, H * 1.2 / h)
    im = cv2.resize(im, (int(w * sc), int(h * sc)), interpolation=cv2.INTER_AREA)
    h, w = im.shape[:2]
    x0 = int(np.clip(cx * w - W * 0.6, 0, w - W * 1.2)); y0 = int(np.clip(cy * h - H * 0.6, 0, h - H * 1.2))
    FOTOS[k] = im[y0:y0 + int(H * 1.2), x0:x0 + int(W * 1.2)]
_cache = {}


def src(name, t):
    if name in FOTOS:
        return FOTOS[name]
    d, n = QD[name]
    i = int(np.clip(round(t * FPS), 0, n - 1)) + 1
    k = (name, i)
    if k not in _cache:
        if len(_cache) > 60:
            _cache.clear()
        _cache[k] = cv2.imread(f"{d}/{i:05d}.jpg")
    return _cache[k]


def warp(img, scale, dx=0.0, dy=0.0, ang=0.0, w=W, h=H):
    ih, iw = img.shape[:2]
    M = cv2.getRotationMatrix2D((iw / 2, ih / 2), ang, scale * max(w / iw, h / ih) * 1.2)
    M[0, 2] += dx + (w - iw) / 2
    M[1, 2] += dy + (h - ih) / 2
    return cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


P = cfg["planos"]

# ------------------------------------------------------------ recorte da pessoa (MediaPipe)
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision
SEG = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=BaseOptions(model_asset_path=cfg.get("modelo_seg", "models/selfie_multiclass.tflite")),
    output_confidence_masks=True))
_mcache = {}


def matte(img, key=None):
    """máscara 0..1 só da silhueta principal (maior região, sem buracos), borda suave."""
    if key is not None and key in _mcache:
        return _mcache[key]
    h, w = img.shape[:2]
    small = cv2.cvtColor(cv2.resize(np.clip(img, 0, 255).astype(np.uint8), (540, 960)), cv2.COLOR_BGR2RGB)
    r = SEG.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(small)))
    conf = 1 - np.clip(np.squeeze(r.confidence_masks[0].numpy_view()), 0, 1)
    conf = cv2.resize(conf.astype(np.float32), (540, 960))
    b = (conf > 0.5).astype(np.uint8) * 255
    cs, _ = cv2.findContours(b, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    keep = np.zeros_like(b)
    if cs:
        cv2.drawContours(keep, [max(cs, key=cv2.contourArea)], -1, 255, -1)
    m = np.minimum(conf * 1.6, 1.0) * (cv2.dilate(keep, np.ones((9, 9), np.uint8)) / 255.0)
    m = np.maximum(m, keep / 255.0 * 0.0)
    m = cv2.GaussianBlur(cv2.resize(m.astype(np.float32), (w, h)), (0, 0), 2.0)
    m = np.clip((m - 0.35) / 0.4, 0, 1)
    if key is not None:
        _mcache[key] = m
    return m


def shot(key, lt, seg=2.0, w=W, h=H, extra=1.0):
    s, ini, vel, z0, z1 = P[key][:5]
    dx, dy = (P[key][5:7] + [0, 0])[:2] if len(P[key]) > 5 else (0, 0)
    z = z0 + (z1 - z0) * min(lt / max(seg, 0.1), 1.0)
    return warp(src(s, ini + lt * vel), z * extra, dx, dy, w=w, h=h).astype(np.float32)


def sticker(canvas, key, lt, cx, cy, scale, appear, t, frm):
    """pessoa recortada (sem fundo) entrando deslizando, por cima de tudo."""
    q = ease((t - appear) / 0.25)
    if q <= 0:
        return
    s = P[key][0]
    im = shot(key, lt)
    m = matte(im, key=key if s in FOTOS else None)
    w, h = int(W * scale), int(H * scale)
    im = cv2.resize(im, (w, h)); m = cv2.resize(m, (w, h))
    off = {"left": (-(1 - q) * W, 0), "right": ((1 - q) * W, 0), "bottom": (0, (1 - q) * H), "top": (0, -(1 - q) * H)}[frm]
    x = int(cx * W - w / 2 + off[0]); y = int(cy * H - h / 2 + off[1])
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0:
        return
    mm = m[y0 - y:y1 - y, x0 - x:x1 - x][..., None]
    # sombra suave para descolar do fundo
    sh = cv2.GaussianBlur(mm[..., 0], (0, 0), 14)[..., None] * 0.45
    canvas[y0:y1, x0:x1] *= 1 - sh
    canvas[y0:y1, x0:x1] = canvas[y0:y1, x0:x1] * (1 - mm) + im[y0 - y:y1 - y, x0 - x:x1 - x] * mm


# ------------------------------------------------------------ efeitos
def motion_blur(img, amt, vertical=False):
    k = int(amt)
    if k < 3:
        return img
    small = cv2.resize(img, (W // 3, H // 3))
    kk = max(3, k // 3)
    small = cv2.blur(small, (1, kk) if vertical else (kk, 1))
    return cv2.resize(small, (W, H))


def streaks(img, power, seed):
    """glitch de listras horizontais esticadas (como no modelo, 11,2 s)."""
    r = np.random.default_rng(seed)
    out = img.copy()
    for _ in range(int(14 * power) + 2):
        y = int(r.uniform(0, H)); hh = int(r.uniform(8, 90))
        band = out[y:y + hh]
        if band.size == 0:
            continue
        sm = cv2.blur(band, (int(r.uniform(150, 600)), 1))
        sm = np.roll(sm, int(r.uniform(-200, 200)), axis=1)
        out[y:y + hh] = sm * (1 + 0.6 * power) + 40 * power
    return out


SCR = {}


def scribbles(t, t0, t1, cx, cy, rad, seed, part=None):
    """rabiscos de luz branca com faíscas, desenhados em volta do assunto."""
    key = seed
    if key not in SCR:
        r = np.random.default_rng(seed)
        curves = []
        for k in range(9):
            a0 = r.uniform(0, 2 * np.pi)
            pts = []
            for j in range(7):
                a = a0 + j * r.uniform(0.5, 1.1) * (1 if k % 2 else -1)
                rr = rad * r.uniform(0.55, 1.35)
                pts.append((cx + np.cos(a) * rr, cy + np.sin(a) * rr * 1.25))
            pts = np.array(pts)
            # Catmull-Rom
            dense = []
            for i in range(len(pts) - 3):
                p0, p1, p2, p3 = pts[i:i + 4]
                for u in np.linspace(0, 1, 30, endpoint=False):
                    dense.append(0.5 * ((2 * p1) + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u
                                        + (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3))
            curves.append((np.array(dense), r.uniform(0, 0.12), r.uniform(1.5, 3.2)))
        sparks = [(r.uniform(cx - rad * 1.3, cx + rad * 1.3), r.uniform(cy - rad * 1.5, cy + rad * 1.5),
                   r.uniform(0, 0.3), r.uniform(6, 18)) for _ in range(14)]
        SCR[key] = (curves, sparks)
    curves, sparks = SCR[key]
    q = (t - t0) / (t1 - t0)
    if q < 0 or q > 1:
        return None
    s = 2
    cv_ = np.zeros((H // s, W // s), np.float32)
    for ci, (pts, off, th) in enumerate(curves):
        if part is not None and ci % 2 != part:
            continue
        u = np.clip((q - off) / 0.55, 0, 1)
        tail = np.clip((q - off - 0.3) / 0.6, 0, 1)
        n = len(pts)
        a, b = int(tail * n), int(ease(u) * n)
        if b - a > 2:
            cv2.polylines(cv_, [(pts[a:b] / s).astype(np.int32)], False, 1.0, max(1, int(th / s + 0.5)), cv2.LINE_AA)
    for x, y, off, sz in (sparks if part != 0 else []):
        v = np.clip(1 - abs(q - off - 0.25) / 0.25, 0, 1)
        if v > 0:
            cv2.circle(cv_, (int(x / s), int(y / s)), max(1, int(sz * v / s)), float(v), -1, cv2.LINE_AA)
            cv2.line(cv_, (int((x - sz * 3 * v) / s), int(y / s)), (int((x + sz * 3 * v) / s), int(y / s)), float(v), 1, cv2.LINE_AA)
            cv2.line(cv_, (int(x / s), int((y - sz * 3 * v) / s)), (int(x / s), int((y + sz * 3 * v) / s)), float(v), 1, cv2.LINE_AA)
    glow = cv2.GaussianBlur(cv_, (0, 0), 6) * 2.2 + cv2.GaussianBlur(cv_, (0, 0), 2) * 1.2 + cv_
    fade = min(1.0, (1 - q) / 0.25)
    return cv2.resize(glow, (W, H)) * fade


def flash(t, at, dur=0.22, peak=1.0):
    d = t - at
    if -0.06 < d < dur:
        return peak * (1 - max(d, 0) / dur) if d >= 0 else peak * (1 + d / 0.06)
    return 0.0


def tile(canvas, key, lt, rect, appear, t, frm="top", border=6):
    """bloco de tela dividida deslizando para dentro."""
    x, y, w, h = [int(v) for v in rect]
    q = ease((t - appear) / 0.22)
    if q <= 0:
        return
    s, ini, vel, z0, z1 = P[key]
    im = warp(src(s, ini + lt * vel), z0, w=w, h=h).astype(np.float32)
    off = {"top": (0, -(1 - q) * (y + h)), "left": (-(1 - q) * (x + w), 0),
           "bottom": (0, (1 - q) * (H - y)), "right": ((1 - q) * (W - x), 0)}[frm]
    xx, yy = int(x + off[0]), int(y + off[1])
    x0, y0, x1, y1 = max(xx, 0), max(yy, 0), min(xx + w, W), min(yy + h, H)
    if x1 <= x0 or y1 <= y0:
        return
    canvas[y0:y1, x0:x1] = 18  # fresta escura entre blocos
    ix0, iy0 = x0 - xx, y0 - yy
    canvas[y0 + border // 2:y1 - border // 2, x0 + border // 2:x1 - border // 2] = \
        im[iy0 + border // 2:iy0 + (y1 - y0) - border // 2, ix0 + border // 2:ix0 + (x1 - x0) - border // 2]


# ------------------------------------------------------------ linha do tempo (cortes do modelo)
T = cfg["linha"]  # lista [t0, t1, plano]
WHIPS = cfg.get("chicotes", [4.00, 6.00, 8.07, 10.10])
REVEAL = [(0.37, 0.10), (0.87, 0.22), (1.40, 0.36), (1.90, 0.50), (2.40, 0.62), (2.90, 0.75), (3.17, 0.88), (3.43, 1.0)]
FLASHES = cfg.get("flashes", [14.17, 16.23, 18.27])
SCRIBBLE = cfg.get("rabiscos", [])  # [t0, t1, cx, cy, raio]
TILES = cfg.get("blocos", [])       # [plano, x, y, w, h, entra, sai, de_onde]


def seg_at(t):
    for i, (a, b, k) in enumerate(T):
        if a <= t < b:
            return i, a, b, k
    a, b, k = T[-1]
    return len(T) - 1, a, b, k


enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                        "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "15", "-preset", "fast",
                        "-pix_fmt", "yuv420p", "homage_mudo.mp4"], stdin=subprocess.PIPE)
nfr = int(round(DUR * FPS))
for n in range(nfr):
    t = n / FPS
    i, a, b, k = seg_at(t)
    if k == "preto":
        fr = np.zeros((H, W, 3), np.float32)
    elif k == "fim":
        # esmaece: cinza claro -> preto (como no modelo)
        q = (t - a) / (b - a)
        prev = shot(T[i - 1][2], t - T[i - 1][0], T[i - 1][1] - T[i - 1][0])
        g = np.linspace(1.0, 0.75, H, dtype=np.float32)[:, None, None]
        gray = np.full((H, W, 3), 205, np.float32) * g
        if q < 0.08:
            fr = prev * (1 - q / 0.08) + gray * (q / 0.08)
        else:
            fr = gray * max(0.0, 1 - (q - 0.08) / 0.85) ** 1.6
    else:
        fr = shot(k, t - a, b - a)
        # chicote: desfoque de movimento crescendo no fim do plano e sumindo no começo do próximo
        for wt in WHIPS:
            d = t - wt
            if -0.14 < d < 0.16:
                amt = (1 - abs(d) / (0.14 if d < 0 else 0.16)) ** 1.5 * 260
                fr = motion_blur(fr, amt, vertical=(wt == WHIPS[-1]))
        # abertura: revelação em faixa que desce
        if t < 3.45:
            prev_y, frac = 0.0, 0.0
            for j, (rt, rf) in enumerate(REVEAL):
                if t >= rt:
                    prev_y = REVEAL[j - 1][1] if j else 0.0
                    frac = prev_y + (rf - prev_y) * ease((t - rt) / 0.16)
            yy = int(frac * H)
            fl = max(flash(t, rt_, 0.25, 0.75) for rt_, _ in REVEAL)
            fr[:yy] = fr[:yy] + (255 - fr[:yy]) * fl * np.linspace(1, 0.3, max(yy, 1))[:, None, None]
            if 0 < yy < H:
                edge = np.exp(-((np.arange(H) - yy) / 6.0) ** 2)[:, None, None] * 140
                fr = fr + edge * (np.arange(H)[:, None, None] <= yy + 12)
            fr[yy:] = 0
        base = fr.copy()
        # telas divididas
        for tk, x, y, w, h, t_in, t_out, frm in TILES:
            if t_in <= t < t_out:
                tile(fr, tk, t - t_in, (x * W, y * H, w * W, h * H), t_in, t, frm)
        # pessoa recortada por cima dos blocos (salta para fora da grade, como o carro no modelo)
        for r0, r1 in cfg.get("recorte", []):
            if r0 <= t < r1:
                m = matte(base)[..., None]
                sh = cv2.GaussianBlur(m[..., 0], (0, 0), 16)[..., None] * 0.4
                fr = fr * (1 - sh * (1 - m)) * (1 - m) + base * m
        for sk, cx, cy, sc_, t_in, t_out, frm in cfg.get("adesivos", []):
            if t_in <= t < t_out:
                sticker(fr, sk, t - t_in, cx, cy, sc_, t_in, t, frm)
        # IMPACTO: o recorte do PRÓXIMO plano vem flutuando (de baixo ou do lado), acelera,
        # bate no recorte que está na tela e toma o lugar dele no corte (com tremor)
        for tc, nk, frm, t_st in cfg.get("impactos", []):
            if t_st <= t < tc:
                u = (t - t_st) / (tc - t_st)
                key_ = "imp_" + nk
                if key_ not in _mcache:
                    im0 = shot(nk, 0.0)
                    _mcache[key_] = (im0, matte(im0))
                im0, m0 = _mcache[key_]
                g = u ** 2.6                                  # flutua devagar e acelera no fim
                sc_ = 0.40 + 0.60 * g
                sx, sy = {"bottom": (0.0, 0.62), "left": (-0.62, 0.32), "right": (0.62, 0.32),
                          "bottomleft": (-0.38, 0.55), "bottomright": (0.38, 0.55)}[frm]
                bob = np.sin(u * np.pi * 2.2) * 0.012 * (1 - g)
                ox, oy = sx * W * (1 - g), (sy * (1 - g) + bob) * H
                w_, h_ = int(W * sc_), int(H * sc_)
                imr = cv2.resize(im0, (w_, h_)); mr = cv2.resize(m0, (w_, h_))
                if u > 0.82:  # rastro de velocidade no final do voo
                    k_ = int(40 * (u - 0.82) / 0.18) * 2 + 1
                    imr = cv2.blur(imr, (1, k_) if frm == "bottom" else (k_, 1))
                    mr = cv2.blur(mr, (1, k_) if frm == "bottom" else (k_, 1))
                x = int(W / 2 - w_ / 2 + ox); y = int(H / 2 - h_ / 2 + oy)
                x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w_, W), min(y + h_, H)
                if x1 > x0 and y1 > y0:
                    mm = mr[y0 - y:y1 - y, x0 - x:x1 - x][..., None]
                    shd = cv2.GaussianBlur(mm[..., 0], (0, 0), 18)[..., None] * 0.5
                    fr[y0:y1, x0:x1] = fr[y0:y1, x0:x1] * (1 - shd)
                    fr[y0:y1, x0:x1] = fr[y0:y1, x0:x1] * (1 - mm) + imr[y0 - y:y1 - y, x0 - x:x1 - x] * mm
            # batida: estouro + tremor quando ele toma o lugar
            d_ = t - tc
            if 0 <= d_ < 0.32:
                q = 1 - d_ / 0.32
                amp = q ** 1.6
                M = cv2.getRotationMatrix2D((W / 2, H / 2), float(rng.uniform(-1.6, 1.6) * amp), 1 + 0.07 * amp)
                M[0, 2] += rng.uniform(-38, 38) * amp; M[1, 2] += rng.uniform(-38, 38) * amp
                fr = cv2.warpAffine(fr, M, (W, H), borderMode=cv2.BORDER_REFLECT)
                sp = int(14 * amp)
                if sp:
                    fr[..., 0] = np.roll(fr[..., 0], sp, axis=1); fr[..., 2] = np.roll(fr[..., 2], -sp, axis=1)
                fr = fr + (255 - fr) * 0.45 * max(0.0, 1 - d_ / 0.1)
        # glitch de listras
        for gt in cfg.get("listras", [11.23, 14.10, 18.20]):
            if gt <= t < gt + 0.17:
                fr = streaks(fr, 1 - (t - gt) / 0.17, int(t * 1000))
        # rabiscos de luz
        for k_, (s0, s1, cx, cy, rad) in enumerate(SCRIBBLE):
            if not (s0 <= t <= s1):
                continue
            # metade dos rabiscos passa POR TRÁS da pessoa e metade pela frente (luz envolvendo)
            clean = fr.copy()
            back = scribbles(t, s0, s1, cx * W, cy * H, rad * W, 100 + k_, part=0)
            front = scribbles(t, s0, s1, cx * W, cy * H, rad * W, 100 + k_, part=1)
            if back is not None:
                m = matte(clean)[..., None]
                fr = (fr + (255 - fr) * np.clip(back, 0, 1)[..., None]) * (1 - m) + clean * m
            if front is not None:
                fr = fr + (255 - fr) * np.clip(front, 0, 1)[..., None]
        # brilho de lente (10,8 s no modelo)
        for lt_ in cfg.get("brilhos", [10.80]):
            v = flash(t, lt_, 0.35, 0.9)
            if v > 0:
                gx, gy = np.meshgrid(np.linspace(-1, 1, W // 4), np.linspace(-1, 1, H // 4))
                fl_ = np.exp(-(((gx - 0.45) / 0.5) ** 2 + ((gy + 0.55) / 0.45) ** 2)) * v
                fr = fr + cv2.resize(fl_.astype(np.float32), (W, H))[..., None] * np.array([235, 245, 255], np.float32)
        # flashes brancos
        v = max([flash(t, ft, 0.2, 0.9) for ft in FLASHES] + [0])
        if v > 0:
            fr = fr + (255 - fr) * v
    enc.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    if n % 60 == 0:
        print(f"{n}/{nfr}", flush=True)
enc.stdin.close(); enc.wait()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "homage_mudo.mp4", "-vf", cfg.get("grade", "null"),
                "-c:v", "libx264", "-crf", "17", "-maxrate", "12M", "-bufsize", "24M", "-preset", "medium",
                "-pix_fmt", "yuv420p", "-an", "-movflags", "+faststart", cfg["saida"]], check=True)
print("PRONTO", cfg["saida"])
