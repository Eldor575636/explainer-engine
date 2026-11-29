"""Eldor Explains E01 Gold: full episode, code-drawn mixed style (maps, rankings, money bars, counters).
Usage: python3 ee_e01.py <seg_start_s> <seg_end_s>  -> e01/seg_<start>.mp4 (video only)
       python3 ee_e01.py PREVIEW t1,t2,...       -> e01/prev_<t>.jpg
       python3 ee_e01.py SFX                      -> e01/sfx.wav"""
import sys, json, math, subprocess, numpy as np
sys.path.insert(0, "/home/claude/tts")
from ee_lib import W, H, FPS, PAPER, INK, GREEN, GOLD, RED, GREY, LAND, LAND2, font, TITLE, TAG, CAP, ease, ease_io, pop, step12, \
    text_center, tag, mascot, logo, Sfx
from PIL import Image, ImageDraw

SP = json.load(open("/home/claude/tts/e01v/raw.wav.sentences.json"))
S = [a for a, b, t in SP]; E = [b for a, b, t in SP]; TXT = [t for a, b, t in SP]
DUR = E[-1] + 16.0                                       # end screen hold
SOFT, DGREEN, PALEG = (236, 232, 222), (10, 90, 66), (214, 234, 224)

def wt(i, word=None, frac=None):
    """Time a word is spoken in sentence i (proportional to character position)."""
    if frac is not None: return S[i] + (E[i] - S[i]) * frac
    if word is None: return S[i]
    p = TXT[i].lower().find(word.lower())
    return S[i] + (E[i] - S[i]) * (max(p, 0) / max(1, len(TXT[i])))

# ---------- captions (key words in gold) ----------
KEYS = {"$5,000", "third", "321", "42%", "half", "trillion", "$11", "billion", "22", "seven-story", "220,000", "27", "grams", "$27",
        "rusts", "print", "2%", "Lydia", "$35", "100", "1971", "395", "$275", "$3.5", "$50", "Fourteen", "310", "4.5", "2022", "$300",
        "frozen", "1,000", "863", "Poland", "102", "674", "Frankfurt", "27%", "22%", "15%", "8,133", "Knox", "$42.22", "24", "400,000",
        "$1.5", "Costco", "nothing.", "$850", "28", "2008", "gap", "Buffett", "$9.6", "16", "both.", "safe", "fear", "dollar", "1980",
        "advice,", "nobody", "numbers."}
def numify(s):
    rep = [("five thousand dollars", "$5,000"), ("three hundred and twenty-one tonnes", "321 tonnes"), ("forty-two percent", "42%"),
           ("eleven billion", "$11 billion"), ("twenty-two meters", "22 meters"), ("two hundred and twenty thousand tonnes", "220,000 tonnes"),
           ("twenty-seven grams", "27 grams"), ("twenty-seven trillion dollars", "$27 trillion"), ("two percent", "2%"),
           ("two and a half thousand years", "2,500 years"), ("thirty-five dollars", "$35"), ("a hundred times", "100 times"),
           ("three hundred and ninety-five tonnes", "395 tonnes"), ("twenty-year", "20-year"), ("two hundred and seventy-five dollars", "$275"),
           ("three and a half billion dollars", "$3.5 billion"), ("fifty billion dollars", "$50 billion"), ("three hundred and ten tonnes", "310 tonnes"),
           ("four and a half grams", "4.5 grams"), ("three hundred billion dollars", "$300 billion"), ("a thousand tonnes", "1,000 tonnes"),
           ("eight hundred and sixty-three tonnes", "863 tonnes"), ("one hundred and two tonnes", "102 tonnes"), ("six hundred and seventy-four tonnes", "674 tonnes"),
           ("twenty-seven percent", "27%"), ("twenty-two percent", "22%"), ("the euro fifteen", "the euro 15%"),
           ("eight thousand one hundred and thirty-three tonnes", "8,133 tonnes"), ("one trillion dollars", "$1 trillion"),
           ("forty-two dollars and twenty-two cents", "$42.22"), ("eleven billion dollars", "$11 billion"), ("twenty-four grams", "24 grams"),
           ("four hundred thousand", "400,000"), ("one and a half million dollars", "$1.5 million"),
           ("one hundred and two hundred million dollars", "$100 and $200 million"), ("eight hundred and fifty dollars", "$850"),
           ("twenty-eight years", "28 years"), ("nine point six trillion dollars", "$9.6 trillion"), ("sixteen companies", "16 companies"),
           ("a trillion dollars", "$1 trillion"), ("five times", "5 times"), ("several percent", "several percent")]
    for a, b in rep: s = s.replace(a, b)
    return s
CAPS = [numify(t) for t in TXT]
def chunks():
    out = []
    for i, t in enumerate(CAPS):
        words = t.split(); groups, g = [], []
        for w in words:
            g.append(w)
            if len(g) >= 4 or (w[-1] in ".,:;?" and len(g) >= 2): groups.append(g); g = []
        if g: groups.append(g)
        tot = sum(len(" ".join(x)) + 1 for x in groups); tt = S[i]
        for x in groups:
            dd = (E[i] - S[i]) * (len(" ".join(x)) + 1) / tot; out.append((tt, tt + dd, " ".join(x))); tt += dd
    for k in range(len(out) - 1):                               # hold a chunk over short pauses
        if out[k + 1][0] - out[k][1] < 0.7: out[k] = (out[k][0], out[k + 1][0], out[k][2])
    return out
CH = chunks()
def caption(d, t):
    for s, e, txt in CH:
        if s <= t < e:
            f = font(CAP, 50); words = txt.split()
            widths = [d.textbbox((0, 0), w + " ", font=f)[2] for w in words]; tw = sum(widths); x = W / 2 - tw / 2
            d.rounded_rectangle([x - 26, 962, x + tw + 14, 1044], radius=14, fill=INK)
            for w, wd in zip(words, widths):
                d.text((x, 975), w, font=f, fill=GOLD if w.strip(".,?:;") in KEYS or w in KEYS else PAPER); x += wd
            return

# ---------- drawing primitives ----------
def ctext(d, xy, s, size, fill, f=TITLE): text_center(d, xy, s, font(f, size), fill)
def appear(t, t0, dur=0.35): return max(0.0, pop((step12(t) - t0) / dur)) if t >= t0 else 0.0
def grow(t, t0, dur=1.0): return ease((t - t0) / dur)
def coin(d, x, y, r, sc=1.0):
    r *= sc
    if r < 2: return
    d.ellipse([x - r, y - r, x + r, y + r], fill=GOLD, outline=INK, width=max(2, int(r / 9)))
    d.ellipse([x - r * .72, y - r * .72, x + r * .72, y + r * .72], outline=(190, 140, 30), width=max(2, int(r / 14)))
def bar_icon(d, x, y, w, sc=1.0):
    w *= sc
    if w < 4: return
    h = w * .42
    d.polygon([(x - w / 2, y + h / 2), (x + w / 2, y + h / 2), (x + w * .36, y - h / 2), (x - w * .36, y - h / 2)], fill=GOLD, outline=INK)
    d.line([(x - w * .2, y - h * .1), (x + w * .2, y - h * .1)], fill=(190, 140, 30), width=max(2, int(w / 40)))
def person(d, x, y, h, fill=INK):
    r = h * .16; d.ellipse([x - r, y, x + r, y + 2 * r], fill=fill)
    d.rounded_rectangle([x - h * .22, y + 2.3 * r, x + h * .22, y + h], radius=int(h * .1), fill=fill)
def stamp(img, x, y, s, t, t0, col=RED, size=76, angle=-8):
    sc = appear(t, t0, 0.25)
    if sc <= 0.02: return
    f = font(TAG, size); d0 = ImageDraw.Draw(img); b = d0.textbbox((0, 0), s, font=f)
    w, h = b[2] - b[0] + 60, b[3] - b[1] + 50
    lay = Image.new("RGBA", (int(w) + 20, int(h) + 20), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle([10, 10, w + 10, h + 10], radius=12, outline=col + (255,), width=9)
    dl.text((40 - b[0], 35 - b[1]), s, font=f, fill=col + (255,))
    lay = lay.rotate(angle, expand=True, resample=Image.BICUBIC)
    ss = 1 + 1.4 * (1 - min(1, (t - t0) / 0.18)) if t - t0 < 0.18 else 1.0
    lay = lay.resize((max(1, int(lay.width * ss)), max(1, int(lay.height * ss))))
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))
def money(v):
    if v >= 1e12: return f"${v / 1e12:,.1f} trillion".replace(".0 ", " ")
    if v >= 1e9: return f"${v / 1e9:,.1f} billion".replace(".0 ", " ")
    if v >= 1e6: return f"${v / 1e6:,.1f} million".replace(".0 ", " ")
    return f"${v:,.0f}"
def counter(d, x, y, t, t0, v0, v1, fmt, size=170, col=INK, dur=1.3):
    if t < t0: return
    v = v0 + (v1 - v0) * ease((t - t0) / dur); ctext(d, (x, y), fmt(v), size * min(1, appear(t, t0, .3) + .3), col, TAG)
def chapter_card(img, d, t, t0, num, title):
    k = grow(t, t0, .5); d.rectangle([0, 0, W, H], fill=INK)
    d.rectangle([0, H / 2 - 4, W * k, H / 2 + 4], fill=GOLD)
    if t > t0 + .15: ctext(d, (W / 2, H / 2 - 110), f"CHAPTER {num}", 46, GOLD, TAG)
    if t > t0 + .3: ctext(d, (W / 2, H / 2 + 110), title, 96 * min(1, appear(t, t0 + .3) + .2), PAPER)
def vbars(img, d, t, items, base=820, left=420, gap=330, maxv=None, maxh=500, unit=""):
    """items: (label, value, t_appear, colour, value_text)"""
    maxv = maxv or max(v for _, v, _, _, _ in items)
    d.line([left - 120, base, left + gap * len(items) + 20, base], fill=INK, width=5)
    for k, (lab, v, ta, col, vt) in enumerate(items):
        x = left + k * gap; g = grow(t, ta, 1.0) if t >= ta else 0
        h = maxh * v / maxv * g
        if g > 0:
            d.rectangle([x - 90, base - h, x + 90, base], fill=col)
            ctext(d, (x, base - h - 48), vt, 52, INK, TAG)
        ctext(d, (x, base + 46), lab, 38, INK, TAG)
def hbars(img, d, t, items, top=230, left=560, maxw=900, rowh=92, maxv=None):
    maxv = maxv or max(v for _, v, _, _, _ in items)
    for k, (lab, v, ta, col, vt) in enumerate(items):
        y = top + k * rowh; g = grow(t, ta, .9) if t >= ta else 0
        d.text((left - 30 - d.textbbox((0, 0), lab, font=font(TAG, 44))[2], y - 26), lab, font=font(TAG, 44), fill=INK)
        if g > 0:
            w = maxw * v / maxv * g; d.rectangle([left, y - 32, left + w, y + 32], fill=col)
            d.text((left + w + 18, y - 26), vt, font=font(TAG, 44), fill=INK)

# ---------- maps ----------
GEO = json.load(open("/home/claude/tts/data/world.geojson")); POLYS = []
for f in GEO["features"]:
    g = f["geometry"]; nm = f["properties"]["name"]
    for p in ([g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]): POLYS.append((nm, p[0]))
_mapc = {}
def map_base(key, lon, lat, dpp, fills):
    """Render a static map 1.25x larger than the frame (for slow push-ins)."""
    if key in _mapc: return _mapc[key]
    MW, MH = int(W * 1.25), int(H * 1.25); im = Image.new("RGBA", (MW, MH), (226, 234, 238, 255)); dm = ImageDraw.Draw(im)
    pr = lambda lo, la: (MW / 2 + (lo - lon) / dpp, MH / 2 - (la - lat) / dpp)
    for nm, ring in POLYS:
        pts = [pr(a, b) for a, b in ring]; xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        if max(xs) < 0 or min(xs) > MW or max(ys) < 0 or min(ys) > MH: continue
        dm.polygon(pts, fill=fills.get(nm, LAND), outline=LAND2)
    _mapc[key] = (im, pr); return _mapc[key]
def draw_map(img, t, t0, t1, key, lon, lat, dpp, fills, zoom=1.08):
    im, pr = map_base(key, lon, lat, dpp, fills)
    z = 1 + (zoom - 1) * ease_io((t - t0) / max(.1, t1 - t0)); cw, ch = im.width / 1.25 / z, im.height / 1.25 / z
    box = ((im.width - cw) / 2, (im.height - ch) / 2, (im.width + cw) / 2, (im.height + ch) / 2)
    img.alpha_composite(im.crop(tuple(int(v) for v in box)).resize((W, H)))
    def P(lo, la):
        x, y = pr(lo, la); return (x - box[0]) * W / cw, (y - box[1]) * H / ch
    return P
def pin(img, d, P, lo, la, label, t, t0, col=RED, side="r"):
    sc = appear(t, t0)
    if sc <= .02: return
    x, y = P(lo, la); r = 18 * sc
    rr = 40 + 22 * ((t - t0) * 1.3 % 1); d.ellipse([x - rr, y - rr, x + rr, y + rr], outline=col, width=4)
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=PAPER, width=4)
    if side == "d": tag(img, x, y + 80, label, 44, col, PAPER, sc, "c")
    else: tag(img, x + (40 if side == "r" else -40 - 14 * len(label) * 1.6), y - 50, label, 44, col, PAPER, sc)
def arrow(d, a, b, t, t0, dur=1.2, col=GOLD, width=12):
    k = ease_io((step12(t) - t0) / dur)
    if k <= 0: return
    mx, my = (a[0] + b[0]) / 2, min(a[1], b[1]) - abs(a[0] - b[0]) * .25
    pts = []
    for i in range(41):
        u = i / 40 * k; pts.append(((1 - u) ** 2 * a[0] + 2 * (1 - u) * u * mx + u * u * b[0], (1 - u) ** 2 * a[1] + 2 * (1 - u) * u * my + u * u * b[1]))
    d.line(pts, fill=INK, width=width + 6, joint="curve"); d.line(pts, fill=col, width=width, joint="curve")
    if k > .95:
        x, y = pts[-1]; px, py = pts[-3]; ang = math.atan2(y - py, x - px)
        d.polygon([(x + 26 * math.cos(ang), y + 26 * math.sin(ang)), (x + 22 * math.cos(ang + 2.4), y + 22 * math.sin(ang + 2.4)),
                   (x + 22 * math.cos(ang - 2.4), y + 22 * math.sin(ang - 2.4))], fill=INK)

# ---------- gold price chart (verified key points) ----------
PRICE = [(1971.6, 35), (1980.05, 850), (1999.6, 252), (2008.2, 1000), (2011.7, 1900), (2015.9, 1050), (2020.6, 2060),
         (2024.0, 2050), (2025.8, 4000), (2026.07, 5000), (2026.08, 5589), (2026.88, 3800)]
def price_chart(img, d, t, t0, x0=2023.6, x1=2027.0, y1=6000, reveal_to=None, dur=2.5, box=(170, 190, 1500, 860), marks=()):
    L, T, R, B = box; d.rectangle([L, T, R, B], fill=(252, 251, 247), outline=LAND2, width=3)
    X = lambda yr: L + (yr - x0) / (x1 - x0) * (R - L); Y = lambda p: B - p / y1 * (B - T)
    for gv in range(0, int(y1) + 1, 1000 if y1 > 2000 else 200):
        d.line([L, Y(gv), R, Y(gv)], fill=SOFT, width=2); d.text((L - 120, Y(gv) - 16), f"${gv:,}", font=font(CAP, 26), fill=GREY)
    pts = [(X(a), Y(b)) for a, b in PRICE if x0 <= a <= x1]
    upto = reveal_to if reveal_to is not None else x1
    k = ease_io((step12(t) - t0) / dur); lim = X(x0 + (upto - x0) * k) if k < 1 else X(upto)
    seg = []
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        if ax >= lim: break
        if bx > lim: by = ay + (by - ay) * (lim - ax) / (bx - ax); bx = lim
        seg.append(((ax, ay), (bx, by)))
    d.rectangle([L, T, R, B], outline=LAND2, width=3)
    for (a, b) in seg: d.line([a, b], fill=GOLD, width=12); d.line([a, b], fill=(160, 115, 20), width=3)
    for yr, lab, tm, col in marks:
        if t >= tm and X(yr) <= lim + 2:
            p = [b for a, b in PRICE if abs(a - yr) < .02]; py = Y(p[0]) if p else B
            d.ellipse([X(yr) - 14, py - 14, X(yr) + 14, py + 14], fill=col, outline=PAPER, width=4)
            tag(img, X(yr) + 24, py - 40, lab, 40, col, PAPER, appear(t, tm))
    return X, Y

# ---------- scene list: (first sentence, kind, params) ----------
def sc_hook_chart(img, d, t, a, b):
    ctext(d, (W / 2 - 200, 130), "Price of one ounce of gold", 58, INK)
    price_chart(img, d, t, S[0] + .2, reveal_to=2026.09 if t < S[1] else 2026.9, dur=3.0 if t < S[1] else 1.4,
                marks=[(2026.08, "$5,589 record", wt(0, "five"), GREEN)] + ([(2026.88, "NOV: −33%", wt(1, "crashed"), RED)] if t >= S[1] else []))
    if t >= S[1]: tag(img, 1560, 300, "PEAK JAN 28", 40, INK, GOLD, appear(t, S[1]))
    d.text((170, 880), "Source: LBMA / Reuters, key prices", font=font(CAP, 22), fill=GREY)
def sc_panic(img, d, t, a, b):
    mascot(img, 120, 150, 780)
    tag(img, 900, 360, "PANIC?", 110, PAPER, RED, appear(t, S[2] + .2), "l")
    tag(img, 900, 560, "SELL!", 110, RED, PAPER, appear(t, wt(2, "sell")), "l")
    if t >= S[3]:
        d.rectangle([860, 250, 1800, 700], fill=PAPER)
        tag(img, 900, 360, "CENTRAL BANKS:", 80, INK, PAPER, appear(t, S[3]))
        tag(img, 900, 540, "BUY MORE GOLD", 110, GREEN, PAPER, appear(t, wt(3, "opposite")))
def sc_q3(img, d, t, a, b):
    ctext(d, (W / 2, 130), "Central bank gold buying, July–September", 58, INK)
    vbars(img, d, t, [("2025", 226, wt(4, "bought"), LAND2, "226 t"), ("2026", 321, wt(4, "three hundred"), GOLD, "321 t")], left=700, gap=520)
    stamp(img, 1530, 380, "+42%", t, wt(4, "forty"), GREEN, 120)
    d.text((170, 880), "Source: World Gold Council, Gold Demand Trends Q3 2026", font=font(CAP, 22), fill=GREY)
def sc_why(img, d, t, a, b):
    ctext(d, (W / 2, 220), "Why hoard a metal that…", 80, INK)
    for k, (s, w) in enumerate([("pays no interest", "interest"), ("produces nothing", "nothing")]):
        x = 560 + k * 800; sc = appear(t, wt(5, w)); tag(img, x, 520, s.upper(), 70, INK, PAPER, sc, "c")
        if sc > .9: d.line([x - 330, 470, x + 330, 570], fill=RED, width=12)
    for k in range(6): bar_icon(d, 520 + k * 175, 760, 150, appear(t, S[5] + .1 * k))
def sc_tease(img, d, t, a, b):
    if t < S[7]:
        P = draw_map(img, t, S[6], S[7], "uk", -2.5, 54.0, .012, {"United Kingdom": GOLD})
        pin(img, d, P, -0.13, 51.5, "UNITED KINGDOM", t, S[6] + .3)
        stamp(img, 1350, 380, "SOLD HALF", t, wt(6, "half"), RED, 96)
        stamp(img, 1350, 620, "WORST MOMENT", t, wt(6, "worst"), INK, 70, 6)
    else:
        ctext(d, (W / 2, 140), "America's gold", 64, INK)
        vbars(img, d, t, [("Real value", 1000, wt(7, "trillion"), GOLD, "$1 trillion"), ("On paper", 11, wt(7, "eleven"), RED, "$11 billion")],
              left=640, gap=640, maxh=560)
def sc_intro(img, d, t, a, b):
    d.rectangle([0, 0, W, H], fill=GREEN)
    k = appear(t, S[8])
    if k > .02:
        d.rounded_rectangle([W / 2 - 560 * k, 300 - 70 * k, W / 2 + 560 * k, 300 + 70 * k], radius=int(70 * k), fill=INK)
        ctext(d, (W / 2 + 40, 300), "Eldor Explains", 96 * k + 1, PAPER)
        coin(d, W / 2 - 470 * k, 300, 50, k)
    if t > S[9]: ctext(d, (W / 2, 470), "One money question at a time. Real numbers.", 52, PAPER, TAG)
    if t > S[10]:
        d.rectangle([0, 600, W, 800], fill=INK); ctext(d, (W / 2, 700), "Why is the world going back to gold?", 74 * min(1, appear(t, S[10]) + .2), GOLD)
    mascot(img, 1520, 520, 560, flip=True) if t < S[10] else None
def sc_ch1(img, d, t, a, b): chapter_card(img, d, t, S[11], 1, "Why is gold so expensive?")
def sc_r1(img, d, t, a, b):
    mascot(img, 1300, 170, 780, flip=True)
    tag(img, 160, 300, "REASON 1", 60, GOLD, INK, appear(t, S[12]))
    tag(img, 160, 450, "THERE IS VERY LITTLE OF IT", 70, INK, PAPER, appear(t, wt(12, "little")))
    if t >= S[13]:
        tag(img, 160, 620, "All gold ever mined, melted into one block:", 44, PAPER, INK, appear(t, S[13]))
        tag(img, 160, 740, "HOW BIG?", 100, RED, PAPER, appear(t, wt(13, "how big")))
def sc_cube(img, d, t, a, b):
    base = 860; d.rectangle([0, base, W, H], fill=(214, 206, 186)); d.line([0, base, W, base], fill=INK, width=4)
    px = 13.0                                                # px per metre
    if t < S[16]:
        if t >= S[14]:                                       # stadium guess
            sc = appear(t, S[14]); w, h = 900 * sc, 300 * sc
            d.ellipse([200, base - h, 200 + w, base + 40], outline=GREY, width=10); tag(img, 650, base - h - 40, "A STADIUM?", 50, PAPER, GREY, sc, "c")
            if t > E[14]: d.line([220, base - 280, 1080, base], fill=RED, width=12)
        if t >= S[15]:
            sc = appear(t, S[15]); h = 680 * sc; d.rectangle([1350, base - h, 1560, base], fill=SOFT, outline=GREY, width=6)
            for fy in range(int(base - h) + 30, base - 20, 60):
                for fx in (1380, 1440, 1500): d.rectangle([fx, fy, fx + 30, fy + 30], fill=LAND2)
            tag(img, 1455, base - h - 40, "A SKYSCRAPER?", 50, PAPER, GREY, sc, "c")
            if t > E[15] - .2: d.line([1330, base - 660, 1580, base], fill=RED, width=12)
    else:
        side = 22 * px * grow(t, S[16], .9); cx = 700
        if side > 2:
            d.polygon([(cx, base), (cx + side, base), (cx + side + side * .35, base - side * .3), (cx + side * .35, base - side * .3)], fill=(200, 150, 40))
            d.rectangle([cx, base - side, cx + side, base], fill=GOLD, outline=INK, width=4)
            d.polygon([(cx, base - side), (cx + side, base - side), (cx + side * 1.35, base - side * 1.3), (cx + side * .35, base - side * 1.3)], fill=(240, 205, 110), outline=INK)
            d.polygon([(cx + side, base), (cx + side, base - side), (cx + side * 1.35, base - side * 1.3), (cx + side * 1.35, base - side * .3)], fill=(196, 150, 45), outline=INK)
        if t >= S[16] + .4: tag(img, cx + side / 2, base - side - 140, "22 m × 22 m × 22 m", 54, INK, GOLD, appear(t, S[16] + .4), "c")
        if t >= S[17]:                                      # seven-storey building next to it
            sc = grow(t, S[17], .8); bw, bh = 220, 22 * px * sc; bx = 1300
            d.rectangle([bx, base - bh, bx + bw, base], fill=SOFT, outline=INK, width=4)
            for k in range(7):
                fy = base - (k + 1) * (22 * px / 7)
                if fy > base - bh: d.line([bx, fy, bx + bw, fy], fill=LAND2, width=3)
            tag(img, bx + bw / 2, base - 22 * px - 60, "~7 STOREYS", 46, PAPER, INK, appear(t, S[17] + .3), "c")
        if t >= S[18]: tag(img, 160, 200, "~220,000 TONNES", 76, GOLD, INK, appear(t, wt(18, "two hundred")))
def sc_share(img, d, t, a, b):
    if t < S[20]:
        ctext(d, (W / 2, 160), "All gold, shared by 8 billion people", 62, INK)
        for k in range(10): person(d, 260 + k * 150, 380, 220, INK if k else GREEN)
        sc = appear(t, wt(19, "twenty")); counter(d, W / 2 - 200, 760, t, wt(19, "twenty"), 0, 27, lambda v: f"{v:.0f} g each", 140, GREEN)
        if sc > .5: bar_icon(d, 1450, 760, 220, sc)
    else:
        ctext(d, (W / 2, 160), "Value of that one cube", 62, INK)
        vbars(img, d, t, [("All the gold", 27, wt(20, "worth"), GOLD, "$27 trillion"), ("US economy, 1 year", 30, wt(20, "american"), GREEN, "~$30 trillion")],
              left=640, gap=640)
def sc_r2(img, d, t, a, b):
    mascot(img, 100, 170, 780)
    tag(img, 860, 280, "REASON 2", 60, GOLD, INK, appear(t, S[21]))
    tag(img, 860, 420, "NEVER RUSTS, NEVER ROTS", 70, INK, PAPER, appear(t, wt(21, "rusts")))
    if t >= S[22]:
        sc = appear(t, S[22]); cx, cy = 1300, 700
        d.ellipse([cx - 160 * sc, cy - 110 * sc, cx + 160 * sc, cy + 110 * sc], outline=GOLD, width=max(2, int(34 * sc)))
        for k in range(8):
            ang = k * math.pi / 4 + (t - S[22]); r1, r2 = 200 * sc, 240 * sc
            d.line([cx + r1 * math.cos(ang), cy + r1 * math.sin(ang) * .7, cx + r2 * math.cos(ang), cy + r2 * math.sin(ang) * .7], fill=GOLD, width=6)
        tag(img, cx, 920 - 40, "THOUSANDS OF YEARS LATER: STILL SHINING", 36, PAPER, INK, appear(t, wt(22, "shining")), "c")
def sc_r3(img, d, t, a, b):
    if t < S[24]:
        mascot(img, 1300, 170, 780, flip=True)
        tag(img, 160, 360, "REASON 3", 60, GOLD, INK, appear(t, S[23]))
        tag(img, 160, 520, "NOBODY CAN PRINT IT", 90, RED, PAPER, appear(t, wt(23, "print")))
        return
    if t < S[25]:
        ctext(d, (W / 2, 160), "New money: a few keystrokes", 62, INK)
        n = int(min(40, (t - S[24]) * 14))
        for k in range(n):
            x, y = 300 + (k % 10) * 135, 360 + (k // 10) * 120
            d.rounded_rectangle([x, y, x + 120, y + 64], radius=8, fill=PALEG, outline=GREEN, width=4); ctext(d, (x + 60, y + 32), "$", 40, GREEN, TAG)
        return
    ctext(d, (W / 2, 160), "New gold from all the world's mines", 62, INK)
    vbars(img, d, t, [("Gold that exists", 100, S[25] + .3, GOLD, "100%"), ("Added each year", 2, wt(25, "two percent"), GREEN, "+2%")],
          left=640, gap=640)
def sc_lydia(img, d, t, a, b):
    P = draw_map(img, t, S[26], E[26], "lydia", 28.0, 39.0, .02, {"Turkey": GOLD})
    pin(img, d, P, 28.03, 38.48, "LYDIA", t, wt(26, "lydia"))
    tag(img, 160, 200, "2,500+ YEARS OF TRUST", 76, INK, GOLD, appear(t, S[26] + .3))
    if t > wt(26, "coins"): coin(d, 1500, 640, 120, appear(t, wt(26, "coins"))); tag(img, 1500, 820, "ONE OF THE FIRST COINS", 40, PAPER, INK, appear(t, wt(26, "coins") + .2), "c")
def sc_ch2(img, d, t, a, b): chapter_card(img, d, t, S[27], 2, "Gold and money")
def sc_standard(img, d, t, a, b):
    if t < S[29]:
        ctext(d, (W / 2, 160), "The gold standard", 64, INK)
        sc = appear(t, S[28] + .2)
        if sc > .02:
            d.rounded_rectangle([340, 400, 340 + 420 * sc, 400 + 220 * sc], radius=14, fill=PALEG, outline=GREEN, width=6)
            ctext(d, (550, 510), "$", 120 * sc, GREEN, TAG)
        arrow(d, (820, 510), (1150, 510), t, wt(28, "swap"), .8)
        bar_icon(d, 1400, 510, 320, appear(t, wt(28, "gold") if wt(28, "gold") > wt(28, "swap") else wt(28, "swap") + .6))
        return
    ctext(d, (W / 2, 130), "After the Second World War", 60, INK)
    for k, c in enumerate(["£", "¥", "€", "₣"]):
        x = 260 + k * 170; sc = appear(t, S[29] + .2 + .12 * k); d.ellipse([x - 60 * sc, 520 - 60 * sc, x + 60 * sc, 520 + 60 * sc], fill=SOFT, outline=INK, width=4)
        if sc > .5: ctext(d, (x, 520), c if c != "€" else "DM", 50, INK, TAG)
    arrow(d, (900, 520), (1060, 520), t, wt(29, "dollar"), .6)
    sc = appear(t, wt(29, "dollar")); d.ellipse([1180 - 80 * sc, 520 - 80 * sc, 1180 + 80 * sc, 520 + 80 * sc], fill=PALEG, outline=GREEN, width=6)
    if sc > .5: ctext(d, (1180, 520), "$", 90, GREEN, TAG)
    arrow(d, (1290, 520), (1450, 520), t, wt(29, "gold"), .6); bar_icon(d, 1620, 520, 260, appear(t, wt(29, "gold") + .5))
    tag(img, 1620, 700, "$35 / OUNCE", 64, GOLD, INK, appear(t, wt(29, "thirty")), "c")
    if t >= S[30]:
        d.rectangle([0, 760, W, 950], fill=INK); ctext(d, (W / 2, 855), "Today: more than 100 times higher", 64 * min(1, appear(t, S[30]) + .3), GOLD)
def sc_nixon(img, d, t, a, b):
    if t < S[33]:
        d.rectangle([0, 0, W, H], fill=INK); ctext(d, (W / 2, 330), "15 AUGUST 1971", 120 * min(1, appear(t, S[31]) + .2), GOLD, TAG)
        if t > wt(31, "television"): tag(img, W / 2, 520, "US PRESIDENT ENDS THE GOLD LINK ON LIVE TV", 50, PAPER, INK, appear(t, wt(31, "television")), "c")
        if t >= S[32]:
            d.ellipse([W / 2 - 300, 640, W / 2 - 160, 780], fill=PALEG); ctext(d, (W / 2 - 230, 710), "$", 70, GREEN, TAG)
            bar_icon(d, W / 2 + 230, 710, 200, 1); d.line([W / 2 - 110, 710, W / 2 + 110, 710], fill=PAPER, width=10)
            k = grow(t, wt(32, "no longer"), .3)
            if k > 0: d.line([W / 2 - 70, 640, W / 2 - 70 + 140 * k, 780], fill=RED, width=16); d.line([W / 2 + 70, 640, W / 2 + 70 - 140 * k, 780], fill=RED, width=16)
        return
    mascot(img, 100, 170, 780)
    sc = appear(t, S[33] + .3); x, y = 1100, 520
    d.rounded_rectangle([x - 330 * sc, y - 200 * sc, x + 330 * sc, y + 200 * sc], radius=int(30 * sc), fill=(120, 80, 50), outline=INK, width=6)
    if sc > .5: d.rounded_rectangle([x - 260, y - 260, x + 220, y - 100], radius=10, fill=PALEG, outline=GREEN, width=5); ctext(d, (x - 20, y - 180), "$100", 60, GREEN, TAG)
    tag(img, x, y + 60, "BACKED BY: TRUST", 60, GOLD, INK, appear(t, wt(33, "trust")), "c")
def sc_uk(img, d, t, a, b):
    P = draw_map(img, t, S[34], S[37], "uk", -2.5, 54.0, .012, {"United Kingdom": GOLD})
    tag(img, 140, 200, "GOLD = A RELIC?", 70, INK, PAPER, appear(t, wt(34, "relic")))
    pin(img, d, P, -0.13, 51.5, "UK TREASURY", t, S[35])
    if t >= S[36]:
        tag(img, 1220, 300, "1999–2002", 60, INK, GOLD, appear(t, S[36]))
        tag(img, 1220, 440, "SOLD 395 TONNES", 70, RED, PAPER, appear(t, wt(36, "three hundred")))
        tag(img, 1220, 580, "~HALF ITS GOLD", 70, PAPER, RED, appear(t, wt(36, "half")))
def sc_uk2(img, d, t, a, b):
    if t < S[39]:
        ctext(d, (W / 2, 140), "Britain told the market first", 62, INK)
        stamp(img, W / 2, 330, "SALE ANNOUNCED IN ADVANCE", t, wt(37, "announced"), RED, 70)
        if t >= S[38]:
            X, Y = price_chart(img, d, t, S[38], 1997.0, 2003.0, 500, None, 1.5, box=(260, 470, 1660, 900))
            pts = [(1997.0, 350), (1998.0, 295), (1999.0, 280), (1999.6, 252), (2000.5, 280), (2001.5, 270), (2002.5, 315), (2003.0, 350)]
            k = ease_io((t - S[38]) / 2.0); lim = 1997 + 6 * k
            seg = [(X(a2), Y(b2)) for a2, b2 in pts if a2 <= lim]
            if len(seg) > 1: d.line(seg, fill=GOLD, width=10)
            if t > wt(38, "low"): tag(img, X(1999.6) + 20, Y(252) + 40, "~$252: 20-YEAR LOW", 36, RED, PAPER, appear(t, wt(38, "low")))
        return
    if t < S[42]:
        ctext(d, (W / 2, 130), "What Britain got vs. what it's worth today", 56, INK)
        vbars(img, d, t, [("Sold for (~$275/oz)", 3.5, wt(39, "raised"), RED, "$3.5 billion"), ("Worth today", 48, wt(40, "fifty"), GOLD, "~$48 billion")],
              left=640, gap=640)
        if t >= S[41]: stamp(img, 1540, 300, "14×", t, S[41], RED, 140)
        return
    mascot(img, 1320, 170, 780, flip=True)
    tag(img, 160, 300, "UK GOLD LEFT: 310 TONNES", 64, INK, GOLD, appear(t, S[42] + .2))
    tag(img, 160, 450, "~4.5 g PER PERSON", 64, GOLD, INK, appear(t, wt(42, "grams")))
    if t >= S[43]: stamp(img, 640, 690, "SOLD AT THE WORST MOMENT", t, wt(43, "wrong"), RED, 60)
def sc_sub(img, d, t, a, b):
    mascot(img, 100, 170, 780)
    t0 = S[44] + .4; x, y = 1220, 500; sc = appear(t, t0)
    if sc > .02:
        clicked = t > wt(44, "subscribe") + .5; col = GREY if clicked else RED
        d.rounded_rectangle([x - 300 * sc, y - 80 * sc, x + 300 * sc, y + 80 * sc], radius=int(80 * sc), fill=col)
        ctext(d, (x, y), "SUBSCRIBED" if clicked else "SUBSCRIBE", 62 * sc + 1, PAPER, TAG)
        if not clicked or t < wt(44, "subscribe") + 1.5:
            k = ease((t - t0) / 1.2); cx, cy = 1700 - 400 * k, 800 - 260 * k; d.polygon([(cx, cy), (cx + 26, cy + 70), (cx + 40, cy + 42), (cx + 70, cy + 40)], fill=INK)
    tag(img, x, 720, "1 MONEY QUESTION A WEEK", 50, INK, GOLD, appear(t, wt(44, "every week")), "c")
def sc_ch3(img, d, t, a, b): chapter_card(img, d, t, S[45], 3, "Why central banks are buying again")
def sc_russia(img, d, t, a, b):
    P = draw_map(img, t, S[46], S[48], "eu_ru", 50.0, 55.0, .045, {"Russia": (232, 160, 150)}, 1.1)
    tag(img, 140, 200, "2022", 110, INK, GOLD, appear(t, S[46]))
    if t >= S[47]:
        pin(img, d, P, 37.6, 55.75, "RUSSIA'S CENTRAL BANK", t, S[47] + .2)
        stamp(img, 1200, 640, "~$300 BILLION FROZEN", t, wt(47, "froze"), RED, 74)
def sc_lesson(img, d, t, a, b):
    ctext(d, (W / 2, 140), "The lesson every government learned", 60, INK)
    if t < S[49]: tag(img, W / 2, 520, "OVERNIGHT, A LESSON FOR EVERY GOVERNMENT", 56, INK, GOLD, appear(t, S[48] + .2), "c"); return
    sc = appear(t, S[49]); x = 560
    if sc > .02: d.rectangle([x - 260 * sc, 300, x + 260 * sc, 720], fill=SOFT, outline=INK, width=5)
    ctext(d, (x, 360), "SOMEONE ELSE'S BANK", 34, INK, TAG) if sc > .5 else None
    if sc > .5:
        for k, c in enumerate(["$", "€"]): d.rounded_rectangle([x - 200 + k * 210, 450, x - 10 + k * 210, 560], radius=10, fill=PALEG, outline=GREEN, width=4); ctext(d, (x - 105 + k * 210, 505), c, 60, GREEN, TAG)
        stamp(img, x, 640, "CAN BE FROZEN", t, wt(49, "agrees"), RED, 46)
    if t >= S[50]:
        x = 1360; sc = appear(t, S[50]); d.rectangle([x - 260 * sc, 300, x + 260 * sc, 720], fill=INK)
        if sc > .5:
            ctext(d, (x, 360), "YOUR OWN VAULT", 34, GOLD, TAG)
            for k in range(3): bar_icon(d, x - 150 + k * 150, 520, 140, 1)
            tag(img, x, 640, "CAN'T BE FROZEN", 46, GREEN, PAPER, appear(t, wt(50, "cannot")), "c")
def sc_spree(img, d, t, a, b):
    ctext(d, (W / 2, 120), "Central bank gold buying, tonnes", 60, INK)
    if t >= S[52]: tag(img, W / 2, 220, "2022, 2023, 2024: MORE THAN 1,000 t EVERY YEAR", 44, GOLD, INK, appear(t, wt(52, "thousand")), "c")
    vbars(img, d, t, [("2024", 1092, wt(52, "three years"), GOLD, "1,092"), ("2025", 863, wt(53, "eight"), (232, 200, 120), "863"),
                      ("2026 (Jan–Sep)", 675, wt(53, "slower") + .2 if t < S[54] else E[53], (240, 220, 160), "675")], left=560, gap=420, maxh=500, base=860)
    d.text((170, 930), "Source: World Gold Council", font=font(CAP, 22), fill=GREY)
def sc_poland(img, d, t, a, b):
    ctext(d, (W / 2, 120), "Biggest gold buyers in 2025, tonnes", 60, INK)
    items = [("Poland", 102, S[55], RED, "102"), ("Kazakhstan", 57, S[54] + .4, LAND2, "57"), ("Brazil", 43, S[54] + .6, LAND2, "43"),
             ("Azerbaijan", 38, S[54] + .8, LAND2, "38"), ("Turkey", 27, S[54] + 1.0, LAND2, "27"), ("China", 27, S[54] + 1.2, LAND2, "27")]
    hbars(img, d, t, items, top=260, left=620, maxw=980)
    if t > wt(54, "china"): stamp(img, 1500, 760, "NOT CHINA, NOT RUSSIA", t, wt(54, "china"), INK, 48)
    d.text((170, 930), "Source: World Gold Council, Gold Demand Trends 2025", font=font(CAP, 22), fill=GREY)
def sc_germany(img, d, t, a, b):
    P = draw_map(img, t, S[56], E[57], "atl", -30.0, 47.0, .05, {"Germany": GOLD, "United States of America": SOFT, "France": SOFT}, 1.0)
    tag(img, 140, 190, "BRINGING THE GOLD HOME", 66, INK, GOLD, appear(t, S[56] + .3))
    if t >= S[57]:
        ny, pa, fr = P(-74.0, 40.7), P(2.35, 48.85), P(8.68, 50.11)
        pin(img, d, P, -74.0, 40.7, "NEW YORK", t, S[57] + .2, INK); pin(img, d, P, 2.35, 48.85, "PARIS", t, S[57] + .5, INK, "l")
        arrow(d, ny, fr, t, wt(57, "moved"), 1.6); arrow(d, pa, fr, t, wt(57, "moved") + .4, 1.0)
        pin(img, d, P, 8.68, 50.11, "FRANKFURT", t, wt(57, "frankfurt"), GREEN, "d")
        tag(img, 140, 330, "2013–2017: 674 TONNES", 60, GOLD, INK, appear(t, wt(57, "six hundred")))
def sc_reserves(img, d, t, a, b):
    ctext(d, (W / 2, 120), "Share of all central bank reserves, end of 2025", 56, INK)
    items = [("Gold", 27, wt(59, "twenty"), GOLD, "27%"), ("US Treasuries", 22, wt(60, "twenty"), GREEN, "22%"), ("Euro", 15, wt(60, "fifteen"), (120, 150, 200), "15%")]
    vbars(img, d, t, items, left=560, gap=420, maxh=520, base=840)
    if t >= S[61]: stamp(img, 1500, 300, "GOLD = No. 1", t, S[61] + .3, GREEN, 80)
    d.text((170, 930), "Source: European Central Bank, The international role of the euro, June 2026", font=font(CAP, 22), fill=GREY)
def sc_usa(img, d, t, a, b):
    P = draw_map(img, t, S[62], E[65], "usa", -96.0, 39.0, .03, {"United States of America": GOLD}, 1.08)
    tag(img, 140, 190, "LARGEST GOLD PILE ON EARTH", 60, INK, GOLD, appear(t, S[62] + .3))
    if t >= S[63]: tag(img, 140, 330, "8,133 TONNES", 90, GOLD, INK, appear(t, wt(63, "eight")))
    if t >= S[64]: pin(img, d, P, -85.95, 37.9, "FORT KNOX ~HALF", t, wt(64, "fort"))
    if t >= S[65]: stamp(img, 1450, 760, "NO VISITORS", t, S[65] + .3, RED, 70)
def sc_book(img, d, t, a, b):
    if t < S[68]:
        mascot(img, 1320, 170, 780, flip=True)
        counter(d, 640, 420, t, wt(66, "worth"), 0, 1.0, lambda v: f"${v:.1f} trillion" if v < .99 else "$1 trillion", 150, GOLD)
        ctext(d, (640, 560), "America's gold at today's price", 50, INK, TAG)
        if t >= S[67]: tag(img, 640, 720, "BUT HERE'S THE STRANGE PART…", 50, INK, PAPER, appear(t, S[67]), "c")
        return
    if t < S[69]:
        ctext(d, (W / 2, 170), "Price on the government's books", 62, INK)
        counter(d, W / 2, 470, t, wt(68, "forty"), 0, 42.22, lambda v: f"${v:,.2f}", 220, RED)
        ctext(d, (W / 2, 640), "per ounce, fixed by law in 1973", 54, INK, TAG)
        return
    ctext(d, (W / 2, 140), "America's gold: two values", 62, INK)
    vbars(img, d, t, [("Market value", 1000, S[69], GOLD, "~$1 trillion"), ("On paper", 11, wt(69, "eleven"), RED, "$11 billion")], left=640, gap=640)
def sc_pp(img, d, t, a, b):
    if t < S[71]:
        ctext(d, (W / 2, 140), "Official gold per person", 62, INK)
        hbars(img, d, t, [("United States", 24, wt(70, "twenty"), GOLD, "~24 g"), ("United Kingdom", 4.5, wt(70, "british"), LAND2, "~4.5 g")],
              top=420, left=700, maxw=900, rowh=200)
        return
    P = draw_map(img, t, S[71], E[72], "london", -0.5, 51.8, .006, {"United Kingdom": GOLD})
    pin(img, d, P, -0.088, 51.514, "BANK OF ENGLAND", t, wt(71, "bank"))
    tag(img, 140, 200, "400,000+ GOLD BARS", 72, INK, GOLD, appear(t, wt(71, "four hundred")))
    tag(img, 140, 340, "~$1.5 MILLION EACH", 60, GOLD, INK, appear(t, wt(71, "million")))
    if t >= S[72]: stamp(img, 1350, 760, "MOSTLY OTHER COUNTRIES' GOLD", t, wt(72, "other"), INK, 50)
def sc_costco(img, d, t, a, b):
    if t < S[74]:
        chapter_card(img, d, t, S[73], 4, "Gold and ordinary people"); return
    ctext(d, (W / 2, 140), "Gold bars at Costco", 64, INK)
    sc = appear(t, S[74] + .3); x, y = 650, 580
    if sc > .02:
        d.line([x - 260 * sc, y - 160 * sc, x - 200 * sc, y + 100 * sc, x + 220 * sc, y + 100 * sc, x + 270 * sc, y - 120 * sc], fill=INK, width=12)
        d.ellipse([x - 170 * sc, y + 130 * sc, x - 110 * sc, y + 190 * sc], fill=INK); d.ellipse([x + 130 * sc, y + 130 * sc, x + 190 * sc, y + 190 * sc], fill=INK)
        for k in range(3): bar_icon(d, x - 120 + k * 120, y + 30 - (k % 2) * 40, 130, sc)
    tag(img, 1060, 420, "$100–200 MILLION", 76, GOLD, INK, appear(t, wt(74, "one hundred")))
    tag(img, 1060, 560, "OF GOLD BARS A MONTH", 54, INK, PAPER, appear(t, wt(74, "every month")))
    if t > wt(74, "toilet"): tag(img, 1060, 700, "NEXT TO THE TOILET PAPER", 46, PAPER, INK, appear(t, wt(74, "toilet")))
    d.text((170, 930), "Source: Wells Fargo analyst estimate, 2024", font=font(CAP, 22), fill=GREY)
def sc_facts(img, d, t, a, b):
    if t < S[76]:
        mascot(img, 100, 170, 780); tag(img, 900, 420, "3 FACTS", 140, INK, GOLD, appear(t, S[75] + .3))
        tag(img, 900, 620, "THE ADS RARELY MENTION", 54, PAPER, INK, appear(t, wt(75, "rarely"))); return
    if t < S[78]:
        tag(img, 160, 180, "FACT 1: GOLD PAYS NOTHING", 64, GOLD, INK, appear(t, S[76]))
        vbars(img, d, t, [("Savings account", 4, wt(77, "interest"), GREEN, "+ interest"), ("Gold bar", 0.08, wt(77, "gold bar"), GOLD, "$0")],
              left=640, gap=640, maxv=4, maxh=380, base=860); return
    if t < S[82]:
        tag(img, 160, 150, "FACT 2: IT CAN FALL HARD, AND STAY DOWN", 54, GOLD, INK, appear(t, S[78]))
        X, Y = price_chart(img, d, t, S[79], 1976.0, 2012.0, 2000, None, 6.0, box=(260, 250, 1660, 880),
                           marks=[(1980.05, "$850", wt(79, "eight"), RED), (2008.2, "BACK TO EVEN", S[81] + .3, GREEN)])
        if t > S[80]:
            k = grow(t, S[80], 1.0); y0 = Y(850); d.line([X(1980.05), y0, X(1980.05) + (X(2008.2) - X(1980.05)) * k, y0], fill=RED, width=5)
            tag(img, (X(1980.05) + X(2008.2)) / 2, y0 - 50, "28 YEARS", 60, RED, PAPER, appear(t, wt(80, "twenty")), "c")
        return
    tag(img, 160, 170, "FACT 3: YOU BUY HIGH, SELL LOWER", 60, GOLD, INK, appear(t, S[82]))
    vbars(img, d, t, [("You buy at", 105, wt(82, "buy"), RED, "$105"), ("You sell at", 99, wt(82, "sell"), GREEN, "$99")],
          left=640, gap=640, maxv=105, maxh=480, base=860)
    if t > S[83]: tag(img, 1500, 270, "SMALL BARS & COINS: GAP OF SEVERAL %", 30, INK, PAPER, appear(t, S[83] + .3), "c")
    if t > S[84]: d.rectangle([0, 870, W, 950], fill=INK); ctext(d, (W / 2, 910), "Gold = long-term protection, not get-rich-quick", 46, GOLD)
    if t <= S[84]: d.text((170, 930), "Illustration: example spread on a small bar", font=font(CAP, 22), fill=GREY)
def sc_ch5(img, d, t, a, b): chapter_card(img, d, t, S[85], 5, "The great gold debate")
def sc_camps(img, d, t, a, b):
    d.rectangle([0, 0, W / 2, H], fill=(250, 243, 222)); d.rectangle([W / 2, 0, W, H], fill=SOFT)
    tag(img, W / 4, 180, "CAMP 1", 60, GOLD, INK, appear(t, S[86]), "c")
    tag(img, W / 4, 320, "MOST RELIABLE STORE OF WEALTH", 38, INK, PAPER, appear(t, wt(86, "reliable")), "c")
    for k, w in enumerate(["WAR", "SANCTIONS", "INFLATION"]): tag(img, W / 4, 470 + k * 110, w, 44, PAPER, INK, appear(t, wt(86, w.lower())), "c")
    if t >= S[87]:
        tag(img, 3 * W / 4, 180, "CAMP 2", 60, INK, PAPER, appear(t, S[87]), "c")
        tag(img, 3 * W / 4, 320, "A ROCK THAT JUST SITS THERE", 38, PAPER, INK, appear(t, wt(87, "rock")), "c")
        sc = appear(t, wt(87, "rock")); d.ellipse([3 * W / 4 - 170 * sc, 520 - 100 * sc, 3 * W / 4 + 170 * sc, 640 + 20 * sc], fill=GREY)
    if t >= S[88]: tag(img, 3 * W / 4, 780, "WARREN BUFFETT", 54, GREEN, PAPER, appear(t, wt(88, "buffett")), "c")
def sc_buffett(img, d, t, a, b):
    if t < S[91]:
        ctext(d, (W / 2, 170), "Buffett's 2011 calculation", 62, INK)
        counter(d, W / 2, 470, t, wt(90, "nine"), 0, 9.6, lambda v: f"${v:.1f} trillion", 170, GOLD)
        ctext(d, (W / 2, 620), "all the gold in the world (2011)", 50, INK, TAG)
        return
    ctext(d, (W / 2, 120), "What the same money could buy instead", 58, INK)
    cards = [("ALL US FARMLAND", wt(91, "farmland"), GREEN), ("16 × EXXON MOBIL", wt(91, "sixteen"), INK), ("+ $1 TRILLION LEFT", S[92] + .2, GOLD)]
    for k, (s, tm, col) in enumerate(cards):
        sc = appear(t, tm)
        if sc > .02:
            x = 360 + k * 600; d.rounded_rectangle([x - 260 * sc, 300, x + 260 * sc, 620], radius=20, fill=col)
            if sc > .6: ctext(d, (x, 460), s, 44, PAPER if col != GOLD else INK, TAG)
    if t >= S[93]:
        for k, (s, w) in enumerate([("CROPS EVERY YEAR", "crops"), ("PROFITS EVERY YEAR", "profits"), ("GOLD: NOTHING", "nothing")]):
            tag(img, 360 + k * 600, 720, s, 40, PAPER, RED if k == 2 else INK, appear(t, wt(93, w)), "c")
def sc_both(img, d, t, a, b):
    mascot(img, 100, 170, 780)
    tag(img, 900, 300, "SO WHO'S RIGHT?", 80, INK, PAPER, appear(t, S[94]))
    tag(img, 900, 450, "BOTH.", 120, GOLD, INK, appear(t, S[95] + .1))
    if t >= S[96]:
        tag(img, 900, 620, "NOT A WEALTH MACHINE", 54, PAPER, RED, appear(t, wt(96, "machine")))
        tag(img, 900, 740, "A SAFE FOR KEEPING IT", 54, GREEN, PAPER, appear(t, wt(96, "safe")))
def sc_you(img, d, t, a, b):
    if t < S[98]: chapter_card(img, d, t, S[97], 6, "What it means for you"); return
    ctext(d, (W / 2, 130), "What it means for you", 64, INK)
    rows = [("1", "Gold price = a fear gauge", S[98]), ("2", "Central bank gold buying = a little less trust in the dollar", S[99]),
            ("3", "\"Safe\" gold can still drop a third", S[100])]
    for k, (n, s, tm) in enumerate(rows):
        sc = appear(t, tm)
        if sc > .02:
            y = 300 + k * 190; d.ellipse([200, y - 60, 320, y + 60], fill=GOLD); ctext(d, (260, y), n, 70, INK, TAG)
            d.text((370, y - 36), s, font=font(TAG, 54), fill=INK)
    if t >= S[101]: d.rectangle([0, 900, W, 950], fill=SOFT); ctext(d, (W / 2, 925), "Not financial advice: just the numbers worth knowing.", 30, INK, CAP)
def sc_answer(img, d, t, a, b):
    if t < S[103]:
        ctext(d, (W / 2, 300), "Why buy gold while its price is falling?", 66, INK)
        mascot(img, 760, 380, 560); return
    d.rectangle([0, 0, W, H], fill=INK)
    rows = [("NOBODY ELSE'S PROMISE", wt(103, "promise")), ("CAN'T BE FROZEN", S[104]), ("CAN'T BE PRINTED", wt(104, "printed")),
            ("BUT NOT RISK-FREE", S[105]), ("KEEPS WEALTH, DOESN'T GROW IT", S[106])]
    for k, (s, tm) in enumerate(rows):
        tag(img, W / 2, 200 + k * 150, s, 64, GOLD if k < 3 else (PAPER if k == 3 else GREEN), INK if k < 4 else PAPER, appear(t, tm), "c")
def sc_outro(img, d, t, a, b):
    if t < S[109]:
        d.rectangle([0, 0, W, H], fill=GREEN); ctext(d, (W / 2, 420), "That's the story of gold.", 90, PAPER)
        if t >= S[108]: ctext(d, (W / 2, 600), "And now you know the numbers.", 80 * min(1, appear(t, S[108]) + .2), GOLD)
        return
    if t < S[111]:
        d.rectangle([0, 0, W / 2, H], fill=GOLD); d.rectangle([W / 2, 0, W, H], fill=GREEN)
        ctext(d, (W / 4, 460), "TEAM GOLD", 110 * min(1, appear(t, S[109] + .3) + .2), INK, TAG)
        ctext(d, (3 * W / 4, 460), "TEAM BUFFETT", 110 * min(1, appear(t, wt(109, "buffett")) + .2), PAPER, TAG)
        ctext(d, (W / 2, 460), "vs", 70, INK, TAG)
        if t >= S[110]: tag(img, W / 2, 700, "TELL ME IN THE COMMENTS", 60, INK, PAPER, appear(t, S[110]), "c")
        return
    # end screen
    d.rectangle([0, 0, W, H], fill=PAPER)
    ctext(d, (W / 2, 120), "NEXT: Why prices almost never go back down", 54, INK)
    for k in range(2):
        y = 230 + k * 370
        d.rounded_rectangle([1080, y, 1080 + 0.32 * W, y + 0.32 * W * 9 / 16], radius=16, outline=GREY, width=4)
    mascot(img, 60, 260, 720)
    sc = appear(t, S[112]); cx, cy = 760, 560
    d.ellipse([cx - 150 * sc, cy - 150 * sc, cx + 150 * sc, cy + 150 * sc], outline=RED, width=10)
    if sc > .5: tag(img, cx, cy + 230, "SUBSCRIBE", 54, RED, PAPER, 1, "c")

SCENES = [(0, sc_hook_chart), (2, sc_panic), (4, sc_q3), (5, sc_why), (6, sc_tease), (8, sc_intro), (11, sc_ch1), (12, sc_r1),
          (14, sc_cube), (19, sc_share), (21, sc_r2), (23, sc_r3), (26, sc_lydia), (27, sc_ch2), (28, sc_standard), (31, sc_nixon),
          (34, sc_uk), (37, sc_uk2), (44, sc_sub), (45, sc_ch3), (46, sc_russia), (48, sc_lesson), (51, sc_spree), (54, sc_poland),
          (56, sc_germany), (58, sc_reserves), (62, sc_usa), (66, sc_book), (70, sc_pp), (73, sc_costco), (75, sc_facts), (85, sc_ch5),
          (86, sc_camps), (89, sc_buffett), (94, sc_both), (97, sc_you), (102, sc_answer), (107, sc_outro)]
STARTS = [max(0, S[i] - .12) for i, _ in SCENES]
def scene_at(t):
    k = max(j for j in range(len(SCENES)) if STARTS[j] <= t or j == 0)
    return k
def frame(t):
    img = Image.new("RGBA", (W, H), PAPER + (255,)); d = ImageDraw.Draw(img)
    k = scene_at(t); fn = SCENES[k][1]; a = STARTS[k]; b = STARTS[k + 1] if k + 1 < len(SCENES) else DUR
    fn(img, d, t, a, b)
    if t - a < .22 and k > 0:                                     # quick wipe between scenes
        u = (t - a) / .22; d.rectangle([0, 0, W * (1 - ease(u)), H], fill=INK)
    if fn not in (sc_intro, sc_outro, sc_ch1, sc_ch2, sc_ch3, sc_ch5) and not (fn in (sc_costco, sc_you) and t < STARTS[k] + 4.5): logo(d)
    if t < E[-1] + .5: caption(d, t)
    return img

def sfx_track():
    s = Sfx(DUR)
    for k, st in enumerate(STARTS):
        if k: s.swoosh(st)
    for fn_t in [wt(0, "five"), wt(1, "crashed"), wt(4, "forty"), wt(6, "half"), wt(16, "cube"), wt(18, "two hundred"), wt(36, "half"),
                 S[41], wt(47, "froze"), S[55], wt(59, "twenty"), S[61] + .3, wt(63, "eight"), wt(69, "eleven"), wt(80, "twenty"), S[95]]:
        s.ding(fn_t)
    for tm in [wt(37, "announced"), wt(43, "wrong"), S[65] + .3, wt(32, "no longer"), wt(47, "froze")]: s.thud(tm)
    for i in range(len(S)): s.pop(S[i] + .25) if i % 3 == 0 else None
    return s

if __name__ == "__main__":
    if sys.argv[1] == "PREVIEW":
        for tt in sys.argv[2].split(","): frame(float(tt)).convert("RGB").save(f"/home/claude/tts/e01/prev_{float(tt):07.1f}.jpg", quality=80)
    elif sys.argv[1] == "SFX":
        import soundfile as sf; sf.write("/home/claude/tts/e01/sfx.wav", sfx_track().a[: int(24000 * DUR)], 24000); print("dur", DUR)
    else:
        t0, t1 = float(sys.argv[1]), min(float(sys.argv[2]), DUR)
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                               "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", f"/home/claude/tts/e01/seg_{int(t0):04d}.mp4"],
                              stdin=subprocess.PIPE)
        for fi in range(int(round(t0 * FPS)), int(round(t1 * FPS))): ff.stdin.write(frame(fi / FPS).convert("RGB").tobytes())
        ff.stdin.close(); ff.wait(); print("seg", t0, t1)
