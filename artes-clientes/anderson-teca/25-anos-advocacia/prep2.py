import cv2, numpy as np
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision
img = cv2.imread('foto.jpg').astype(np.float32) / 255
H, W = img.shape[:2]
# cor clara e quente, arejada (combina com fundo branco)
b, g, r = cv2.split(img)
r = np.clip(r * 1.03 + 0.02, 0, 1); b = np.clip(b * 0.95, 0, 1)
img = cv2.merge([b, g, r])
img = np.clip(img ** 0.9 * 1.04, 0, 1)                       # mais luz
gray = img.mean(2, keepdims=True); img = np.clip(gray + (img - gray) * 0.92, 0, 1)
img = np.clip((img - 0.5) * 1.06 + 0.5, 0, 1)
# máscara da pessoa (blocos sobrepostos)
seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=BaseOptions(model_asset_path='models/selfie_multiclass.tflite'),
    output_confidence_masks=True))
rgb = cv2.cvtColor((img * 255).astype(np.uint8), cv2.COLOR_BGR2RGB)
acc = np.zeros((H, W), np.float32); cnt = np.zeros((H, W), np.float32)
boxes = [(0, 0, W, H)] + [(0, y, W, min(H, y + W)) for y in range(0, H - W // 3, W // 3)]
for x0, y0, x1, y1 in boxes:
    m = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(rgb[y0:y1, x0:x1]))).confidence_masks[0].numpy_view()
    acc[y0:y1, x0:x1] += cv2.resize(1 - np.squeeze(m), (x1 - x0, y1 - y0), interpolation=cv2.INTER_CUBIC); cnt[y0:y1, x0:x1] += 1
p = np.clip(acc / np.maximum(cnt, 1), 0, 1)
# filtro guiado (borda acompanha a imagem de verdade)
def guided(I, p, r, eps):
    mean = lambda x: cv2.boxFilter(x, -1, (r, r))
    mI, mp_ = mean(I), mean(p); cov = mean(I * p) - mI * mp_; var = mean(I * I) - mI * mI
    a = cov / (var + eps); b_ = mp_ - a * mI
    return mean(a) * I + mean(b_)
I = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
alpha = guided(I, p, 24, 1e-3)
alpha = guided(I, alpha, 8, 1e-4)
alpha = np.clip((alpha - 0.2) / 0.6, 0, 1)
n, lab, st, _ = cv2.connectedComponentsWithStats((alpha > 0.5).astype(np.uint8))
if n > 1:
    big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); alpha *= cv2.dilate((lab == big).astype(np.uint8), np.ones((21, 21))) > 0
alpha = cv2.GaussianBlur(alpha, (0, 0), 0.8)
out = (img * 255).astype(np.uint8)
cv2.imwrite('bg2.jpg', out, [cv2.IMWRITE_JPEG_QUALITY, 95])
cv2.imwrite('pessoa2.png', np.dstack([out, (alpha * 255).astype(np.uint8)]))
# prévia da borda: pessoa sobre fundo creme, zoom no braço esquerdo e cabeça
cre = np.array([236, 243, 247], np.float32)
comp = (out * alpha[..., None] + cre * (1 - alpha[..., None])).astype(np.uint8)
crop1 = comp[80:700, 380:1180]; crop2 = comp[500:1300, 250:900]
cv2.imwrite('borda_prev.jpg', np.hstack([cv2.resize(crop1, (480, 372)), cv2.resize(crop2, (390, 372))]))
print('ok')
