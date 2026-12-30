"""The Vignette 1.0 launch reel, room look. python3 reel.py <lang> prep | still <t...> | render <out.mp4> [<out-4k.mp4>]
1080x1920, 30 fps. Type: Inter Tight only (the site's display face); JetBrains Mono only inside the folder card, as on the site.
Colours: the site's tokens; one accent, the site's green."""
import sys, json, math, subprocess
from functools import lru_cache
from pathlib import Path
import numpy as np
from PIL import Image as I, ImageDraw as D, ImageFont as F, ImageFilter as FX, ImageOps
from grade import neutro as GRADE   # Daniel chose the neutral grade (C), 2026-12-29

ROOT = Path(__file__).resolve().parent           # launch-2026/: the timelines and the work folders
REPO = ROOT.parent                                 # fonts/, brand/, tools/
TAKES = Path('/Users/daniel/Desktop/vignette/intro-video')
REC = Path('/Users/daniel/Documents/Workspace/vignette-docs-media/output/launch-video')
PHOTOS = TAKES / 'muestras' / 'fotos'   # Daniel's own action photos (his, used with his OK); not in git
DOCS = Path('/Users/daniel/Documents/Workspace/vignette-docs-media/output')
MUSIC = TAKES / 'music' / 'lnplusmusic-upbeat-upbeat-music-649038.mp3'   # Pixabay Content License
SWIFT = REPO / 'tools' / 'person-mask.swift'
W, H, FPS = 1080, 1920, 30
BG, SURFACE, LINE = (10, 11, 13), (18, 20, 24), (34, 38, 44)
INK, FAINT, GREEN = (238, 240, 242), (134, 142, 151), (107, 239, 160)

LANG = sys.argv[1]
CFG = json.loads((ROOT / f'{LANG}.json').read_text())
WORK = ROOT / f'work-{LANG}'

# ---------- the timeline: each scene is one take, trimmed in its pauses ----------
SC = []; t0 = 0.
for s in CFG['scenes']:
    d = s['out'] - s['in']; SC.append(dict(s, a=t0, b=t0 + d)); t0 += d
END = t0
def scene_at(t): return next((i for i, s in enumerate(SC) if s['a'] <= t < s['b']), len(SC) - 1)
def loc(i, t): return t - SC[i]['a'] + SC[i]['in']          # time inside the take

# ---------- easing ----------
def cl(v): return min(1., max(0., v))
def land(t, a, b): return 1 - (1 - cl((t - a) / (b - a))) ** 4
def travel(t, a, b):
    u = cl((t - a) / (b - a)); return u * u * u * (u * (6 * u - 15) + 10)
def lerp(a, b, u): return a + (b - a) * u
def keys(t, ks):
    """Piecewise travel between keyframes [(t, value...)]: the camera never stops dead inside a move."""
    if t <= ks[0][0]: return ks[0][1:]
    for (ta, *va), (tb, *vb) in zip(ks, ks[1:]):
        if t <= tb: u = travel(t, ta, tb); return tuple(lerp(x, y, u) for x, y in zip(va, vb))
    return ks[-1][1:]

# ---------- type ----------
@lru_cache(64)
def font(name, px, wght):
    f = F.truetype(str(REPO / 'fonts' / name), round(px)); f.set_variation_by_axes([wght]); return f
def sans(px, w): return font('InterTight.ttf', px, w)
def mono(px, w=450): return font('JetBrainsMono.ttf', px, w)
def text_layer(s, f, fill, track=0.):
    asc, desc = f.getmetrics(); x = 0; adv = []
    for ch in s: adv.append(x); x += f.getlength(ch) + track * f.size
    k = I.new('RGBA', (int(x - track * f.size) + 6, asc + desc + 4)); d = D.Draw(k)
    for ch, ax in zip(s, adv): d.text((ax + 3, 2), ch, font=f, fill=fill)
    return k
def put(bg, k, cx, cy, op=1.):
    if op <= .01: return
    if op < 1: k = k.copy(); k.putalpha(k.getchannel('A').point(lambda v: round(v * op)))
    x, y = round(cx - k.width / 2), round(cy - k.height / 2)
    l, t = max(0, -x), max(0, -y)
    if l >= k.width or t >= k.height: return
    if l or t: k = k.crop((l, t, k.width, k.height)); x += l; y += t
    if x < bg.width and y < bg.height: bg.alpha_composite(k, (x, y))

# ---------- captions: the speech, word for word ----------
CAP_Y = 1250   # chest height; centred at 482 so every line stays inside x 120-845, clear of the apps' buttons
def caption(bg, t):
    i = scene_at(t)
    for a, b, s, *mark in SC[i].get('captions', []):
        la = loc(i, t)
        if a <= la < b:
            f = sans(56, 600); k = text_layer(s, f, INK + (255,), -.01)
            if k.width > 660: f = sans(56 * 660 / k.width, 600); k = text_layer(s, f, INK + (255,), -.01)
            px, py = 26, 12; plate = I.new('RGBA', (k.width + 2 * px, k.height + 2 * py))
            D.Draw(plate).rounded_rectangle((0, 0, plate.width - 1, plate.height - 1), 18, fill=BG + (190,)); plate.alpha_composite(k, (px, py))
            if mark:   # the one accent: a green line drawn through the words it marks, landing on its word
                word, at = mark[0], mark[1]; j = s.index(word); x0 = px + 3 + f.getlength(s[:j]); x1 = x0 + f.getlength(word)
                u = land(la, at - .30, at); y = py + f.getmetrics()[0] * .62
                if u > 0: D.Draw(plate).line((x0 - 4, y, x0 - 4 + (x1 - x0 + 8) * u, y), fill=GREEN + (255,), width=6)
            put(bg, plate, 482, CAP_Y + 10 * (1 - land(la, a, a + .18)), cl((la - a) / .1))

# ---------- footage ----------
def crop_for(s):
    fx, fy = s['face']; tw = {'close': 1020, 'medium': 1270, 'wide': 2160}[s['shot']]; th = round(tw * 16 / 9)
    at = {'close': .40, 'medium': .45, 'wide': .5}[s['shot']]
    if s['shot'] == 'wide': return 0, 0, 2160, 3840
    x0 = min(2160 - tw, max(0, round(fx * 2160 - tw / 2))); y0 = min(3840 - th, max(0, round(fy * 3840 - at * th)))
    return x0, y0, tw, th
def prep():
    WORK.mkdir(exist_ok=True)
    for i, s in enumerate(SC):
        d = WORK / f's{i + 1}'
        if (d / 'ok').exists() or s['kind'] not in ('face', 'rec'): continue
        d.mkdir(exist_ok=True)
        if s['kind'] == 'face':
            x0, y0, tw, th = crop_for(s)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(s['in']), '-t', str(s['out'] - s['in'] + .5), '-i', str(TAKES / s['take']),
                            '-vf', f'fps={FPS},crop={tw}:{th}:{x0}:{y0}' + (',' + CFG['denoise'] if CFG.get('denoise') else ''), '-q:v', '1', str(d / '%05d.jpg')], check=True)
            if s.get('title'): subprocess.run(['swift', str(SWIFT), str(d)], check=True, capture_output=True)
        else:
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(REC / LANG / s['rec']), '-vf', f'fps={FPS}', '-q:v', '2', str(d / '%05d.jpg')], check=True)
        (d / 'ok').touch(); print('prepared', d.name, len(list(d.glob('*.jpg'))), 'frames')

def push_box(size, z, cy=860):
    """The part of a frame that a push of z (centred at x 540, y cy of the output) shows, in that frame's own pixels."""
    kx, ky = size[0] / W, size[1] / H
    return (kx * (540 - 540 / z), ky * (cy - cy / z), min(size[0], kx * (540 + 540 / z)), min(size[1], ky * (cy + (H - cy) / z)))
def face_frame(i, n, z):
    """Take frame n of scene i, pushed in by z: cropped, pushed and scaled to 1080 in one resample, then graded at that size."""
    d = WORK / f's{i + 1}'; n = max(1, min(n, len(list(d.glob('[0-9]*.jpg')))))
    src = I.open(d / f'{n:05d}.jpg').convert('RGB'); im = src.resize((W, H), I.Resampling.LANCZOS, box=push_box(src.size, z))
    g = GRADE(np.asarray(im).astype(np.float32) / 255)
    rgb = I.fromarray((g * 255 + .5).astype(np.uint8)).filter(FX.UnsharpMask(radius=1.6, percent=50, threshold=3)).convert('RGBA'); m = None   # the takes are soft at the source
    mp = d / f'{n:05d}.mask.png'
    if mp.exists():
        mk = I.open(mp).convert('L'); m = mk.resize((W, H), I.Resampling.BICUBIC, box=push_box(mk.size, z)).point(lambda v: round(255 * cl((v - 90) / 120))).filter(FX.GaussianBlur(1.2))
    return rgb, m
def push(im, z, cy=860):
    return im.transform(im.size, I.Transform.AFFINE, (1 / z, 0, 540 - 540 / z, 0, 1 / z, cy - cy / z), I.Resampling.BICUBIC)

def wall_title(i, t, parts):
    """Words on the wall above Daniel's head, behind him. parts: [(text, weight, appears at, leaves at or None)] on one line."""
    s = SC[i]; la = loc(i, t); n = round((t - s['a']) * FPS) + 1
    z = 1 + .065 * (t - s['a']) / (s['b'] - s['a']); src, m = face_frame(i, n, z)
    bg = src.copy(); layer = I.new('RGBA', (W, H)); ks = []
    for text, wght, at, gone, px in parts:
        k = text_layer(text, sans(px, wght), BG + (255,), -.045 if wght > 500 else -.03); ks.append((k, at, gone))
    ic = s['title'].get('icon')
    if ic:
        up = land(la, ic['at'] - .42, ic['at'] + .02); icon = I.open(REPO / 'brand' / 'app-icon.png').convert('RGBA').resize((ic['size'], ic['size']), I.Resampling.LANCZOS)
        put(layer, icon, 540, ic['y'] + 220 * (1 - up), cl((la - ic['at'] + .42) / .1))
    vis = [(k, at, gone) for k, at, gone in ks if la >= at - .45 and (gone is None or la < gone + .5)]
    total = sum(k.width for k, _, _ in vis) + 22 * (len(vis) - 1); x = 540 - total / 2; base = s['title']['y']
    for k, at, gone in vis:
        up = land(la, at - .42, at + .02); y = base + 260 * (1 - up)
        if gone is not None: y -= 420 * travel(la, gone, gone + .45)
        out = s['title'].get('exit')
        if out is not None: y -= 520 * travel(la, out, out + .5)
        put(layer, k, x + k.width / 2, y); x += k.width + 22
    bg.alpha_composite(layer.filter(FX.GaussianBlur(.6)))
    if s.get('cards'): bg.alpha_composite(cards_layer(s['cards'], la))
    if m is not None: person = src.copy(); person.putalpha(m); bg.alpha_composite(person)
    return bg

# ---------- Daniel's photos: prints that run along the wall behind him while he says he's an action photographer ----------
@lru_cache(32)
def card_img(name, h):
    im = ImageOps.exif_transpose(I.open(next(PHOTOS.glob(f'{name}.*')))).convert('RGB'); im.thumbnail((1400, 1400)); w = round(im.width * h / im.height)
    im = im.resize((w, h), I.Resampling.LANCZOS).convert('RGBA'); r = I.new('L', (w, h), 0); D.Draw(r).rounded_rectangle((0, 0, w - 1, h - 1), 10, fill=255); im.putalpha(r)
    pad = 30; k = I.new('RGBA', (w + 2 * pad, h + 2 * pad)); k.alpha_composite(im, (pad, pad)); return k   # flat, no shadow: nothing else in the reel casts one
def cards_layer(c, la):
    """A row of prints travelling left; each one drops onto the wall as it enters, and the row leaves upward before the title rises."""
    h, gap = c['h'], 26; xs = []; x = 0
    for n in c['files']: k = card_img(n, h); xs.append((k, x)); x += k.width - 60 + gap
    l = la; x0 = W - c['speed'] * (l - c['from']); y = c['y'] - 760 * travel(l, c['exit'], c['exit'] + .45)
    layer = I.new('RGBA', (W, H))
    for k, ox in xs:
        cx = x0 + ox + k.width / 2
        if cx + k.width / 2 < 0 or cx - k.width / 2 > W: continue
        enter = c['from'] + (ox - 60) / c['speed']; u = land(l, enter, enter + .35)
        put(layer, k, cx, y + 90 * (1 - u))
    return layer

# ---------- the burst: the app's screens, four frames each, on "con todas sus funciones" ----------
@lru_cache(16)
def burst_img(path, cx):
    im = I.open(DOCS / path).convert('RGB'); cw = im.height * 9 / 16; x = min(im.width - cw, max(0, cx * im.width - cw / 2))
    return im.crop((round(x), 0, round(x + cw), im.height)).resize((W, H), I.Resampling.LANCZOS).convert('RGBA')
def burst(b, la, end):
    if la < b['at']: return None
    n = int((la - b['at']) * FPS); last = len(b['shots']) - 1; j = min(n // b['frames'], last); u = (n % b['frames'] + 1) / b['frames']
    if j == last:   # the last screen stays until the cut: one slow push over the time left, never a restart
        n0 = last * b['frames']; u = min(1., (n - n0 + 1) / max(b['frames'], round((end - b['at']) * FPS) - n0))
    path, cx = b['shots'][j]; return push(burst_img(path, cx), 1 + .05 * u, H / 2)

def scene_face(i, t):
    s = SC[i]
    if s.get('title'): return wall_title(i, t, [tuple(p) for p in s['title']['parts']])
    if s.get('burst'):
        k = burst(s['burst'], loc(i, t), s['out'])
        if k is not None: return k
    n = round((t - s['a']) * FPS) + 1; return face_frame(i, n, 1 + .06 * (t - s['a']) / (s['b'] - s['a']))[0]

# ---------- the app's own recordings ----------
@lru_cache(3)
def rec_frame(i, r):
    d = WORK / f's{i + 1}'; n = max(1, min(round(r * FPS) + 1, len(list(d.glob('*.jpg')))))
    return I.open(d / f'{n:05d}.jpg').convert('RGB')
def rec_view(i, r, cx, cy, cw):
    """A vertical window into the 2880x1736 recording, cw wide, cropped by the frame's edges like a close shot."""
    ch = cw * 16 / 9; cx = min(2880 - cw / 2, max(cw / 2, cx)); cy = min(1736 - ch / 2, max(ch / 2, cy))
    im = rec_frame(i, r); box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    return im.transform((W, H), I.Transform.EXTENT, box, I.Resampling.BICUBIC).convert('RGBA')
def scene_rec(i, t):
    s = SC[i]; la = loc(i, t); kind = s['view']
    if kind == 'mixer':
        r = min(la + s['offset'], s.get('rec_max', 1e9))   # rec_max: hold before the recording's last change, if the take outruns it
        cx, cy, cw = keys(r, s['cam'])
        return rec_view(i, r, cx, cy, cw)
    if kind == 'recipe':
        g = s['grid_at']
        if la < g:   # the recipe in Graph, real time
            r = la + s['offset']; cx, cy, cw = keys(la, s['cam_graph']); k = rec_view(i, r, cx, cy, cw)
        else:        # the run, four times faster: the counter and the label dots
            sp = s['speed']; r = s['grid_rec'] + (la - g) * sp; cx, cy, cw = keys(la, s['cam_grid']); k = rec_view(i, r, cx, cy, cw)
        return k

# ---------- the folder card ----------
def branch(d, x, y, up, last, c, w=4):
    d.line((x, y - up, x, y + (0 if last else 50)), fill=c, width=w); d.line((x, y, x + 38, y), fill=c, width=w)
def arrow(d, x, y, c, w=4):
    d.line((x, y, x + 40, y), fill=c, width=w); d.line((x, y, x + 14, y - 12), fill=c, width=w); d.line((x, y, x + 14, y + 12), fill=c, width=w)
def scene_card(i, t):
    s = SC[i]; la = loc(i, t); c = s['card']; k = I.new('RGBA', (W, H), BG + (255,))
    cam = travel(t, s['a'] - .3, s['b'] + .4); z = 1.0 + .06 * cam; dy = -70 * cam
    card = I.new('RGBA', (W + 260, 1060)); d = D.Draw(card)
    d.rounded_rectangle((0, 0, card.width - 1, card.height - 1), 40, fill=SURFACE + (255,), outline=LINE + (255,), width=3)
    f = mono(52); X = 190; Y = 130; lh = 128; tx = X + 64
    p0 = c['path_at']; path = c['folder'][:max(0, round(len(c['folder']) * cl((la - p0) / .32)))]
    d.text((X - 10, Y - 34), path, font=f, fill=FAINT)
    rows = [(1, c['files'][0], INK, c['arw_at'], False), (2, c['files'][0] + '.vignette.xmp', GREEN, c['xmp1_at'], True),
            (4, c['files'][1], INK, c['arw_at'] + .1, False), (5, c['files'][1] + '.vignette.xmp', GREEN, c['xmp2_at'], True)]
    for row, txt, col, at, typed in rows:
        yy = Y + lh * row; up = lh * (2 if row == 4 else 1) * .62 + (lh * .38 if row in (2, 4, 5) else 0)
        if typed:
            u = cl((la - (at - .52)) / .52); shown = txt[:round(len(txt) * u)]   # the last letter lands on its word
            if la >= at - .52:
                branch(d, X, yy, up, row == 5, LINE); d.text((tx, yy - 34), shown, font=f, fill=col)
                if u < 1: d.rectangle((tx + f.getlength(shown) + 4, yy - 30, tx + f.getlength(shown) + 30, yy + 30), fill=col)
        else:
            o = land(la, at, at + .35)
            if o > 0: branch(d, X, yy, up, False, LINE + (round(255 * o),)); d.text((tx - 30 * (1 - o), yy - 34), txt, font=f, fill=col + (round(255 * o),))
    on = land(la, c['note_at'] - .4, c['note_at'])
    if on > 0:
        yy = Y + lh * 3 - 8 - 14 * (1 - on); col = FAINT + (round(255 * on),); arrow(d, tx, yy, col); d.text((tx + 60, yy - 28), c['note'], font=sans(46, 500), fill=col)
    sc = card.resize((round(card.width * z), round(card.height * z)), I.Resampling.BICUBIC)
    k.alpha_composite(sc, (round(540 - sc.width / 2 + 60), round(300 + dy)))
    return k

def scene(i, t):
    s = SC[i]
    return {'face': scene_face, 'rec': scene_rec, 'card': scene_card}[s['kind']](i, t)

# ---------- joins ----------
def frame_at(t):
    i = scene_at(t); s = SC[i]; k = scene(i, t)
    j = s.get('in_from')
    if j and i:
        L = j.get('len', .34); u0 = t - s['a']
        if u0 < L:
            prev = scene(i - 1, t); u = travel(u0, 0, L)
            if j['type'] == 'rise':      # the new scene's surface rises from below and carries its top edge
                e = min(H - 1, round(H * (1 - u))); prev.alpha_composite(k.crop((0, e, W, H)), (0, e)); D.Draw(prev).line((0, e, W, e), fill=LINE + (255,), width=3); k = prev
            elif j['type'] == 'left':    # everything travels left together: the old world out, the new one in
                x = round(W * u); z = I.new('RGBA', (W, H)); z.alpha_composite(prev.crop((x, 0, W, H)), (0, 0))
                if x > 0: z.alpha_composite(k.crop((0, 0, x, H)), (W - x, 0))
                k = z
    caption(k, t)
    return k.convert('RGB')

def audio():
    """The voice of each take, trimmed at the same points, joined with 10 ms crossfades. Clean WAVs, if given, win."""
    parts = []
    for s in SC:
        src = TAKES / 'audio' / s['take'].replace('.mov', '.wav')
        parts += ['-ss', str(s['in']), '-t', str(s['out'] - s['in']), '-i', str(src if src.exists() else TAKES / s['take'])]
    n = len(SC); fc = ''.join(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo[a{k}];' for k in range(n))
    fc += ''.join(f'[a{k}]' for k in range(n)) + f'concat=n={n}:v=0:a=1[c];[c]{CFG["voice_chain"]}[v]'
    out = WORK / 'voice.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *parts, '-filter_complex', fc, '-map', '[v]', '-ar', '48000', str(out)], check=True); return out

def mix(v):
    """The track under the voice: its drop lands on the cut to scene 2; it dips under each word and ends with the reel."""
    m = CFG['music']; out = WORK / 'mix.wav'; ss = m['drop'] - SC[m['drop_on']]['a']
    fc = (f"[1:a]atrim=start={ss:.3f}:duration={END:.3f},asetpts=PTS-STARTPTS,aresample=48000,loudnorm=I=-16:TP=-2,volume={m['gain_db']}dB,"
          f"afade=t=out:st={END - 1.2:.3f}:d=1.2[m];[0:a]asplit[v][sc];[m][sc]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=300[d];"
          f"[v][d]amix=inputs=2:normalize=0,alimiter=limit=0.84[o]")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(v), '-i', str(MUSIC), '-filter_complex', fc, '-map', '[o]', '-ar', '48000', str(out)], check=True); return out

if __name__ == '__main__':
    mode = sys.argv[2]
    if mode == 'prep': prep(); print('length', round(END, 2), 's')
    elif mode == 'still':
        for x in sys.argv[3:]:
            t = float(x); frame_at(t).save(WORK / f'still-{t:05.2f}.jpg', quality=90)
    elif mode == 'render':
        out = sys.argv[3]; v = mix(audio()); N = round(END * FPS)
        cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', str(v),
               '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '256k', '-shortest',
               '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-tune', 'film',
               '-bsf:v', 'h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1', '-movflags', '+faststart', out]
        if len(sys.argv) > 4:   # a second, 2160x3840 copy for YouTube Shorts, which gives 4K uploads a better codec and bitrate
            cmd += ['-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '256k', '-shortest',
                    '-vf', 'scale=2160:3840:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-tune', 'film',
                    '-bsf:v', 'h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1', '-movflags', '+faststart', sys.argv[4]]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for n in range(N): p.stdin.write(frame_at(n / FPS).tobytes())
        p.stdin.close(); p.wait(); print('wrote', out, N, 'frames,', round(END, 2), 's')
