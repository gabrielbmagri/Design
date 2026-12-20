import cv2, json, sys, subprocess
src = json.load(open(sys.argv[1])); vin, out, grade = sys.argv[2], sys.argv[3], open(sys.argv[4]).read().strip()
cap = cv2.VideoCapture(vin); W, H = int(cap.get(3)), int(cap.get(4))
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "120", "-i", "-",
    "-vf", f"{grade},tmix=frames=3:weights='1 1 1',fps=30,format=yuv420p",
    "-c:v", "libx264", "-crf", "10", "-preset", "fast", "-profile:v", "high", out], stdin=subprocess.PIPE)
k, frame = -1, None
for t in src:
    want = min(int(round(t * 120)), 1020)
    while k < want:
        ok, f = cap.read()
        if not ok: break
        frame, k = f, k + 1
    ff.stdin.write(frame.tobytes())
ff.stdin.close(); ff.wait(); print("ok", len(src))
