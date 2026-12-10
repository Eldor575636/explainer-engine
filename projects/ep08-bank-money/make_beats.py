"""Builds ep08_beats.json (Bank money) from uz/ep08_sentences.json + this beat plan.
New pictures in layers/ (Higgsfield nano_banana_pro, 2026-12-10, prompts in picture_prompts.json); mascot library, map_world,
bg_bank_card, bg_bank_desk, bg_central_bank, bg_tashkent_cb, bg_family_home, bg_debate_scale etc. reused from E01-E07."""
import json
S = json.load(open("uz/ep08_sentences.json", encoding="utf-8"))["sentences"]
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
beat([0, "Telefoningizdagi"], "scene", bg="bg_phone_card", mood="curious", ev=[T([0, "kartasiga"], "KARTANGIZDAGI PUL")])
beat([1, "U"], "scene", bg="bg_money_press", ev=[ST([1, "chop"], "CHOP ETILMAGAN")])
beat([2, "O'zbekistonda"], "object", ev=[L([2, "O'zbekistonda"], "O'ZBEKISTON · HAR 100 SO'M"),
     PIE([2, "17"], [{"label": "NAQD", "value": 17}, {"label": "BANK HISOBLARIDA", "value": 83}], x=.42, y=.55, r=.22)])
beat([3, "Qolgan"], "scene", bg="bg_cash_vs_digital", ev=[T([3, "83"], "83 SO'M — FAQAT RAQAM", True)])
beat([4, "Buyuk"], "object", ev=[F([4, "Buyuk"], "gb"), L([4, "Buyuk"], "BRITANIYA · HAR 100 FUNT"),
     BARS([4, "3"], [{"label": "NAQD", "value": 3, "hl": True}, {"label": "BANK HISOBLARIDA", "value": 97, "at": [4, "banknota"]}], suffix=" £")])
beat([5, "Xo'sh"], "object", ev=[M([5, "Xo'sh"], "p_pointer"), T([5, "kim"], "KIM YARATGAN?", True, x=.36, y=.45)])
beat([6, "Javob"], "scene", bg="s_bank", vfocus=.6, ev=[ST([6, "tijorat"], "TIJORAT BANKLARI", x=.66, y=.3)])
beat([7, "Bugun"], "scene", bg="bg_german_bank", ev=[T([7, "professor"], "PROFESSOR"), T([7, "200"], "€200 000 QARZ", True)])
beat([8, "Shuningdek"], "scene", bg="bg_swiss_vote", ev=[F([8, "Shveytsariya"], "ch"), T([8, "taqiqlash"], "BANKLARGA TAQIQ?", True)])
# ---------------- Intro ----------------
beat([9, "Mening"], "intro", pose=3)
beat([10, "Bilganlarim"], "object", ev=[M([10, "Bilganlarim"], "p_book"), T([10, "Bilganlarim"], "BILIM = BOYLIK", x=.32, y=.3),
     T([10, "savollar"], "SO'RAYMAN", x=.32, y=.45), T([10, "izlanaman"], "IZLANAMAN", x=.32, y=.58)])
beat([11, "Hamda"], "scene", bg="s_library", vfocus=.33, ev=[T([11, "topganlarimni"], "TOPGANLARIMNI"), T([11, "ulashib"], "SIZ BILAN ULASHAMAN", True)])
beat([12, "O'tgan"], "scene", bg="bg_send_money", ev=[L([12, "O'tgan"], "7-QISM: PUL O'TKAZMALARI")])
beat([13, "Bu"], "scene", bg="bg_bank_card", ev=[T([13, "banklarga"], "BANK"), T([13, "kartaga"], "→ KARTA"), T([13, "so'mga"], "→ SO'M", True)])
beat([14, "Lekin"], "object", ev=[M([14, "Lekin"], "p_piggy"), T([14, "saqlab"], "FAQAT SAQLAYDIMI?", True, x=.36, y=.45)])
beat([15, "Demak"], "title", title="BUGUNGI MAVZU", title2="BANKLAR PULNI QANDAY YARATADI?")
# ---------------- 1-qism ----------------
beat([16, "Avval"], "chapter", num="1-QISM", title="PUL BUGUN QANDAY KO'RINISHDA?")
beat([17, "2026-yil"], "scene", bg="bg_cash_vs_digital", crop="left", ev=[F([17, "O'zbekistonda"], "uz"), L([17, "2026-yil"], "2026-YIL, SENTABR")])
beat([17, "437"], "number", prop="prop_banknote_stack", value="437,7 TRLN SÖM", sub="O'ZBEKISTON · PUL MASSASI · 2026", show=[17, "437"])
beat([18, "Shundan"], "object", ev=[L([18, "Shundan"], "PUL MASSASI · 2026, SENTABR"),
     PIE([18, "76"], [{"label": "NAQD", "value": 17.5}, {"label": "BANK HISOBLARIDA", "value": 82.5}], x=.42, y=.55, r=.22)])
beat([19, "AQShda"], "scene", bg="bg_fed_building", ev=[F([19, "AQShda"], "us"), T([19, "23"], "$23,4 TRLN — PUL MASSASI")])
beat([19, "naqd"], "scene", bg="bg_fed_building", crop="right", ev=[T([19, "naqd"], "$2,5 TRLN — NAQD", True)])
beat([20, "Ya'ni"], "object", ev=[L([20, "Ya'ni"], "AMERIKA · HAR $100"),
     BARS([20, "11"], [{"label": "NAQD", "value": 11, "hl": True}, {"label": "BANK HISOBLARIDA", "value": 89, "at": [20, "muomalada"]}], prefix="$")])
beat([21, "Qolgani"], "scene", bg="bg_cash_vs_digital", crop="right", ev=[T([21, "elektron"], "ELEKTRON RAQAMLAR", True)])
beat([22, "Endi"], "object", ev=[M([22, "Endi"], "p_pointer"), T([22, "savol"], "SAVOL", True, x=.36, y=.45)])
beat([23, "Bankdan"], "scene", bg="bg_bank_desk", ev=[T([23, "qayerdan"], "KREDIT QAYERDAN KELADI?", True)])
beat([24, "Birinchi"], "object", ev=[M([24, "Birinchi"], "p_piggy"), T([24, "omonatlaridan"], "A) BOSHQALARNING OMONATI", x=.36, y=.32)])
beat([25, "Ikkinchi"], "scene", bg="bg_money_press", crop="left", ev=[T([25, "Markaziy"], "B) MARKAZIY BANK CHOP ETGAN PUL")])
beat([26, "Uchinchi"], "scene", bg="bg_ledger", ev=[T([26, "yaratadi"], "C) BANK O'ZI YARATADI")])
beat([27, "To'g'ri"], "object", sfx=[[0, "ding"]], ev=[M([27, "To'g'ri"], "p_newspaper"), BIG([27, "uchinchi"], "C ✓", x=.36, y=.45)])
beat([28, "Buni"], "scene", bg="bg_boe_building", ev=[F([28, "Angliya"], "gb"), L([28, "Angliya"], "ANGLIYA BANKI · 2014")])
beat([29, "Unga"], "object", props=[P([29, "Unga"], "prop_dossier", .3, .5, .55)], ev=[T([29, "depozit"], "KREDIT = YANGI DEPOZIT", True, x=.68, y=.4),
     T([29, "yangi"], "= YANGI PUL", x=.68, y=.56)])
beat([30, "O'sha"], "scene", bg="bg_ledger", crop="right", ev=[ST([30, "mavjud"], "OLDIN YO'Q EDI")])
beat([31, "Shu"], "object", sfx=[[0, "ding"]], ev=[M([31, "Shu"], "p_pointer"), {"at": [31, "obuna"], "k": "subscribe", "x": .4, "y": .45, "dur": 3.4}])
beat([32, "Davom"], "scene", bg="s_bank", ev=[])
# ---------------- 2-qism ----------------
beat([33, "Ko'pchiligimiz"], "chapter", num="2-QISM", title="DARSLIKLARDA QANDAY YOZILGAN?")
beat([33, "maktab"], "scene", bg="bg_lecture_hall", ev=[T([33, "universitetda"], "MAKTAB · UNIVERSITET")])
beat([34, "Darsliklarga"], "object", ev=[L([34, "Darsliklarga"], "DARSLIKDAGI SXEMA"),
     BARS([34, "10"], [{"label": "ZAXIRA", "value": 10, "at": [34, "10"]}, {"label": "QARZGA", "value": 90, "hl": True, "at": [34, "90"]}], suffix=" SO'M")])
beat([35, "Bu"], "scene", bg="bg_lecture_hall", crop="right", ev=[T([35, "yana"], "YANA BANKKA → YANA QARZGA"), T([35, "ko'payib"], "PUL KO'PAYADI", True)])
beat([36, "Bu"], "object", ev=[M([36, "Bu"], "p_book"), BIG([36, "multiplikatori"], "PUL MULTIPLIKATORI", x=.36, y=.45)])
beat([37, "Unga"], "object", ev=[M([37, "Unga"], "p_scale"), T([37, "majburiy"], "MAJBURIY ZAXIRA NORMASI", True, x=.36, y=.45)])
beat([38, "Lekin"], "scene", bg="bg_fed_building", crop="left", ev=[ST([38, "boshqacha"], "AMALDA BOSHQACHA")])
beat([39, "AQShda"], "number", prop="prop_dollar", value="0%", sub="AQSH · ZAXIRA NORMASI · 2020-YIL 26-MART", show=[39, "nolga"])
beat([40, "Ya'ni"], "scene", bg="bg_fed_building", ev=[F([40, "Amerika"], "us"), T([40, "shart"], "ZAXIRA SHART EMAS", True)])
beat([41, "Shunga"], "object", ev=[M([41, "Shunga"], "p_banknotes"), T([41, "cheksiz"], "CHEKSIZ PUL? ✗", True, x=.36, y=.45)])
beat([42, "Demak"], "object", ev=[M([42, "Demak"], "p_pointer"), T([42, "boshqa"], "BOSHQA CHEKLOVLAR BOR", x=.36, y=.45)])
# ---------------- 3-qism ----------------
beat([43, "Unda"], "chapter", num="3-QISM", title="AMALDA QANDAY ISHLAYDI?")
beat([44, "Tasavvur"], "scene", bg="bg_car_loan", ev=[T([44, "100"], "100 MLN SO'M KREDIT", True)])
beat([45, "Bank"], "scene", bg="bg_bank_desk", ev=[T([45, "hisobidan"], "BOSHQALARNING HISOBI ✗", True)])
beat([46, "U"], "scene", bg="bg_phone_card", crop="right", ev=[T([46, "hisobingizga"], "HISOBINGIZ: +100 MLN SO'M", True)])
beat([47, "Shu"], "scene", bg="bg_ledger", ev=[T([47, "qarzdor"], "SIZ BANKKA QARZDORSIZ: 100 MLN")])
beat([48, "Natijada"], "number", prop="prop_banknote_stack", value="+100 MLN SÖM", sub="YANGI PUL PAYDO BO'LDI", show=[48, "yangi"])
beat([49, "Kreditni"], "object", ev=[M([49, "Kreditni"], "p_empty_wallet"), T([49, "qaytarganingizda"], "QARZ QAYTDI", x=.36, y=.38),
     T([49, "yo'q"], "→ PUL YO'Q BO'LDI", True, x=.36, y=.54)])
beat([50, "Angliya"], "scene", bg="bg_boe_building", crop="right", ev=[T([50, "boylik"], "BOYLIK EMAS ✗"), T([50, "pul"], "PUL YARATADI ✓", True)])
beat([51, "Bu"], "object", ev=[M([51, "Bu"], "p_newspaper"), T([51, "nazariya"], "SHUNCHAKI NAZARIYAMI?", True, x=.36, y=.45)])
beat([52, "2013-yilning"], "scene", bg="bg_german_bank", ev=[F([52, "nemis"], "de"), L([52, "2013-yilning"], "GERMANIYA · 2013, AVGUST"), T([52, "Verner"], "PROF. RICHARD VERNER")])
beat([53, "U"], "number", prop="prop_huge_note", value="€200 000", sub="KICHIK BANKDAN QARZ", show=[53, "200"])
beat([53, "ichki"], "scene", bg="bg_ledger", ev=[T([53, "kuzatib"], "BANK HISOB-KITOBINI KUZATDI", True)])
beat([54, "Natija"], "scene", bg="bg_ledger", crop="left", ev=[T([54, "boshqa"], "BOSHQA HISOBLARDAN ✗", True)])
beat([55, "Pul"], "scene", bg="bg_cash_vs_digital", crop="right", ev=[ST([55, "yangidan"], "YANGIDAN PAYDO BO'LDI")])
beat([56, "O'shanda"], "object", ev=[M([56, "O'shanda"], "p_book"), T([56, "yo'qdan"], "PULNI YO'QDAN YARATADI", True, x=.36, y=.45)])
beat([57, "Xo'sh"], "object", ev=[M([57, "Xo'sh"], "p_scale"), T([57, "cheksiz"], "NEGA CHEKSIZ EMAS?", True, x=.36, y=.45)])
beat([58, "Birinchidan"], "scene", bg="bg_central_bank_control", ev=[T([58, "foiz"], "1. FOIZ STAVKASI", True)])
beat([59, "Ikkinchidan"], "scene", bg="s_vault", vfocus=.6, ev=[T([59, "kapitalidan"], "2. BANK KAPITALI", True)])
beat([59, "ayni"], "object", ev=[M([59, "ayni"], "p_book"), T([59, "talab"], "QONUN TALABI: YETARLI KAPITAL", True, x=.36, y=.45)])
beat([60, "Misol"], "number", prop="prop_banknote_stack", value="500 MLRD SÖM", sub="O'ZBEKISTON · MINIMAL USTAV KAPITALI", show=[60, "500"])
beat([61, "Uchinchidan"], "scene", bg="bg_small_business", ev=[T([61, "ishonchli"], "3. ISHONCHLI QARZ OLUVCHI", True)])
# ---------------- 4-qism ----------------
beat([62, "Umuman"], "chapter", num="4-QISM", title="TIZIMNING ZAIF JOYI")
beat([63, "Bank"], "object", ev=[L([63, "Bank"], "BANK ICHIDA"),
     PIE([63, "kichik"], [{"label": "NAQD / TEZ SOTILADIGAN", "value": 15}, {"label": "KREDITLAR VA BOSHQA", "value": 85}], x=.42, y=.55, r=.22)])
beat([64, "Agar"], "scene", bg="bg_bank_run_queue", crop="left", ev=[T([64, "hamma"], "HAMMA BIR VAQTDA", True)])
beat([65, "Bunday"], "object", ev=[M([65, "Bunday"], "p_newspaper"), BIG([65, "ommaviy"], "BANK RUN", x=.36, y=.45)])
beat([66, "2007-yil"], "scene", bg="bg_bank_run_queue", ev=[F([66, "Britaniyadagi"], "gb"), L([66, "2007-yil"], "NORTHERN ROCK · 2007")])
beat([67, "Bu"], "scene", bg="bg_bank_run_queue", crop="right", ev=[ST([67, "1866-yildan"], "1866-YILDAN BERI BIRINCHI")])
beat([68, "2023-yilning"], "scene", bg="bg_svb_panic", ev=[F([68, "Amerikadagi"], "us"), L([68, "2023-yilning"], "SILICON VALLEY BANK · 2023"),
     T([68, "42"], "1 KUNDA $42 MLRD", True)])
beat([69, "Bu"], "number", prop="prop_dollar", value="$1 MLN+", sub="HAR SONIYADA · 10 SOAT", show=[69, "1"])
beat([70, "Ertasi"], "scene", bg="bg_bank_closed", ev=[ST([70, "yopildi"], "YOPILDI")])
beat([71, "Bunday"], "scene", bg="s_vault", ev=[T([71, "kafolatlaydi"], "OMONAT KAFOLATI", True)])
beat([72, "AQShda"], "object", ev=[L([72, "AQShda"], "OMONAT KAFOLATI"), T([72, "250"], "AQSH: $250 000", x=.5, y=.38), T([72, "120"], "BRITANIYA: £120 000", x=.5, y=.52)])
beat([73, "O'zbekistonda"], "number", prop="prop_banknote_stack", value="200 MLN SÖM", sub="O'ZBEKISTON · 1 OMONATCHI · 1 BANK", show=[73, "200"])
beat([74, "Xo'sh"], "scene", bg="bg_bank_closed", crop="right", ev=[T([74, "yopilsa"], "BANK YOPILSA?", True)])
beat([75, "2026-yil"], "scene", bg="bg_tashkent_cb", ev=[L([75, "2026-yil"], "2026-YIL 15-YANVAR"), ST([75, "litsenziyasini"], "LITSENZIYA BEKOR")])
beat([76, "Bankning"], "object", ev=[L([76, "Bankning"], "USTAV KAPITALI, MLRD SO'M"),
     BARS([76, "500"], [{"label": "TALAB", "value": 500, "at": [76, "500"]}, {"label": "YANGI BANK", "value": 355, "color": "red", "at": [76, "355"]}])])
beat([77, "Omonatlarni"], "scene", bg="bg_compensation", ev=[T([77, "31"], "31 500 OMONATCHI"), T([77, "208"], "≈ 208 MLRD SO'M", True)])
beat([78, "Omonatchilarning"], "number", prop="prop_banknote_stack", value="86%", sub="11 ISH KUNI ICHIDA OLDI", show=[78, "86"])
# ---------------- Pul ko'payishi ----------------
beat([79, "Banklar"], "scene", bg="bg_money_supply_up", ev=[T([79, "kredit"], "KREDIT ↑"), T([79, "ko'payadi"], "PUL ↑", True)])
beat([80, "O'zbekistonda"], "object", ev=[L([80, "O'zbekistonda"], "PUL MASSASI, TRLN SO'M"),
     BARS([80, "277"], [{"label": "2025 BOSHI", "value": 277}, {"label": "2026 BOSHI", "value": 379, "hl": True, "at": [80, "379"]}])])
beat([80, "ya'ni"], "object", ev=[M([80, "ya'ni"], "p_calculator"), BIG([80, "37"], "+37%", x=.36, y=.42), T([80, "oshdi"], "BIR YILDA", x=.36, y=.62)])
beat([81, "Bu"], "scene", bg="bg_bank_card", ev=[T([81, "depozitlari"], "ASOSAN BANK DEPOZITLARI", True)])
beat([82, "Agar"], "scene", bg="bg_bazaar", ev=[T([82, "narxlar"], "NARXLAR ↑", True)])
beat([83, "Biz"], "object", ev=[M([83, "Biz"], "p_basket"), L([83, "inflyatsiya"], "5-QISM: INFLYATSIYA"), T([83, "YouTube"], "YOUTUBE'DA KO'RING", x=.36, y=.45)])
# ---------------- Bahs ----------------
beat([84, "Xullas"], "scene", bg="bg_debate_scale", ev=[L([84, "iqtisodchilar"], "IQTISODCHILAR"), T([84, "bahs"], "KATTA BAHS", True)])
beat([85, "Bahs"], "object", ev=[M([85, "Bahs"], "p_scale"), T([85, "taqiqlash"], "BANKLARGA TAQIQLASH KERAKMI?", True, x=.36, y=.45)])
beat([86, "Bir"], "scene", bg="bg_money_supply_up", crop="left", ev=[T([86, "xavfli"], "1-FIKR: XAVFLI", True)])
beat([87, "Ular"], "scene", bg="bg_bank_run_queue", crop="left", ev=[T([87, "narxlarning"], "NARX ↑"), T([87, "inqirozlarga"], "INQIROZ", True)])
beat([88, "Ularning"], "scene", bg="bg_central_bank", ev=[T([88, "faqat"], "PULNI FAQAT MARKAZIY BANK", True)])
beat([89, "2018-yil"], "scene", bg="bg_swiss_vote", ev=[F([89, "Shveytsariya"], "ch"), L([89, "2018-yil"], "SHVEYTSARIYA · 2018-YIL 10-IYUN"), T([89, "referendumiga"], "REFERENDUM", True)])
beat([90, "Natijada"], "object", ev=[L([90, "Natijada"], "REFERENDUM NATIJASI"),
     PIE([90, "75,7"], [{"label": "QARSHI", "value": 75.7}, {"label": "YOQLADI", "value": 24.3}], x=.42, y=.55, r=.22)])
beat([91, "Ikkinchi"], "scene", bg="bg_small_business", crop="left", ev=[T([91, "biznes"], "2-FIKR: BIZNES"), T([91, "uy"], "UY · MASHINA", True)])
beat([92, "Shveytsariya"], "scene", bg="bg_central_bank_control", crop="right", ev=[F([92, "Shveytsariya"], "ch"), T([92, "inflyatsiyani"], "INFLYATSIYANI BOSHQARISH QIYIN", True)])
beat([93, "Bunday"], "scene", bg="bg_real_trade", ev=[L([93, "Islomiy"], "ISLOMIY MOLIYA")])
beat([93, "ya'ni"], "scene", bg="bg_real_trade", crop="right", ev=[T([93, "real"], "REAL TOVAR · SAVDO", True)])
# ---------------- Biz uchun ----------------
beat([94, "Xo'sh"], "chapter", num="BIZ UCHUN", title="NIMA UCHUN MUHIM?")
beat([95, "Birinchidan"], "object", ev=[M([95, "Birinchidan"], "p_piggy"), T([95, "qarzdir"], "1. OMONAT = BANKKA QARZ", True, x=.36, y=.38),
     T([95, "kafolatlashini"], "KAFOLAT CHEGARASINI BILING", x=.36, y=.54)])
beat([96, "Ikkinchidan"], "scene", bg="bg_car_loan", crop="right", ev=[T([96, "yaratadi"], "2. KREDIT = YANGI PUL"), T([96, "foizi"], "FOIZI BILAN QAYTADI", True)])
beat([97, "Uchinchidan"], "scene", bg="bg_bazaar", crop="right", ev=[T([97, "kreditlar"], "3. KREDIT ↑ → NARX ↑", True)])
# ---------------- Javob ----------------
beat([98, "Demak"], "title", title="JAVOB", title2="KARTANGIZDAGI PULNI KIM YARATGAN?")
beat([99, "Uning"], "scene", bg="s_bank", vfocus=.6, ev=[ST([99, "tijorat"], "TIJORAT BANKLARI", x=.66, y=.3)])
beat([100, "Markaziy"], "scene", bg="bg_central_bank_control", ev=[T([100, "foiz"], "FOIZ VA QOIDALAR", True)])
beat([101, "Bu"], "scene", bg="bg_money_supply_up", crop="right", ev=[T([101, "o'sish"], "TEZ O'SISH ✓"), T([101, "qulashi"], "ISHONCH YO'QOLSA — QULASH", True)])
beat([102, "Banklar"], "title", title="BANKLAR PULNI QANDAY YARATISHI HAQIDA MEN HAM BILMAS EDIM", title2="ENDI ESA HAMMAMIZ BILAMIZ")
beat([104, "Ana"], "object", ev=[M([104, "Ana"], "p_scale"), T([104, "Markaziy"], "FAQAT MARKAZIY BANKMI...", x=.36, y=.38),
     T([104, "banklar"], "...YOKI BANKLAR HAMMI?", True, x=.36, y=.55), {"at": [104, "sizningcha"], "k": "like", "x": .82, "y": .2}])
beat([105, "Fikringizni"], "scene", bg="s_office", vfocus=.3, ev=[T([105, "izohlarda"], "IZOHDA YOZING", True)])
beat([106, "Keyingi"], "object", ev=[M([106, "Keyingi"], "p_receipt"), T([106, "qarz"], "KEYINGI QISM:", x=.36, y=.42), T([106, "to'lashini"], "DAVLAT QARZINI KIM TO'LAYDI?", True, x=.36, y=.57)])
beat([107, "O'tkazib"], "end", pose=1, ev=[{"at": [107, "obuna"], "k": "subscribe", "x": .47, "y": .35, "dur": 3.4}])

VF = {
    (6, "Javob"): {"vfocus": [0.28, 0.62]},
    (23, "Bankdan"): {"vfocus": [0.3, 0.75]},
    (33, "maktab"): {"vfocus": [0.22, 0.55]},
    (52, "2013-yilning"): {"vfocus": [0.35, 0.76]},
    (71, "Bunday"): {"vfocus": [0.3, 0.6]},
    (77, "Omonatlarni"): {"vfocus": [0.3, 0.72]},
}
for _d in B:
    if _d['type'] in ('scene', 'portrait', 'map'):
        _d.update(VF.get(tuple(_d['at']), {}))

cfg = {"layers": "layers", "auto_skip": ["2025-yil", "2026-yil", "AQSh", "Northern", "Silicon", "YouTube"],
       "music": {"curious": "../../assets/music/curious.mp3", "dramatic": "../../assets/music/dramatic.mp3", "calm": "../../assets/music/calm.mp3"},
       "mascot": {"img": "mascot_v2", "parts": 4, "full_body": True,
                  "more": [{"img": f"mascot_v3{s_}_{i_}", "parts": 1} for s_ in "ab" for i_ in range(4)]},
       "yt_bar": False, "ui": {"subscribe": "OBUNA BO'LING", "subscribed": "OBUNA BO'LDINGIZ", "like": "LAYK", "next": "KEYINGI VIDEO"},
       "sentences": S, "beats": B,
       "shorts": [{"name": "printed", "from": [0, "Telefoningizdagi"], "to": [6, "Javob"], "hook": "PULINGIZ CHOP ETILMAGAN"},
                  {"name": "loan", "from": [23, "Bankdan"], "to": [30, "O'sha"], "hook": "KREDITINGIZ QAYERDAN KELADI?"},
                  {"name": "textbook", "from": [33, "Ko'pchiligimiz"], "to": [42, "Demak"], "hook": "DARSLIKDAGI QOIDA ESKIRGAN"},
                  {"name": "werner", "from": [52, "2013-yilning"], "to": [56, "O'shanda"], "hook": "200 MING YEVROLIK TAJRIBA"},
                  {"name": "bankrun", "from": [66, "2007-yil"], "to": [73, "O'zbekistonda"], "hook": "1 SONIYADA 1 MLN DOLLAR"},
                  {"name": "yangibank", "from": [74, "Xo'sh"], "to": [78, "Omonatchilarning"], "hook": "BANK YOPILSA PULINGIZ NIMA BO'LADI?"},
                  {"name": "debate", "from": [85, "Bahs"], "to": [93, "Bunday"], "hook": "BANKLARGA PUL YARATISHNI TAQIQLASHMI?"}],
       "end_hold": 9, "pauses": {"31": 1.2, "32": 1.1}, "end_slots": 2, "end_next": "DAVLAT QARZI", "series_label": "8-QISM: BANKLAR VA PUL",
       "partners": "Hamkorlarimiz: californiauzbek.com va bysmillah.com loyihalari.",
       "partner_logos": [{"img": "assets/partners/californiauzbek.png", "anim": "assets/partners/californiauzbek_anim.webm", "site": "californiauzbek.com"},
                         {"img": "assets/partners/bysmillah.png", "anim": "assets/partners/bysmillah_anim.mp4", "loop": True, "site": "bysmillah.com", "round": True}], "handle": "@bilmasboy",
       "socials": [["youtube", "@bilmasboy"], ["instagram", "@bilmas.boy"], ["tiktok", "@bilmas.boy"], ["facebook", "@bilmas.boy"], ["telegram", "@bilmas_boy"]]}
json.dump(cfg, open("ep08_beats.json", "w"), ensure_ascii=False, indent=1)
print(len(B), "beats")
