#!/usr/bin/env python3
"""Render entry.png (1024x1024) for Amber Ledger Nine, news-image-20261204.
Build-time only; main.py (stdlib) copies the PNG for the grader."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (23, 18, 13)
AMBER = (240, 165, 26)
AMBER_D = (32, 20, 8)
CREAM = (247, 234, 210)
PAPER = (243, 229, 199)
INK = (34, 24, 14)
MUTED = (203, 184, 150)
PANEL = (38, 29, 19)
PANEL2 = (46, 35, 22)
TEAL = (18, 51, 50)
LAND = (217, 179, 108)
RED = (214, 69, 47)
GREEN = (94, 168, 110)
BLUE = (92, 150, 196)

SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, fill, max_w, lh, max_lines, label):
    lines = wrap(draw, text, fnt, max_w)
    assert len(lines) <= max_lines, f"{label}: {len(lines)} lines > {max_lines}: {lines}"
    for i, line in enumerate(lines):
        draw.text((x, y + i * lh), line, font=fnt, fill=fill)
    return y + len(lines) * lh


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# ---- Masthead: amber band, date large ----
d.rectangle([0, 0, W, 78], fill=(23, 18, 13))
d.text((430, 13), "Friday 4 December 2026", font=font(SERIF_B, 46), fill=AMBER)
r1 = "AMBER LEDGER NINE"
f_r1 = font(SANS_B, 21)
d.text((18, 10), r1, font=f_r1, fill=CREAM)
r2 = "31 STORIES · TWO SOURCES EACH"
f_r2 = font(SANS_B, 14)
d.text((18, 40), r2, font=f_r2, fill=AMBER)
d.rectangle([0, 78, W, 84], fill=RED)

# ---- Hero 1: Papua (dark rust panel, big number right) ----
d.rectangle([316, 90, 1012, 258], fill=PAPER)
d.rectangle([316, 90, 324, 258], fill=AMBER)
d.text((336, 100), "1 · INDONESIA — PAPUA · OFFICIAL", font=font(SANS_B, 15), fill=RED)
text_block(d, 336, 120, "62 dead in Papua, 2 in Kendari", font(SERIF_B, 48),
           INK, 500, 48, 2, "hero1 headline")
f_big = font(SERIF_B, 92)
d.text((996 - d.textlength("64", font=f_big), 98), "64", font=f_big, fill=RED)
d.text((900, 194), "TOTAL TOLL", font=font(SANS_B, 14), fill=INK)
text_block(d, 336, 218,
           "Police announced Friday: 64 died across the unrest, 69 injured, "
           "11,111 displaced; Wamena alone 39 dead. Main riots 1–2 Dec. Reuters · AP",
           font(SANS, 16), INK, 656, 18, 2, "hero1 body")

# ---- Heroes 2-3 ----
heroes = [
    (316, "2 · RUSSIA — SAROV · OFFICIAL", "5 die at Sarov",
     "Thu night 3 Dec blast, disclosed Fri: gunpowder self-detonated at a "
     "conventional ammo site; radiation normal. Reuters · AP", BLUE),
    (668, "3 · UNITED STATES — JOBS · OFFICIAL", "Jobs: -6,000",
     "November vs +90,000 expected; jobless 4.0% as workforce shrank. "
     "October revised +144,000. Reuters · BLS", GREEN),
]
for hi, (x, kicker, headline, body, accent) in enumerate(heroes):
    dark = hi == 0
    d.rectangle([x, 266, x + 344, 406], fill=PANEL if dark else PAPER)
    d.rectangle([x, 266, x + 344, 272], fill=accent)
    d.text((x + 14, 278), kicker, font=font(SANS_B, 14),
           fill=AMBER if dark else (154, 84, 0))
    text_block(d, x + 14, 298, headline, font(SERIF_B, 44),
               CREAM if dark else INK, 316, 46, 1, "hero headline " + headline)
    text_block(d, x + 14, 348, body, font(SANS, 15),
               MUTED if dark else (88, 68, 44), 316, 17, 3, "hero body " + headline)

# ---- 12 scene cards: 3 cols x 4 rows ----
scenes = [
    ("4 Ukraine: plant hit",
     "Sverdlov explosives plant in Dzerzhinsk struck overnight; 53rd GRAU Arsenal also targeted. Reuters · Ukraine General Staff"),
    ("5 Gaza: 'disaster zones'",
     "Winter committee Friday urged move to higher ground; 22,500 flooded tents was Thursday's figure. Anadolu · ANTARA"),
    ("6 Transcript row deepens",
     "UK envoy Casey in Moscow calls Burnham–Macron transcript fake; Paris summons Russian official. Reuters · AP"),
    ("7 India: RBI to 6.00%",
     "Repo rate +50bp from 5.50%, MPC 5–1; October inflation 6.09%, above the 6% tolerance cap. RBI · Reuters"),
    ("8 Bitcoin tests $50,000",
     "Friday snapshot ~$51,100, lowest since Aug 2024; US spot ETFs lost $715.6m on Thursday. CoinDesk · Reuters"),
    ("9 OpenAI revenue flat",
     "~$50bn annualised to November, flat ~2 months, ~20% under Q4 target; Nvidia -4% early. WSJ · Investopedia"),
    ("10 Yoon cut to 23 years",
     "Seoul appeal court cuts 30 to 23 years over North Korea drone plot; Kim 23, Yeo 10. Reuters · Yonhap"),
    ("11 Nuclear sub near-ready",
     "Seoul intel Friday: 8,700-ton submarine exterior in final stage; reactor status unclear. Reuters · Yonhap"),
    ("12 Houthi missile stopped",
     "Cruise missile toward Riyadh intercepted, 2nd straight night; debris injuries were Thu. Al Jazeera · SPA"),
    ("13 OECD growth to 3.2%",
     "2026 global growth forecast raised Friday; 3.3% seen in 2027–28. OECD · Reuters"),
    ("14 EU tyre duties 24.01%",
     "Anti-subsidy duties on China tyres 23.89–24.01%; light thermal paper 28.8–70.5%, five years. Reuters · MLex"),
    ("15 Mercosur summit",
     "Leaders in Montevideo Friday amid Milei–Lula tension over collective vs solo trade talks. Reuters · CNA"),
]
accents = [RED, AMBER, BLUE, GREEN]
for i, (headline, body) in enumerate(scenes):
    col, row = i % 2, i // 2
    x = 316 + col * 352
    y = 412 + row * 95
    dark = (col + row) % 2 == 0
    d.rectangle([x, y, x + 344, y + 89], fill=PANEL if dark else (243, 229, 199))
    d.rectangle([x, y, x + 6, y + 89], fill=accents[i % 4])
    text_block(d, x + 14, y + 6, headline, font(SERIF_B, 24),
               CREAM if dark else INK, 320, 26, 1, "scene headline " + headline)
    text_block(d, x + 14, y + 35, body, font(SANS, 15),
               MUTED if dark else (88, 68, 44), 320, 17, 3, "scene body " + headline)

# ---- KPI ticker under scenes ----
d.rectangle([316, 984, 1012, 1012], fill=(23, 18, 13))
ticker = "KPI  Papua toll 64 · RBI 6.00% · BTC ~$51,100 Fri · US payrolls -6,000 · Yoon 23 yrs"
d.text((326, 990), ticker, font=font(SANS_B, 14), fill=AMBER)

# ---- Right rail: map ----
d.rectangle([12, 90, 308, 328], fill=PAPER)
d.text((24, 98), "WHERE IT HAPPENED", font=font(SANS_B, 16), fill=INK)
MX, MY, MW, MH = 20, 122, 280, 152
d.rectangle([MX, MY, MX + MW, MY + MH], fill=(10, 38, 42))


def proj(lon, lat):
    return (MX + (lon + 180) / 360 * MW, MY + (82 - lat) / 140 * MH)


land = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66), (-80, 62),
     (-78, 58), (-65, 50), (-70, 44), (-74, 39), (-76, 35), (-81, 31), (-81, 25),
     (-84, 30), (-90, 29), (-97, 26), (-97, 22), (-94, 18), (-87, 15), (-83, 9),
     (-79, 9), (-86, 13), (-92, 15), (-97, 16), (-105, 20), (-110, 24), (-114, 30),
     (-117, 33), (-122, 37), (-124, 46), (-130, 55), (-150, 60), (-165, 60)],
    [(-79, 9), (-72, 12), (-64, 10), (-52, 5), (-44, -3), (-35, -8), (-39, -15),
     (-41, -23), (-48, -28), (-52, -33), (-58, -39), (-65, -41), (-65, -45),
     (-67, -50), (-69, -54), (-71, -54), (-73, -46), (-73, -37), (-70, -30),
     (-70, -20), (-75, -15), (-79, -8), (-80, -4), (-77, 4)],
    [(-17, 15), (-10, 31), (0, 36), (10, 37), (20, 32), (30, 31), (34, 28),
     (38, 22), (43, 12), (51, 12), (51, 10), (46, 5), (41, -2), (40, -10),
     (36, -20), (33, -27), (28, -33), (20, -35), (17, -29), (14, -22), (12, -15),
     (13, -5), (9, 0), (6, 4), (-3, 5), (-8, 5), (-13, 8)],
    [(-9, 43), (-2, 44), (0, 46), (-5, 48), (0, 50), (5, 53), (8, 55), (12, 56),
     (18, 56), (21, 60), (25, 66), (30, 70), (45, 68), (60, 69), (75, 72),
     (90, 75), (105, 77), (120, 73), (140, 72), (160, 70), (178, 66), (170, 60),
     (158, 52), (142, 50), (141, 42), (135, 35), (129, 33), (122, 31), (120, 25),
     (110, 20), (108, 12), (104, 8), (100, 7), (98, 10), (94, 17), (91, 22),
     (88, 22), (80, 15), (77, 8), (72, 20), (66, 25), (57, 27), (51, 28), (48, 30),
     (44, 29), (42, 37), (36, 36), (30, 36), (27, 37), (23, 36), (19, 40), (15, 38),
     (12, 44), (7, 44), (3, 43), (-2, 37), (-9, 37), (-9, 43)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (130, -32),
     (136, -35), (140, -38), (145, -38), (150, -37), (153, -30), (153, -25),
     (151, -20), (149, -20), (146, -19), (143, -15), (142, -11), (141, -13),
     (136, -12), (132, -11), (130, -13), (126, -14), (122, -17), (118, -20)],
    [(95, 5), (100, 0), (105, -3), (110, -2), (115, -3), (120, -2), (125, -1),
     (131, -1), (136, -2), (141, -3), (146, -6), (150, -9), (146, -8), (141, -8),
     (136, -7), (131, -4), (126, -4), (120, -6), (115, -7), (110, -7), (105, -6),
     (100, -2), (96, 2)],
    [(-22, 64), (-14, 64), (-14, 66), (-22, 66)],
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (142, 44), (140, 42),
     (138, 38), (135, 35), (131, 33)],
]
for poly in land:
    d.polygon([proj(lon, lat) for lon, lat in poly], fill=LAND)

pins = [(1, 138, -4, RED), (2, 50, 58, BLUE), (3, -98, 39, GREEN),
        (4, 36, 51, RED), (5, 34, 31, AMBER), (7, 78, 21, AMBER),
        (10, 127, 37, BLUE), (12, 45, 24, RED), (15, -56, -33, GREEN)]
for num, lon, lat, color in pins:
    cx, cy = proj(lon, lat)
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=color, outline=CREAM, width=2)
    f_pin = font(SANS_B, 11 if num < 10 else 10)
    tw = d.textlength(str(num), font=f_pin)
    d.text((cx - tw / 2, cy - 7), str(num), font=f_pin, fill=(255, 255, 255))
text_block(d, 24, 282,
           "1 Papua · 2 Sarov · 3 USA · 4 Ukraine · 5 Gaza · 7 India · "
           "10 Korea · 12 Saudi · 15 Mercosur",
           font(SANS, 13), INK, 272, 16, 3, "map legend")

# ---- Date check ----
d.rectangle([12, 336, 308, 414], fill=AMBER, outline=RED, width=2)
d.text((24, 343), "DATE CHECK", font=font(SANS_B, 15), fill=AMBER_D)
text_block(d, 24, 366,
           "3 Dec and earlier quarantined — not Friday news. Older items dated.",
           font(SANS, 14), AMBER_D, 272, 17, 2, "date check")

# ---- ALSO 16 ----
d.rectangle([8, 418, 312, 1016], fill=PAPER)
d.text((16, 424), "ALSO FRIDAY — 16 MORE", font=font(SANS_B, 16), fill=RED)
also = [
    "16 HORMUZ CLAIM: IRGC says 3 tankers hit mines — unverified. AP · Arab News",
    "17 HONG KONG: Abby Choi's ex-husband, 2 in-laws jailed for life. AP · BBC",
    "18 ETHIOPIA: amended constitution effective 8 Dec. Abay Times · EBC",
    "19 PARIS: UK–France lead ~40-nation shadow-fleet talks. Reuters · Le Monde",
    "20 ESTONIA — Tsahkna: close Baltic if NATO attacked. RND · DW",
    "21 KYIV: mourning day Fri; power 700 of 1,600 MW needed. Reuters · SRN",
    "22 SYRIA: 4 officers' bodies home Fri; died Thu in Saudi. SANA · MEE",
    "23 G20: Trump — Putin unlikely at Florida summit 14–15 Dec. AP · NY Post",
    "24 BOLTON: sentencing Fri 09:30 EST; seek 5 yrs + $2.25m. Reuters · AP",
    "25 JAPAN: ¥70tn defence budget weighed, undecided. Reuters · Traders Union",
    "26 TESLA: France backs EU approval, vote 15 Dec. Reuters · CryptoBriefing",
    "27 EU BANKS: 6 plan €500m+ defence funds for 2027. Reuters · Euronext",
    "28 KIOXIA: US listing draft; buyback up to 25%, ¥2.2tn. Reuters · Morningstar",
    "29 AIRASIA: carbon fee RM2–RM15 intl from 15 Jan. Reuters · AFP",
    "30 SENSEX: +429.57 (+0.52%) to 83,796.94 Fri. Hindu BL · TradeBrains",
    "31 ABU DHABI GP: Verstappen FP1 fastest 1:26.381. BBC · F1i",
]
y = 448
for item in also:
    text_block(d, 16, y, item, font(SANS, 14), INK, 288, 16, 2, "also " + item[:24])
    y += 35
    d.line([16, y - 3, 304, y - 3], fill=(180, 155, 110), width=1)

img.save("entry.png")
print("entry.png saved", img.size)
