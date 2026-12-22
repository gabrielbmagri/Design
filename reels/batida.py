#!/usr/bin/env python3
"""Trilha phonk/trap com grave pesado (808), gerada em código (sem direitos autorais).

  python3 batida.py saida.wav [bpm=130] [compassos_drop=6] [tempos_intro=4]

Gera também saida.json com a grade: bpm, tempo da batida, drop, bumbos, caixas e fim,
para a edição do vídeo cortar e aplicar efeitos exatamente na batida.
Estrutura: intro filtrada com riser -> DROP (impacto + 808 + bumbo + caixa + chimbal +
cowbell de phonk) -> golpe final com cauda.
"""
import json, sys, wave
import numpy as np

SR = 44100
rng = np.random.default_rng(11)


def add(buf, t, x, g=1.0):
    j = int(t * SR)
    if j >= len(buf) or j + len(x) <= 0:
        return
    e = min(j + len(x), len(buf))
    buf[j:e] += x[: e - j] * g


def env(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(t / max(a, 1e-4), 1) * np.exp(-t * d)


def lp(x, k):  # passa-baixa simples (média móvel)
    return np.convolve(x, np.ones(k) / k, "same")


def kick():
    n = int(SR * 0.35); t = np.arange(n) / SR
    f = 45 + 110 * np.exp(-t * 28)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.tanh(2.2 * np.sin(ph) * np.exp(-t * 9)) * 0.9


def b808(freq, dur, glide_to=None):
    n = int(SR * dur); t = np.arange(n) / SR
    f = np.full(n, freq)
    if glide_to:
        f = freq + (glide_to - freq) * np.clip((t - dur * 0.55) / (dur * 0.3), 0, 1)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) * (np.minimum(t / 0.005, 1)) * np.exp(-t * 1.6)
    return np.tanh(2.8 * x) * 0.75  # saturação = grave encorpado


def clap():
    n = int(SR * 0.25); t = np.arange(n) / SR
    nz = rng.standard_normal(n)
    nz = nz - lp(nz, 9)  # tira o grave do ruído
    e = sum(np.exp(-np.clip(t - d, 0, None) * 40) * (t >= d) for d in (0, 0.011, 0.022))
    body = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * 0.5
    return (nz * e * 0.5 + body) * 0.8


def hat(open_=False):
    n = int(SR * (0.18 if open_ else 0.045)); t = np.arange(n) / SR
    nz = rng.standard_normal(n)
    nz = nz - lp(nz, 3)
    return lp(nz, 2) * np.exp(-t * (14 if open_ else 90)) * 0.22


def cowbell(freq, dur=0.2):
    n = int(SR * dur); t = np.arange(n) / SR
    sq = lambda f: np.sign(np.sin(2 * np.pi * f * t))
    x = (sq(freq) + sq(freq * 1.48)) * 0.5
    x = lp(x, 5) - lp(x, 40)  # passa-faixa grosseiro
    return x * env(n, 0.002, 13) * 0.32


def bell(freq, dur=0.9):
    """sino escuro de trap (parciais inarmônicas)."""
    n = int(SR * dur); t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * freq * r * t) * np.exp(-t * d)
            for r, a, d in [(1, 1, 4), (2.76, 0.45, 9), (5.4, 0.2, 16), (0.5, 0.25, 3)])
    return x * np.minimum(t / 0.003, 1) * 0.28


def riser(dur):
    n = int(SR * dur); t = np.arange(n) / SR
    nz = rng.standard_normal(n)
    out = np.zeros(n); y = 0.0
    for i in range(n):  # filtro que abre
        a = 0.01 + 0.6 * (t[i] / dur) ** 2
        y += a * (nz[i] - y); out[i] = y
    tone = np.sin(2 * np.pi * np.cumsum(200 + 900 * (t / dur) ** 2) / SR) * 0.25
    return (out * 0.6 + tone) * (t / dur) ** 1.5


def impact():
    n = int(SR * 1.6); t = np.arange(n) / SR
    boom = np.sin(2 * np.pi * np.cumsum(38 + 70 * np.exp(-t * 6)) / SR) * np.exp(-t * 2.2)
    nz = rng.standard_normal(n); nz = nz - lp(nz, 6)
    crash = lp(nz, 2) * np.exp(-t * 3.2) * 0.35
    return np.tanh(1.6 * boom) * 0.9 + crash


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def make(bpm=130, bars=6, intro_beats=4, estilo="phonk"):
    b = 60 / bpm
    drop = intro_beats * b
    end = drop + bars * 4 * b
    total = end + 1.6
    L = np.zeros(int(SR * total)); R = np.zeros_like(L)

    # melodia phonk (Fá# menor) em semínimas/colcheias
    mel = [66, 69, 71, 69, 66, 64, 66, 61]
    roots = [42, 42, 38, 40]  # F#  F#  D  E  (uma por compasso)
    kicks, snares = [], []

    trap = estilo == "trap"
    if trap:
        mel = [72, 75, 79, 75, 74, 75, 72, 67]  # Dó menor, sino sombrio
        roots = [36, 36, 32, 34]
    # intro: melodia abafada + riser
    for i in range(intro_beats * 2):
        cb = lp(bell(hz(mel[i % 8])) if trap else cowbell(hz(mel[i % 8])), 25)
        add(L, i * b / 2, cb, 0.6); add(R, i * b / 2, cb, 0.6)
    rs = riser(drop)
    add(L, 0, rs, 0.5); add(R, 0, rs, 0.5)
    imp = impact()
    add(L, drop, imp); add(R, drop, imp)

    for bar in range(bars):
        t0 = drop + bar * 4 * b
        last = bar == bars - 1
        # 808: raiz do compasso, desliza no fim de alguns compassos
        r = roots[bar % 4]
        glide = hz(r + 5) if bar % 2 == 1 else None
        x = b808(hz(r), 4 * b * 0.95, glide)
        add(L, t0, x); add(R, t0, x)
        # bumbo: 1, "e" do 2, (3,5 nos compassos pares)
        kpat = ([0, 1.75, 2.5] if bar % 2 == 0 else [0, 0.75, 2.75, 3.5]) if trap else \
            ([0, 1.5] + ([2.5] if bar % 2 == 0 else [3.25]))
        for kb in kpat:
            add(L, t0 + kb * b, kick()); add(R, t0 + kb * b, kick()); kicks.append(round(t0 + kb * b, 4))
        # caixa (clap) no 2 e no 4
        for sb in ((2, 3.5, 3.75) if (trap and bar % 2 == 1) else (2,) if trap else (1, 3)):
            c = clap()
            add(L, t0 + sb * b, c, 0.9); add(R, t0 + sb * b, c, 0.8); snares.append(round(t0 + sb * b, 4))
        # chimbal em colcheias, com rajada de 1/32 no fim de compassos ímpares
        for k in range(8):
            h = hat(open_=(k == 7 and bar % 2 == 0))
            add(L, t0 + k * b / 2, h, 0.8); add(R, t0 + k * b / 2, h, 1.0)
        if bar % 2 == 1:
            for k in range(8):
                add(L, t0 + 3.5 * b + k * b / 16, hat(), 0.5 + k * 0.05)
                add(R, t0 + 3.5 * b + k * b / 16, hat(), 0.5 + k * 0.05)
        # chimbal em semicolcheias com tercinas (trap)
        if trap:
            for k in range(16):
                add(L, t0 + k * b / 4, hat(), 0.45); add(R, t0 + k * b / 4, hat(), 0.55)
            for k in range(6):  # rolo em tercina no 2º tempo
                add(L, t0 + 1 * b + k * b / 6, hat(), 0.5); add(R, t0 + 1 * b + k * b / 6, hat(), 0.5)
        # melodia: cowbell (phonk) ou sino (trap)
        for k in range(8):
            if last and k > 3:
                break
            if trap:
                bl = bell(hz(mel[(bar * 8 + k) % 8]))
                add(L, t0 + k * b / 2, bl, 0.6); add(R, t0 + k * b / 2, bl, 0.6)
                continue
            cb = cowbell(hz(mel[(bar * 8 + k) % 8] + (12 if bar >= 2 and k in (2, 6) else 0)))
            pan = 0.35 if k % 2 else 0.65
            add(L, t0 + k * b / 2, cb, 1 - pan); add(R, t0 + k * b / 2, cb, pan)
    # golpe final
    add(L, end, imp); add(R, end, imp)
    add(L, end, b808(hz(30), 1.5)); add(R, end, b808(hz(30), 1.5))
    x = np.stack([L, R], 1)
    x = np.tanh(x * 1.1)
    x /= np.max(np.abs(x)) + 1e-9
    fade = np.ones(len(x)); nf = int(SR * 0.6); fade[-nf:] = np.linspace(1, 0, nf)
    x *= fade[:, None] * 0.95
    grid = {"bpm": bpm, "beat": b, "drop": drop, "fim": end, "total": total,
            "bumbos": kicks, "caixas": snares}
    return x, grid


# ------------------------------------------------------------ R&B (estilo "rnb")
def rhodes(freq, dur, vel=1.0):
    """piano elétrico (FM): ataque com brilho que some + tremolo suave."""
    n = int(SR * dur); t = np.arange(n) / SR
    idx = 1.6 * np.exp(-t * 6) + 0.25
    mod = np.sin(2 * np.pi * freq * t) * idx
    x = np.sin(2 * np.pi * freq * t + mod) + 0.25 * np.sin(2 * np.pi * freq * 2 * t) * np.exp(-t * 4)
    tine = np.sin(2 * np.pi * freq * 7.1 * t) * np.exp(-t * 30) * 0.12
    e = np.minimum(t / 0.004, 1) * np.exp(-t * 1.1) * np.minimum(1, (dur - t) / 0.08)
    return (x + tine) * e * (1 + 0.12 * np.sin(2 * np.pi * 4.5 * t)) * 0.42 * vel


def soft_pad(freqs, dur):
    n = int(SR * dur); t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * t + 0.3 * np.sin(2 * np.pi * 0.25 * t)) + 0.3 * np.sin(2 * np.pi * f * 2.003 * t)
            for f in freqs)
    e = np.minimum(t / 0.6, 1) * np.minimum(1, (dur - t) / 0.5)
    return x * e * 0.05


def sub(freq, dur):
    n = int(SR * dur); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * freq * t) + 0.15 * np.sin(2 * np.pi * freq * 2 * t)
    return np.tanh(1.6 * x) * np.minimum(t / 0.01, 1) * np.exp(-t * 0.9) * np.minimum(1, (dur - t) / 0.05) * 0.36


def kick_rnb():
    n = int(SR * 0.4); t = np.arange(n) / SR
    f = 48 + 70 * np.exp(-t * 35)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)
    click = rng.standard_normal(n) * np.exp(-t * 400) * 0.15
    return np.tanh(1.8 * x) * 0.85 + click


def snap():
    n = int(SR * 0.2); t = np.arange(n) / SR
    nz = rng.standard_normal(n); nz = nz - lp(nz, 6)
    e = sum(np.exp(-np.clip(t - d, 0, None) * 60) * (t >= d) for d in (0, 0.008))
    tail = nz * np.exp(-t * 14) * 0.18
    return (nz * e * 0.55 + tail) * 0.75


def crackle(dur):
    n = int(SR * dur); x = np.zeros(n)
    pos = rng.integers(0, n, int(dur * 14))
    x[pos] = rng.uniform(-1, 1, len(pos))
    return lp(x, 3) * 0.25 + rng.standard_normal(n) * 0.004


def make_rnb(bpm=88, bars=4, intro_beats=4):
    b = 60 / bpm
    drop = intro_beats * b
    end = drop + bars * 4 * b
    total = end + 1.8
    L = np.zeros(int(SR * total)); R = np.zeros_like(L)
    sw = b / 4 * 0.18  # swing nas semicolcheias
    # Abmaj9 | Gm7 | Cm9 | Bb9sus   (Mib maior, clima R&B anos 2000)
    chords = [[56, 60, 63, 67, 70], [55, 58, 62, 65], [48, 55, 58, 62, 63], [46, 53, 56, 60, 63]]
    roots = [44, 43, 36, 46]
    kicks, snares = [], []
    # intro: piano abafado + chiado de vinil + subida suave
    for k in range(intro_beats // 4 + (1 if intro_beats % 4 else 0)):
        ch = chords[k % 4]
        for j, m in enumerate(ch):
            x = lp(rhodes(hz(m), 4 * b), 9)
            add(L, k * 4 * b + j * 0.018, x, 0.8 if j % 2 else 1.0); add(R, k * 4 * b + j * 0.018, x, 1.0 if j % 2 else 0.8)
    cr = crackle(total)
    add(L, 0, cr, 0.8); add(R, 0, cr, 0.8)
    rs = riser(drop) * 0.6
    add(L, 0, rs, 0.35); add(R, 0, rs, 0.35)
    imp = impact()
    add(L, drop, imp, 0.45); add(R, drop, imp, 0.45)
    for bar in range(bars):
        t0 = drop + bar * 4 * b
        ch, r = chords[bar % 4], roots[bar % 4]
        last = bar == bars - 1
        # piano: acorde no 1 e "empurrado" no 'e' do 2 (síncope)
        for at, dur, v in ((0, 1.75 * b, 1.0), (1.75 * b, 2.25 * b, 0.75)):
            for j, m in enumerate(ch):
                x = rhodes(hz(m), dur, v)
                add(L, t0 + at + j * 0.012, x, 0.9 if j % 2 else 1.0); add(R, t0 + at + j * 0.012, x, 1.0 if j % 2 else 0.9)
        pd = soft_pad([hz(m + 12) for m in ch[1:4]], 4 * b)
        add(L, t0, pd); add(R, t0, pd)
        # baixo: raiz no 1, oitava no 'e' do 3, nota de passagem no 4
        for at, m, d in ((0, r, 1.4 * b), (2.5 * b, r + 12, 0.5 * b), (3.25 * b, r + 7, 0.7 * b)):
            add(L, t0 + at, sub(hz(m - 12), d)); add(R, t0 + at, sub(hz(m - 12), d))
        # bumbo: 1, 'a' do 2, 3 e meio (varia)
        kpat = [0, 1.75, 2.5] if bar % 2 == 0 else [0, 0.75, 2.5, 3.75]
        for kb in kpat:
            add(L, t0 + kb * b, kick_rnb()); add(R, t0 + kb * b, kick_rnb()); kicks.append(round(t0 + kb * b, 4))
        for sb in (1, 3):
            c = snap()
            add(L, t0 + sb * b, c, 0.85); add(R, t0 + sb * b, c, 0.95); snares.append(round(t0 + sb * b, 4))
        # chimbal em semicolcheias com swing e dinâmica
        for k in range(16):
            at = k * b / 4 + (sw if k % 2 else 0)
            v = (0.55, 0.25, 0.4, 0.22)[k % 4]
            add(L, t0 + at, hat(), v * 0.55); add(R, t0 + at, hat(), v * 0.7)
        if bar % 2 == 1:  # rolo rápido de chimbal no fim do compasso
            for k in range(6):
                add(L, t0 + 3.5 * b + k * b / 12, hat(), 0.3); add(R, t0 + 3.5 * b + k * b / 12, hat(), 0.3)
        if last:
            break
    # final: acorde longo + grave
    for j, m in enumerate(chords[0]):
        x = rhodes(hz(m), 1.8)
        add(L, end + j * 0.03, x); add(R, end + j * 0.03, x)
    add(L, end, sub(hz(roots[0] - 12), 1.6)); add(R, end, sub(hz(roots[0] - 12), 1.6))
    add(L, end, kick_rnb()); add(R, end, kick_rnb())
    x = np.stack([L, R], 1)
    x = np.tanh(x * 1.05)
    x /= np.max(np.abs(x)) + 1e-9
    fade = np.ones(len(x)); nf = int(SR * 1.0); fade[-nf:] = np.linspace(1, 0, nf)
    x *= fade[:, None] * 0.95
    return x, {"bpm": bpm, "beat": b, "drop": drop, "fim": end, "total": total, "bumbos": kicks, "caixas": snares}


if __name__ == "__main__":
    out = sys.argv[1]
    bpm = float(sys.argv[2]) if len(sys.argv) > 2 else 130
    bars = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    intro = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    estilo = sys.argv[5] if len(sys.argv) > 5 else "phonk"
    x, grid = make_rnb(bpm, bars, intro) if estilo == "rnb" else make(bpm, bars, intro, estilo)
    with wave.open(out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())
    json.dump(grid, open(out.rsplit(".", 1)[0] + ".json", "w"), indent=1)
    print("ok", out, f"{grid['total']:.2f}s drop={grid['drop']:.2f}s fim={grid['fim']:.2f}s")
