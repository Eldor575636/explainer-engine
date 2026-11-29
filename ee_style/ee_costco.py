"""How X makes money sample: Costco, fiscal 2024 (10-K: net sales $249,625m, merchandise costs $222,358m,
SG&A $22,810m, membership fees $4,828m, operating income $9,285m)."""
from ee_lib import *

LINES = ["Costco sold about two hundred and fifty billion dollars of goods last year.",
         "But after paying for the goods and running the stores, all that selling left just four and a half billion dollars.",
         "That's less than two cents on every dollar.",
         "Then come the membership fees: four point eight billion dollars.",
         "So more than half of Costco's operating profit comes from people paying just to walk in."]
CAPS = ["Costco sold about $250 billion of goods last year.",
        "But after paying for the goods and running the stores, all that selling left just $4.5 billion.",
        "That's less than 2 cents on every dollar.", "Then come the membership fees: $4.8 billion.",
        "So more than half of Costco's operating profit comes from people paying just to walk in."]
KEYS = {"$250", "$4.5", "2", "$4.8", "half", "walk"}

vw, spans, DUR = voice(LINES, tail=3.0)
S = [s for s, _ in spans]; E = [e for _, e in spans]
chunks = caption_chunks(spans, CAPS)
sfx = Sfx(DUR)
sfx.swoosh(S[0] - 0.3); sfx.ding(S[0] + 2.0)
sfx.add(S[1] + 1.2, Sfx.tone(500, 200, 0.6, 0.14, 3)); sfx.add(S[1] + 2.6, Sfx.tone(420, 160, 0.6, 0.14, 3)); sfx.thud(E[1] - 0.4)
sfx.swoosh(S[2] - 0.2); sfx.pop(S[2] + 0.8)
sfx.swoosh(S[3] - 0.2); sfx.pop(S[3] + 0.3); sfx.ding(E[3] - 0.6)
sfx.swoosh(S[4] - 0.2); sfx.pop(S[4] + 0.6); sfx.pop(S[4] + 1.1); sfx.ding(S[4] + 2.2)

BASE, BX, BWID, SCALE = 880, 300, 300, 640 / 249.6   # px per $billion for the sales bar
def card(d, cx, cy, s):
    if s < 0.02: return
    w, h = 420 * s, 260 * s
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=int(24 * s), fill=INK)
    d.rectangle([cx - w / 2, cy - h / 2 + 50 * s, cx + w / 2, cy - h / 2 + 90 * s], fill=GOLD)
    if s > 0.3:
        d.text((cx - w / 2 + 30 * s, cy + 10 * s), "MEMBER", font=font(TAG, 52 * s), fill=PAPER)
        d.text((cx - w / 2 + 30 * s, cy + 70 * s), "$65 / year", font=font(CAP, 30 * s), fill=GOLD)

def frame(img, d, t):
    logo(d)
    if t < S[2] - 0.1:                                       # sales bar eaten by costs
        text_center(d, (W / 2, 150), "Costco, fiscal 2024", font(TITLE, 60), INK)
        g = ease((t - S[0] - 0.2) / 1.6); hs = 249.6 * SCALE * g
        cut1 = ease((t - S[1] - 1.0) / 0.9); cut2 = ease((t - S[1] - 2.4) / 0.9)
        goods, run = 222.4 * SCALE, 22.8 * SCALE
        d.rectangle([BX, BASE - hs, BX + BWID, BASE], fill=GREEN)
        if cut1 > 0:                                           # red block slides off to the right
            off = 520 * cut1
            d.rectangle([BX + off, BASE - goods, BX + BWID + off, BASE], fill=RED)
            d.rectangle([BX, BASE - goods, BX + BWID, BASE], fill=PAPER, outline=LAND2, width=3)
            if cut1 > 0.5: tag(img, BX + off + 20, BASE - goods / 2, "− $222.4B goods", 40, PAPER, RED)
        if cut2 > 0:
            off = 520 * cut2
            d.rectangle([BX + off, BASE - goods - run, BX + BWID + off, BASE - goods], fill=(240, 140, 130))
            d.rectangle([BX, BASE - goods - run, BX + BWID, BASE - goods], fill=PAPER, outline=LAND2, width=3)
            if cut2 > 0.5: tag(img, BX + off + 20, BASE - goods - run / 2 - 30, "− $22.8B running stores", 36, PAPER, RED)
        if t > S[0] + 0.4 and cut1 < 0.3:
            tag(img, BX + BWID + 60, BASE - hs + 40, f"${249.6 * g:,.1f}B sales", 64, INK, GOLD)
        d.line([BX - 60, BASE, BX + 1200, BASE], fill=INK, width=6)
        if t > E[1] - 0.5:                                     # the sliver left
            s = pop((t - E[1] + 0.5) / 0.35)
            top = BASE - 249.6 * SCALE; sl = 4.5 * SCALE
            d.ellipse([BX - 40, top - 50, BX + BWID + 40, top + sl + 50], outline=RED, width=8)
            tag(img, BX - 20, top - 130, "$4.5B left", 64, GREEN, PAPER, s)
    elif t < S[3] - 0.1:                                     # two cents on the dollar
        text_center(d, (W / 2, 300), "Profit from selling, per $1 of sales", font(TITLE, 56), INK)
        s = pop((t - S[2] - 0.6) / 0.4)
        d.ellipse([W / 2 - 330 - 160 * s, 600 - 160 * s, W / 2 - 330 + 160 * s, 600 + 160 * s], fill=GOLD, outline=INK, width=8)
        text_center(d, (W / 2 - 330, 600), "$1", font(TAG, 120 * s + 1), INK)
        d.line([W / 2 - 60, 600, W / 2 + 120, 600], fill=INK, width=14)
        d.polygon([(W / 2 + 150, 600), (W / 2 + 100, 565), (W / 2 + 100, 635)], fill=INK)
        if t > S[2] + 1.0:
            text_center(d, (W / 2 + 420, 600), "1.8¢", font(TAG, 220 * pop((t - S[2] - 1.0) / 0.35) + 1), GREEN)
    elif t < S[4] - 0.1:                                     # membership card
        s = pop((t - S[3] - 0.2) / 0.4); card(d, 640, 560, 1.4 * s)
        if t > S[3] + 1.2:
            n = 4.8 * ease((t - S[3] - 1.2) / 1.4)
            text_center(d, (1340, 520), f"${n:.1f}B", font(TAG, 200), GOLD)
            text_center(d, (1340, 680), "membership fees", font(CAP, 48), INK)
    else:                                                    # stacked profit + mascot
        text_center(d, (W / 2 - 160, 150), "Costco operating profit: $9.3B", font(TITLE, 60), INK)
        px = 70; x0, base = 640, 900
        a = ease((t - S[4] - 0.4) / 0.6); b = ease((t - S[4] - 0.9) / 0.6)
        d.rectangle([x0, base - 4.5 * px * a, x0 + 320, base], fill=GREEN)
        d.rectangle([x0, base - 4.5 * px - 4.8 * px * b, x0 + 320, base - 4.5 * px], fill=GOLD)
        if a > 0.9: tag(img, x0 + 360, base - 4.5 * px / 2, "Selling goods  $4.5B", 40, PAPER, GREEN)
        if b > 0.9: tag(img, x0 + 360, base - 4.5 * px - 4.8 * px / 2, "Membership fees  $4.8B", 40, PAPER, (150, 110, 20))
        d.line([x0 - 60, base, x0 + 820, base], fill=INK, width=6)
        if t > S[4] + 2.2:
            tag(img, x0 - 300, 420, "52% FROM FEES", 64, GOLD, INK, pop((t - S[4] - 2.2) / 0.3), "c")
        mascot(img, 1480, 170, 780, flip=True)
    d.text((60, 920), "Source: Costco 10-K, fiscal year ended Sept 1, 2024", font=font(CAP, 22), fill=GREY)
    draw_caption(d, t, chunks, KEYS)

render("EE_sample_how_costco_makes_money", DUR, frame, vw, sfx, "curious")
print("done costco", round(DUR, 1))
