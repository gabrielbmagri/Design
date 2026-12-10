"""Gera clipe + máscara (pessoas na frente) para texto "atrás das cabeças".
uso: matte.py fonte.mp4 inicio velocidade duracao saida_base"""
import sys, os, subprocess, numpy as np, cv2
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision
src, ini, vel, dur, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
W, H, FPS = 1080, 1920, 30
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ini), '-t', str(dur * vel + 0.2), '-i', src, '-vf',
                f"scale=1080:1920:flags=lanczos,setpts=PTS/{vel},fps={FPS}", '-t', str(dur), '-an', '-c:v', 'libx264', '-crf', '15', '-pix_fmt', 'yuv420p', out + '.mp4'], check=True)
seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=BaseOptions(model_asset_path=os.environ.get('SELFIE_MODEL', 'selfie_multiclass.tflite')),
    output_confidence_masks=True))
def guided(I, p, r, eps):
    m = lambda x: cv2.boxFilter(x, -1, (r, r)); mI, mp_ = m(I), m(p)
    a = (m(I * p) - mI * mp_) / (m(I * I) - mI * mI + eps); b = mp_ - a * mI
    return m(a) * I + m(b)
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', out + '.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-c:v', 'libvpx-vp9', '-pix_fmt', 'yuva420p', '-b:v', '6M', '-auto-alt-ref', '0', out + '_matte.webm'], stdin=subprocess.PIPE)
prev = None
while True:
    raw = dec.stdout.read(W * H * 3)
    if len(raw) < W * H * 3: break
    fr = np.frombuffer(raw, np.uint8).reshape(H, W, 3)
    acc = np.zeros((H, W), np.float32); cnt = np.zeros((H, W), np.float32)
    for y0 in (0, 420, 840):  # blocos quadrados sobrepostos = mais detalhe
        crop = np.ascontiguousarray(fr[y0:y0 + W])
        m = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=crop)).confidence_masks[0].numpy_view()
        acc[y0:y0 + W] += cv2.resize(1 - np.squeeze(m), (W, W), interpolation=cv2.INTER_CUBIC); cnt[y0:y0 + W] += 1
    p = np.clip(acc / np.maximum(cnt, 1), 0, 1)
    if prev is not None: p = 0.65 * p + 0.35 * prev
    prev = p
    I = cv2.cvtColor(fr, cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    a = guided(I, p, 16, 1e-3)
    a = np.clip((a - 0.25) / 0.5, 0, 1)
    enc.stdin.write(np.dstack([fr, (a * 255).astype(np.uint8)]).tobytes())
enc.stdin.close(); enc.wait(); print('ok', out)
