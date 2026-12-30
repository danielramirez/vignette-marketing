"""Grades for Daniel's talking takes. Each takes and returns float RGB 0..1 (H, W, 3)."""
import numpy as np

def _luma(a): return a[..., 0] * .2126 + a[..., 1] * .7152 + a[..., 2] * .0722

def _vignette(h, w, amount):
    y, x = np.ogrid[:h, :w]
    r = np.sqrt(((x - w / 2) / (w / 2)) ** 2 + ((y - h * .42) / (h * .62)) ** 2)
    return 1 - amount * np.clip(r - .35, 0, None) ** 2

def natural(a):
    """Highlights brought down so the wall stops outshining the face, a little contrast in the mids, a touch more colour."""
    L = _luma(a)
    hi = np.clip((L - .6) / .4, 0, 1) ** 1.5             # the wall
    a = a * (1 - .10 * hi[..., None])
    a = .5 + (a - .5) * 1.06                             # gentle contrast
    a = np.clip(a, 0, 1)
    g = _luma(a)[..., None]; a = g + (a - g) * 1.06      # saturation +6 %
    return np.clip(a * _vignette(*a.shape[:2], .10)[..., None], 0, 1)

def warm(a):
    """Natural, then warm highlights and slightly cool, muted shadows, as in the desk-setup reference."""
    a = natural(a); L = _luma(a)[..., None]
    hi = np.clip((L - .45) / .55, 0, 1); lo = np.clip((.45 - L) / .45, 0, 1)
    a = a + hi * np.array([.030, .010, -.025]) + lo * np.array([-.012, .004, .014])
    a = .5 + (a - .5) * 1.03
    g = _luma(a)[..., None]; a = g + (a - g) * .97
    return np.clip(a * _vignette(*a.shape[:2], .08)[..., None], 0, 1)

def warm2(a):
    """Warm, without washing out: blacks and whites set (about 1 % and 99 %), a gentle S-curve for contrast,
    more colour where there was little (the footage is very neutral), warm highlights and slightly cool shadows."""
    a = np.clip((a - .012) / (.965 - .012), 0, 1)                    # black and white points
    s = a * a * (3 - 2 * a); a = a + (s - a) * .28                    # S-curve
    L = _luma(a)[..., None]
    hi = np.clip((L - .45) / .55, 0, 1); lo = np.clip((.45 - L) / .45, 0, 1)
    a = a + hi * np.array([.022, .006, -.022]) + lo * np.array([-.010, .002, .012])
    L = _luma(a)[..., None]; sat = (a.max(-1, keepdims=True) - a.min(-1, keepdims=True))
    a = L + (a - L) * (1.18 + .25 * np.clip(.15 - sat, 0, .15) / .15)  # vibrance: more on the greys
    return np.clip(a * _vignette(*a.shape[:2], .05)[..., None], 0, 1)

GRADES = {'warm2': warm2, 'original': lambda a: a, 'natural': natural, 'warm': warm}

def make(tint=1., grey_vib=.25, wb=(1., 1., 1.)):
    """warm2 with its warmth turned down: tint scales the warm-highlight / cool-shadow shift, grey_vib the extra colour on near-greys
    (which is what turns a cream wall yellow), wb a white balance applied first."""
    def g(a):
        a = np.clip(a * np.array(wb), 0, 1)
        a = np.clip((a - .012) / (.965 - .012), 0, 1)
        s = a * a * (3 - 2 * a); a = a + (s - a) * .28
        L = _luma(a)[..., None]
        hi = np.clip((L - .45) / .55, 0, 1); lo = np.clip((.45 - L) / .45, 0, 1)
        a = a + tint * (hi * np.array([.022, .006, -.022]) + lo * np.array([-.010, .002, .012]))
        L = _luma(a)[..., None]; sat = (a.max(-1, keepdims=True) - a.min(-1, keepdims=True))
        a = L + (a - L) * (1.18 + grey_vib * np.clip(.15 - sat, 0, .15) / .15)
        return np.clip(a * _vignette(*a.shape[:2], .05)[..., None], 0, 1)
    return g

templado = make(tint=.45, grey_vib=.08)
neutro = make(tint=0., grey_vib=0., wb=(.986, .990, 1.026))
