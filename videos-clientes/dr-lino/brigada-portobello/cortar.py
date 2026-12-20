import json, subprocess, sys
src_v, src_a, outdir = sys.argv[1:4]
START, END = 1.12, 48.45
CUTS = [(7.5, 7.8), (9.9, 10.16), (13.16, 13.62), (14.34, 14.54), (15.84, 16.28), (18.52, 18.9),
        (24.78, 25.0), (26.42, 26.66), (37.54, 37.84), (42.34, 42.56)]
keep, t = [], START
for a, b in CUTS:
    keep.append((t, a)); t = b
keep.append((t, END))
fv, fa, lab = [], [], []
for i, (a, b) in enumerate(keep):
    fv.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,fps=30[v{i}]")
    d = b - a
    fa.append(f"[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={d-0.015:.3f}:d=0.015[a{i}]")
    lab.append(f"[v{i}][a{i}]")
fc = ";".join(fv + fa) + ";" + "".join(lab) + f"concat=n={len(keep)}:v=1:a=1[v][a]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src_v, "-i", src_a, "-filter_complex", fc, "-map", "[v]", "-c:v", "libx264",
                "-crf", "15", "-pix_fmt", "yuv420p", "-an", f"{outdir}/base.mp4", "-map", "[a]", "-ar", "48000", "-ac", "1", f"{outdir}/voz_cut.wav"], check=True)
# mapa de tempo original -> final
segs, acc = [], 0.0
for a, b in keep:
    segs.append({"a": a, "b": b, "f": round(acc, 3)}); acc += b - a
json.dump({"segs": segs, "dur": round(acc, 3)}, open(f"{outdir}/cortes.json", "w"), indent=1)
print("dur", round(acc, 3), "cortes em", [s["f"] for s in segs[1:]])
