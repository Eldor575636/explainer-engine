"""Ranking sample: bar chart race of the largest economies, 1990-2023 (World Bank GDP, current US$)."""
import csv
from ee_lib import *

LINES = ["In 1990, Japan's economy was almost nine times the size of China's.",
         "Then China took off.",
         "In 2010, it overtook Japan.",
         "By 2023, China was more than four times bigger than Japan, and only the United States was ahead."]
CAPS = ["In 1990, Japan's economy was almost 9 times the size of China's.", "Then China took off.",
        "In 2010, it overtook Japan.", "By 2023, China was more than 4 times bigger than Japan, and only the United States was ahead."]
KEYS = {"1990", "9", "China", "2010", "Japan", "2023", "4", "United"}

NAMES = {"USA": "United States", "CHN": "China", "JPN": "Japan", "DEU": "Germany", "IND": "India", "GBR": "United Kingdom",
         "FRA": "France", "ITA": "Italy", "BRA": "Brazil", "RUS": "Russia", "CAN": "Canada"}
COL = {"USA": INK, "CHN": RED, "JPN": GOLD}
data = {}
for r in csv.DictReader(open("/home/claude/tts/data/gdp.csv")):
    if r["Country Code"] in NAMES and 1990 <= int(r["Year"]) <= 2023:
        data.setdefault(r["Country Code"], {})[int(r["Year"])] = float(r["Value"]) / 1e12
for c in data:                                    # fill gaps (Russia starts 1989/1990)
    for y in range(1990, 2024):
        if y not in data[c]: data[c][y] = data[c].get(y - 1, 0.0)

vw, spans, DUR = voice(LINES, tail=3.0)
S = [s for s, _ in spans]
# year timeline: hold 1990 through sentence 0, race 1990->2010 lands mid sentence 2, 2010->2023 by end of sentence 3
keys_t = [(0, 1990), (S[1], 1990), ((S[2] + spans[2][1]) / 2, 2010), (spans[3][1] - 0.5, 2023), (DUR, 2023)]
def year_at(t):
    for (t0, y0), (t1, y1) in zip(keys_t, keys_t[1:]):
        if t0 <= t <= t1: return y0 + (y1 - y0) * ease_io((t - t0) / max(1e-6, t1 - t0)) if y1 != y0 else y0
    return 2023
def vals(yf):
    y0 = int(min(2022, max(1990, yf // 1))); f = yf - y0
    return {c: data[c][y0] + (data[c][min(2023, y0 + 1)] - data[c][y0]) * f for c in data}

chunks = caption_chunks(spans, CAPS)
sfx = Sfx(DUR); sfx.swoosh(0.2)
for yy in range(1991, 2024):                       # soft tick per year
    for t in np.arange(S[1], DUR, 1 / FPS):
        if year_at(t) >= yy: sfx.add(t, Sfx.tone(1000, 1000, 0.04, 0.03, 40)); break
sfx.ding((S[2] + spans[2][1]) / 2); sfx.ding(spans[3][1] - 0.5)

TOP, X0, BW, BH, GAP = 230, 420, 1180, 64, 18
rank_pos = {}
LAST = []
def frame(img, d, t):
    logo(d)
    text_center(d, (W / 2, 140), "The world's largest economies", font(TITLE, 64), INK)
    yf = year_at(t); v = vals(yf)
    order = LAST[:] + [c for c in sorted(v, key=lambda c: -v[c]) if c not in LAST]
    for _ in range(len(order)):                       # hysteresis: swap neighbours only on a 3% lead
        for i in range(len(order) - 1):
            if v[order[i + 1]] > v[order[i]] * 1.03: order[i], order[i + 1] = order[i + 1], order[i]
    LAST[:] = order
    order = order[:8]
    mx = max(v.values())
    for c in v:                                    # smooth rank glide
        target = order.index(c) if c in order else 9
        rank_pos[c] = target if c not in rank_pos else rank_pos[c] + (target - rank_pos[c]) * 0.3
    for c in sorted(order, key=lambda c: rank_pos[c]):
        y = TOP + rank_pos[c] * (BH + GAP)
        if y > TOP + 8 * (BH + GAP): continue
        w = max(6, BW * v[c] / mx)
        d.rectangle([X0, y, X0 + w, y + BH], fill=COL.get(c, (196, 192, 182)))
        lf = font(CAP, 34); b = d.textbbox((0, 0), NAMES[c], font=lf)
        d.text((X0 - 20 - (b[2] - b[0]), y + 12), NAMES[c], font=lf, fill=INK)
        d.text((X0 + w + 16, y + 12), f"${v[c]:.1f}T", font=font(TAG, 38), fill=INK)
    d.text((1560, 720), f"{int(yf)}", font=font(TAG, 150), fill=(205, 200, 188))
    if t > (S[2] + spans[2][1]) / 2 and t < S[3]:
        tag(img, 1250, 900, "2010: CHINA PASSES JAPAN", 44, RED, PAPER, pop((t - (S[2] + spans[2][1]) / 2) / 0.3), "c")
    if t > spans[3][1] - 0.5:
        tag(img, 1250, 900, "CHINA = 4.2 × JAPAN", 50, GOLD, INK, pop((t - spans[3][1] + 0.5) / 0.3), "c")
    d.text((60, 920), "Source: World Bank, GDP in current US$", font=font(CAP, 22), fill=GREY)
    draw_caption(d, t, chunks, KEYS)

render("EE_sample_ranking_gdp_race", DUR, frame, vw, sfx, "dramatic")
print("done ranking", round(DUR, 1))
