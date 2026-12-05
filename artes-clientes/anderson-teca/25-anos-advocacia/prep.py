import cv2, numpy as np, sys
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision
img = cv2.imread('foto.jpg').astype(np.float32) / 255
# cor: quente e encorpada (meios quentes, sombras levemente frias), contraste +
def curve(x, lift, gamma, gain): return np.clip(lift + (x ** gamma) * (gain - lift), 0, 1)
b, g, r = cv2.split(img)
r = curve(r, 0.015, 1.05, 1.0); g = curve(g, 0.012, 1.08, 0.97); b = curve(b, 0.03, 1.14, 0.9)
img = cv2.merge([b, g, r])
img = np.clip((img - 0.5) * 1.12 + 0.5, 0, 1)
gray = img.mean(2, keepdims=True); img = np.clip(gray + (img - gray) * 0.85, 0, 1)
seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=BaseOptions(model_asset_path='models/selfie_multiclass.tflite'),
    output_confidence_masks=True))
rgb = cv2.cvtColor((img * 255).astype(np.uint8), cv2.COLOR_BGR2RGB)
H, W = rgb.shape[:2]
# segmenta em blocos sobrepostos para ter borda melhor (imagem alta)
acc = np.zeros((H, W), np.float32); cnt = np.zeros((H, W), np.float32)
for scale_box in [(0, 0, W, H)] + [(0, y, W, min(H, y + W)) for y in range(0, H - W // 2, W // 2)]:
    x0, y0, x1, y1 = scale_box
    crop = np.ascontiguousarray(rgb[y0:y1, x0:x1])
    m = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=crop)).confidence_masks[0].numpy_view()
    m = 1 - np.squeeze(m)
    acc[y0:y1, x0:x1] += cv2.resize(m, (x1 - x0, y1 - y0), interpolation=cv2.INTER_CUBIC); cnt[y0:y1, x0:x1] += 1
mask = np.clip(acc / np.maximum(cnt, 1), 0, 1)
mask = cv2.GaussianBlur(mask, (0, 0), 2.0)
mask = np.clip((mask - 0.35) / 0.3, 0, 1)
# remove pedaços soltos: maior componente
bin_ = (mask > 0.5).astype(np.uint8)
n, lab, stats, _ = cv2.connectedComponentsWithStats(bin_)
if n > 1:
    big = 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA]); mask *= (cv2.dilate((lab == big).astype(np.uint8), np.ones((15, 15))) > 0)
out = (img * 255).astype(np.uint8)
cv2.imwrite('bg.jpg', out, [cv2.IMWRITE_JPEG_QUALITY, 95])
rgba = np.dstack([out, (mask * 255).astype(np.uint8)])
cv2.imwrite('pessoa.png', rgba)
prev = (out * mask[..., None] + np.array([40, 120, 40]) * (1 - mask[..., None])).astype(np.uint8)
cv2.imwrite('mask_prev.jpg', cv2.resize(prev, (450, 600)))
print('ok', W, H)
