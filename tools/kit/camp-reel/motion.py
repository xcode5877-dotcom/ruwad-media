# Ruwad camp reel v2 «عطلتين»: stills that actually move.
# Per scene: Ken Burns + 2-layer parallax, procedural foam / smoke / bubbles / sparks / glow / rain, caption pop-in.
# 21/12: whip direction fixed (used to leave black bars mid-transition); timed 'overlays' list added.
# Usage: motion.py SCENES.json OUT.mp4   (frames piped to ffmpeg; 30 fps, 1080x1920)
import json, sys, math, subprocess
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageChops

W, H, FPS = 1080, 1920, 30
PW, PH = 512, 768          # particle layer resolution, in source-image space (2:3)
cfg = json.load(open(sys.argv[1])); out = sys.argv[2]
rng = np.random.default_rng(2012)

def hexc(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def load_bg(p):
    im = Image.open(p).convert('RGB')
    s = max(W * 1.25 / im.width, H * 1.25 / im.height)
    return im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)

def ease(t): return t * t * (3 - 2 * t)

def camera(bg, t, mv, focus):
    # output-aspect crop that pushes in toward focus (fx, fy in 0..1 of bg)
    if mv == 'punch': z = 1.0 + 0.12 * (1 - math.exp(-t * 6))
    elif mv == 'out': z = 1.10 - 0.10 * ease(t)
    elif mv == 'hold': z = 1.04
    else: z = 1.0 + 0.12 * ease(t)
    cw0 = min(bg.width, bg.height * W / H); cw = cw0 / z; ch = cw * H / W
    fx, fy = focus
    dx = (0.5 - t) * 0.05 * bg.width if mv == 'pan' else 0
    cx = min(max(fx * bg.width + dx, cw / 2), bg.width - cw / 2)
    cy = min(max(fy * bg.height, ch / 2), bg.height - ch / 2)
    return (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)

def apply_grow(bg, g, tt):
    out = bg
    for e in g:
        x0, y0, x1, y1 = [int(v * (bg.width if i % 2 == 0 else bg.height)) for i, v in enumerate(e['box'])]
        k = min(1, max(0, (tt - e.get('start', 0.2)) / e.get('dur', 0.9))); k = 1 - (1 - k) ** 3
        f = 1 + (e.get('to', 1.35) - 1) * k + 0.025 * math.sin(tt * 7) * k
        if f <= 1.001: continue
        reg = bg.crop((x0, y0, x1, y1)); nh = int((y1 - y0) * f); nw = int((x1 - x0) * (1 + (f - 1) * 0.35))
        reg = reg.resize((nw, nh), Image.BILINEAR)
        m = Image.new('L', (nw, nh), 0); ImageDraw.Draw(m).ellipse((nw * .08, 0, nw * .92, nh * 1.6), fill=255)
        m = m.filter(ImageFilter.GaussianBlur(nw * 0.06))
        if out is bg: out = bg.copy()
        out.paste(reg, (x0 - (nw - (x1 - x0)) // 2, y1 - nh), m)
    return out

def render_bg(bg, t, mv, focus, par, grow=None, tt=0):
    if grow: bg = apply_grow(bg, grow, tt)
    box = camera(bg, t, mv, focus)
    global LASTBOX; LASTBOX = box
    base = bg.transform((W, H), Image.EXTENT, box, Image.BILINEAR)
    if par:  # foreground band (lower part) drifts faster = parallax depth
        y0 = int(H * par)
        sh = int(18 * math.sin(t * math.pi) + 26 * t)
        fg = base.crop((0, y0, W, H)).resize((W + 2 * sh, H - y0 + sh), Image.BILINEAR).crop((sh, 0, sh + W, H - y0))
        m = Image.linear_gradient('L').resize((W, H - y0)).point(lambda v: min(255, v * 3))
        base.paste(fg, (0, y0), m)
    return base

# ---------- particle systems (each returns RGBA layer at PW x PH, additive-ish) ----------
class Foam:
    def __init__(s, p):
        s.x, s.y = p['x'] * PW, p['y'] * PH; s.cols = [hexc(c) for c in p.get('colors', ['#ff2fb3', '#3ee08a'])]
        s.t0 = p.get('start', 0.3); s.h = p.get('height', 0.35) * PH; s.w = p.get('width', 0.12) * PW
        n = 90; s.b = [(rng.random(), rng.normal(0, 1), rng.random(), rng.integers(len(s.cols))) for _ in range(n)]
    def draw(s, d, t):
        if t < s.t0: return
        k = min(1, (t - s.t0) / 1.1); k = 1 - (1 - k) ** 3
        for (u, side, sz, ci) in s.b:
            if u > k: continue
            yy = s.y - s.h * u ** 0.8
            spread = s.w * (0.35 + 1.4 * u ** 1.6)
            xx = s.x + side * spread * 0.45 + 6 * math.sin(t * 5 + u * 20)
            r = (4 + 10 * sz) * (0.6 + 0.6 * (1 - abs(u - k * 0.8)))
            c = s.cols[ci]
            d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=c + (150,))
            d.ellipse((xx - r * .45, yy - r * .7, xx - r * .05, yy - r * .3), fill=(255, 255, 255, 120))

class Smoke:
    def __init__(s, p):
        s.x, s.y = p['x'] * PW, p['y'] * PH; s.cols = [hexc(c) for c in p.get('colors', ['#ff2fb3', '#3ee08a'])]
        s.t0 = p.get('start', 0.2); s.rate = p.get('rate', 22); s.rise = p.get('rise', 190)
        s.seed = [(rng.random() * 6.28, rng.normal(0, 1), rng.integers(len(s.cols))) for _ in range(400)]
    def draw(s, d, t):
        if t < s.t0: return
        n = int((t - s.t0) * s.rate)
        for i in range(max(0, n - 70), n):
            ph, dr, ci = s.seed[i % 400]; age = (t - s.t0) - i / s.rate
            if age < 0: continue
            yy = s.y - s.rise * age; xx = s.x + 30 * math.sin(age * 2.2 + ph) * (0.4 + age) + dr * 10 * age
            r = 10 + 40 * age; a = int(max(0, 70 * (1 - age / 2.6)))
            if a <= 0: continue
            d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=s.cols[ci] + (a,))

class Bubbles:
    def __init__(s, p):
        s.x, s.y, s.w = p['x'] * PW, p['y'] * PH, p.get('width', 0.2) * PW; s.c = hexc(p.get('color', '#bff8ff'))
        s.b = [(rng.random(), rng.random(), 3 + 7 * rng.random(), 0.6 + rng.random()) for _ in range(60)]
    def draw(s, d, t):
        for (u, ph, r, sp) in s.b:
            age = (t * sp + ph * 3) % 2.2
            yy = s.y - age * 160; xx = s.x + (u - 0.5) * s.w + 8 * math.sin(age * 6 + ph * 9)
            a = int(200 * (1 - age / 2.2))
            d.ellipse((xx - r, yy - r, xx + r, yy + r), outline=s.c + (a,), width=2)

class Sparks:
    def __init__(s, p):
        s.x, s.y = p['x'] * PW, p['y'] * PH; s.c = hexc(p.get('color', '#fff3a0')); s.t0 = p.get('start', 0.3)
        s.s = [(rng.random() * 6.28, 60 + 140 * rng.random(), rng.random() * 0.9) for _ in range(70)]
    def draw(s, d, t):
        for (ang, v, delay) in s.s:
            age = ((t - s.t0 - delay) % 1.1)
            if t - s.t0 - delay < 0: continue
            x0 = s.x + math.cos(ang) * v * age; y0 = s.y + math.sin(ang) * v * age + 120 * age * age
            x1 = x0 - math.cos(ang) * 10; y1 = y0 - math.sin(ang) * 10
            a = int(255 * (1 - age / 1.1)); d.line((x0, y0, x1, y1), fill=s.c + (a,), width=3)

class Glow:  # pulsing light spots (robot eyes, phone screen, bulbs)
    def __init__(s, p):
        s.pts = [(x * PW, y * PH) for x, y in p['pts']]; s.c = hexc(p.get('color', '#3ee08a'))
        s.r = p.get('r', 0.03) * PW; s.t0 = p.get('start', 0.4); s.mode = p.get('mode', 'on')
    def draw(s, d, t):
        if t < s.t0: return
        k = min(1, (t - s.t0) / 0.25)
        pul = 0.75 + 0.25 * math.sin((t - s.t0) * (9 if s.mode == 'on' else 3))
        for (x, y) in s.pts:
            for j in range(5, 0, -1):
                rr = s.r * j * 0.7; a = int(60 * k * pul * (6 - j) / 5)
                d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=s.c + (a,))
            rr = s.r * 0.45; d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(235, 255, 240, int(255 * k)))

class Rain:
    def __init__(s, p):
        s.box = [v * PW if i % 2 == 0 else v * PH for i, v in enumerate(p['box'])]
        s.d = [(rng.random(), rng.random(), 0.8 + rng.random()) for _ in range(90)]
    def draw(s, d, t):
        x0, y0, x1, y1 = s.box
        for (u, ph, sp) in s.d:
            yy = y0 + ((ph + t * sp * 1.6) % 1) * (y1 - y0); xx = x0 + u * (x1 - x0)
            d.line((xx, yy, xx - 3, yy + 16), fill=(220, 235, 255, 110), width=1)

KIND = dict(foam=Foam, smoke=Smoke, bubbles=Bubbles, sparks=Sparks, glow=Glow, rain=Rain)

def text_layer(path, t, start):
    im = Image.open(path).convert('RGBA')
    if t < start: return None
    k = min(1, (t - start) / 0.28); s = 0.86 + 0.14 * (1 - (1 - k) ** 3) + 0.04 * math.sin(k * math.pi)
    a = im.getchannel('A').point(lambda v: int(v * min(1, k * 1.6)))
    im.putalpha(a)
    if abs(s - 1) > 0.005:
        nw, nh = int(W * s), int(H * s); im2 = im.resize((nw, nh), Image.BILINEAR)
        c = Image.new('RGBA', (W, H)); c.paste(im2, ((W - nw) // 2, (H - nh) // 2)); im = c
    return im

ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
XF = cfg.get('xfade', 0.18)
scenes = []
for sc in cfg['scenes']:
    bg = load_bg(sc['bg']) if sc.get('bg') else None
    fx = [KIND[e['type']](e) for e in sc.get('fx', [])]
    ov = sc.get('overlay'); ovs = {}
    scenes.append((sc, bg, fx, ov))

def frame(si, t):
    sc, bg, fx, ov = scenes[si]; d = sc['dur']; u = t / d
    if bg is not None: img = render_bg(bg, u, sc.get('move', 'in'), sc.get('focus', (0.5, 0.35)), sc.get('parallax', 0.55), sc.get('grow'), t)
    else: img = Image.open(sc['card']).convert('RGB').resize((W, H))
    if fx:
        lay = Image.new('RGBA', (PW, PH), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay, 'RGBA')
        for e in fx: e.draw(dr, t)
        sx, sy = PW / bg.width, PH / bg.height; b = LASTBOX
        lay = lay.filter(ImageFilter.GaussianBlur(sc.get('blur', 3.0))).transform((W, H), Image.EXTENT, (b[0]*sx, b[1]*sy, b[2]*sx, b[3]*sy), Image.BILINEAR)
        glow = lay.filter(ImageFilter.GaussianBlur(14))
        img = img.convert('RGBA'); img.alpha_composite(glow); img.alpha_composite(lay); img = img.convert('RGB')
    if sc.get('flash') is not None and 0 <= t - sc['flash'] < 0.12:
        img = Image.blend(img, Image.new('RGB', (W, H), (255, 255, 255)), 0.55 * (1 - (t - sc['flash']) / 0.12))
    if ov:
        tl = text_layer(ov, t, sc.get('text_at', 0.15))
        if tl: img = img.convert('RGBA'); img.alpha_composite(tl); img = img.convert('RGB')
    for o in sc.get('overlays', []):   # extra timed layers: {"p":png,"at":s,"to":s}
        if o['at'] <= t < o.get('to', 99):
            tl = text_layer(o['p'], t, o['at'])
            if tl: img = img.convert('RGBA'); img.alpha_composite(tl); img = img.convert('RGB')
    if sc.get('grade') == 'cold':
        img = Image.blend(img, ImageChops.multiply(img, Image.new('RGB', (W, H), (190, 205, 225))), 0.55)
    return img

cuts = []; T = 0
for si, (sc, *_r) in enumerate(scenes):
    n = int(round(sc['dur'] * FPS))
    for f in range(n):
        t = f / FPS; img = frame(si, t)
        # whip transition into next scene: last XF seconds slide-blur toward next frame
        if si + 1 < len(scenes) and t > sc['dur'] - XF:
            k = (t - (sc['dur'] - XF)) / XF; nxt = frame(si + 1, 0)
            off = int(W * ease(k)); dirn = scenes[si + 1][0].get('whip', 1)
            a = img.transform((W, H), Image.AFFINE, (1, 0, off * dirn, 0, 1, 0)).filter(ImageFilter.BoxBlur(18 * math.sin(k * math.pi)))
            b = nxt.transform((W, H), Image.AFFINE, (1, 0, -(W - off) * dirn, 0, 1, 0)).filter(ImageFilter.BoxBlur(18 * math.sin(k * math.pi)))
            c = Image.new('RGB', (W, H)); c.paste(a, (0, 0));
            mask = Image.new('L', (W, H), 0); ImageDraw.Draw(mask).rectangle(((W - off) if dirn > 0 else 0, 0, W if dirn > 0 else off, H), fill=255)
            c = Image.composite(b, a, mask); img = c
        ff.stdin.write(img.tobytes())
    T += sc['dur']; cuts.append(round(T, 3))
ff.stdin.close(); ff.wait()
json.dump({'cuts': cuts[:-1], 'total': T}, open(out + '.json', 'w'))
print(cuts)
