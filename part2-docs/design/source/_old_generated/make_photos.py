"""Procedural landscape 'photographs' for Discover Kashmir (numpy + scipy + Pillow, seeded, reproducible).
Layered fractal ridgelines, atmospheric haze, relief shading, snow, forest texture, water reflections, film grain.
These are generated images, NOT real photographs of the places.
Usage: python3 -I make_photos.py <outdir>   -> writes <outdir>/<name>.png at 1600 px wide."""
import sys, os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter, gaussian_filter1d

def rs(a, w, h):
    return np.asarray(Image.fromarray(a.astype(np.float32), mode='F').resize((w, h), Image.BICUBIC))

def fbm(h, w, seed, octv=5, bx=3, by=3, pers=0.55):
    rng = np.random.default_rng(seed); out = np.zeros((h, w), np.float32); amp, tot = 1.0, 0.0
    for o in range(octv):
        gh, gw = max(2, int(by * 2 ** o)), max(2, int(bx * 2 ** o))
        out += amp * rs(rng.random((gh, gw)), w, h); tot += amp; amp *= pers
    out /= tot
    return (out - out.min()) / (out.max() - out.min() + 1e-9)

def fbm1(w, seed, octv=7, base=3, pers=0.52, ridged=False):
    n = fbm(1, w, seed, octv, base, 1, pers)[0]
    if ridged: n = 1 - np.abs(2 * n - 1)
    return (n - n.min()) / (n.max() - n.min() + 1e-9)

def lerp(a, b, t): return a + (b - a) * t
def C(*c): return np.array(c, np.float32)

TIMES = {
    'day':   dict(top=C(62, 112, 178), hor=C(188, 214, 236), haze=C(196, 216, 232), sun=(0.74, 0.20), sunc=C(255, 244, 214), glow=0.35, light=(-0.7, -0.5), warm=0.0),
    'dawn':  dict(top=C(70, 92, 150), hor=C(252, 196, 150), haze=C(236, 192, 176), sun=(0.30, 0.50), sunc=C(255, 214, 160), glow=0.7, light=(-0.9, -0.2), warm=0.5),
    'dusk':  dict(top=C(44, 56, 118), hor=C(242, 146, 104), haze=C(206, 152, 150), sun=(0.78, 0.50), sunc=C(255, 186, 120), glow=0.75, light=(0.9, -0.2), warm=0.6),
    'mist':  dict(top=C(146, 164, 180), hor=C(208, 217, 222), haze=C(206, 215, 220), sun=(0.5, 0.2), sunc=C(240, 242, 240), glow=0.1, light=(-0.4, -0.6), warm=0.0),
    'gold':  dict(top=C(86, 128, 186), hor=C(246, 218, 168), haze=C(232, 214, 186), sun=(0.22, 0.34), sunc=C(255, 232, 178), glow=0.55, light=(-0.9, -0.3), warm=0.35),
    'night': dict(top=C(10, 18, 46), hor=C(48, 62, 104), haze=C(60, 72, 108), sun=(0.8, 0.12), sunc=C(220, 230, 255), glow=0.2, light=(-0.4, -0.8), warm=0.0),
}

class Scene:
    def __init__(self, w, h, time, seed):
        self.w, self.h, self.t, self.seed = w, h, TIMES[time], seed
        self.yy = np.arange(h, dtype=np.float32)[:, None]; self.xx = np.arange(w, dtype=np.float32)[None, :]
        self.img = np.zeros((h, w, 3), np.float32); self.horizon = 0.55
        self.sky()
    # ---------- sky
    def sky(self):
        h, w, t = self.h, self.w, self.t
        v = np.clip(self.yy / (h * 0.62), 0, 1) ** 0.8
        sky = lerp(t['top'], t['hor'], v[..., None]) * np.ones((1, w, 1), np.float32)
        sx, sy = t['sun'][0] * w, t['sun'][1] * h
        d = np.sqrt((self.xx - sx) ** 2 + ((self.yy - sy) * 1.2) ** 2)
        glow = np.exp(-(d / (w * 0.28)) ** 2) * t['glow'] + np.exp(-(d / (w * 0.05)) ** 2) * t['glow'] * 0.8
        sky = sky + glow[..., None] * t['sunc'][None, None, :] * 0.55
        disc = np.clip(1 - (d - w * 0.012) / 3, 0, 1) * (1 if t['glow'] > 0.2 else 0)
        sky = lerp(sky, t['sunc'], disc[..., None])
        cl = fbm(h, w, self.seed + 11, 7, 4, 3, 0.6)
        cl = np.clip((cl - 0.56) * 3.0, 0, 1) * 0.8 * np.clip(1 - self.yy / (h * 0.7), 0, 1) ** 0.7
        cl = gaussian_filter(cl, 2)
        ccol = lerp(np.array([255, 255, 255], np.float32), t['hor'], 0.35)
        sky = lerp(sky, ccol, (cl * 0.7)[..., None])
        self.img = np.clip(sky, 0, 255)
    # ---------- mountain layer
    def ridge(self, base, amp, seed, depth, snow=0.0, forest=0.0, rock=(90, 100, 118), peaky=True, lit=1.0, tex=1.0):
        h, w, t = self.h, self.w, self.t
        prof = fbm1(w, seed, 8, 3 if peaky else 2, 0.5, ridged=peaky)
        prof = gaussian_filter1d(prof, 1.2)
        py = (base - amp * (prof - 0.3)) * h
        mask = np.clip((self.yy - py[None, :]) / 1.6, 0, 1)
        tt = np.clip((self.yy - py[None, :]) / (h * 0.35), 0, 1)
        # relief: stretched noise as pseudo height field, lit from the light direction
        rel = fbm(h, w, seed + 5, 7, 14, 4, 0.66); rel = gaussian_filter(rel, 0.7)
        gy, gx = np.gradient(rel); lx, ly = t['light']
        shade = np.clip(0.5 - (gx * lx + gy * ly) * 26.0 * tex, 0, 1)
        gul = fbm(h, w, seed + 9, 5, 28, 3, 0.55)
        col0 = np.array(rock, np.float32)
        col = lerp(col0 * 0.78, col0 * 1.25, shade[..., None] * lit)
        col = col * (0.7 + 0.6 * gul[..., None])
        col = lerp(col, col0 * 0.55, (tt ** 1.5)[..., None] * 0.5)
        if snow > 0:
            sn = fbm(h, w, seed + 21, 6, 8, 3, 0.6)
            sline = snow * (0.55 + 0.9 * sn) * (0.25 + 0.75 * (1 - tt))
            smask = np.clip((sline - tt * 1.15) * 7, 0, 1); smask = gaussian_filter(smask, 1.1) * (1 - np.clip(tt * 2.2, 0, 1) * 0.0)
            scol = lerp(C(168, 184, 210), C(252, 252, 255), shade[..., None]) * (0.8 + 0.2 * sn[..., None]) * (0.78 + 0.3 * gul[..., None])
            if t['warm'] > 0: scol = lerp(scol, C(255, 226, 196), t['warm'] * 0.35 * shade[..., None])
            col = lerp(col, scol, (smask * 0.96)[..., None])
        if forest > 0:
            fo = fbm(h, w, seed + 31, 6, 70, 18, 0.6)
            fm = np.clip((tt - (0.55 - forest * 0.45)) * 5, 0, 1) * np.clip(0.4 + fo * 1.2, 0, 1)
            fcol = lerp(C(18, 38, 30), C(44, 74, 50), fo[..., None]) * (0.7 + 0.5 * shade[..., None])
            col = lerp(col, fcol, np.clip(fm, 0, 1)[..., None] * 0.92)
        hz = t['haze']; hz_k = depth
        col = lerp(col, hz, hz_k)
        # valley fog at the foot of each layer
        fogm = np.clip((tt - 0.5) * 2.2, 0, 1) * (0.1 + 0.45 * depth)
        col = lerp(col, hz, fogm[..., None])
        # warm rim light along the ridge
        if t['warm'] > 0:
            rim = np.exp(-((self.yy - py[None, :]) / (h * 0.012)) ** 2) * mask * t['warm'] * 0.6
            col = lerp(col, t['sunc'], rim[..., None] * np.clip(0.5 - np.gradient(py)[None, :, None] * 0.05, 0, 1))
        self.img = lerp(self.img, col, mask[..., None])
        return py
    def mist(self, y, thick, a=0.5):
        h = self.h; m = np.exp(-((self.yy - y * h) / (thick * h)) ** 2) * a
        n = fbm(h, self.w, self.seed + 77, 4, 4, 2, 0.6) * 0.5 + 0.75
        self.img = lerp(self.img, self.t['haze'], np.clip(m * n, 0, 1)[..., None])
    # ---------- ground helpers
    def ground(self, top_y, c_top, c_bot, grain=1.0, seed=3, blades=True, curve=0.0):
        h, w = self.h, self.w
        py = top_y * h + curve * h * (fbm1(w, self.seed + seed, 4, 2) - 0.5)
        mask = np.clip((self.yy - py[None, :]) / 1.4, 0, 1)
        tt = np.clip((self.yy - py[None, :]) / (h * (1 - top_y)), 0, 1)
        col = lerp(c_top, c_bot, tt[..., None] ** 0.8)
        n = fbm(h, w, self.seed + seed, 6, 40, 14, 0.62)
        col = col * (0.72 + 0.6 * n[..., None] * grain)
        if blades:
            fine = fbm(h, w, self.seed + seed + 1, 3, 220, 90, 0.5)
            col = col * (0.86 + 0.3 * fine[..., None] * np.clip(tt * 2.5, 0, 1)[..., None] + 0.05)
        lx = self.t['light'][0]
        col = lerp(col, self.t['sunc'] * 0.9, (self.t['warm'] * 0.12 * (1 - tt))[..., None])
        self.img = lerp(self.img, col, mask[..., None]); return py
    def water(self, top_y, tint=(40, 90, 120), amount=0.78, ripples=1.0):
        h, w = self.h, self.w; y0 = int(top_y * h)
        above = self.img[:y0][::-1]
        refl = above[:h - y0] if above.shape[0] >= h - y0 else np.vstack([above, np.repeat(above[-1:], h - y0 - above.shape[0], 0)])
        refl = refl[:h - y0]
        rip = fbm(h - y0, w, self.seed + 41, 5, 3, 40, 0.6)
        dx = ((rip - 0.5) * 22 * ripples).astype(np.int32)
        idx = np.clip(np.arange(w)[None, :] + dx, 0, w - 1)
        refl = np.take_along_axis(refl, np.repeat(idx[..., None], 3, 2), 1)
        refl = gaussian_filter(refl, (1.5, 3.5, 0))
        depth = np.linspace(0, 1, h - y0, dtype=np.float32)[:, None, None]
        wc = lerp(np.array(tint, np.float32) * 1.2, np.array(tint, np.float32) * 0.55, depth)
        wat = lerp(wc, refl, amount * (1 - 0.55 * depth))
        sp = np.clip((rip - 0.62) * 6, 0, 1)[..., None] * self.t['glow'] * 70
        wat = wat + sp
        edge = np.clip(np.arange(h - y0, dtype=np.float32) / 2.0, 0, 1)[:, None, None]
        self.img[y0:] = lerp(self.img[y0:], wat, edge)
    def conifers(self, n, y_range, size_range, x_range=(0, 1), seed=0, dark=(14, 36, 28), light=(46, 84, 58), spread=1.0):
        rng = np.random.default_rng(self.seed + seed); h, w = self.h, self.w
        lay = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        items = sorted([(rng.uniform(*y_range), rng.uniform(*x_range)) for _ in range(int(n * 1.6))])
        for yb, xf in items:
            k = (yb - y_range[0]) / max(1e-6, (y_range[1] - y_range[0]))
            th = lerp(size_range[0], size_range[1], k) * 0.78 * h * rng.uniform(0.75, 1.2); tw = th * 0.36
            x = xf * w; y = yb * h; tilt = rng.uniform(-0.03, 0.03) * th
            tiers = 7
            for tier in range(tiers):
                f0 = tier / tiers; ytop = y - th + th * f0 * 0.86; ybot = y - th + th * (f0 + 0.26) * 0.98
                half = tw * (0.18 + 0.82 * (tier + 1) / tiers) * 0.55
                pts = [(x + tilt * (1 - f0), ytop)]
                steps = 5
                for j in range(steps + 1):
                    px = x - half + 2 * half * j / steps + tilt * (1 - f0); jag = rng.uniform(-0.1, 0.18) * th * 0.06
                    pts.append((px, ybot + jag + (abs(j - steps / 2) / (steps / 2) - 1) * -th * 0.012))
                dc = tuple(int(v) for v in lerp(np.array(dark), np.array(light), 0.12 + 0.28 * k + 0.12 * tier / tiers + rng.uniform(-0.05, 0.08)))
                d.polygon(pts, fill=dc + (255,))
                lit = tuple(min(255, int(v * 1.45)) for v in dc)
                d.polygon([pts[0]] + pts[1:steps // 2 + 2], fill=lit + (255,))
            d.rectangle([x - tw * 0.03, y - th * 0.05, x + tw * 0.03, y], fill=(36, 26, 20, 255))
        lay = lay.filter(ImageFilter.GaussianBlur(1.1 if size_range[1] > 0.2 else 0.7))
        a = np.asarray(lay, np.float32) / 255.0
        tex = fbm(h, w, self.seed + 123 + seed, 4, 260, 160, 0.6)
        col = a[..., :3] * 255 * (0.75 + 0.5 * tex[..., None])
        warm = self.t['sunc'] * self.t['warm'] * 0.14
        col = lerp(col + warm, self.t['haze'], 0.22 * (1 - y_range[1]) * 1.2)
        self.img = lerp(self.img, col, a[..., 3:4])
    def houses(self, items, scale=1.0, seed=0):
        rng = np.random.default_rng(self.seed + seed); h, w = self.h, self.w
        lay = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for xf, yf, s in sorted(items, key=lambda i: i[1]):
            x, y = xf * w, yf * h; bw, bh = s * w * 0.04 * scale, s * w * 0.026 * scale
            wall = tuple(int(v) for v in np.array([118, 86, 58]) * rng.uniform(0.8, 1.15))
            roof = tuple(int(v) for v in np.array([86, 96, 104]) * rng.uniform(0.8, 1.1))
            d.rectangle([x - bw / 2, y - bh, x + bw / 2, y], fill=wall + (255,))
            d.rectangle([x - bw / 2, y - bh, x - bw / 2 + bw * 0.28, y], fill=tuple(int(v * 0.8) for v in wall) + (255,))
            d.polygon([(x - bw * 0.62, y - bh), (x + bw * 0.62, y - bh), (x + bw * 0.38, y - bh - bh * 0.62), (x - bw * 0.38, y - bh - bh * 0.62)], fill=roof + (255,))
            d.rectangle([x + bw * 0.1, y - bh * 0.62, x + bw * 0.28, y - bh * 0.28], fill=(255, 214, 140, 255) if self.t['warm'] > 0.3 else (60, 54, 50, 255))
        lay = lay.filter(ImageFilter.GaussianBlur(0.7)); a = np.asarray(lay, np.float32) / 255.0
        self.img = lerp(self.img, a[..., :3] * 255, a[..., 3:4])
    def finish(self, grain=3.2, vignette=0.28, contrast=1.06, sat=1.05, bloom=0.12):
        im = self.img
        if bloom:
            b = gaussian_filter(np.clip(im - 170, 0, 255), (6, 6, 0)); im = im + b * bloom * 2
        im = (im - 128) * contrast + 128
        g = im.mean(2, keepdims=True); im = g + (im - g) * sat
        h, w = self.h, self.w
        v = 1 - vignette * (((self.xx - w / 2) / (w / 2)) ** 2 * 0.6 + ((self.yy - h / 2) / (h / 2)) ** 2 * 0.8)
        im = im * v[..., None]
        rng = np.random.default_rng(self.seed + 99)
        im = im + rng.normal(0, grain, im.shape[:2])[..., None] * (0.6 + 0.4 * (1 - im.mean(2, keepdims=True) / 255))
        return Image.fromarray(np.clip(im, 0, 255).astype(np.uint8))

ROCK_FAR, ROCK_MID, ROCK_NEAR = (104, 116, 140), (86, 98, 116), (64, 76, 74)
def mountains(s, n=4, base=0.52, snow=0.5, seed=0, forest_near=0.6, step=0.07, amp=0.3):
    for i in range(n):
        k = i / max(1, n - 1)
        rock = tuple(lerp(np.array(ROCK_FAR), np.array(ROCK_NEAR), k))
        s.ridge(base + i * step, amp * (1 - 0.45 * k), seed + i * 7, depth=0.5 * (1 - k) ** 1.25 + 0.04, snow=snow * (1 - k) ** 0.7 if k < 0.75 else 0, forest=forest_near * k, rock=rock, peaky=k < 0.7)
        if i < n - 1: s.mist(base + i * step + 0.06, 0.05, 0.28)

def weave(w, h, seed, palette):
    rng = np.random.default_rng(seed); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cell = 22; u, v = (xx % cell) / cell, (yy % cell) / cell; iu, iv = (xx // cell).astype(int), (yy // cell).astype(int)
    pat = ((iu + iv) % 6 == 0) | ((iu - iv) % 8 == 0) | ((iu * 3 + iv) % 11 == 0)
    stripe = ((iv // 3) % 5)
    pal = [np.array(p, np.float32) for p in palette]
    base = np.zeros((h, w, 3), np.float32)
    for k in range(5): base[stripe == k] = pal[k % len(pal)]
    base[pat] = pal[(len(pal) - 1)]
    thread = 0.84 + 0.2 * np.sin(xx * 1.8) * 0.5 + 0.12 * np.sin(yy * 1.8 + 1.0)
    fib = fbm(h, w, seed, 6, 120, 120, 0.7)
    img = base * (thread[..., None]) * (0.8 + 0.35 * fib[..., None])
    sh = fbm(h, w, seed + 3, 3, 3, 3, 0.6); img *= (0.78 + 0.4 * sh[..., None])
    return img


def path_mask(s, x_fn, w_fn, y0, y1):
    h, w = s.h, s.w; m = np.zeros((h, w), np.float32)
    for y in range(int(y0 * h), int(y1 * h)):
        k = (y - y0 * h) / max(1, (y1 - y0) * h); cx = x_fn(k) * w; hw = w_fn(k) * w
        m[y] = np.clip((hw - np.abs(s.xx[0] - cx)) / 1.5, 0, 1)
    return gaussian_filter(m, 0.8)

def river(s, y0=0.62, y1=1.0, cx=0.45, sw=0.18, wn=0.01, ww=0.09, tint=(52, 104, 132)):
    xf = lambda k: cx + sw * math.sin(k * 5.0 + s.seed) * (1 - 0.4 * k) * (0.5 + k)
    wf = lambda k: wn + (ww - wn) * k ** 1.3
    m = path_mask(s, xf, wf, y0, y1)
    n = fbm(s.h, s.w, s.seed + 55, 5, 4, 40, 0.6)
    refl = lerp(s.t['hor'], s.t['top'], 0.35)
    col = lerp(np.array(tint, np.float32) * 0.8, refl, 0.5 + 0.3 * n[..., None]) + (np.clip((n - 0.6) * 5, 0, 1) * 60 * s.t['glow'])[..., None]
    s.img = lerp(s.img, col, (m * 0.95)[..., None])
    rocks = fbm(s.h, s.w, s.seed + 66, 5, 90, 30, 0.6); rim = np.clip(gaussian_filter(m, 4) - m, 0, 1) * 1.5
    s.img = lerp(s.img, C(150, 146, 136) * (0.6 + 0.6 * rocks[..., None]), np.clip(rim, 0, 0.7)[..., None])

def road(s, y0=0.6, y1=1.0, cx=0.5, sw=0.22, col=(112, 108, 102)):
    xf = lambda k: cx + sw * math.sin(k * 4.2 + s.seed) * (0.3 + k)
    wf = lambda k: 0.004 + 0.07 * k ** 1.4
    m = path_mask(s, xf, wf, y0, y1); n = fbm(s.h, s.w, s.seed + 71, 6, 80, 30, 0.6)
    c = np.array(col, np.float32) * (0.7 + 0.5 * n[..., None]); s.img = lerp(s.img, c, (m * 0.97)[..., None])
    mid = path_mask(s, xf, lambda k: 0.0012 + 0.003 * k, y0, y1) * (np.arange(s.h)[:, None] % 40 < 20)
    s.img = lerp(s.img, C(230, 226, 210), (mid * 0.6)[..., None])
    return xf

def fence(s, y, x0, x1, post_h=0.085):
    lay = Image.new('RGBA', (s.w, s.h), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); h, w = s.h, s.w
    d.rectangle([x0 * w, (y - post_h * 0.62) * h, x1 * w, (y - post_h * 0.56) * h], fill=(58, 60, 64, 255))
    d.rectangle([x0 * w, (y - post_h * 0.28) * h, x1 * w, (y - post_h * 0.22) * h], fill=(58, 60, 64, 255))
    n = 14
    for i in range(n + 1):
        x = (x0 + (x1 - x0) * i / n) * w; d.rectangle([x - 5, (y - post_h) * h, x + 5, y * h], fill=(46, 48, 52, 255))
        d.rectangle([x - 5, (y - post_h) * h, x - 2, y * h], fill=(86, 90, 96, 255))
    lay = lay.filter(ImageFilter.GaussianBlur(0.8)); a = np.asarray(lay, np.float32) / 255.0
    s.img = lerp(s.img, a[..., :3] * 255, a[..., 3:4])

def arches(s, x0=0.52, y=0.93, w_=0.42, h_=0.48):
    W, H = s.w, s.h
    X0, X1, Y1, Y0 = x0 * W, (x0 + w_) * W, y * H, (y - h_) * H
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    solid = ((xx >= X0) & (xx <= X1) & (yy >= Y0) & (yy <= Y1))
    n = 3; aw = (X1 - X0) / (n * 1.5 + 0.5)
    for i in range(n):
        ax = X0 + aw * 0.5 + i * aw * 1.5; top = Y0 + (Y1 - Y0) * 0.32
        hole = ((xx >= ax) & (xx <= ax + aw) & (yy >= top) & (yy <= Y1)) | ((((xx - (ax + aw / 2)) ** 2 + (yy - top) ** 2) <= (aw / 2) ** 2) & (yy <= top))
        solid &= ~hole
    a = gaussian_filter(solid.astype(np.float32), 0.8)
    n1 = fbm(H, W, s.seed + 88, 6, 60, 40, 0.65)
    col = np.array([176, 140, 104], np.float32) * (0.7 + 0.55 * n1[..., None])
    lit = np.clip(0.95 - np.gradient(gaussian_filter(a, 3), axis=1) * 25, 0.55, 1.25)
    col = col * lit[..., None] * (1 - ((yy % 34 < 2) * 0.25))[..., None]
    s.img = lerp(s.img, np.clip(col, 0, 255), a[..., None])

def tent(s, x=0.55, y=0.83, size=0.2, glow=False):
    W, H = s.w, s.h; lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    cx, cy, tw, th = x * W, y * H, size * W, size * W * 0.55
    d.polygon([(cx, cy - th), (cx - tw / 2, cy), (cx + tw / 2, cy)], fill=(226, 120, 52, 255))
    d.polygon([(cx, cy - th), (cx - tw / 2, cy), (cx - tw * 0.05, cy)], fill=(176, 84, 36, 255))
    d.polygon([(cx - tw * 0.07, cy - th * 0.5), (cx + tw * 0.08, cy - th * 0.5), (cx + tw * 0.12, cy), (cx - tw * 0.12, cy)], fill=((255, 214, 130, 255) if glow else (60, 40, 30, 255)))
    lay = lay.filter(ImageFilter.GaussianBlur(0.8)); a = np.asarray(lay, np.float32) / 255.0
    if glow:
        g = np.exp(-(((s.xx - cx) / (tw * 1.3)) ** 2 + ((s.yy - (cy - th * 0.3)) / (th * 1.2)) ** 2))
        s.img = s.img + g[..., None] * C(255, 160, 70) * 0.55
    s.img = lerp(s.img, a[..., :3] * 255, a[..., 3:4])
    if glow:
        fx, fy = (x + size * 0.85) * W, (y + 0.025) * H
        g = np.exp(-(((s.xx - fx) / 70) ** 2 + ((s.yy - fy) / 55) ** 2)); s.img = s.img + g[..., None] * C(255, 150, 50) * 0.9
        s.img[int(fy) - 6:int(fy) + 4, int(fx) - 5:int(fx) + 5] = C(255, 220, 130)

def snowfall(s, n=700):
    rng = np.random.default_rng(s.seed + 5); lay = Image.new('RGBA', (s.w, s.h), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for _ in range(n):
        x, y, r = rng.uniform(0, s.w), rng.uniform(0, s.h), rng.uniform(1, 3.2); d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, int(rng.uniform(120, 230))))
    lay = lay.filter(ImageFilter.GaussianBlur(0.9)); a = np.asarray(lay, np.float32) / 255.0; s.img = lerp(s.img, a[..., :3] * 255, a[..., 3:4])

def flowers(s, y_range=(0.7, 1.0), n=1800, colors=((250, 244, 220), (244, 205, 70), (200, 90, 150))):
    rng = np.random.default_rng(s.seed + 6); lay = Image.new('RGBA', (s.w, s.h), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for _ in range(n):
        k = rng.random() ** 0.7; y = lerp(y_range[0], y_range[1], k) * s.h; x = rng.uniform(0, s.w); r = 1 + 3.5 * k; c = colors[rng.integers(len(colors))]
        d.ellipse([x - r, y - r * 0.8, x + r, y + r * 0.8], fill=c + (255,))
    lay = lay.filter(ImageFilter.GaussianBlur(0.6)); a = np.asarray(lay, np.float32) / 255.0; s.img = lerp(s.img, a[..., :3] * 255, a[..., 3:4])

def scene(kind, time, seed, w=1600, h=1000):
    s = Scene(w, h, time, seed)
    if kind == 'hero':
        mountains(s, 5, 0.44, 0.62, seed, 0.5, 0.055, 0.34); s.mist(0.60, 0.06, 0.5)
        s.ground(0.66, C(70, 104, 60), C(34, 62, 36), seed=4, curve=0.05); river(s, 0.67, 1.0, 0.5, 0.2, 0.012, 0.11)
        s.conifers(90, (0.64, 0.98), (0.05, 0.3), (0, 1), 1)
    elif kind == 'neelum':
        mountains(s, 4, 0.46, 0.55, seed, 0.55, 0.06, 0.32); s.mist(0.6, 0.05, 0.45)
        s.ground(0.64, C(78, 112, 62), C(30, 58, 34), seed=4, curve=0.04); river(s, 0.65, 1.0, 0.52, 0.17, 0.012, 0.13)
        s.conifers(70, (0.64, 0.99), (0.05, 0.34), (0, 1), 2)
    elif kind == 'baboon':
        mountains(s, 4, 0.5, 0.35, seed, 0.6, 0.06, 0.28)
        s.ground(0.6, C(118, 150, 70), C(52, 92, 44), seed=4, curve=0.06); flowers(s, (0.66, 1.0))
        s.conifers(40, (0.58, 0.98), (0.06, 0.38), (0, 0.28), 3); s.conifers(40, (0.58, 0.98), (0.06, 0.38), (0.74, 1.0), 4)
    elif kind == 'ratti':
        mountains(s, 5, 0.38, 0.65, seed, 0.3, 0.05, 0.36); s.mist(0.52, 0.05, 0.35)
        s.ground(0.54, C(120, 118, 108), C(70, 70, 66), seed=4, blades=False, curve=0.03); s.water(0.56, (36, 96, 124), 0.82)
        s.ground(0.9, C(110, 108, 100), C(60, 62, 58), seed=7, blades=False, curve=0.05)
        s.conifers(30, (0.55, 0.62), (0.03, 0.07), (0, 1), 5)
    elif kind == 'sharda':
        mountains(s, 4, 0.5, 0.4, seed, 0.55, 0.06, 0.3)
        s.ground(0.74, C(116, 128, 72), C(62, 86, 44), seed=4, curve=0.03); arches(s, 0.5, 0.9, 0.44, 0.52)
        s.conifers(26, (0.7, 0.99), (0.06, 0.3), (0, 0.42), 6)
    elif kind == 'taobut':
        mountains(s, 4, 0.4, 0.5, seed, 0.5, 0.07, 0.3); s.mist(0.58, 0.05, 0.4)
        s.ground(0.58, C(110, 130, 74), C(52, 80, 42), seed=4, curve=0.1)
        for i, yy in enumerate((0.66, 0.74, 0.82, 0.9)): s.ground(yy, C(130, 150, 80) * (1 - i * 0.07), C(60, 90, 44), seed=10 + i, curve=0.02)
        rng = np.random.default_rng(seed); s.houses([(rng.uniform(0.1, 0.9), rng.uniform(0.62, 0.95), rng.uniform(0.6, 1.3)) for _ in range(16)], 1.0, seed)
        s.conifers(24, (0.6, 0.98), (0.05, 0.22), (0, 1), 7)
    elif kind == 'arang':
        mountains(s, 4, 0.44, 0.45, seed, 0.6, 0.06, 0.32)
        s.ground(0.6, C(92, 140, 64), C(40, 90, 40), seed=4, curve=0.08); flowers(s, (0.7, 1.0), 900)
        s.houses([(0.62, 0.7, 1.0), (0.69, 0.74, 1.2), (0.55, 0.76, 1.1), (0.76, 0.8, 1.4), (0.46, 0.82, 1.3)], 1.1, seed)
        s.conifers(60, (0.6, 0.99), (0.06, 0.36), (0, 1), 8)
    elif kind == 'loc':
        mountains(s, 5, 0.42, 0.45, seed, 0.5, 0.06, 0.32); s.mist(0.6, 0.06, 0.5)
        s.ground(0.84, C(96, 100, 92), C(52, 54, 52), seed=4, blades=False); fence(s, 0.92, 0.0, 1.0, 0.16)
    elif kind == 'trail':
        mountains(s, 4, 0.46, 0.5, seed, 0.5, 0.06, 0.32); s.ground(0.6, C(112, 136, 78), C(54, 86, 46), seed=4, curve=0.06)
        road(s, 0.62, 1.0, 0.5, 0.16, (150, 128, 100)); tent(s, 0.66, 0.74, 0.1); s.conifers(46, (0.6, 0.99), (0.06, 0.34), (0, 1), 9)
    elif kind == 'camp':
        mountains(s, 4, 0.5, 0.4, seed, 0.5, 0.06, 0.3); s.ground(0.7, C(70, 96, 62), C(30, 50, 34), seed=4, curve=0.05)
        tent(s, 0.5, 0.86, 0.3, glow=True); s.conifers(40, (0.66, 0.99), (0.06, 0.34), (0, 1), 10)
    elif kind == 'winter':
        mountains(s, 5, 0.42, 0.95, seed, 0.0, 0.06, 0.34); s.ground(0.66, C(228, 236, 246), C(190, 204, 224), seed=4, curve=0.05, grain=0.35)
        s.conifers(60, (0.64, 0.99), (0.06, 0.34), (0, 1), 11, dark=(34, 58, 56), light=(120, 150, 150)); snowfall(s)
    elif kind == 'village':
        mountains(s, 4, 0.5, 0.45, seed, 0.5, 0.06, 0.3); s.ground(0.68, C(100, 126, 70), C(46, 78, 40), seed=4, curve=0.05)
        s.houses([(0.3, 0.76, 1.6), (0.45, 0.8, 1.8), (0.62, 0.78, 1.6), (0.75, 0.86, 2.0), (0.2, 0.88, 2.0)], 1.3, seed); s.conifers(40, (0.66, 0.99), (0.06, 0.3), (0, 1), 12)
    elif kind == 'road':
        mountains(s, 4, 0.44, 0.5, seed, 0.5, 0.06, 0.32); s.ground(0.58, C(104, 124, 80), C(60, 74, 52), seed=4, curve=0.06, blades=False)
        road(s, 0.6, 1.0, 0.5, 0.2); s.conifers(36, (0.6, 0.99), (0.06, 0.3), (0, 1), 13)
    return s.finish()

SCENES = {
    'neelum': ('neelum', 'day', 3), 'baboon': ('baboon', 'gold', 5), 'ratti': ('ratti', 'day', 8), 'sharda': ('sharda', 'gold', 12),
    'taobut': ('taobut', 'dawn', 14), 'arang': ('arang', 'day', 17), 'loc': ('loc', 'dusk', 21),
    'adventure': ('trail', 'gold', 23), 'camp': ('camp', 'dusk', 27), 'winter': ('winter', 'mist', 31), 'plan': ('road', 'day', 35), 'culture': ('village', 'dawn', 41),
}
GALLERY = {
    'neelum': [('neelum', 'dawn', 103), ('neelum', 'gold', 104)], 'baboon': [('baboon', 'day', 105), ('baboon', 'dawn', 106)],
    'ratti': [('ratti', 'gold', 107), ('ratti', 'mist', 108)], 'sharda': [('sharda', 'day', 109), ('sharda', 'dusk', 110)],
    'taobut': [('taobut', 'gold', 111), ('taobut', 'day', 112)], 'arang': [('arang', 'gold', 113), ('arang', 'dawn', 114)],
    'loc': [('loc', 'gold', 115), ('loc', 'mist', 116)],
}
if __name__ == '__main__':
    out = sys.argv[1]; only = sys.argv[2:]; os.makedirs(out, exist_ok=True)
    jobs = [('hero', ('hero', 'gold', 1), (1600, 900))] + [(n, v, (1600, 1000)) for n, v in SCENES.items()]
    for n, vs in GALLERY.items(): jobs += [(f'{n}-{"bc"[i]}', v, (1600, 1000)) for i, v in enumerate(vs)]
    for name, (kind, time, seed), (w, h) in jobs:
        if only and name not in only: continue
        scene(kind, time, seed, w, h).save(f'{out}/{name}.png'); print(name, flush=True)
    if not only or 'crafts' in only:
        im = Image.fromarray(np.clip(weave(1600, 1000, 7, [(170, 40, 50), (232, 196, 90), (28, 90, 84), (240, 232, 214), (40, 36, 60)]), 0, 255).astype(np.uint8)); im.save(f'{out}/crafts.png'); print('crafts')
