"""Builds ep07_beats.json (Remittances) from ep07_sentences.json + this beat plan.
New pictures in layers/ (Higgsfield nano_banana_pro, 2026-12-07, prompts in picture_prompts.json); maps, mascot library,
bg_migrant_work, bg_family_home, bg_tashkent_exchange, bg_uzbek_wedding, bg_central_bank etc. reused from E01-E06."""
import json
S = json.load(open("ep07_sentences.json", encoding="utf-8"))["sentences"]
# map_world coordinates (same map as E01-E06)
US, DE, UK, RU, KZ, TR, UZ, KR, TJ, KG = (.22, .37), (.51, .28), (.479, .265), (.58, .25), (.658, .30), (.575, .364), (.645, .35), (.82, .38), (.66, .37), (.675, .33)
def L(at, t): return {"at": at, "k": "label", "text": t}
def T(at, t, red=False, **kw):
    d = {"at": at, "k": "tag", "text": t}; d.update(kw)
    if red: d["fg"] = "red"
    return d
def ST(at, t, **kw):
    d = {"at": at, "k": "stamp", "text": t}; d.update(kw); return d
def AR(at, a, b, straight=False): return {"at": at, "k": "arrow", "from": list(a), "to": list(b), "straight": straight}
def PIN(at, p): return {"at": at, "k": "pin", "x": p[0], "y": p[1]}
def RG(at, p): return {"at": at, "k": "rings", "x": p[0], "y": p[1]}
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
beat([0, "Har"], "scene", bg="bg_send_money", mood="curious", ev=[L([0, "Har"], "HAR YILI"), T([0, "19"], "≈ $19 MLRD", True)])
beat([1, "Bu"], "scene", bg="bg_construction_moscow", ev=[T([1, "neft"], "NEFT ✗", x=.2, y=.25), T([1, "oltin"], "OLTIN ✗", x=.2, y=.37),
     T([1, "oddiy"], "ODDIY ODAMLAR ✓", True, x=.2, y=.49)])
beat([2, "2025-yilda"], "number", prop="prop_dollar", value="$18,9 MLRD", sub="2025 · PUL O'TKAZMALARI", show=[2, "900"])
beat([3, "Bu"], "object", ev=[L([3, "Bu"], "PUL O'TKAZMALARI, MLRD $"),
     BARS([3, "besh"], [{"label": "2020", "value": 6.0}, {"label": "2025", "value": 18.9, "text": "18,9", "hl": True, "at": [3, "uch"]}]), ST([3, "barobar"], "×3", x=.84, y=.25)])
beat([4, "Ya'ni"], "object", ev=[M([4, "Ya'ni"], "p_calculator"), T([4, "52"], "HAR KUNI ≈ $52 MLN", True, x=.36, y=.38),
     T([4, "490"], "1 ODAMGA ≈ $490 / YIL", x=.36, y=.55)])
beat([5, "Taqqoslash"], "object", ev=[L([5, "Taqqoslash"], "2025 · VALYUTA MANBALARI, MLRD $"),
     BARS([5, "Taqqoslash"], [{"label": "O'TKAZMALAR", "value": 18.9, "text": "18,9", "hl": True}, {"label": "OLTIN EKSPORTI", "value": 9.9, "at": [5, "oltin"]}])])
beat([6, "Ya'ni"], "scene", bg="bg_warehouse_workers", ev=[T([6, "qurilishda"], "QURILISH"), T([6, "omborlarda"], "OMBOR"), ])
beat([6, "taksida"], "scene", bg="bg_taxi_night", ev=[T([6, "taksida"], "TAKSI"), ST([6, "ikki"], "OLTINDAN ×2")])
beat([7, "Lekin"], "map", bg="map_world", ev=[PIN([7, "Lekin"], UZ), F([7, "Rossiyadan"], "ru", x=.86, y=.15), AR([7, "Rossiyadan"], RU, UZ),
     T([7, "to'rtdan"], "3/4 — ROSSIYADAN", True, x=.3, y=.2)])
beat([8, "Xo'sh"], "scene", bg="bg_receive_money", ev=[T([8, "qanchalik"], "QANCHALIK MUHIM?", True)])
beat([9, "Va"], "scene", bg="bg_rouble_dollar", ev=[T([9, "kamaysa"], "AGAR KESKIN KAMAYSA?", True)])
# ---------------- Intro ----------------
beat([10, "Mening"], "intro", pose=3)
beat([11, "Bilganlarim"], "object", ev=[M([11, "Bilganlarim"], "p_pointer"), T([11, "Bilganlarim"], "BILIM = BOYLIK", x=.32, y=.3),
     T([11, "savollar"], "SO'RAYMAN", x=.32, y=.45), T([11, "izlanaman"], "IZLANAMAN", x=.32, y=.58)])
beat([12, "Hamda"], "scene", bg="s_library", vfocus=.33, ev=[T([12, "topganlarimni"], "TOPGANLARIMNI"), T([12, "ulashib"], "SIZ BILAN ULASHAMAN", True)])
beat([13, "O'tgan"], "object", props=[P([13, "O'tgan"], "prop_gold", .3, .5, .45)], ev=[L([13, "O'tgan"], "6-QISM: OLTIN"),
     T([13, "oltinga"], "NEGA DUNYO OLTINGA QAYTMOQDA?", x=.66, y=.5)])
beat([14, "Oltin"], "scene", bg="bg_send_money", crop="right", ev=[T([14, "kattaroq"], "UNDAN HAM KATTAROQ MANBA", True)])
beat([15, "Va"], "scene", bg="bg_family_home", ev=[T([15, "oilaga"], "DEYARLI HAR BIR OILAGA TANISH")])
beat([16, "Demak"], "title", title="BUGUNGI MAVZU", title2="PUL O'TKAZMALARI")
# ---------------- 1-qism: pul o'tkazmasi nima ----------------
beat([17, "Avval"], "chapter", num="1-QISM", title="PUL O'TKAZMASI NIMA?")
beat([18, "Pul"], "scene", bg="bg_send_money", ev=[T([18, "chet"], "CHET ELDA ISHLAYDI"), T([18, "oilasiga"], "→ OILASIGA YUBORADI", True)])
beat([19, "Iqtisodchilar"], "object", ev=[M([19, "Iqtisodchilar"], "p_newspaper"), BIG([19, "remittance"], "REMITTANCE", x=.36, y=.45)])
beat([20, "2024-yilda"], "map", bg="map_world", ev=[L([20, "2024-yilda"], "2024 · BUTUN DUNYO"), AR([20, "migrantlar"], US, (.69, .5)), AR([20, "migrantlar"], DE, TR),
     AR([20, "vatanlariga"], RU, UZ), CNT([20, "900"], 900, prefix="$", suffix=" MLRD", y=.8)])
beat([21, "Shundan"], "object", ev=[L([21, "Shundan"], "$900 MLRD QAYERGA BORADI"),
     PIE([21, "680"], [{"label": "KAM/O'RTA DAROMADLI", "value": 76}, {"label": "BOY DAVLATLAR", "value": 24}], x=.4, y=.55, r=.22)])
beat([22, "Ba'zi"], "map", bg="map_central_asia", ev=[T([22, "iqtisodning"], "IQTISODNING KATTA QISMI", True)])
beat([23, "Jahon"], "scene", bg="bg_tajik_village", ev=[F([23, "Tojikistonda"], "tj"), L([23, "Tojikistonda"], "TOJIKISTON · 2024"),
     T([23, "45"], "YIM'NING 45%", True)])
beat([23, "dunyodagi"], "map", bg="map_central_asia", ev=[ST([23, "yuqori"], "DUNYODA 1-O'RIN")])
beat([24, "Ya'ni"], "object", ev=[L([24, "Ya'ni"], "TOJIKISTON IQTISODI"),
     PIE([24, "yarmiga"], [{"label": "O'TKAZMALAR", "value": 45}, {"label": "QOLGANI", "value": 55}], x=.5, y=.55, r=.22)])
beat([25, "Qirg'izistonda"], "object", ev=[L([25, "Qirg'izistonda"], "O'TKAZMALAR, YIM'GA NISBATAN"),
     BARS([25, "Qirg'izistonda"], [{"label": "TOJIKISTON", "value": 45}, {"label": "QIRG'IZISTON", "value": 24, "at": [25, "24"]},
                                    {"label": "O'ZBEKISTON", "value": 14, "hl": True, "at": [25, "14"]}], suffix="%")])
beat([26, "Oddiy"], "object", ev=[M([26, "Oddiy"], "p_banknotes"), T([26, "100"], "100 SO'M — ISHLAB CHIQARAMIZ", x=.36, y=.4)])
beat([26, "chet"], "scene", bg="bg_send_money", ev=[T([26, "14"], "+14 SO'M — CHET ELDAN", True)])
beat([27, "Shu"], "object", sfx=[[0, "ding"]], ev=[M([27, "Shu"], "p_pointer"), {"at": [27, "obuna"], "k": "subscribe", "x": .4, "y": .45, "dur": 3.4}])
beat([28, "Davom"], "scene", bg="s_bank", ev=[])
# ---------------- 2-qism: nega odamlar ketadi ----------------
beat([29, "Xo'sh"], "chapter", num="2-QISM", title="NEGA ODAMLAR KETADI?")
beat([30, "Asosiy"], "scene", bg="bg_airport_departure", ev=[T([30, "farq"], "ASOSIY SABAB: MAOSH FARQI", True)])
beat([31, "Rossiya"], "object", ev=[M([31, "Rossiya"], "p_scale"), F([31, "Rossiya"], "ru", x=.36, y=.25), F([31, "Koreya"], "kr", x=.36, y=.25),
     F([31, "Yevropada"], "eu", x=.36, y=.25), T([31, "xuddi"], "XUDDI SHU ISH", x=.36, y=.45)])
beat([31, "to'lanadigan"], "scene", bg="bg_payslip", ev=[T([31, "maosh"], "MAOSH"), T([31, "barobar"], "BIR NECHA BAROBAR KO'P", True)])
beat([32, "Bundan"], "scene", bg="bg_youth_jobs", ev=[T([32, "aholi"], "AHOLI TEZ O'SMOQDA"), T([32, "yuz"], "HAR YILI YUZ MINGLAB YOSHLAR", True)])
beat([33, "Ularning"], "scene", bg="bg_youth_jobs", crop="right", ev=[ST([33, "yetarli"], "ISH O'RNI YETMAYDI")])
beat([34, "Jahon"], "map", bg="map_world", ev=[L([34, "Jahon"], "O'ZBEK MIGRANTLARI QAYERDA?"), PIN([34, "Jahon"], UZ),
     AR([34, "57"], UZ, RU), T([34, "57"], "ROSSIYA 57%", True), AR([34, "15"], UZ, KZ), T([34, "Qozog'istonda"], "QOZOG'ISTON 15%")])
beat([35, "Ularning"], "scene", bg="bg_construction_moscow", ev=[T([35, "95"], "95%+ PAST MALAKALI ISH", True)])
# ---------------- 3-qism: pul qanday keladi ----------------
beat([36, "Chet"], "chapter", num="3-QISM", title="PUL QANDAY KELADI?")
beat([37, "2025-yilda"], "object", ev=[L([37, "2025-yilda"], "2025 · O'TKAZMA KANALLARI"),
     PIE([37, "52"], [{"label": "O'TKAZMA TIZIMLARI", "value": 52}, {"label": "BANK KARTALARI", "value": 46}, {"label": "BOSHQA", "value": 2}], x=.4, y=.55, r=.22)])
beat([37, "kartalariga"], "scene", bg="bg_bank_card", ev=[T([37, "kartalariga"], "46% — TO'G'RIDAN-TO'G'RI KARTAGA", True)])
beat([38, "Markaziy"], "number", prop="prop_dollar", value="$2 000–4 000", sub="1 OILAGA · 1 YILDA", show=[38, "2"])
beat([39, "Bu"], "scene", bg="bg_house_building", ev=[T([39, "uy"], "UY QURISH"), T([39, "to'y"], "TO'Y"), T([39, "o'qish"], "O'QISH"),
     T([39, "davolanish"], "DAVOLANISH"), T([39, "kundalik"], "KUNDALIK XARAJAT", True)])
beat([39, "to'y"], "scene", bg="bg_uzbek_wedding")
# ---------------- 4-qism: nimani o'zgartiradi ----------------
beat([40, "Endi"], "chapter", num="4-QISM", title="BU PUL NIMANI O'ZGARTIRADI?")
beat([41, "Jahon"], "object", ev=[M([41, "Jahon"], "p_empty_wallet"), L([41, "Jahon"], "O'ZBEKISTONDA KAMBAG'ALLIK"), BIG([41, "9,6"], "9,6%", x=.36, y=.45)])
beat([42, "Agar"], "object", ev=[L([42, "Agar"], "KAMBAG'ALLIK DARAJASI"),
     BARS([42, "Agar"], [{"label": "HOZIR", "value": 9.6, "hl": True}, {"label": "O'TKAZMALARSIZ", "value": 16.8, "text": "16,8%", "color": "red", "at": [42, "16,8"]}], suffix="%")])
beat([43, "Ya'ni"], "scene", bg="bg_family_home", crop="right", ev=[ST([43, "ikki"], "×2 KAMBAG'AL OILA", x=.3, y=.8)])
beat([44, "O'tkazmalar"], "scene", bg="bg_tashkent_exchange", ev=[T([44, "oilalar"], "OILALAR ✓"), T([44, "so'm"], "SO'M HAM ✓", True)])
beat([45, "Migrantlar"], "object", props=[P([45, "Migrantlar"], "prop_currencies", .3, .5, .5)], ev=[T([45, "dollar"], "$ · ₽", x=.68, y=.38),
     T([45, "so'mga"], "→ SO'MGA ALMASHTIRILADI", True, x=.68, y=.54)])
beat([46, "2025-yilda"], "object", ev=[L([46, "2025-yilda"], "2025 · AHOLI VA BANKLAR, MLRD $"),
     BARS([46, "sotgan"], [{"label": "SOTGAN", "value": 21.6, "text": "21,6", "hl": True}, {"label": "SOTIB OLGAN", "value": 12.0, "at": [46, "12"]}])])
beat([47, "Ya'ni"], "number", prop="prop_dollar", value="+$9,7 MLRD", sub="BANKLARGA ORTIQCHA VALYUTA", show=[47, "700"])
beat([48, "Bunday"], "scene", bg="bg_central_bank", ev=[T([48, "barqaror"], "SO'M KURSI BARQAROR", True)])
# ---------------- 5-qism: Rossiyaga bog'liqlik ----------------
beat([49, "Lekin"], "chapter", num="5-QISM", title="BITTA ZAIF JOY")
beat([50, "2025-yilning"], "object", ev=[F([50, "Rossiyadan"], "ru"), L([50, "2025-yilning"], "2025 · 10 OY · O'TKAZMALAR"),
     PIE([50, "78"], [{"label": "ROSSIYA", "value": 78}, {"label": "BOSHQALAR", "value": 22}], x=.42, y=.55, r=.22)])
beat([51, "Bu"], "scene", bg="bg_receive_money", crop="right", ev=[T([51, "Rossiyadagi"], "ROSSIYADAGI O'ZGARISH"), T([51, "hamyoniga"], "→ OILA HAMYONI", True)])
beat([52, "Masalan"], "scene", bg="bg_rouble_dollar", ev=[T([52, "rubl"], "RUBL ↓"), T([52, "kamroq"], "UYGA KAMROQ $", True)])
beat([53, "2026-yil"], "scene", bg="bg_migration_center", ev=[L([53, "2026-yil"], "ROSSIYA · 2026"), ST([53, "qattiqlashdi"], "QOIDALAR QATTIQLASHDI")])
beat([54, "Moskvada"], "object", ev=[L([54, "Moskvada"], "MOSKVA · PATENT, OYIGA"),
     BARS([54, "8"], [{"label": "2025", "value": 8900}, {"label": "2026", "value": 10000, "color": "red", "at": [54, "10"]}], suffix=" ₽")])
beat([55, "Qurilishda"], "object", ev=[L([55, "Qurilishda"], "QURILISH · CHET ELLIK ISHCHILAR CHEGARASI"),
     BARS([55, "Qurilishda"], [{"label": "OLDIN", "value": 80}, {"label": "ENDI", "value": 50, "color": "red", "at": [55, "50"]}], suffix="%")])
beat([55, "qishloq"], "object", ev=[L([55, "qishloq"], "QISHLOQ XO'JALIGI · CHEGARA"),
     BARS([55, "qishloq"], [{"label": "OLDIN", "value": 50}, {"label": "ENDI", "value": 40, "color": "red", "at": [55, "40"]}], suffix="%")])
beat([56, "Moskvadan"], "scene", bg="bg_taxi_night", ev=[T([56, "spirtli"], "SPIRTLI ICHIMLIK, TAMAKI SAVDOSIDA ISHLASH", True), ST([56, "taqiqlandi"], "TAQIQ")])
beat([57, "Davlat"], "scene", bg="bg_clinic_reception", ev=[T([57, "sug'urtasidan"], "DAVLAT TIBBIY SUG'URTASI"), T([57, "besh"], "3 YIL → 5 YIL", True)])
beat([58, "Natijada"], "scene", bg="bg_train_migrants", ev=[L([58, "Natijada"], "2026 · 1-YARIM YIL")])
beat([58, "rasmiy"], "scene", bg="bg_construction_moscow", ev=[T([58, "rasmiy"], "RASMIY HISOB"), T([58, "13"], "-13%+", True)])
beat([58, "million"], "scene", bg="bg_airport_departure", crop="right", ev=[T([58, "million"], "1,18 MLN KISHI", True)])
beat([59, "Bu"], "scene", bg="bg_tashkent_far", ev=[T([59, "Toshkent"], "> TOSHKENT AHOLISINING 1/3 QISMI", True)])
beat([60, "Rossiyadan"], "scene", bg="bg_rouble_dollar", ev=[T([60, "ulushi"], "ROSSIYA ULUSHI ↓", True)])
beat([60, "2026-yilning"], "object", ev=[L([60, "2026-yilning"], "ROSSIYA ULUSHI · 2026, 1-CHORAK"),
     BARS([60, "77,6"], [{"label": "OLDIN", "value": 77.6, "text": "77,6%"}, {"label": "ENDI", "value": 72.4, "text": "72,4%", "color": "red", "at": [60, "72,4"]}], suffix="%")])
# ---------------- 6-qism: yangi yo'nalishlar ----------------
beat([61, "Rossiyaga"], "chapter", num="6-QISM", title="YANGI YO'NALISHLAR")
beat([62, "Javob"], "map", bg="map_world", ev=[PIN([62, "Javob"], UZ), AR([62, "xaritasi"], UZ, UK), AR([62, "xaritasi"], UZ, KR), AR([62, "o'zgarmoqda"], UZ, TR),
     AR([62, "o'zgarmoqda"], UZ, US), T([62, "xaritasi"], "MIGRATSIYA XARITASI O'ZGARMOQDA", True)])
beat([63, "2025-yilda"], "object", ev=[L([63, "2025-yilda"], "2025 · O'TKAZMALAR O'SISHI"),
     BARS([63, "Britaniyadan"], [{"label": "BRITANIYA", "value": 39, "hl": True, "at": [63, "39"]}, {"label": "YEVROPA ITTIFOQI", "value": 37, "at": [63, "37"]},
                                 ], prefix="+", suffix="%")])
beat([63, "AQSh"], "map", bg="map_world", ev=[PIN([63, "AQSh"], UZ), AR([63, "AQSh"], US, UZ), AR([63, "Koreyadan"], KR, UZ), T([63, "15"], "AQSH VA KOREYA: +15%", True)])
beat([64, "2026-yilning"], "scene", bg="bg_uk_farm", ev=[F([64, "Britaniyadan"], "gb"), L([64, "2026-yilning"], "2026 · 1-YARIM YIL"), ST([64, "62"], "+62%")])
beat([65, "1-iyul"], "scene", bg="bg_korea_factory", ev=[F([65, "Koreyada"], "kr"), T([65, "102"], "JANUBIY KOREYA: 102 200", True)])
beat([65, "Turkiyada"], "scene", bg="bg_istanbul_work", ev=[F([65, "Turkiyada"], "tr"), T([65, "70"], "TURKIYA: ≈ 70 000", True)])
beat([66, "Bu"], "object", ev=[M([66, "Bu"], "p_globe"), T([66, "maosh"], "MAOSH YUQORIROQ ✓", x=.36, y=.32), T([66, "til"], "TIL", x=.36, y=.46),
     T([66, "malaka"], "MALAKA", x=.36, y=.58), T([66, "viza"], "VIZA KERAK", True, x=.36, y=.7)])
# ---------------- O'sish sekinlashmoqda ----------------
beat([67, "Bu"], "chapter", num="7-QISM", title="O'SISH SEKINLASHMOQDA")
beat([68, "Hozircha"], "scene", bg="bg_send_money", crop="left", ev=[T([68, "o'sishda"], "HOZIRCHA O'SISHDA ↑")])
beat([69, "2026-yilning"], "number", prop="prop_dollar", value="$15,16 MLRD", sub="2026 · 9 OY · +8,9%", show=[69, "160"])
beat([69, "bir"], "object", ev=[M([69, "bir"], "p_calculator"), T([69, "8,9"], "+8,9% / 1 YIL", True, x=.36, y=.45)])
beat([70, "Lekin"], "object", ev=[M([70, "Lekin"], "p_newspaper"), T([70, "sekinlashdi"], "LEKIN O'SISH SEKINLASHDI", True, x=.36, y=.45)])
beat([71, "Birinchi"], "object", ev=[L([71, "Birinchi"], "O'TKAZMALAR O'SISHI, 2026"),
     BARS([71, "Birinchi"], [{"label": "1-YARIM YIL", "value": 13}, {"label": "3-CHORAK", "value": 2.9, "color": "red", "at": [71, "2,9"]}], prefix="+", suffix="%"),
     ST([71, "2,9"], "SEKINLASHDI", x=.84, y=.22)])
# ---------------- Bahs ----------------
beat([72, "Iqtisodchilar"], "scene", bg="bg_debate_scale", ev=[L([72, "Iqtisodchilar"], "IQTISODCHILAR"), T([72, "ikki"], "IKKI XIL FIKR", True)])
beat([73, "Bir"], "scene", bg="bg_family_home", ev=[T([73, "kambag'allikdan"], "1-FIKR: KAMBAG'ALLIKDAN SAQLAYDI", True), ])
beat([73, "so'mni"], "scene", bg="bg_tashkent_exchange", crop="left", ev=[T([73, "so'mni"], "SO'MNI QO'LLAYDI"), T([73, "yengillashtiradi"], "ISH MUAMMOSINI YENGILLASHTIRADI", True)])
beat([74, "Ikkinchi"], "scene", bg="bg_airport_departure", crop="left", ev=[T([74, "kuchli"], "2-FIKR: ENG KUCHLI YOSH ISHCHILAR", True)])
beat([74, "davlat"], "scene", bg="bg_construction_moscow", crop="right", ev=[T([74, "davlat"], "BOSHQA DAVLATNI QURMOQDA", True)])
beat([75, "Oilalar"], "scene", bg="bg_family_apart", ev=[T([75, "yillab"], "YILLAB AJRALIB"), T([75, "bolalar"], "OTA-ONASIZ ULG'AYISH", True)])
beat([76, "Ularning"], "object", ev=[M([76, "Ularning"], "p_receipt"), T([76, "biznesga"], "YANGI BIZNES ✗", x=.36, y=.42), T([76, "kundalik"], "KUNDALIK XARAJAT ✓", True, x=.36, y=.57)])
beat([77, "Jahon"], "object", ev=[M([77, "Jahon"], "p_globe"), L([77, "Jahon"], "JAHON BANKI"), T([77, "uchinchi"], "3-YO'L", True, x=.36, y=.45)])
beat([77, "yurtdoshlarni"], "scene", bg="bg_returnee_workshop", ev=[T([77, "qaytarish"], "TAJRIBA + PUL → UYGA", True)])
# ---------------- Biz uchun ----------------
beat([78, "Xo'sh"], "chapter", num="BIZ UCHUN", title="NIMA UCHUN MUHIM?")
beat([79, "Birinchidan"], "object", ev=[M([79, "Birinchidan"], "p_empty_wallet"), T([79, "oilangizda"], "1. OILA DAROMADI", True, x=.36, y=.38),
     ])
beat([79, "qonunlari"], "scene", bg="bg_rouble_dollar", ev=[T([79, "qonunlari"], "BOSHQA DAVLAT QONUNI"), T([79, "kursiga"], "VA KURSIGA BOG'LIQ", True)])
beat([80, "Ikkinchidan"], "scene", bg="bg_tashkent_exchange", ev=[T([80, "kursiga"], "2. SO'M KURSI", True), T([80, "kamroq"], "O'TKAZMA ↓ = DOLLAR ↓")])
beat([81, "Uchinchidan"], "scene", bg="bg_youth_jobs", ev=[T([81, "yaxshi"], "3. YAXSHI ISH O'RNI ↑", True), T([81, "kam"], "KETISH ↓")])
# ---------------- Javob ----------------
beat([82, "Demak"], "title", title="JAVOB", title2="PUL O'TKAZMALARI QANCHALIK MUHIM?")
beat([83, "Juda"], "object", ev=[L([83, "Juda"], "VALYUTA MANBALARI, MLRD $"),
     BARS([83, "oltin"], [{"label": "O'TKAZMALAR", "value": 18.9, "text": "18,9", "hl": True}, {"label": "OLTIN EKSPORTI", "value": 9.9}])])
beat([83, "millionlab"], "scene", bg="bg_family_home", ev=[T([83, "millionlab"], "MILLIONLAB OILA UCHUN"), T([83, "asosiy"], "ASOSIY DAROMAD", True), ST([83, "xizmat"], "JUDA MUHIM", x=.26, y=.24)])
beat([84, "Agar"], "object", ev=[M([84, "Agar"], "p_newspaper"), T([84, "oilalar"], "1. OILALAR", x=.36, y=.42), T([84, "kursi"], "2. SO'M KURSI", True, x=.36, y=.57)])
beat([85, "Shuning"], "map", bg="map_world", ev=[PIN([85, "Shuning"], UZ), AR([85, "bog'liqlikni"], RU, UZ), AR([85, "kamaytirish"], UK, UZ), AR([85, "kamaytirish"], KR, UZ),
     AR([85, "kamaytirish"], TR, UZ), T([85, "bog'liqlikni"], "BITTA DAVLATGA BOG'LIQLIK ↓", True)])
beat([85, "uyda"], "scene", bg="bg_youth_jobs", crop="left", ev=[T([85, "yaxshi"], "UYDA YAXSHI ISH ↑", True)])
beat([86, "Pul"], "title", title="PUL O'TKAZMALARI HAQIDA MEN HAM BILMAS EDIM", title2="ENDI ESA HAMMAMIZ BILAMIZ")
beat([88, "Ana"], "object", ev=[M([88, "Ana"], "p_scale"), T([88, "foyda"], "FOYDAMI...", x=.36, y=.38),
     T([88, "keltiradimi"], "...YOKI ZARARMI?", True, x=.36, y=.55), {"at": [88, "sizningcha"], "k": "like", "x": .82, "y": .2}])
beat([89, "Fikringizni"], "scene", bg="s_office", vfocus=.3, ev=[T([89, "izohlarda"], "IZOHDA YOZING", True)])
beat([90, "Keyingi"], "object", ev=[M([90, "Keyingi"], "p_banknotes"), T([90, "banklar"], "KEYINGI QISM:", x=.36, y=.42), T([90, "yaratishini"], "BANKLAR PULNI QANDAY YARATADI?", True, x=.36, y=.57)])
beat([91, "O'tkazib"], "end", pose=1, ev=[{"at": [91, "obuna"], "k": "subscribe", "x": .47, "y": .35, "dur": 3.4}])

VF = {
    (0, "Har"): {"vfocus": [0.4, 0.78]},
    (1, "Bu"): {"vfocus": 0.72},
    (6, "Ya'ni"): {"vfocus": [0.35, 0.85]},
    (6, "taksida"): {"vfocus": 0.38},
    (7, "Lekin"): {"vfocus": 0.6},
    (8, "Xo'sh"): {"vfocus": 0.47},
    (9, "Va"): {"vfocus": [0.3, 0.83]},
    (22, "Ba'zi"): {"vfocus": 0.42},
    (23, "Jahon"): {"vfocus": 0.68},
    (23, "dunyodagi"): {"vfocus": 0.35},
    (26, "chet"): {"vfocus": [0.4, 0.78]},
    (30, "Asosiy"): {"vfocus": [0.45, 0.85]},
    (31, "to'lanadigan"): {"vfocus": 0.42},
    (32, "Bundan"): {"vfocus": 0.55},
    (33, "Ularning"): {"vfocus": 0.5},
    (35, "Ularning"): {"vfocus": 0.68},
    (43, "Ya'ni"): {"vfocus": [0.25, 0.7]},
    (44, "O'tkazmalar"): {"vfocus": [0.3, 0.75]},
    (48, "Bunday"): {"vfocus": 0.45},
    (53, "2026-yil"): {"vfocus": [0.35, 0.85]},
    (56, "Moskvadan"): {"vfocus": 0.42},
    (57, "Davlat"): {"vfocus": 0.42},
    (58, "Natijada"): {"vfocus": 0.55},
    (58, "rasmiy"): {"vfocus": 0.72},
    (58, "million"): {"vfocus": [0.3, 0.8]},
    (59, "Bu"): {"vfocus": 0.35},
    (60, "Rossiyadan"): {"vfocus": [0.3, 0.83]},
    (62, "Javob"): {"vfocus": 0.55},
    (63, "AQSh"): {"vfocus": 0.55},
    (64, "2026-yilning"): {"vfocus": 0.72},
    (65, "1-iyul"): {"vfocus": [0.3, 0.75]},
    (65, "Turkiyada"): {"vfocus": 0.6},
    (73, "Bir"): {"vfocus": [0.25, 0.7]},
    (73, "so'mni"): {"vfocus": [0.3, 0.75]},
    (74, "Ikkinchi"): {"vfocus": [0.3, 0.8]},
    (74, "davlat"): {"vfocus": 0.72},
    (75, "Oilalar"): {"vfocus": [0.3, 0.68]},
    (77, "yurtdoshlarni"): {"vfocus": [0.3, 0.65]},
}
for _d in B:
    if _d['type'] in ('scene', 'portrait', 'map'):
        _d.update(VF.get(tuple(_d['at']), {}))

cfg = {"layers": "layers", "auto_skip": ["remittance", "2025-yil", "2026-yil", "AQSh"],
       "music": {"curious": "../../assets/music/curious.mp3", "dramatic": "../../assets/music/dramatic.mp3", "calm": "../../assets/music/calm.mp3"},
       "mascot": {"img": "mascot_v2", "parts": 4, "full_body": True,
                  "more": [{"img": f"mascot_v3{s_}_{i_}", "parts": 1} for s_ in "ab" for i_ in range(4)]},
       "yt_bar": False, "ui": {"subscribe": "OBUNA BO'LING", "subscribed": "OBUNA BO'LDINGIZ", "like": "LAYK", "next": "KEYINGI VIDEO"},
       "sentences": S, "beats": B,
       "shorts": [{"name": "hook", "from": [0, "Har"], "to": [9, "Va"], "hook": ""},
                  {"name": "tajik", "from": [22, "Ba'zi"], "to": [26, "Oddiy"], "hook": "IQTISODNING YARMI CHET ELDAN"},
                  {"name": "why", "from": [29, "Xo'sh"], "to": [35, "Ularning"], "hook": "NEGA YOSHLAR CHET ELGA KETADI?"},
                  {"name": "som", "from": [41, "Jahon"], "to": [48, "Bunday"], "hook": "O'TKAZMALARSIZ NIMA BO'LARDI?"},
                  {"name": "russia", "from": [53, "2026-yil"], "to": [59, "Bu"], "hook": "ROSSIYADA YANGI QOIDALAR"},
                  {"name": "newmap", "from": [61, "Rossiyaga"], "to": [66, "Bu"], "hook": "MIGRANTLAR ENDI QAYERGA KETMOQDA?"},
                  {"name": "debate", "from": [72, "Iqtisodchilar"], "to": [77, "Jahon"], "hook": "FOYDAMI YOKI ZARARMI?"}],
       "end_hold": 9, "pauses": {"27": 1.2, "28": 1.1}, "end_slots": 2, "end_next": "BANKLAR VA PUL", "series_label": "7-QISM: PUL O'TKAZMALARI",
       "partners": "Hamkorlarimiz: californiauzbek.com va bysmillah.com loyihalari.",
       "partner_logos": [{"img": "assets/partners/californiauzbek.png", "anim": "assets/partners/californiauzbek_anim.webm", "site": "californiauzbek.com"},
                         {"img": "assets/partners/bysmillah.png", "anim": "assets/partners/bysmillah_anim.mp4", "loop": True, "site": "bysmillah.com", "round": True}], "handle": "@bilmasboy",
       "socials": [["youtube", "@bilmasboy"], ["instagram", "@bilmas.boy"], ["tiktok", "@bilmas.boy"], ["facebook", "@bilmas.boy"], ["telegram", "@bilmas_boy"]]}
json.dump(cfg, open("ep07_beats.json", "w"), ensure_ascii=False, indent=1)
print(len(B), "beats")
