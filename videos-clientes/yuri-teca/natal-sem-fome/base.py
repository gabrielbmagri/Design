#!/usr/bin/env python3
"""Base do reels Natal sem Fome: corta, faz tone-map HDR->SDR, cor, câmera lenta e junta no tempo da música."""
import json, os, subprocess, sys
N = sys.argv[1]                     # pasta natal/
DL = f"{N}/dl"; SEG = f"{N}/seg"
BPM = 100.25; B = 60 / BPM; PH = 0.30
TM = "zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
GRADE = ("eq=contrast=1.04:saturation=1.05:gamma=1.03,"
         "colorbalance=rs=0.02:bs=-0.02:rm=0.035:gm=0.005:bm=-0.03:rh=0.02:bh=-0.03,"
         "curves=all='0/0.025 0.25/0.24 0.5/0.52 0.8/0.83 1/0.975',vibrance=intensity=0.08,unsharp=5:5:0.22")
# (arquivo, início na fonte, batidas na saída, velocidade, tipo)
SHOTS = [
    ("00_IMG_1193.MOV", 21.2, None, 1.0, "hdr"),   # van: panetones + sacolas (abertura)
    ("07_IMG_1246.MOV", 0.6, 4, 1.0, "hdr"),       # carregando a sacola no caminhão
    ("00_IMG_1193.MOV", 0.0, 2, 1.0, "hdr"),       # caçamba cheia
    ("03_IMG_1205.MOV", 1.6, 4, 1.0, "hdr"),       # levando até as famílias
    ("06_IMG_1233.MOV", 0.05, 4, 0.5, "hdr"),      # sorriso com a sacola (câmera lenta)
    ("12_IMG_1289.MOV", 4.3, 4, 1.0, "hdr"),       # entregando o panetone
    ("17_1c6ee985-b697-4700-aed2-6e7241b87f75.mp4", 0.9, 4, 1.0, "card"),  # abraço
    ("15_IMG_1303.MOV", 1.0, 4, 1.0, "hdr"),       # distribuição na caçamba
    ("14_IMG_1296.MOV", 0.0, 4, 0.6, "hdr"),       # bola para as crianças (lenta)
    ("21_1bf4e4af-28d7-45cf-87ff-0bc72c249672.mp4", 6.0, 4, 1.0, "card"),  # crianças com brinquedos
    ("20_204cfafd-7c03-4293-8b85-081d3ddce4f8.mp4", 6.2, 4, 1.0, "card"),  # crianças correndo
    ("10_IMG_1286.MOV", 4.2, 4, 1.0, "hdr"),       # a comunidade reunida
    ("09_IMG_1251.MOV", 4.0, 7, 0.6, "hdr"),       # sacola no ombro, seguindo (lenta) -> final
]
OPEN_BEATS = 6
out, t = [], 0.0
for i, (f, ss, beats, sp, kind) in enumerate(SHOTS):
    dur = PH + OPEN_BEATS * B if i == 0 else beats * B
    src_d = dur * sp + 0.1
    dst = f"{SEG}/s{i:02d}.mp4"
    if kind == "hdr":
        pre = f"{TM},"
        blur = "tmix=frames=3," if sp >= 0.99 else ""
        vf = f"{pre}setpts=(PTS-STARTPTS)/{sp},{blur}fps=30,scale=1080:1920:flags=lanczos,{GRADE},trim=duration={dur:.4f},format=yuv420p"
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", f"{src_d:.3f}", "-i", f"{DL}/{f}", "-vf", vf, "-an",
               "-c:v", "libx264", "-crf", "14", "-preset", "fast", dst]
    else:  # vídeo de baixa resolução: card sobre fundo desfocado
        fc = (f"[0:v]setpts=PTS-STARTPTS,fps=30,split[a][b];"
              f"[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=28:2,eq=brightness=-0.06:saturation=0.9[bg];"
              f"[b]scale=884:1586:flags=lanczos,unsharp=5:5:0.6,pad=900:1602:8:8:color=0xFFF6E6[fg];"
              f"[bg][fg]overlay=90:159,{GRADE},trim=duration={dur:.4f},format=yuv420p[v]")
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", f"{src_d:.3f}", "-i", f"{DL}/{f}", "-filter_complex", fc,
               "-map", "[v]", "-an", "-c:v", "libx264", "-crf", "14", "-preset", "fast", dst]
    if not os.path.exists(dst) or "--force" in sys.argv:
        subprocess.run(cmd, check=True)
    out.append({"i": i, "src": f, "start": round(t, 3), "dur": round(dur, 3), "kind": kind, "speed": sp})
    t += dur
lst = f"{SEG}/list.txt"
open(lst, "w").write("".join(f"file 's{s['i']:02d}.mp4'\n" for s in out))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", f"{N}/base.mp4"], check=True)
json.dump({"shots": out, "dur": round(t, 3), "bpm": BPM, "phase": PH}, open(f"{N}/base.json", "w"), indent=1)
print("base", round(t, 2), "s")
