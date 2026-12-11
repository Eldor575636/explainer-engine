"""Builds ep09_beats.json (National debt) from uz/ep09_sentences.json + this beat plan.
New pictures in layers/ (Higgsfield nano_banana_pro, 2026-12-11, prompts in picture_prompts.json); mascot library, map_world,
bg_bank_card, bg_bank_desk, bg_central_bank, bg_tashkent_cb, bg_family_home, bg_debate_scale etc. reused from E01-E07."""
import json
S = json.load(open("uz/ep09_sentences.json", encoding="utf-8"))["sentences"]
US, DE, UK, CH, UZ = (.22, .37), (.51, .28), (.479, .265), (.505, .30), (.645, .35)
def L(at, t): return {"at": at, "k": "label", "text": t}
def T(at, t, red=False, **kw):
    d = {"at": at, "k": "tag", "text": t}; d.update(kw)
    if red: d["fg"] = "red"
    return d
def ST(at, t, **kw):
    d = {"at": at, "k": "stamp", "text": t}; d.update(kw); return d
def AR(at, a, b, straight=False): return {"at": at, "k": "arrow", "from": list(a), "to": list(b), "straight": straight}
def PIN(at, p): return {"at": at, "k": "pin", "x": p[0], "y": p[1]}
def M(at, pose, side="right"): return {"at": at, "k": "mascot", "pose": pose, "side": side}
def F(at, code, **kw):
    d = {"at": at, "k": "flag", "code": code}; d.update(kw); return d
def P(at, img, x, y, h, **kw):
    d = {"img": img, "x": x, "y": y, "h": h, "at": at}; d.update(kw); return d
def BIG(at, t, x=.5, y=.45, **kw):
    d = {"at": at, "k": "bigtext", "text": t, "x": x, "y": y}; d.update(kw); return d
def BARS(at, items, **kw):
    d = {"at": at, "k": "bars", "x": .5, "w": .45, "items": items}; d.update(kw); return d
def PIE(at, slices, **kw):
    d = {"at": at, "k": "pie", "slices": slices}; d.update(kw); return d
def CNT(at, to, **kw):
    d = {"at": at, "k": "counter", "to": to, "x": .5, "y": .5}; d.update(kw); return d
B = []
def beat(at, typ, **kw):
    d = {"at": at, "type": typ}; d.update(kw); B.append(d)

# ---------------- Hook ----------------
beat([0, "Amerika"], "scene", bg="bg_debt_counter", mood="dramatic", ev=[F([0, "Amerika"], "us"), T([0, "76"], "$76 000 / SONIYA", True)])
beat([1, "2026-yil"], "number", prop="prop_huge_note", value="$40 TRLN", sub="AQSH DAVLAT QARZI · 2026, AVGUST", show=[1, "40"])
beat([2, "Bu"], "scene", bg="bg_capitol_money", ev=[T([2, "118"], "$118 000 — HAR BIR AMERIKALIKKA", True)])
beat([3, "Faqat"], "scene", bg="bg_interest_vs_army", crop="right", ev=[T([3, "foizlari"], "FOIZLAR: $1 TRLN+ / YIL", True)])
beat([4, "Bu"], "scene", bg="bg_interest_vs_army", crop="left", ev=[ST([4, "armiyasiga"], "ARMIYADAN KO'P")])
beat([5, "Lekin"], "scene", bg="bg_world_borrowers", ev=[T([5, "faqat"], "HAMMA QARZ OLADI")])
beat([6, "Deyarli"], "scene", bg="bg_world_borrowers", crop="right", ev=[F([6, "O'zbekiston"], "uz"), T([6, "O'zbekiston"], "O'ZBEKISTON HAM", True)])
beat([7, "Xo'sh"], "object", ev=[M([7, "Xo'sh"], "p_pointer"), T([7, "nega"], "NEGA QARZ OLADI?", x=.36, y=.38), T([7, "kim"], "KIM TO'LAYDI?", True, x=.36, y=.54)])
beat([8, "Bugun"], "scene", bg="bg_bond_buyers", ev=[F([8, "Xitoy"], "cn"), ST([8, "emasligini"], "XITOY EMAS", x=.7, y=.3)])
beat([9, "Shuningdek"], "scene", bg="bg_japan_savers", ev=[T([9, "ikki"], "QARZ = 2 × IQTISODIYOT", True), T([9, "inqirozga"], "INQIROZ YO'Q")])
# ---------------- Intro ----------------
beat([10, "Mening"], "intro", pose=3)
beat([11, "Bilganlarim"], "object", ev=[M([11, "Bilganlarim"], "p_book"), T([11, "Bilganlarim"], "BILIM = BOYLIK", x=.32, y=.3),
     T([11, "savollar"], "SO'RAYMAN", x=.32, y=.45), T([11, "izlanaman"], "IZLANAMAN", x=.32, y=.58)])
beat([12, "Hamda"], "scene", bg="s_library", vfocus=.33, ev=[T([12, "topganlarimni"], "TOPGANLARIMNI"), T([12, "ulashib"], "SIZ BILAN ULASHAMAN", True)])
beat([13, "O'tgan"], "scene", bg="bg_ledger", ev=[L([13, "O'tgan"], "8-QISM: BANKLAR VA PUL")])
beat([14, "Lekin"], "scene", bg="bg_bank_desk", ev=[T([14, "davlatlar"], "DAVLATLAR HAM QARZ OLADI", True)])
beat([15, "Demak"], "title", title="BUGUNGI MAVZU", title2="DAVLAT QARZI")
# ---------------- 1-qism ----------------
beat([16, "Avval"], "chapter", num="1-QISM", title="DAVLAT QARZI NIMA?")
beat([17, "Davlat"], "scene", bg="bg_budget_gap", ev=[T([17, "soliqlardan"], "SOLIQ < XARAJAT"), T([17, "qarz"], "FARQ = QARZ", True)])
beat([18, "Bu"], "scene", bg="bg_budget_gap", crop="right", ev=[ST([18, "taqchilligi"], "BYUDJET TAQCHILLIGI")])
beat([19, "Har"], "object", ev=[M([19, "Har"], "p_calculator"), T([19, "taqchilliklar"], "TAQCHILLIK + TAQCHILLIK + ...", x=.36, y=.4),
     T([19, "qarzini"], "= DAVLAT QARZI", True, x=.36, y=.56)])
beat([20, "Davlat"], "scene", bg="bg_bond_iou", ev=[T([20, "obligatsiyalar"], "OBLIGATSIYA", True)])
beat([21, "Obligatsiya"], "scene", bg="bg_bond_iou", crop="right", ev=[T([21, "tilxati"], "= DAVLATNING TILXATI"), T([21, "foizi"], "+ FOIZI BILAN QAYTADI", True)])
beat([22, "Odatda"], "scene", bg="bg_bond_buyers", ev=[T([22, "banklar"], "BANKLAR · PENSIYA FONDLARI"), T([22, "oddiy"], "ODDIY ODAMLAR · DAVLATLAR", True)])
beat([23, "Endi"], "object", ev=[M([23, "Endi"], "p_pointer"), T([23, "savol"], "SAVOL", True, x=.36, y=.45)])
beat([24, "Chet"], "scene", bg="bg_world_borrowers", crop="left", ev=[F([24, "Amerikaga"], "us"), T([24, "eng"], "AMERIKAGA KIM ENG KO'P QARZ BERGAN?", True)])
beat([25, "Birinchi"], "object", ev=[M([25, "Birinchi"], "p_globe"), F([25, "Birinchi"], "cn"), T([25, "Birinchi"], "A) XITOY", x=.36, y=.45)])
beat([26, "Ikkinchi"], "object", ev=[M([26, "Ikkinchi"], "p_banknotes"), F([26, "Saudiya"], "sa"), T([26, "Saudiya"], "B) SAUDIYA ARABISTONI", x=.36, y=.45)])
beat([27, "Uchinchi"], "scene", bg="bg_tokyo_bonds", crop="left", ev=[F([27, "Yaponiya"], "jp"), T([27, "Yaponiya"], "C) YAPONIYA")])
beat([28, "Ko'pchilik"], "object", sfx=[[0, "ding"]], ev=[M([28, "Ko'pchilik"], "p_newspaper"), BIG([28, "Yaponiya"], "C ✓", x=.36, y=.45)])
beat([29, "2026-yil"], "number", prop="prop_huge_note", value="$1,06 TRLN", sub="YAPONIYA · AQSH OBLIGATSIYALARI", show=[29, "1"])
beat([30, "Ikkinchi"], "object", ev=[L([30, "Ikkinchi"], "AQSH OBLIGATSIYALARI · MLRD $ · 2026, SENTABR"),
     BARS([30, "Ikkinchi"], [{"label": "YAPONIYA", "value": 1063}, {"label": "BRITANIYA", "value": 986, "at": [30, "Britaniya"]},
                             {"label": "XITOY", "value": 564, "hl": True, "at": [30, "564"]}], prefix="$", suffix="")])
beat([31, "Eng"], "scene", bg="bg_capitol_money", crop="left", ev=[T([31, "amerikaliklarning"], "KO'P QISMI — AMERIKALIKLARDA", True)])
beat([32, "Chet"], "object", ev=[L([32, "Chet"], "AQSH QARZI KIMDA?"),
     PIE([32, "9"], [{"label": "CHET ELDA", "value": 23}, {"label": "AMERIKA ICHIDA", "value": 77}], x=.42, y=.55, r=.22)])
beat([33, "Shu"], "object", sfx=[[0, "ding"]], ev=[M([33, "Shu"], "p_pointer"), {"at": [33, "obuna"], "k": "subscribe", "x": .4, "y": .45, "dur": 3.4}])
beat([34, "Davom"], "scene", bg="s_office", ev=[])
# ---------------- 2-qism ----------------
beat([35, "Xo'sh"], "chapter", num="2-QISM", title="DAVLATLAR NEGA QARZ OLADI?")
beat([36, "Nazariyada"], "object", ev=[M([36, "Nazariyada"], "p_book"), T([36, "Nazariyada"], "NAZARIYADA — ODDIY", x=.36, y=.45)])
beat([37, "Yo'l"], "scene", bg="bg_infrastructure", ev=[T([37, "Yo'l"], "YO'L · MAKTAB · ELEKTR"), T([37, "o'nlab"], "O'NLAB YILLAR FOYDA", True)])
beat([38, "Shuning"], "scene", bg="bg_generations", ev=[T([38, "avlod"], "BIR NECHA AVLOD TO'LAYDI", True)])
beat([39, "Bu"], "scene", bg="bg_family_home", ev=[T([39, "ipoteka"], "IPOTEKA KABI", True)])
beat([40, "Urush"], "scene", bg="bg_crisis_support", ev=[T([40, "Urush"], "URUSH · PANDEMIYA · INQIROZ"), T([40, "qo'llab"], "AHOLI VA BIZNESGA YORDAM", True)])
beat([41, "Yana"], "object", ev=[M([41, "Yana"], "p_receipt"), T([41, "butunlay"], "QARZ BUTUNLAY TO'LANMAYDI", True, x=.36, y=.45)])
beat([42, "Misol"], "scene", bg="bg_rollover", ev=[T([42, "muddati"], "ESKI OBLIGATSIYA →"), T([42, "yangi"], "→ YANGI OBLIGATSIYA", True)])
beat([43, "Asosiy"], "object", ev=[M([43, "Asosiy"], "p_scale"), T([43, "foizi"], "FOIZ O'SISHI...", x=.36, y=.4), T([43, "iqtisodiyot"], "...IQTISODIYOTDAN TEZMI?", True, x=.36, y=.56)])
# ---------------- 3-qism ----------------
beat([44, "Endi"], "chapter", num="3-QISM", title="AMALDA NIMA BO'LMOQDA?")
beat([45, "2017-yilda"], "object", ev=[F([45, "Amerika"], "us"), L([45, "2017-yilda"], "AQSH DAVLAT QARZI"),
     BARS([45, "20"], [{"label": "2017", "value": 20}, {"label": "2026", "value": 40, "hl": True, "at": [46, "40"]}], prefix="$", suffix=" TRLN")])
beat([47, "So'nggi"], "scene", bg="bg_debt_counter", crop="right", ev=[T([47, "6"], "+$6,55 MLRD / KUN", True)])
beat([48, "Qarz"], "scene", bg="bg_interest_rising", ev=[T([48, "foiz"], "FOIZ STAVKALARI ↑", True)])
beat([49, "2021-moliya"], "object", ev=[L([49, "2021-moliya"], "AQSH · QARZ FOIZLARIGA TO'LOV"),
     BARS([49, "392"], [{"label": "2021", "value": 392}, {"label": "2026", "value": 1100, "hl": True, "at": [49, "trillion"]}], prefix="$", suffix=" MLRD")])
beat([50, "Ya'ni"], "object", ev=[M([50, "Ya'ni"], "p_calculator"), BIG([50, "uch"], "×3", x=.36, y=.45)])
beat([51, "Bu"], "number", prop="prop_banknote_stack", value="$3 MLRD", sub="HAR KUNI · FAQAT FOIZLARGA", show=[51, "3"])
beat([52, "Endi"], "scene", bg="bg_interest_vs_army", ev=[T([52, "uchinchi"], "BYUDJETDA 3-O'RIN"), ST([52, "mudofaa"], "MUDOFAADAN KO'P")])
beat([53, "Har"], "object", ev=[L([53, "Har"], "HAR $5 SOLIQDAN"),
     PIE([53, "1"], [{"label": "FOIZLARGA", "value": 20}, {"label": "QOLGAN XARAJATLAR", "value": 80}], x=.42, y=.55, r=.22)])
# ---------------- 4-qism ----------------
beat([54, "Lekin"], "chapter", num="4-QISM", title="YAPONIYA JUMBOG'I")
beat([55, "U"], "scene", bg="bg_tokyo_bonds", ev=[F([55, "Yaponiya"], "jp"), T([55, "inqirozga"], "NEGA INQIROZ YO'Q?", True)])
beat([56, "Axir"], "number", prop="prop_huge_note", value="207%", sub="YAPONIYA QARZI / IQTISODIYOT · XVF", show=[56, "207"])
beat([57, "Bu"], "object", ev=[M([57, "Bu"], "p_globe"), T([57, "eng"], "RIVOJLANGANLAR ORASIDA", x=.36, y=.4), T([57, "eng"], "ENG YUQORI", True, x=.36, y=.52)])
beat([58, "Sir"], "scene", bg="bg_japan_savers", ev=[T([58, "o'zi"], "QARZ — O'ZIGA", True)])
beat([59, "Uning"], "scene", bg="bg_japan_savers", crop="right", ev=[T([59, "markaziy"], "MARKAZIY BANK · BANKLAR"), T([59, "pensiya"], "SUG'URTA · PENSIYA FONDLARI", True)])
beat([60, "Chet"], "object", ev=[L([60, "Chet"], "YAPONIYA OBLIGATSIYALARI KIMDA?"),
     PIE([60, "12"], [{"label": "CHET ELDA", "value": 12}, {"label": "YAPONIYA ICHIDA", "value": 88}], x=.42, y=.55, r=.22)])
beat([61, "Bundan"], "scene", bg="bg_tokyo_bonds", crop="right", ev=[ST([61, "iyenada"], "O'Z VALYUTASIDA")])
# ---------------- 5-qism ----------------
beat([62, "Xo'p"], "chapter", num="5-QISM", title="QARZ QACHON XAVFLI?")
beat([63, "Agar"], "object", ev=[M([63, "Agar"], "p_newspaper"), T([63, "qachon"], "QACHON MUAMMO?", True, x=.36, y=.45)])
beat([64, "Ko'pincha"], "scene", bg="bg_som_dollar", ev=[T([64, "chet"], "CHET EL VALYUTASIDA QARZ"), T([64, "topa"], "VALYUTA YETMASA — MUAMMO", True)])
beat([65, "Masalan"], "scene", bg="bg_sri_lanka_queue", ev=[F([65, "Shri-Lanka"], "lk"), L([65, "2022-yil"], "2022-YIL, 12-APREL"), T([65, "51"], "$51 MLRD TO'LANMADI", True)])
beat([66, "Bu"], "scene", bg="bg_sri_lanka_queue", crop="right", ev=[ST([66, "birinchi"], "1948-YILDAN BERI BIRINCHI")])
beat([66, "o'sha"], "scene", bg="bg_sri_lanka_queue", crop="left", ev=[T([66, "yoqilg'i"], "YOQILG'I · ELEKTR · DORI YO'Q", True)])
beat([67, "O'sha"], "object", ev=[L([67, "O'sha"], "SHRI-LANKA · 2022"),
     BARS([67, "7"], [{"label": "TO'LASH KERAK", "value": 7}, {"label": "ZAXIRADA", "value": 1.9, "hl": True, "at": [67, "zaxirasida"]}], prefix="$", suffix=" MLRD")])
# ---------------- O'zbekiston ----------------
beat([68, "Xo'sh"], "chapter", num="O'ZBEKISTON", title="VAZIYAT QANDAY?")
beat([70, "Iqtisodiyot"], "scene", bg="bg_tashkent_finance", ev=[F([70, "O'zbekistonning"], "uz"), L([70, "2026-yil"], "2026-YIL, 1-OKTABR")])
beat([70, "48"], "number", prop="prop_banknote_stack", value="$48,86 MLRD", sub="O'ZBEKISTON DAVLAT QARZI", show=[70, "48"])
beat([71, "Bu"], "object", ev=[M([71, "Bu"], "p_calculator"), BIG([71, "1"], "$1 300", x=.36, y=.4), T([71, "fuqaroga"], "HAR BIR FUQAROGA", True, x=.36, y=.62)])
beat([72, "2025-yil"], "object", ev=[L([72, "2025-yil"], "DAVLAT QARZI / IQTISODIYOT"),
     BARS([72, "32"], [{"label": "O'ZBEKISTON", "value": 32, "hl": True}, {"label": "AQSH", "value": 100, "at": [73, "Amerikada"]},
                       {"label": "YAPONIYA", "value": 200, "at": [73, "Yaponiyada"]}], suffix="%")])
beat([74, "O'zbekistonga"], "scene", bg="bg_lenders_projects", ev=[T([74, "Jahon"], "JAHON BANKI · $8,9 MLRD"), T([74, "Osiyo"], "OSIYO TARAQQIYOT BANKI · $8,3 MLRD", True)])
beat([74, "ularning"], "scene", bg="bg_lenders_projects", crop="right", ev=[T([74, "8"], "HAR BIRI $8 MLRD+", True)])
beat([75, "Qonunga"], "scene", bg="bg_tashkent_finance", crop="right", ev=[ST([75, "60"], "CHEGARA: 60%")])
beat([76, "Lekin"], "scene", bg="bg_som_dollar", crop="left", ev=[T([76, "dollarda"], "ASOSAN DOLLARDA", True)])
beat([77, "2026-yilning"], "object", ev=[L([77, "2026-yilning"], "DAVLAT QARZI · 2026, 1-CHORAK"),
     PIE([77, "58"], [{"label": "AQSH DOLLARIDA", "value": 58}, {"label": "BOSHQA VALYUTALARDA", "value": 42}], x=.42, y=.55, r=.22)])
beat([78, "Shuning"], "scene", bg="bg_som_dollar", crop="right", ev=[T([78, "so'm"], "SO'M KURSI = QARZ YUKI", True)])
# ---------------- Bahs ----------------
beat([79, "Iqtisodchilar"], "chapter", num="BAHS", title="DAVLAT QARZI: YOMONMI YOKI FOYDALIMI?")
beat([81, "Bir"], "scene", bg="bg_debate_debt", crop="left", ev=[T([81, "kelajak"], "1-FIKR: KELAJAKKA YUK", True)])
beat([82, "Foizlar"], "scene", bg="bg_interest_rising", crop="right", ev=[T([82, "maktab"], "MAKTAB · SHIFOXONA · YO'L ↓", True)])
beat([83, "Shri-Lanka"], "scene", bg="bg_sri_lanka_queue", crop="left", ev=[F([83, "Shri-Lanka"], "lk"), T([83, "oddiy"], "ODDIY ODAMLAR JABR KO'RADI", True)])
beat([84, "Ikkinchi"], "scene", bg="bg_debate_debt", crop="right", ev=[T([84, "yomon"], "2-FIKR: QARZ O'Z-O'ZIDAN YOMON EMAS", True)])
beat([85, "Agar"], "scene", bg="bg_infrastructure", crop="right", ev=[T([85, "yo'l"], "YO'L · ENERGETIKA · TA'LIM"), T([85, "oqlaydi"], "O'ZINI OQLAYDI", True)])
beat([86, "Ular"], "scene", bg="bg_japan_savers", crop="left", ev=[F([86, "Yaponiya"], "jp"), T([86, "boshqarilsa"], "TO'G'RI BOSHQARILSA", True)])
beat([87, "Ikkala"], "object", ev=[M([87, "Ikkala"], "p_scale"), T([87, "nima"], "NIMA UCHUN OLINADI...", True, x=.36, y=.4),
     T([87, "miqdoridan"], "...QANCHASIDAN MUHIMROQ", x=.36, y=.56)])
# ---------------- Biz uchun ----------------
beat([88, "Xo'sh"], "chapter", num="BIZ UCHUN", title="NIMA UCHUN MUHIM?")
beat([89, "Birinchidan"], "scene", bg="bg_taxpayers", ev=[T([89, "soliqlar"], "1. SOLIQLARDAN QAYTARILADI"), T([89, "barchamiz"], "BARCHAMIZ TO'LAYMIZ", True)])
beat([90, "Ikkinchidan"], "object", ev=[M([90, "Ikkinchidan"], "p_empty_wallet"), T([90, "foizlariga"], "2. FOIZLARGA KETGAN SO'M", x=.36, y=.4),
     T([90, "boshqa"], "BOSHQA EHTIYOJGA YETMAYDI", True, x=.36, y=.56)])
beat([91, "Uchinchidan"], "scene", bg="bg_som_dollar", ev=[T([91, "so'm"], "3. SO'M KURSI → QARZ YUKI", True)])
# ---------------- Javob ----------------
beat([92, "Demak"], "title", title="JAVOB", title2="DAVLATLAR NEGA QARZ OLADI VA KIM TO'LAYDI?")
beat([93, "Davlatlar"], "scene", bg="bg_infrastructure", ev=[T([93, "loyihalar"], "LOYIHALAR · INQIROZLAR", True)])
beat([94, "Uni"], "scene", bg="bg_generations", crop="right", ev=[T([94, "soliq"], "SOLIQ TO'LOVCHILAR"), T([94, "kelajak"], "BUGUN — BIZ, ERTAGA — AVLODLAR", True)])
beat([95, "Qaytarib"], "object", ev=[M([95, "Qaytarib"], "p_pointer"), T([95, "miqdor"], "MIQDORI EMAS", x=.36, y=.4)])
beat([95, "qanday"], "scene", bg="bg_som_dollar", ev=[T([95, "valyutada"], "QAYSI VALYUTADA?", True)])
beat([95, "qayerga"], "scene", bg="bg_infrastructure", crop="right", ev=[T([95, "qayerga"], "QAYERGA SARFLANADI?", True)])
beat([96, "Davlat"], "title", title="DAVLAT QARZI HAQIDA MEN HAM BILMAS EDIM", title2="ENDI ESA HAMMAMIZ BILAMIZ")
beat([98, "Ana"], "object", ev=[M([98, "Ana"], "p_scale"), T([98, "qarz"], "QARZ BILAN TEZROQ...", x=.36, y=.38),
     T([98, "qarzsiz"], "...YOKI QARZSIZ SEKINROQ?", True, x=.36, y=.55), {"at": [98, "sizningcha"], "k": "like", "x": .82, "y": .2}])
beat([99, "Fikrlaringizni"], "scene", bg="s_office", vfocus=.3, ev=[T([99, "izohlarda"], "IZOHDA YOZING", True)])
beat([100, "Keyingi"], "object", ev=[M([100, "Keyingi"], "p_banknotes"), T([100, "bitkoin"], "KEYINGI QISM:", x=.36, y=.42), T([100, "haqiqiy"], "BITKOIN — HAQIQIY PULMI?", True, x=.36, y=.57)])
beat([101, "O'tkazib"], "end", pose=1, ev=[{"at": [101, "obuna"], "k": "subscribe", "x": .47, "y": .35, "dur": 3.4}])

VF = {(84, "Ikkinchi"): {"vfocus": .78}, (0, "Amerika"): {"vfocus": .45}}
for _d in B:
    if _d['type'] in ('scene', 'portrait', 'map'):
        _d.update(VF.get(tuple(_d['at']), {}))

cfg = {"layers": "layers", "auto_skip": ["2025-yil", "2026-yil", "AQSh", "Shri-Lanka", "Xalqaro", "2021-moliya"],
       "music": {"curious": "../../assets/music/curious.mp3", "dramatic": "../../assets/music/dramatic.mp3", "calm": "../../assets/music/calm.mp3"},
       "mascot": {"img": "mascot_v2", "parts": 4, "full_body": True,
                  "more": [{"img": f"mascot_v3{s_}_{i_}", "parts": 1} for s_ in "ab" for i_ in range(4)]},
       "yt_bar": False, "ui": {"subscribe": "OBUNA BO'LING", "subscribed": "OBUNA BO'LDINGIZ", "like": "LAYK", "next": "KEYINGI VIDEO"},
       "sentences": S, "beats": B,
       "shorts": [{"name": "persecond", "from": [0, "Amerika"], "to": [4, "Bu"], "hook": "AMERIKA HAR SONIYADA $76 000 QARZ OLMOQDA"},
                  {"name": "lender", "from": [24, "Chet"], "to": [32, "Chet"], "hook": "AMERIKAGA KIM ENG KO'P QARZ BERGAN?"},
                  {"name": "interest", "from": [45, "2017-yilda"], "to": [53, "Har"], "hook": "FOIZLARGA ARMIYADAN KO'P PUL"},
                  {"name": "japan", "from": [55, "U"], "to": [61, "Bundan"], "hook": "QARZ 207%, LEKIN INQIROZ YO'Q"},
                  {"name": "srilanka", "from": [63, "Agar"], "to": [67, "O'sha"], "hook": "DAVLAT QARZINI TO'LAY OLMASA NIMA BO'LADI?"},
                  {"name": "uzbekistan", "from": [70, "Iqtisodiyot"], "to": [78, "Shuning"], "hook": "O'ZBEKISTON QANCHA QARZDOR?"},
                  {"name": "debate", "from": [81, "Bir"], "to": [87, "Ikkala"], "hook": "DAVLAT QARZI YOMONMI?"}],
       "end_hold": 9, "pauses": {"33": 1.2, "34": 1.1}, "end_slots": 2, "end_next": "BITKOIN", "series_label": "9-QISM: DAVLAT QARZI",
       "partners": "Hamkorlarimiz: californiauzbek.com va bysmillah.com loyihalari.",
       "partner_logos": [{"img": "assets/partners/californiauzbek.png", "anim": "assets/partners/californiauzbek_anim.webm", "site": "californiauzbek.com"},
                         {"img": "assets/partners/bysmillah.png", "anim": "assets/partners/bysmillah_anim.mp4", "loop": True, "site": "bysmillah.com", "round": True}], "handle": "@bilmasboy",
       "socials": [["youtube", "@bilmasboy"], ["instagram", "@bilmas.boy"], ["tiktok", "@bilmas.boy"], ["facebook", "@bilmas.boy"], ["telegram", "@bilmas_boy"]]}
json.dump(cfg, open("ep09_beats.json", "w"), ensure_ascii=False, indent=1)
print(len(B), "beats")
