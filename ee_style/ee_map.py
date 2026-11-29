"""Map sample: Singapore and the Strait of Malacca. Vector world map, camera zoom, route draw-on, 12 fps overlays."""
import json
from ee_lib import *

LINES = ["Singapore has no oil, no gas and almost no farmland.",
         "So how did a tiny island become one of the richest places on Earth?",
         "Look at the map.",
         "Ships sailing between the Indian Ocean and the Pacific squeeze through one narrow lane: the Strait of Malacca.",
         "And Singapore sits right at its southern end."]
CAPS = LINES
KEYS = {"oil", "gas", "farmland", "richest", "map", "Malacca", "Singapore"}

geo = json.load(open("/home/claude/tts/data/world.geojson"))
polys = []
for f in geo["features"]:
    g = f["geometry"]; nm = f["properties"]["name"]
    rings = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
    for poly in rings: polys.append((nm, poly[0]))
HL = {"Malaysia", "Indonesia"}

vw, spans, DUR = voice(LINES, tail=3.0)
S = [s for s, _ in spans]; E = [e for _, e in spans]
chunks = caption_chunks(spans, CAPS)
sfx = Sfx(DUR)
for i in range(3): sfx.pop(S[0] + 0.5 + i * 0.7)
sfx.swoosh(S[1] + 0.3); sfx.add(S[1] + 0.3, Sfx.tone(180, 90, 2.5, 0.05, 0.8))
sfx.add(S[3] + 0.8, Sfx.tone(300, 600, 3.0, 0.04, 0.6)); sfx.ding(E[3] - 0.8)
sfx.thud(S[4] + 0.6); sfx.ding(S[4] + 0.9)

WORLD = (15.0, 20.0, 360 / 1700)          # center lon, lat, degrees per pixel
ZOOM = (101.5, 2.5, 26 / 1700)
def cam(t):
    z = ease_io((t - S[1] - 0.3) / (E[2] - S[1] - 0.3))
    lon = WORLD[0] + (ZOOM[0] - WORLD[0]) * z; lat = WORLD[1] + (ZOOM[1] - WORLD[1]) * z
    dpp = math.exp(math.log(WORLD[2]) + (math.log(ZOOM[2]) - math.log(WORLD[2])) * z)
    return lon, lat, dpp
def proj(lon, lat, c):
    return W / 2 + (lon - c[0]) / c[2], H / 2 - 40 - (lat - c[1]) / c[2]

ROUTE = [(80, 5.5), (92, 6.2), (96.5, 5.6), (98.6, 4.0), (100.4, 2.7), (102.3, 1.75), (103.6, 1.15), (104.4, 1.25), (105.5, 2.6), (108, 5), (112, 8.5)]
def route_pts(c, frac):
    pts = [proj(lon, lat, c) for lon, lat in ROUTE]
    seg = [math.dist(a, b) for a, b in zip(pts, pts[1:])]; tot = sum(seg); want = tot * frac; out = [pts[0]]
    for (a, b), L in zip(zip(pts, pts[1:]), seg):
        if want >= L: out.append(b); want -= L
        else:
            out.append((a[0] + (b[0] - a[0]) * want / L, a[1] + (b[1] - a[1]) * want / L)); break
    return out
def along(c, frac): return route_pts(c, frac)[-1]

def frame(img, d, t):
    c = cam(t)
    d.rectangle([0, 0, W, H], fill=(232, 238, 240))                 # sea
    for nm, ring in polys:
        pts = [proj(lon, lat, c) for lon, lat in ring]
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        if max(xs) < -50 or min(xs) > W + 50 or max(ys) < -50 or min(ys) > H + 50: continue
        hl = nm in HL and t > S[2]
        d.polygon(pts, fill=(222, 206, 160) if hl else LAND, outline=LAND2 if not hl else (190, 165, 100))
    logo(d)
    ts = step12(t)                                                   # overlays step at 12 fps
    if t < S[1] + 0.3:
        for i, s_ in enumerate(("NO OIL", "NO GAS", "NO FARMLAND")):
            sc = pop((ts - S[0] - 0.5 - i * 0.7) / 0.3)
            if sc > 0.02:
                tag(img, 560 + i * 400, 300, s_, 54, PAPER, RED, sc, "c")
                cx = 560 + i * 400; d.line([cx - 120 * sc, 260, cx + 120 * sc, 340], fill=RED, width=8)
    if S[1] + 0.4 < t < E[1] + 0.2:
        text_center(d, (W / 2, 170), "How did a tiny island get rich?", font(TITLE, 64), INK)
    if t > S[2]:
        for lab, lon, lat in (("INDIAN OCEAN", 92.0, 0.5), ("SOUTH CHINA SEA", 110.5, 6.0)):
            x, y = proj(lon, lat, c); sc = pop((ts - S[2] - 0.3) / 0.3)
            if sc > 0.02: tag(img, x, y, lab, 34, PAPER, INK, sc, "c")
    if t > S[3] + 0.6:
        frac = ease_io((ts - S[3] - 0.6) / (E[3] - S[3] - 1.0))
        pts = route_pts(c, frac)
        if len(pts) > 1: d.line(pts, fill=RED, width=10, joint="curve")
        for k in range(5):                                           # ships along the drawn part
            f2 = frac - k * 0.08
            if f2 > 0.02:
                x, y = along(c, f2); d.polygon([(x - 16, y + 8), (x + 16, y + 8), (x + 22, y - 4), (x - 22, y - 4)], fill=INK)
        if t > E[3] - 0.9:
            x, y = proj(100.0, 4.4, c); tag(img, x - 40, y - 70, "STRAIT OF MALACCA", 44, GOLD, INK, pop((ts - E[3] + 0.9) / 0.3), "c")
    if t > S[4] + 0.6:
        x, y = proj(103.82, 1.35, c); sc = pop((ts - S[4] - 0.6) / 0.35)
        r = 60 + 30 * ((t - S[4]) * 1.2 % 1.0)
        d.ellipse([x - r, y - r, x + r, y + r], outline=RED, width=5)
        d.ellipse([x - 16 * sc, y - 16 * sc, x + 16 * sc, y + 16 * sc], fill=RED, outline=PAPER, width=4)
        tag(img, x + 60, y + 90, "SINGAPORE", 56, RED, PAPER, sc)
        mascot(img, 1520, 300, 640, flip=True)
    draw_caption(d, t, chunks, KEYS)

render("EE_sample_map_singapore", DUR, frame, vw, sfx, "calm")
print("done map", round(DUR, 1))
