"""Builds ep10_beats.json (Bitcoin) from uz/ep10_sentences.json. Pictures: layers/ (nano_banana_pro 2026-12-22, picture_prompts.json + extra_prompts.json); mascot library and a few E09 backgrounds reused."""
import json
S = json.load(open("uz/ep10_sentences.json", encoding="utf-8"))["sentences"]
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
beat([0, "2010-yilda"], "scene", bg="bg_pizza_2010", mood="curious", ev=[F([0, "Amerikada"], "us"), L([0, "2010-yilda"], "2010-YIL, MAY"), T([0, "pitsa"], "2 TA PITSA = 10 000 BITKOIN", True)])
beat([1, "O'sha"], "number", prop="prop_pizza", value="$41", sub="10 000 BITKOIN · 2010", show=[1, "41"])
beat([2, "2025-yil"], "scene", bg="bg_pizza_fortune", ev=[L([2, "2025-yil"], "2025-YIL, OKTABR"), T([2, "milliard"], "$1,26 MLRD+", True)])
beat([3, "Lekin"], "scene", bg="bg_coin_crash", ev=[ST([3, "yarmidan"], "YARMIDAN KO'P ↓", x=.3, y=.3)])
beat([4, "Xo'sh"], "object", ev=[M([4, "Xo'sh"], "p_scale"), T([4, "haqiqiy"], "HAQIQIY PULMI?", x=.36, y=.4), T([4, "o'yinchog'imi"], "YOKI QIMMAT O'YINCHOQMI?", True, x=.36, y=.56)])
beat([5, "Bugun"], "scene", bg="bg_salvador_town", ev=[F([5, "birinchi"], "sv"), T([5, "birinchi"], "BIRINCHI DAVLAT"), T([5, "qaytganini"], "NEGA QAYTDI?", True)])
beat([6, "Shuningdek"], "scene", bg="bg_tashkent_crypto", ev=[F([6, "O'zbekistonda"], "uz"), T([6, "mumkin"], "NIMA MUMKIN?"), T([6, "emasligini"], "NIMA MUMKIN EMAS?", True)])
# ---------------- Intro ----------------
beat([7, "Mening"], "intro", pose=3)
beat([8, "Bilganlarim"], "object", ev=[M([8, "Bilganlarim"], "p_book"), T([8, "Bilganlarim"], "BILIM = BOYLIK", x=.32, y=.3),
     T([8, "savollar"], "SO'RAYMAN", x=.32, y=.45), T([8, "izlanaman"], "IZLANAMAN", x=.32, y=.58)])
beat([9, "Hamda"], "scene", bg="s_library", vfocus=.33, ev=[T([9, "topganlarimni"], "TOPGANLARIMNI"), T([9, "ulashib"], "SIZ BILAN ULASHAMAN", True)])
beat([10, "O'tgan"], "scene", bg="bg_ledger", ev=[L([10, "O'tgan"], "9-QISM: DAVLAT QARZI")])
beat([11, "Bitkoin"], "scene", bg="bg_money_press", ev=[T([11, "qarz"], "QARZ VA KO'P PUL CHOP ETISH")])
beat([11, "yaratilgan"], "scene", bg="bg_digital_gold", ev=[T([11, "yechim"], "BITKOIN — YECHIMMI?", True)])
beat([12, "Hatto"], "scene", bg="bg_first_block", crop="right", ev=[T([12, "birinchi"], "BIRINCHI BLOK", True)])
beat([12, "2009-yil"], "scene", bg="bg_first_block", ev=[F([12, "Britaniya"], "gb"), L([12, "2009-yil"], "2009-YIL, 3-YANVAR"), T([12, "Moliya"], "\"MOLIYA VAZIRI BANKLARNI...", x=.3, y=.3),
     T([12, "ikkinchi"], "...IKKINCHI MARTA QUTQARISH ARAFASIDA\"", True, x=.3, y=.45)])
beat([12, "degan"], "scene", bg="bg_first_block", crop="left", ev=[T([12, "sarlavhasi"], "GAZETA SARLAVHASI · THE TIMES", True)])
beat([13, "Demak"], "title", title="BUGUNGI MAVZU", title2="BITKOIN")
# ---------------- 1-qism ----------------
beat([14, "Avval"], "chapter", num="1-QISM", title="BITKOIN NIMA?")
beat([15, "Bitkoin"], "number", prop="prop_btc_coin", value="2009", sub="RAQAMLI VALYUTA ISHGA TUSHDI", show=[15, "2009-yil"])
beat([16, "Uni"], "scene", bg="bg_satoshi_mystery", ev=[T([16, "Satoshi"], "SATOSHI NAKAMOTO", True)])
beat([17, "Bu"], "scene", bg="bg_satoshi_mystery", crop="right", ev=[ST([17, "noma'lum"], "NOMA'LUM", x=.3, y=.35)])
beat([18, "Bitkoinning"], "object", ev=[M([18, "Bitkoinning"], "p_pointer"), T([18, "markaziy"], "MARKAZIY BANK — YO'Q", x=.36, y=.4), T([18, "egasi"], "EGASI — YO'Q", True, x=.36, y=.56)])
beat([19, "Barcha"], "scene", bg="bg_blockchain_ledger", ev=[T([19, "minglab"], "MINGLAB KOMPYUTERLAR"), T([19, "daftarga"], "BITTA UMUMIY DAFTAR", True)])
beat([20, "Bu"], "scene", bg="bg_blockchain_ledger", crop="right", ev=[ST([20, "blokcheyn"], "BLOKCHEYN")])
beat([21, "Eng"], "scene", bg="bg_21m_vault", ev=[BIG([21, "21"], "21 MLN", x=.45, y=.2), T([21, "oshmasligi"], "BUNDAN KO'P BO'LMAYDI", True)])
beat([22, "Yangi"], "scene", bg="bg_mining_farm", ev=[T([22, "matematik"], "MATEMATIK MASALALAR"), T([22, "qiyinlashib"], "BORGAN SARI QIYINROQ", True)])
beat([23, "Bu"], "scene", bg="bg_mining_farm", crop="right", ev=[ST([23, "mayning"], "MAYNING")])
beat([24, "Har"], "object", ev=[L([24, "Har"], "MUKOFOT · BITKOIN / BLOK"),
     BARS([24, "Har"], [{"label": "2009", "value": 50}, {"label": "2012", "value": 25, "at": [24, "ikki"]}, {"label": "2016", "value": 12.5, "at": [24, "ikki"]},
                         {"label": "2020", "value": 6.25, "at": [24, "kamayib"]}, {"label": "2024", "value": 3.125, "hl": True, "at": [24, "kamayib"]}], suffix="")])
beat([25, "Endi"], "object", ev=[M([25, "Endi"], "p_newspaper"), T([25, "savol"], "SAVOL", True, x=.36, y=.45)])
beat([26, "Bitkoinni"], "object", ev=[M([26, "Bitkoinni"], "p_globe"), T([26, "birinchi"], "BITKOINNI RASMIY PUL QILGAN", x=.36, y=.4), T([26, "qaysi"], "BIRINCHI DAVLAT?", True, x=.36, y=.56)])
beat([27, "Amerika"], "object", ev=[M([27, "Amerika"], "p_pointer"), F([27, "Amerika"], "us"), T([27, "Amerika"], "A) AMERIKA", x=.36, y=.35),
     F([27, "Shveytsariya"], "ch"), T([27, "Shveytsariya"], "B) SHVEYTSARIYA", x=.36, y=.48), F([27, "Salvadormi"], "sv"), T([27, "Salvadormi"], "C) SALVADOR", x=.36, y=.61)])
beat([28, "To'g'ri"], "object", sfx=[[0, "ding"]], ev=[M([28, "To'g'ri"], "p_newspaper"), F([28, "Salvador"], "sv"), BIG([28, "Salvador"], "C ✓", x=.36, y=.45)])
beat([29, "Bu"], "scene", bg="bg_salvador_town", ev=[L([29, "2021-yilda"], "2021-YIL"), T([29, "kichik"], "MARKAZIY AMERIKA")])
beat([29, "bitkoinni"], "object", ev=[M([29, "bitkoinni"], "p_banknotes"), T([29, "dollari"], "BITKOIN + DOLLAR", x=.36, y=.4), T([29, "qonuniy"], "QONUNIY TO'LOV VOSITASI", True, x=.36, y=.56)])
beat([30, "Do'konlar"], "scene", bg="bg_salvador_shop", ev=[T([30, "majbur"], "DO'KONLAR MAJBUR", True), T([30, "soliqlarni"], "SOLIQ HAM BITKOINDA")])
beat([31, "Bu"], "scene", bg="bg_salvador_town", crop="right", ev=[T([31, "tugaganini"], "QANDAY TUGADI?", True)])
beat([32, "Shu"], "object", sfx=[[0, "ding"]], ev=[M([32, "Shu"], "p_pointer"), {"at": [32, "obuna"], "k": "subscribe", "x": .4, "y": .45, "dur": 3.4}])
beat([33, "Davom"], "scene", bg="s_office", ev=[])
# ---------------- 2-qism ----------------
beat([34, "Ta'kidlash"], "chapter", num="2-QISM", title="QANDAY ISHLASHI KERAK EDI?")
beat([35, "Birinchidan"], "scene", bg="bg_21m_vault", crop="right", ev=[T([35, "cheklangan"], "1. SONI CHEKLANGAN"), T([35, "chop"], "CHOP ETIB BO'LMAYDI", True)])
beat([36, "Shu"], "scene", bg="bg_digital_gold", ev=[ST([36, "oltin"], "RAQAMLI OLTIN", x=.5, y=.22)])
beat([37, "Ikkinchidan"], "object", ev=[M([37, "Ikkinchidan"], "p_banknotes"), T([37, "bank"], "2. BANK HAM, DAVLAT HAM", x=.36, y=.4), T([37, "to'xtatib"], "TO'XTATA OLMAYDI", True, x=.36, y=.56)])
beat([38, "Uchinchidan"], "scene", bg="bg_send_world", ev=[T([38, "bank"], "3. BANKSIZ"), T([38, "istalgan"], "DUNYONING ISTALGAN NUQTASIGA", True)])
beat([39, "Nazariyada"], "scene", bg="bg_send_world", crop="left", ev=[T([39, "migrantlar"], "MIGRANTLAR UCHUN QULAY?", True)])
# ---------------- 3-qism ----------------
beat([40, "Endi"], "chapter", num="3-QISM", title="AMALDA NIMA BO'LDI?")
beat([41, "Pul"], "object", ev=[M([41, "Pul"], "p_basket"), T([41, "barqaror"], "PUL = BARQAROR NARX", x=.36, y=.4), T([41, "o'zgaradigan"], "TEZ O'ZGARSA...", True, x=.36, y=.56)])
beat([41, "iqtisodiyotga"], "scene", bg="bg_bread_shop", crop="right", ev=[T([41, "kundalik"], "KUNDALIK HAYOTGA TA'SIR", True)])
beat([42, "Bitkoin"], "scene", bg="bg_rollercoaster", ev=[T([42, "tez"], "JUDA TEZ O'ZGARADI", True)])
beat([43, "2025-yil"], "number", prop="prop_btc_coin", value="$126 000+", sub="1 BITKOIN · 2025, 6-OKTABR", show=[43, "126"])
beat([43, "tarixiy"], "scene", bg="bg_pizza_fortune", crop="right", ev=[ST([43, "rekord"], "TARIXIY REKORD", x=.3, y=.3)])
beat([44, "2026-yil"], "object", ev=[L([44, "2026-yil"], "1 BITKOIN NARXI · MING $"),
     BARS([44, "2026-yil"], [{"label": "2025, 6-OKT", "value": 126}, {"label": "2026, 5-DEK", "value": 41, "hl": True, "at": [44, "41"]}], prefix="$", suffix=" MING")])
beat([45, "Ya'ni"], "object", ev=[L([45, "Ya'ni"], "BIR YILDA YO'QOTILGAN QADR"),
     PIE([45, "uchdan"], [{"label": "YO'QOLDI", "value": 67}, {"label": "QOLDI", "value": 33}], x=.42, y=.55, r=.22)])
beat([46, "Tasavvur"], "object", ev=[M([46, "Tasavvur"], "p_empty_wallet"), T([46, "oyligingiz"], "OYLIGINGIZ BITKOINDA BO'LSA...", x=.36, y=.4), T([46, "yarmidan"], "...YARMIDAN KO'PI YO'Q", True, x=.36, y=.56)])
beat([47, "Aynan"], "scene", bg="bg_bread_shop", ev=[T([47, "non"], "NON · GO'SHT"), ST([47, "yozib"], "BITKOINDA NARX YO'Q", x=.55, y=.17)])
beat([48, "Biroz"], "scene", bg="bg_salvador_town", crop="left", ev=[F([48, "Salvadorda-chi"], "sv"), T([48, "nima"], "SALVADORDA NIMA BO'LDI?", True)])
beat([49, "Davlat"], "scene", bg="bg_chivo_kiosk", ev=[T([49, "hamyonini"], "DAVLAT HAMYONI"), T([49, "30"], "+$30 BONUS", True)])
beat([50, "Shunga"], "scene", bg="bg_salvador_shop", crop="right", ev=[T([50, "dollardan"], "BARIBIR DOLLAR", True)])
beat([51, "Xalqaro"], "scene", bg="bg_imf_deal", crop="left", ev=[T([51, "Xalqaro"], "XALQARO VALYUTA JAMG'ARMASI"), ST([51, "xavf"], "XAVF!", x=.75, y=.3)])
beat([52, "Jamg'arma"], "object", ev=[M([52, "Jamg'arma"], "p_receipt"), T([52, "barqarorlik"], "MOLIYAVIY BARQARORLIK", x=.36, y=.32),
     T([52, "byudjeti"], "DAVLAT BYUDJETI", x=.36, y=.46), T([52, "jinoiy"], "JINOIY PULLAR", True, x=.36, y=.6)])
beat([53, "Oxir-oqibat"], "scene", bg="bg_imf_deal", ev=[T([53, "milliard"], "$1,4 MLRD KREDIT", True), ])
beat([53, "kreditning"], "scene", bg="bg_imf_deal", crop="right", ev=[T([53, "shartlaridan"], "SHART: BITKOIN QONUNINI O'ZGARTIRISH", True)])
beat([54, "2025-yil"], "scene", bg="bg_parliament_vote", ev=[F([54, "Salvador"], "sv"), L([54, "2025-yil"], "2025-YIL, 29-YANVAR"), T([54, "o'zgartirdi"], "QONUN O'ZGARTIRILDI", True)])
beat([55, "Endilikda"], "scene", bg="bg_salvador_shop", ev=[ST([55, "majbur"], "MAJBUR EMAS", x=.3, y=.3), T([55, "soliqlarni"], "SOLIQ BITKOINDA — YO'Q", True)])
# ---------------- 4-qism ----------------
beat([56, "Bitkoinning"], "chapter", num="4-QISM", title="IKKI JIDDIY MUAMMO")
beat([57, "Birinchisi"], "scene", bg="bg_energy_mining", ev=[T([57, "elektr"], "1. ELEKTR ENERGIYASI", True)])
beat([58, "Kembrij"], "number", prop="prop_btc_coin", value="138 TVt·soat", sub="BITKOIN TARMOG'I · BIR YILDA · KEMBRIJ", show=[58, "138"])
beat([59, "Bu"], "scene", bg="bg_norway_power", ev=[F([59, "Norvegiya"], "no"), T([59, "0,5"], "DUNYO ELEKTRINING ~0,5%"), T([59, "Norvegiya"], "≈ NORVEGIYA BIR YILDA", True)])
beat([60, "Ikkinchi"], "scene", bg="bg_fake_coins", crop="left", ev=[T([60, "firibgarlik"], "2. FIRIBGARLIK", True)])
beat([61, "Bitkoin"], "object", ev=[M([61, "Bitkoin"], "p_scale"), T([61, "buzish"], "TIZIMNI BUZISH — QIYIN", x=.36, y=.4), T([61, "birjalar"], "BIRJALAR — BOSHQA GAP", True, x=.36, y=.56)])
beat([62, "Bundan"], "scene", bg="bg_fake_coins", ev=[T([62, "minglab"], "MINGLAB YANGI TANGALAR", True)])
beat([62, "ularning"], "scene", bg="bg_fake_coins", crop="right", ev=[T([62, "firibgarlik"], "AYRIMLARI — FIRIBGARLIK UCHUN"), ST([62, "qulab"], "QULADI", x=.3, y=.3)])
beat([63, "Masalan"], "scene", bg="bg_exchange_collapse", ev=[L([63, "2022-yil"], "2022-YIL, NOYABR"), T([63, "FTX"], "FTX QULADI", True)])
beat([64, "Sud"], "number", prop="prop_banknote_stack", value="~$8 MLRD", sub="MIJOZLAR PULI YO'QOLGAN · SUD", show=[64, "8"])
beat([65, "Birja"], "scene", bg="bg_courtroom", ev=[ST([65, "25"], "25 YIL QAMOQ", x=.3, y=.3)])
# ---------------- O'zbekiston ----------------
beat([66, "Xo'sh"], "chapter", num="O'ZBEKISTON", title="VAZIYAT QANDAY?")
beat([67, "O'zbekistonda"], "scene", bg="bg_tashkent_crypto", ev=[F([67, "O'zbekistonda"], "uz"), T([67, "litsenziyaga"], "FAQAT LITSENZIYALI PLATFORMALAR", True)])
beat([68, "Ularni"], "scene", bg="bg_tashkent_crypto", crop="right", ev=[T([68, "Istiqbolli"], "ISTIQBOLLI LOYIHALAR MILLIY AGENTLIGI", True)])
beat([69, "2026-yil"], "object", ev=[L([69, "2026-yil"], "O'ZBEKISTON · 2026-YIL BOSHI"),
     BARS([69, "3"], [{"label": "BIRJA", "value": 3}, {"label": "DO'KON", "value": 12, "at": [69, "12"]}, {"label": "DEPOZITARIY", "value": 6, "at": [69, "6"]}], suffix="")])
beat([70, "Ularning"], "number", prop="prop_btc_coin", value="663 000+", sub="MIJOZLAR", show=[70, "663"])
beat([71, "2025-yilda"], "number", prop="prop_banknote_stack", value="$2 MLRD+", sub="RASMIY KRIPTO AYLANMASI · 2025", show=[71, "2"])
beat([72, "Shu"], "scene", bg="bg_blocked_sites", ev=[T([72, "litsenziyasiz"], "LITSENZIYASIZ SAYTLAR"), T([72, "3"], "3 000+ BLOKLASHGA", True)])
beat([73, "2026-yildan"], "scene", bg="bg_stablecoin", crop="left", ev=[L([73, "2026-yildan"], "2026-YILDAN"), T([73, "stabilkoinlar"], "STABILKOIN = TO'LOV VOSITASI", True)])
beat([74, "Stabilkoin"], "scene", bg="bg_stablecoin", ev=[T([74, "dollar"], "DOLLARGA BOG'LANGAN", True)])
beat([75, "Ularning"], "object", ev=[M([75, "Ularning"], "p_scale"), T([75, "daromad"], "KATTA DAROMAD — YO'Q", x=.36, y=.4), T([75, "zarar"], "KATTA ZARAR — YO'Q", True, x=.36, y=.56)])
# ---------------- Bahs ----------------
beat([76, "Iqtisodchilar"], "chapter", num="BAHS", title="KELAJAK PULIMI YOKI PUFAKMI?")
beat([77, "Ular"], "scene", bg="bg_debate_btc", ev=[T([77, "kelajak"], "KELAJAK PULI?"), T([77, "pufakmi"], "YOKI PUFAK?", True)])
beat([78, "Bir"], "scene", bg="bg_debate_btc", crop="left", ev=[T([78, "oltin"], "1-FIKR: RAQAMLI OLTIN", True)])
beat([79, "Ular"], "scene", bg="bg_21m_vault", crop="left", ev=[T([79, "cheklangani"], "SONI CHEKLANGAN"), ])
beat([79, "yillar"], "scene", bg="bg_pizza_fortune", crop="right", ev=[T([79, "o'sgan"], "ENG KO'P O'SGANLARDAN", True)])
beat([80, "Ikkinchi"], "scene", bg="bg_debate_btc", crop="right", ev=[T([80, "zavod"], "2-FIKR: ZAVOD YO'Q · YER YO'Q · DAROMAD YO'Q", True)])
beat([81, "Ular"], "scene", bg="bg_rollercoaster", crop="right", ev=[T([81, "ishonchiga"], "NARX = ISHONCH"), T([81, "yo'qolishi"], "ISHONCH TEZ YO'QOLADI", True)])
beat([82, "Ular"], "scene", bg="bg_exchange_collapse", crop="right", ev=[F([82, "Salvador"], "sv"), T([82, "elektr"], "SALVADOR · ELEKTR · FTX", True)])
beat([83, "Ammo"], "object", ev=[M([83, "Ammo"], "p_scale"), T([83, "kundalik"], "KUNDALIK PUL EMAS", x=.36, y=.4), T([83, "tebranuvchan"], "TEBRANUVCHAN AKTIV", True, x=.36, y=.56)])
# ---------------- Biz uchun ----------------
beat([84, "Xo'sh"], "chapter", num="BIZ UCHUN", title="NIMA UCHUN MUHIM?")
beat([85, "Birinchidan"], "scene", bg="bg_rollercoaster", ev=[T([85, "ikki"], "1. ×2 HAM, ÷2 HAM", True)])
beat([86, "Ikkinchidan"], "scene", bg="bg_bank_desk", ev=[T([86, "omonatlardan"], "BANK OMONATI EMAS"), T([86, "kafolatlamaydi"], "2. DAVLAT KAFOLATI YO'Q", True)])
beat([87, "Uchinchidan"], "scene", bg="bg_blocked_sites", crop="right", ev=[T([87, "litsenziyaga"], "3. FAQAT LITSENZIYALI"), T([87, "firibgarlik"], "BOSHQA JOYDA — FIRIBGARLIK XAVFI", True)])
# ---------------- Javob ----------------
beat([88, "Demak"], "title", title="JAVOB", title2="BITKOIN HAQIQIY PULMI?")
beat([89, "Hozircha"], "scene", bg="bg_bread_shop", crop="left", ev=[T([89, "tez"], "NARX TEZ O'ZGARADI"), T([89, "kam"], "KAM JOYDA TO'LOV", True)])
beat([90, "U"], "scene", bg="bg_rollercoaster", crop="left", ev=[ST([90, "investitsiya"], "YUQORI XAVFLI AKTIV", x=.6, y=.3)])
beat([91, "Uning"], "scene", bg="bg_debate_btc", crop="right", ev=[T([91, "ishonishiga"], "KELAJAGI = ISHONCH", True)])
beat([92, "Bitkoin"], "title", title="BITKOIN HAQIDA MEN HAM BILMAS EDIM", title2="ENDI ESA HAMMAMIZ BILAMIZ")
beat([94, "Ana"], "object", ev=[M([94, "Ana"], "p_scale"), T([94, "kelajak"], "KELAJAK PULIMI...", x=.36, y=.38),
     T([94, "pufakmi"], "...YOKI KATTA PUFAKMI?", True, x=.36, y=.55), {"at": [94, "sizningcha"], "k": "like", "x": .82, "y": .2}])
beat([95, "Fikringizni"], "scene", bg="s_office", vfocus=.3, ev=[T([95, "izohlarda"], "IZOHDA YOZING", True)])
beat([96, "Keyingi"], "object", ev=[M([96, "Keyingi"], "p_calculator"), T([96, "uy-joy"], "KEYINGI QISM:", x=.36, y=.42), T([96, "qimmatlashayotganini"], "UY-JOY NEGA QIMMATLASHMOQDA?", True, x=.36, y=.57)])
beat([97, "O'tkazib"], "end", pose=1, ev=[{"at": [97, "obuna"], "k": "subscribe", "x": .47, "y": .35, "dur": 3.4}])

SHORTS = [{"name": "pizza", "from": [0, "2010-yilda"], "to": [4, "Xo'sh"], "hook": "2 TA PITSA = 1,26 MLRD $"},
          {"name": "firstcountry", "from": [26, "Bitkoinni"], "to": [31, "Bu"], "hook": "BITKOINNI KIM BIRINCHI PUL QILDI?"},
          {"name": "crash", "from": [42, "Bitkoin"], "to": [47, "Aynan"], "hook": "126 MING $ DAN 41 MING $ GA"},
          {"name": "salvador", "from": [48, "Biroz"], "to": [55, "Endilikda"], "hook": "SALVADOR NEGA ORTGA QAYTDI?"},
          {"name": "ftx", "from": [60, "Ikkinchi"], "to": [65, "Birja"], "hook": "8 MLRD $ QAYERGA KETDI?"},
          {"name": "uzbekistan", "from": [67, "O'zbekistonda"], "to": [75, "Ularning"], "hook": "O'ZBEKISTONDA BITKOIN MUMKINMI?"},
          {"name": "debate", "from": [77, "Ular"], "to": [83, "Ammo"], "hook": "BITKOIN: KELAJAK PULIMI YOKI PUFAK?"}]
VF = {(0, "2010-yilda"): {"vfocus": [.3, .7]}, (77, "Ular"): {"vfocus": [.25, .75]}, (80, "Ikkinchi"): {"vfocus": .82},
      (81, "Ular"): {"vfocus": .85}, (42, "Bitkoin"): {"vfocus": .85}, (47, "Aynan"): {"vfocus": .22}, (55, "Endilikda"): {"vfocus": .3}}
for _d in B:
    if _d['type'] in ('scene', 'portrait', 'map'):
        _d.update(VF.get(tuple(_d['at']), {}))

cfg = {"layers": "layers", "auto_skip": ["2025-yil", "2026-yil", "2009-yil", "2010-yilda", "2021-yilda", "2022-yil", "AQSh", "Xalqaro", "FTX", "Satoshi"],
       "music": {"curious": "../../assets/music/curious.mp3", "dramatic": "../../assets/music/dramatic.mp3", "calm": "../../assets/music/calm.mp3"},
       "mascot": {"img": "mascot_v2", "parts": 4, "full_body": True,
                  "more": [{"img": f"mascot_v3{s_}_{i_}", "parts": 1} for s_ in "ab" for i_ in range(4)]},
       "yt_bar": False, "ui": {"subscribe": "OBUNA BO'LING", "subscribed": "OBUNA BO'LDINGIZ", "like": "LAYK", "next": "KEYINGI VIDEO"},
       "sentences": S, "beats": B,
       "shorts": SHORTS,
       "end_hold": 9, "pauses": {"32": 1.2, "33": 1.1}, "end_slots": 2, "end_next": "UY-JOY", "series_label": "10-QISM: BITKOIN",
       "partners": "Hamkorlarimiz: californiauzbek.com va bysmillah.com loyihalari.",
       "partner_logos": [{"img": "assets/partners/californiauzbek.png", "anim": "assets/partners/californiauzbek_anim.webm", "site": "californiauzbek.com"},
                         {"img": "assets/partners/bysmillah.png", "anim": "assets/partners/bysmillah_anim.mp4", "loop": True, "site": "bysmillah.com", "round": True}], "handle": "@bilmasboy",
       "socials": [["youtube", "@bilmasboy"], ["instagram", "@bilmas.boy"], ["tiktok", "@bilmas.boy"], ["facebook", "@bilmas.boy"], ["telegram", "@bilmas_boy"]]}
json.dump(cfg, open("ep10_beats.json", "w"), ensure_ascii=False, indent=1)
print(len(B), "beats")
