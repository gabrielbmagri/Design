"""Papel escrito à mão na mão do cliente: compõe o papel atrás dos dedos e corta 9:16 para o story."""
import sys, cv2, numpy as np, random
from PIL import Image, ImageDraw, ImageFont
D = sys.argv[1]
FONT = f'{D}/fonts/ArchitectsDaughter-Regular.ttf'
LINHAS = ['MEU TRABALHO', 'É A HORA FAVORITA', 'DE ALGUÉM, E', 'ISSO É MASSA.']
HANDLE = '@REI_DO_DISFARCE'

def papel(W=1600, H=1420, seed=3):
    rnd = random.Random(seed); g = np.random.default_rng(seed)
    base = np.ones((H, W, 3), np.float32) * np.array([247, 245, 241], np.float32)
    yy, xx = np.mgrid[0:H, 0:W] / np.array([H, W])[:, None, None]
    shade = 1.0 - 0.035 * yy - 0.03 * xx - 0.03 * (1 - np.sin(np.pi * xx))         # leve curvatura/luz
    base *= shade[..., None]
    base += g.normal(0, 2.2, (H, W, 1))                                     # fibra do papel
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    size = 136; f = ImageFont.truetype(FONT, size)
    x0, y = 170, 160; lh = 290
    for i, ln in enumerate(LINHAS):
        x = x0 + rnd.uniform(-10, 10)
        for ch in ln:
            s = int(size * rnd.uniform(.96, 1.05)); fc = ImageFont.truetype(FONT, s)
            gl = Image.new('L', (s * 2, s * 2), 0); ImageDraw.Draw(gl).text((s // 2, s // 3), ch, font=fc, fill=255, stroke_width=1, stroke_fill=255)
            gl = gl.rotate(rnd.uniform(-4, 4), resample=Image.BICUBIC)
            im.paste((22, 22, 24), (int(x - s // 2), int(y - s // 3 + rnd.uniform(-7, 7))), gl)
            x += fc.getlength(ch) * 1.0 + 1
        if i == 1:   # @ no meio, como no original
            fh = ImageFont.truetype(FONT, 54)
            gl = Image.new('L', (900, 120), 0); ImageDraw.Draw(gl).text((10, 10), HANDLE, font=fh, fill=255, stroke_width=1, stroke_fill=255)
            gl = gl.rotate(-1.5, resample=Image.BICUBIC)
            im.paste((30, 30, 32), (int(W * 0.36), y + 190), gl)
        y += lh
    a = np.array(im); pad = 40
    a = cv2.copyMakeBorder(a, pad, pad, 0, 0, cv2.BORDER_CONSTANT, value=(0, 0, 0))
    m = np.full(a.shape[:2], 255, np.uint8); m[:pad] = 0; m[-pad:] = 0
    gy, gx = np.mgrid[0:a.shape[0], 0:W].astype(np.float32)
    dy = 26 * np.sin(np.pi * gx / W) * (0.6 + 0.4 * gx / W)
    a = cv2.remap(a, gx, gy - dy, cv2.INTER_LINEAR); m = cv2.remap(m, gx, gy - dy, cv2.INTER_LINEAR)
    return a, m, W, H + 2 * pad

def compoe(n, quad, polegar, crop, out):
    foto = cv2.imread(f'{D}/f{n}.jpg'); h, w = foto.shape[:2]
    p, pm, W, H = papel(seed=n + 2)
    p = cv2.GaussianBlur(cv2.cvtColor(p, cv2.COLOR_RGB2BGR), (0, 0), 1.1)
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [W, 0], [W, H], [0, H]]), np.float32(quad))
    pw = cv2.warpPerspective(p, M, (w, h), flags=cv2.INTER_AREA)
    a = cv2.warpPerspective(pm, M, (w, h), flags=cv2.INTER_AREA).astype(np.float32) / 255
    a = cv2.GaussianBlur(a, (0, 0), 0.8)
    # luz da cena no papel (tom quente e mais escuro embaixo), sem estourar
    amb = cv2.GaussianBlur(foto, (0, 0), 60).astype(np.float32)
    tint = amb / max(amb.mean(), 1); tint = tint / tint.mean(axis=(0, 1)) * np.array([0.93, 0.97, 1.03])
    pw = np.clip(pw.astype(np.float32) * (0.84 + 0.16 * tint), 0, 255)
    pw += np.random.default_rng(n).normal(0, 3.0, pw.shape)                 # grão da câmera
    # dedos na frente do papel: máscara de pele refinada
    skin = np.zeros((h, w), np.float32); x0, y0 = {1: (0, 500), 2: (0, 700)}[n]
    s = np.load(f'{D}/skin{n}.npy'); skin[y0:y0 + s.shape[0], x0:x0 + s.shape[1]] = s
    I = cv2.cvtColor(foto, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    def gf(I, p, r, eps):
        m = lambda x: cv2.boxFilter(x, -1, (r, r)); mI, mp_ = m(I), m(p)
        A = (m(I * p) - mI * mp_) / (m(I * I) - mI * mI + eps); return m(A) * I + m(mp_ - A * mI)
    b = (skin > 0.3).astype(np.uint8)
    b = cv2.morphologyEx(b, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41)))
    cs, _ = cv2.findContours(b, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    b = np.zeros_like(b); cv2.drawContours(b, [max(cs, key=cv2.contourArea)], -1, 1, -1)   # unha e vãos preenchidos
    # só o POLEGAR fica na frente do papel (pinça: polegar na frente, demais dedos atrás)
    pol = np.zeros_like(b); cv2.fillPoly(pol, [np.int32(polegar)], 1)
    thumb = (b * pol).astype(np.float32)
    hand = np.clip((gf(I, thumb, 5, 1e-3) - 0.2) / 0.6, 0, 1) * cv2.GaussianBlur(pol.astype(np.float32), (0, 0), 1.2)
    # sombra suave dos dedos sobre o papel
    sh = cv2.GaussianBlur(np.roll(np.roll(hand, 7, 0), 5, 1), (0, 0), 6)
    pw *= (1 - 0.45 * sh)[..., None]
    al = (a * (1 - hand))[..., None]
    comp = foto.astype(np.float32) * (1 - al) + pw * al
    # sombra do papel na cena (bem leve, papel está no ar)
    cx0, cy0, cw, ch = crop
    comp = np.clip(comp, 0, 255).astype(np.uint8)[cy0:cy0 + ch, cx0:cx0 + cw]
    comp = cv2.resize(comp, (1080, 1920), interpolation=cv2.INTER_AREA)
    cv2.imwrite(out, comp, [cv2.IMWRITE_JPEG_QUALITY, 95])

if __name__ == '__main__':
    # quadriláteros: canto sup-esq, sup-dir, inf-dir, inf-esq (o papel sai de trás dos dedos)
    # papel: a borda esquerda entra entre o polegar (frente) e os dedos (atrás); o lado livre cede um pouco
    compoe(1, [[680, 385], [1458, 405], [1470, 1104], [692, 1112]],
           [[650, 801], [690, 791], [712, 791], [724, 799], [730, 812], [725, 826], [710, 835], [690, 839], [650, 842]],
           (432, 0, 1068, 1899), f'{D}/rei-papel-1.jpg')
    compoe(2, [[622, 568], [1396, 588], [1406, 1276], [632, 1284]],
           [[600, 990], [645, 981], [662, 980], [672, 985], [677, 995], [674, 1005], [664, 1012], [645, 1015], [600, 1020]],
           (432, 0, 1068, 1899), f'{D}/rei-papel-2.jpg')
