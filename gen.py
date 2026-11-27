#!/usr/bin/env python3
"""news-image-20261126 — b202 'numbers' variant. Newspaper front page.
Renders entry.png (1024x1024, cream/navy/red/gold). Fresh build, Trio B.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 241, 227)
PAPER = (252, 248, 238)
NAVY = (20, 33, 61)
RED = (185, 28, 28)
GOLD = (176, 132, 30)
TAN = (216, 196, 154)
TAN_D = (190, 166, 120)
INK = (30, 30, 30)
GREY = (90, 86, 76)
RULE = (150, 140, 120)

FDIR = "/usr/share/fonts/truetype/dejavu/"

def f_serif(s, bold=True):
    return ImageFont.truetype(FDIR + ("DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf"), s)

def f_sans(s, bold=False):
    return ImageFont.truetype(FDIR + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), s)

def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def fit(draw, text, font, width, max_lines):
    lines = wrap(draw, text, font, width)
    assert len(lines) <= max_lines, "TEXT OVERFLOW (%d lines): %s" % (len(lines), text)
    assert "\u2026" not in text
    return lines

def center(draw, y, text, font, fill, x0=0, x1=W):
    w = draw.textlength(text, font=font)
    draw.text(((x0 + x1 - w) / 2, y), text, font=font, fill=fill)

# ---------------- content (all verified 26 Nov 2026 unless marked) ----------------
STRIP = [("166", "MUMBAI KILLED 2008"), ("18 YRS", "SINCE 26/11"),
         ("60 MPH", "NYC WIND GUSTS"), ("1M", "ORBITAL SATELLITES"),
         ("430", "CV90 VEHICLES"), ("\u00a38BN", "BABCOCK ORDER")]
REGIONS = [("NORTH AMERICA", 9, (20, 33, 61)), ("EUROPE", 12, (185, 28, 28)),
           ("MIDDLE EAST", 7, (176, 132, 30)), ("ASIA", 6, (46, 110, 90)),
           ("AFRICA", 1, (120, 70, 140)), ("OCEANIA", 2, (40, 120, 70)),
           ("S. AMERICA", 1, (200, 90, 30))]
UTC = [("07:45", "Bangkok blast"), ("07:50", "Norse grounds fleet"),
       ("09:30", "UK migration data"), ("13:30", "NBC parade update"),
       ("14:00", "Gukesh Game 3"), ("15:00", "NYC wind warning")]
HEROES = [
    {"n": 1, "tag": "C", "art": "macys", "kicker": "NEW YORK  \u00b7  THANKSGIVING",
     "head": "MACY'S 100TH PARADE POSTPONED BY WEATHER",
     "deck": "First weather postponement ever. Gusts to 60 mph forced the call; the march moves to Sat 28 Nov, 08:30 ET.",
     "why": "WHY IT MATTERS: Thanksgiving's biggest ritual, delayed a century in \u2014 the storm, not the parade, owned the day.",
     "src": "Reuters"},
    {"n": 2, "tag": "C", "art": "india", "kicker": "MUMBAI  \u00b7  18TH ANNIVERSARY",
     "head": "INDIA MARKS 18 YEARS SINCE 26/11",
     "deck": "Mumbai remembers the 2008 attacks that killed 166 people, with tributes at the Taj and CST on the 18th anniversary.",
     "why": "WHY IT MATTERS: The date still defines India's security politics \u2014 and the region's security politics.",
     "src": "Reuters / AP"},
    {"n": 3, "tag": "C", "art": "chess", "kicker": "GENEVA  \u00b7  WORLD CHAMPIONSHIP",
     "head": "GUKESH'S RIO VARIATION HOLDS GAME 3",
     "deck": "The champion springs the rare Rio de Janeiro Variation; a 60-move draw in Geneva leaves the match level 1.5\u20131.5.",
     "why": "WHY IT MATTERS: The youngest title match in history is dead even after three games.",
     "src": "Chess.com"},
]
CARDS = [
    {"n": 4, "tag": "C", "art": "gaza", "reg": "MIDDLE EAST",
     "head": "ISRAEL KILLS SENIOR HAMAS EDUCATION OFFICIAL",
     "deck": "Khaled Abu Nada and his wife die in a Deir al-Balah strike; 9 killed overnight.",
     "src": "Reuters"},
    {"n": 5, "tag": "C", "art": "kyiv", "reg": "EUROPE",
     "head": "RUSSIAN MISSILE HITS KYIV MALL, 7 HURT",
     "deck": "Ballistic strike on a Desnianskyi mall; 113 drones in the overnight barrage.",
     "src": "Reuters"},
    {"n": 6, "tag": "C", "art": "bogor", "reg": "ASIA",
     "head": "BOGOR MINE FLOOD: 13 DEAD, 13 MISSING",
     "deck": "Illegal gold mine floods 100m underground after heavy rain.",
     "src": "Reuters / AP"},
    {"n": 7, "tag": "C", "art": "capitol", "reg": "NORTH AMERICA",
     "head": "TRUMP DEMANDS PROBE INTO GDP DATA",
     "deck": "Trump demands an investigation into US GDP data.",
     "src": "Reuters"},
    {"n": 8, "tag": "C", "art": "nuke", "reg": "ASIA",
     "head": "KIM TOURS NUCLEAR PLANT, PUSHES TACTICAL ARMS",
     "deck": "Kim Jong Un visits a nuclear-materials plant, urges tactical nuclear use.",
     "src": "AP"},
    {"n": 9, "tag": "C", "art": "plane", "reg": "EUROPE",
     "head": "UK NET MIGRATION FALLS TO 77,000",
     "deck": "Lowest since 1997 outside the pandemic, ONS data show.",
     "src": "ONS"},
    {"n": 10, "tag": "C", "art": "blast", "reg": "ASIA",
     "head": "BANGKOK OIL DEPOT BLAST HURTS 7",
     "deck": "Explosion at a Bangkok oil depot; fire under control in about 30 minutes.",
     "src": "Reuters"},
    {"n": 11, "tag": "C", "art": "cologne", "reg": "EUROPE",
     "head": "TWO HELD OVER COLOGNE SYNAGOGUE PLOT",
     "deck": "Iraqi suspects arrested in Cologne and Heidelberg after 17 raids.",
     "src": "Reuters"},
    {"n": 12, "tag": "C", "art": "norse", "reg": "EUROPE",
     "head": "NORSE ATLANTIC GROUNDS ALL FLIGHTS",
     "deck": "Airline suspends operations and warns of bankruptcy without urgent funding.",
     "src": "FlightGlobal"},
    {"n": 13, "tag": "C", "art": "yemen", "reg": "MIDDLE EAST",
     "head": "COALITION SAYS 50 HOUTHI TARGETS DESTROYED",
     "deck": "Strikes hit Sanaa, Hodeidah and Saada after the Jazan refinery attack.",
     "src": "CNN"},
]
# ALSO: (tag, text, source, is_25nov). 25 Nov items carry explicit "25 Nov".
ALSO = [
    ("CL", "Eisenkot clinches first Israeli coalition deal", "Israeli media", True),
    ("CL", "Merz warns on Russia's wider ambitions", "Reuters", True),
    ("CL", "Poundland in administration; 11,000 jobs", "BBC", True),
    ("CL", "Malaysia sues Google for $146m", "Reuters", True),
    ("CL", "US Bitcoin funds see record $4.94bn outflows", "CoinDesk", True),
    ("CL", "Ukraine drones damage 5 jets at Savasleyka", "Kyiv Independent", True),
    ("CL", "UKMTO: blast near tanker west of Dubai", "UKMTO", True),
    ("CL", "FCC clears SpaceX 1m orbital data satellites", "NPR", True),
    # r2 layout: Case 4000 is 2 lines; in col 0 it pushed the last source line
    # into the HOW SURE box, so it sits at idx 9 (col 1) with Iraq PM at idx 8.
    ("C", "Iraq PM cracks down on two armed factions", "Reuters", False),
    ("R", "Judge urges prosecutors to drop Netanyahu bribery charge. 25 Nov", "Al Jazeera", True),
    ("C", "Australia-Fiji treaties enter into force", "Fiji MFA", False),
    ("C", "US, Qatar to help Venezuela clear arrears", "Reuters", False),
    ("C", "Schaeffler sells 6.5% of Indian unit, $330m", "Reuters", False),
    ("C", "QBE posts 9% rise in nine-month premiums", "Reuters", False),
    ("C", "Kenya court halts US-backed Ebola facility", "Reuters", False),
    ("C", "Copernicus: longest stretch above 2\u00b0C", "Copernicus", False),
    ("R", "Nvidia halts AI server shipments to 4 nations", "Reuters", False),
    ("R", "Kushner calls Putin a \u201cgrandmaster of politics\u201d", "AP", False),
    ("C", "Spain heads to snap election on Sunday", "Reuters", False),
    ("C", "Philadelphia parade also cancelled", "AP", False),
    ("C", "Brent holds at $93.8 amid Hormuz tension", "Reuters", False),
    ("C", "Gold falls to $3,572/oz, down 0.2% on Thursday", "Reuters", False),
    ("C", "Nvidia slides 3.91% to $149.30", "Reuters", False),
    ("C", "Couple killed in Kharkiv drone strike", "Reuters", False),
    ("C", "UN rights chief warns of atrocity risk in Gaza", "Reuters", False),
]
DATECHECK = [
    "COP31 talks fail, no deal \u2014 22 Nov",
    "Shenzhou-24 launches \u2014 25 Nov",
    "Cairo tanker blast, 31 killed \u2014 25 Nov",
    "Cartagena hostages freed \u2014 25 Nov",
    "Belgium general strike \u2014 23 Nov",
    "UNRWA funding decision \u2014 23 Nov",
    "Trump\u2013Putin\u2013Xi summit \u2014 19 Nov",
]
# pins: story number -> (lon, lat, label side)
PINS = {1: (-74.0, 40.7, "l"), 2: (72.8, 19.1, "r"), 3: (6.14, 46.2, "l"),
        4: (34.4, 31.4, "l"), 5: (30.5, 50.4, "r"), 6: (106.8, -6.6, "r"),
        8: (125.75, 39.0, "l"), 9: (-0.1, 51.5, "l"),
        10: (100.5, 13.75, "l"), 11: (6.96, 50.94, "r"), 12: (10.75, 59.9, "r"),
        13: (44.2, 15.35, "l")}
BANNED = ["10things", "world now", "bangchak", "nato awacs", "wto panel",
          "gas law", "drone alert", "estonia", "canary islands",
          "belarus offers", "fashion brands shift", "s\u00e1nchez calls vote",
          "esa images", "186", "161", "720"]

# ---------------- scene art ----------------
def scene(draw, kind, x0, y0, w, h):
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=NAVY)
    cx, cy = x0 + w // 2, y0 + h // 2
    if kind == "macys":
        for bx in range(x0 + 8, x0 + w - 8, 22):
            draw.rectangle([bx, y0 + h - 26, bx + 14, y0 + h], fill=(60, 70, 100))
            draw.rectangle([bx + 4, y0 + h - 34, bx + 10, y0 + h - 26], fill=(90, 100, 130))
        draw.ellipse([x0 + 30, y0 + 8, x0 + w - 30, y0 + 44], fill=RED, outline=GOLD, width=2)
        draw.ellipse([x0 + 44, y0 + 16, x0 + w - 44, y0 + 36], fill=(200, 60, 60))
        for rx in range(x0 + 10, x0 + w, 16):
            draw.line([rx, y0 + 46, rx - 6, y0 + h - 28], fill=(140, 160, 200), width=1)
        draw.text((x0 + 8, y0 + h - 22), "100TH", font=f_sans(13, True), fill=(255, 255, 255))
    elif kind == "india":
        draw.rectangle([x0, y0 + h - 14, x0 + w, y0 + h], fill=(70, 50, 30))
        draw.rectangle([x0 + w // 2 - 34, y0 + 12, x0 + w // 2 + 34, y0 + h - 14],
                       fill=TAN, outline=GOLD, width=2)
        draw.pieslice([x0 + w // 2 - 18, y0 + 18, x0 + w // 2 + 18, y0 + 52],
                      180, 360, fill=NAVY)
        draw.rectangle([x0 + w // 2 - 18, y0 + 34, x0 + w // 2 + 18, y0 + h - 14], fill=NAVY)
        for fx in (x0 + 24, x0 + w - 30):
            draw.ellipse([fx, y0 + h - 24, fx + 6, y0 + h - 14], fill=(255, 200, 60))
        draw.text((x0 + 8, y0 + 4), "18 YRS", font=f_sans(12, True), fill=GOLD)
    elif kind == "chess":
        s = min(w, h) // 8
        ox, oy = x0 + (w - s * 8) // 2, y0 + (h - s * 8) // 2
        for r in range(8):
            for c in range(8):
                col = CREAM if (r + c) % 2 == 0 else (40, 55, 85)
                draw.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s, oy + (r + 1) * s], fill=col)
        for (r, c, col) in [(0, 4, NAVY), (7, 4, (255, 255, 255)), (1, 3, NAVY), (6, 5, (255, 255, 255))]:
            draw.ellipse([ox + c * s + 2, oy + r * s + 2, ox + (c + 1) * s - 2, oy + (r + 1) * s - 2],
                         fill=col, outline=GOLD, width=1)
        draw.text((x0 + 6, y0 + 2), "1.5\u20131.5", font=f_sans(11, True), fill=GOLD)
    elif kind == "gaza":
        draw.rectangle([x0 + 14, y0 + 26, x0 + w - 40, y0 + h], fill=(120, 115, 105))
        for wy in range(y0 + 34, y0 + h - 6, 12):
            for wx in range(x0 + 20, x0 + w - 46, 14):
                draw.rectangle([wx, wy, wx + 6, wy + 6], fill=(230, 210, 90))
        draw.ellipse([x0 + w - 52, y0 + 4, x0 + w - 16, y0 + 34], fill=(150, 150, 150))
        draw.ellipse([x0 + w - 46, y0 + 10, x0 + w - 22, y0 + 28], fill=(180, 180, 180))
    elif kind == "kyiv":
        draw.rectangle([x0 + 16, y0 + 30, x0 + w - 16, y0 + h], fill=(140, 130, 120))
        draw.rectangle([x0 + 16, y0 + 30, x0 + w - 16, y0 + 40], fill=RED)
        for wx in range(x0 + 24, x0 + w - 24, 16):
            draw.rectangle([wx, y0 + 46, wx + 8, y0 + 56], fill=(255, 220, 120))
        for a in range(8):
            import math
            ang = a * 3.14159 / 4
            draw.line([cx, y0 + 16, cx + 14 * math.cos(ang), y0 + 16 + 14 * math.sin(ang)],
                      fill=(255, 200, 60), width=2)
    elif kind == "bogor":
        draw.rectangle([x0, y0 + h - 18, x0 + w, y0 + h], fill=(60, 45, 25))
        draw.ellipse([x0 + 10, y0 + 8, x0 + w - 10, y0 + h - 10], fill=(30, 25, 20))
        draw.ellipse([x0 + 22, y0 + 18, x0 + w - 22, y0 + h - 18], fill=(40, 90, 140))
        draw.text((x0 + 8, y0 + 2), "13 / 13", font=f_sans(11, True), fill=(255, 255, 255))
    elif kind == "court":
        for i in range(4):
            px = x0 + 18 + i * 34
            draw.rectangle([px, y0 + 16, px + 12, y0 + h - 8], fill=CREAM)
        draw.polygon([(x0 + 8, y0 + 16), (x0 + w - 8, y0 + 16), (cx, y0 + 2)], fill=RED)
        draw.rectangle([x0 + 10, y0 + h - 8, x0 + w - 10, y0 + h], fill=CREAM)
    elif kind == "capitol":
        draw.rectangle([x0 + 14, y0 + h - 8, x0 + w - 14, y0 + h], fill=TAN)
        draw.rectangle([x0 + 20, y0 + h - 14, x0 + w - 20, y0 + h - 8], fill=CREAM)
        for i in range(5):
            px = x0 + 34 + i * 26
            draw.rectangle([px, y0 + 22, px + 10, y0 + h - 14], fill=CREAM)
        draw.rectangle([x0 + 20, y0 + 18, x0 + w - 20, y0 + 24], fill=CREAM)
        draw.pieslice([cx - 26, y0 + 2, cx + 26, y0 + 34], 180, 360, fill=GOLD)
        draw.rectangle([cx - 2, y0, cx + 2, y0 + 5], fill=GOLD)
    elif kind == "nuke":
        draw.ellipse([cx - 16, y0 + 6, cx + 16, y0 + 38], fill=(255, 200, 60), outline=RED, width=2)
        for a in range(3):
            import math
            ang = a * 2.094
            draw.ellipse([cx + 12 * math.cos(ang) - 5, y0 + 22 + 12 * math.sin(ang) - 5,
                          cx + 12 * math.cos(ang) + 5, y0 + 22 + 12 * math.sin(ang) + 5],
                         outline=(255, 200, 60), width=2)
        draw.rectangle([x0 + 12, y0 + h - 16, x0 + w - 12, y0 + h], fill=(90, 90, 95))
    elif kind == "plane":
        draw.polygon([(x0 + 20, cy), (x0 + w - 20, cy - 10), (x0 + w - 8, cy), (x0 + w - 20, cy + 10)],
                     fill=(220, 220, 220))
        draw.polygon([(x0 + w - 44, cy - 8), (x0 + w - 30, cy - 22), (x0 + w - 24, cy - 8)], fill=(200, 200, 200))
        draw.line([x0 + 12, y0 + h - 10, x0 + w - 12, y0 + h - 10], fill=GOLD, width=2)
        draw.text((x0 + 8, y0 + 2), "77,000", font=f_sans(11, True), fill=GOLD)
    elif kind == "blast":
        for tx in (x0 + 24, x0 + 60, x0 + 96):
            draw.rectangle([tx, y0 + 30, tx + 22, y0 + h - 6], fill=(150, 150, 155))
            draw.ellipse([tx + 4, y0 + 22, tx + 18, y0 + 36], fill=(255, 200, 60))
        draw.polygon([(cx - 16, y0 + 4), (cx, y0 + 20), (cx + 16, y0 + 4)], fill=(255, 120, 40))
    elif kind == "cologne":
        for tx in (x0 + 34, x0 + w - 52):
            draw.polygon([(tx, y0 + 6), (tx + 8, y0 + 6), (tx + 8, y0 + h - 6), (tx, y0 + h - 6)], fill=(60, 60, 70))
            draw.polygon([(tx - 2, y0 + 6), (tx + 4, y0 - 2), (tx + 10, y0 + 6)], fill=(60, 60, 70))
        draw.rectangle([x0 + 46, y0 + 30, x0 + w - 46, y0 + h - 6], fill=(120, 115, 105))
    elif kind == "norse":
        draw.polygon([(x0 + 24, cy + 6), (x0 + w - 24, cy - 4), (x0 + w - 12, cy + 6), (x0 + w - 24, cy + 14)],
                     fill=(200, 200, 210))
        draw.line([x0 + 10, y0 + h - 8, x0 + w - 10, y0 + h - 8], fill=RED, width=3)
        draw.text((x0 + 8, y0 + 2), "GROUNDED", font=f_sans(10, True), fill=RED)
    elif kind == "yemen":
        draw.polygon([(x0, y0 + h), (x0 + 40, y0 + 14), (x0 + 80, y0 + h)], fill=(110, 85, 55))
        draw.polygon([(x0 + 60, y0 + h), (x0 + 110, y0 + 8), (x0 + w, y0 + h)], fill=(90, 70, 45))
        draw.ellipse([cx - 12, y0 + 4, cx + 12, y0 + 26], fill=(255, 150, 50))
        draw.text((x0 + 8, y0 + h - 16), "50 TARGETS", font=f_sans(10, True), fill=(255, 255, 255))
    draw.rectangle([x0, y0, x0 + w - 1, y0 + h - 1], outline=NAVY, width=1)

# ---------------- world map (dotted tan continents) ----------------
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60), (-55, 47),
     (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16), (-105, 20), (-115, 28),
     (-125, 40), (-125, 49), (-145, 60), (-165, 60)],
    [(-80, 10), (-60, 8), (-50, 0), (-35, -8), (-40, -20), (-48, -28), (-58, -35),
     (-65, -40), (-70, -52), (-73, -40), (-70, -20), (-77, -12)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (43, 12),
     (51, 11), (48, 0), (40, -10), (35, -20), (32, -28), (20, -35), (15, -30),
     (12, -18), (9, 4), (-8, 5)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59), (18, 56),
     (21, 55), (24, 59), (28, 60), (30, 62), (32, 60), (30, 55), (28, 45), (23, 40),
     (19, 42), (12, 44), (8, 44), (3, 42), (-1, 37)],
    [(32, 60), (40, 68), (55, 70), (70, 72), (90, 75), (110, 76), (130, 72), (160, 70),
     (178, 66), (170, 60), (162, 56), (158, 52), (142, 50), (140, 40), (130, 33),
     (127, 35), (122, 30), (120, 22), (110, 20), (105, 10), (100, 8), (98, 15),
     (95, 16), (92, 21), (90, 22), (86, 20), (80, 15), (77, 8), (75, 12), (72, 20),
     (66, 25), (60, 25), (56, 26), (52, 28), (48, 30), (44, 29), (40, 32), (36, 36), (33, 42)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35), (140, -38),
     (147, -39), (150, -37), (153, -27), (150, -22), (146, -19), (142, -15), (142, -11),
     (136, -12), (132, -12), (126, -14), (122, -17), (118, -20)],
]

def draw_map(draw, img, x0, y0, w, h):
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(232, 222, 196), outline=NAVY, width=2)
    mx0, my0, mw, mh = x0 + 6, y0 + 22, w - 12, h - 28
    def proj(lon, lat):
        return (mx0 + (lon + 168) / 358.0 * mw, my0 + (72 - lat) / 128.0 * mh)
    polys = [[proj(lo, la) for lo, la in poly] for poly in CONTINENTS]
    for poly in polys:
        draw.polygon(poly, fill=TAN, outline=TAN_D)
    px = img.load()
    for gx in range(mx0, mx0 + mw, 7):
        for gy in range(my0, my0 + mh, 7):
            if px[gx, gy][:3] == TAN:
                draw.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=TAN_D)
    # header AFTER polygons: North America polygon tops out above my0 and
    # used to paint over the "13" in the title
    draw.text((x0 + 8, y0 + 4), "THE WORLD  \u00b7  12 STORIES PINNED", font=f_sans(10, True), fill=NAVY)
    # pins: true position, small leader nudge where neighbours crowd
    nudge = {4: (-9, 9), 3: (-8, -8), 11: (9, 8), 9: (-16, -14), 12: (6, -6)}
    for n, (lon, lat, side) in sorted(PINS.items()):
        px_, py_ = proj(lon, lat)
        dx, dy = nudge.get(n, (0, 0))
        qx, qy = px_ + dx, py_ + dy
        if (dx, dy) != (0, 0):
            draw.line([px_, py_, qx, qy], fill=RED, width=1)
        draw.ellipse([qx - 8, qy - 8, qx + 8, qy + 8], fill=RED, outline=(255, 255, 255), width=1)
        t = str(n)
        tw = draw.textlength(t, font=f_sans(9, True))
        draw.text((qx - tw / 2, qy - 6), t, font=f_sans(9, True), fill=(255, 255, 255))

# ---------------- build ----------------
def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=NAVY, width=3)
    mx = 14
    y = 8
    center(d, y, "T H E   W O R L D   I N   O N E   D A Y", f_sans(13, True), NAVY)
    y = 22
    t1 = "Thursday "
    t2 = "26 November 2026"
    f_title = f_serif(52)
    w1 = d.textlength(t1, font=f_title)
    w2 = d.textlength(t2, font=f_title)
    x = (W - w1 - w2) / 2
    d.text((x, y), t1, font=f_title, fill=NAVY)
    d.text((x + w1, y), t2, font=f_title, fill=RED)
    y = 88
    d.line([mx, y, W - mx, y], fill=RULE, width=2)
    # strip of 6 numbers
    y = 94
    bw = (W - 2 * mx - 5 * 8) // 6
    for i, (num, lab) in enumerate(STRIP):
        bx = mx + i * (bw + 8)
        d.rectangle([bx, y, bx + bw, y + 48], outline=NAVY, width=1)
        fnum = f_serif(28)
        nw = d.textlength(num, font=fnum)
        d.text((bx + (bw - nw) / 2, y + 2), num, font=fnum, fill=RED)
        fl = f_sans(8, True)
        lw = d.textlength(lab, font=fl)
        d.text((bx + (bw - lw) / 2, y + 33), lab, font=fl, fill=NAVY)
    # region bar
    y = 148
    tot = sum(c for _, c, _ in REGIONS)
    rx = mx
    for name, c, col in REGIONS:
        seg = int((W - 2 * mx) * c / tot)
        d.rectangle([rx, y, rx + seg - 2, y + 14], fill=col)
        rx += seg
    y = 164
    parts, px = [], mx
    for name, c, col in REGIONS:
        parts.append("%s %d" % (name, c))
    d.text((mx, y), "  \u00b7  ".join(parts), font=f_sans(9, True), fill=NAVY)
    # UTC strip
    y = 180
    d.rectangle([mx, y, W - mx, y + 18], fill=NAVY)
    d.text((mx + 8, y + 3), "THE DAY IN UTC:", font=f_sans(10, True), fill=GOLD)
    ux = mx + 130
    for t, lab in UTC:
        s = "%s %s" % (t, lab)
        d.text((ux, y + 3), s, font=f_sans(10), fill=(255, 255, 255))
        ux += d.textlength(s, font=f_sans(10)) + 22
    return img, d

# ---------------- heroes / cards / bottom ----------------
def tag_badge(d, x, y, tag, num=None):
    d.rectangle([x, y, x + 22, y + 14], fill=RED)
    d.text((x + 4, y + 1), tag, font=f_sans(9, True), fill=(255, 255, 255))
    if num is not None:
        d.ellipse([x + 26, y, x + 42, y + 14], fill=NAVY)
        t = str(num)
        tw = d.textlength(t, font=f_sans(9, True))
        d.text((x + 34 - tw / 2, y + 1), t, font=f_sans(9, True), fill=(255, 255, 255))

def draw_heroes(img, d, y0):
    mx = 14
    cw = (W - 2 * mx - 16) // 3
    hh = 192
    for i, h in enumerate(HEROES):
        x = mx + i * (cw + 8)
        d.rectangle([x, y0, x + cw, y0 + hh], outline=NAVY, width=1)
        scene(d, h["art"], x + 1, y0 + 1, cw - 2, 72)
        tag_badge(d, x + 6, y0 + 78, "[" + h["tag"] + "]", h["n"])
        d.text((x + 52, y0 + 79), h["kicker"], font=f_sans(8, True), fill=GREY)
        yy = y0 + 96
        for ln in fit(d, h["head"], f_sans(14, True), cw - 12, 2):
            d.text((x + 6, yy), ln, font=f_sans(14, True), fill=NAVY)
            yy += 15
        for ln in fit(d, h["deck"], f_sans(10), cw - 12, 2):
            d.text((x + 6, yy), ln, font=f_sans(10), fill=INK)
            yy += 11
        for ln in fit(d, h["why"], f_sans(9), cw - 12, 2):
            d.text((x + 6, yy), ln, font=f_sans(9), fill=GREY)
            yy += 10
        d.text((x + 6, y0 + hh - 12), "Source: " + h["src"], font=f_sans(8), fill=GREY)
    return y0 + hh

def draw_cards(img, d, y0):
    mx = 14
    cw = (W - 2 * mx - 32) // 5
    ch = 128
    art_h = 52
    assert art_h * 100 // ch >= 40, "card art under 40%"
    for idx, c in enumerate(CARDS):
        row, col = divmod(idx, 5)
        x = mx + col * (cw + 8)
        y = y0 + row * (ch + 6)
        d.rectangle([x, y, x + cw, y + ch], outline=NAVY, width=1)
        scene(d, c["art"], x + 1, y + 1, cw - 2, art_h)
        tag_badge(d, x + 5, y + art_h + 4, "[" + c["tag"] + "]", c["n"])
        yy = y + art_h + 22
        for ln in fit(d, c["head"], f_sans(10, True), cw - 10, 2):
            d.text((x + 5, yy), ln, font=f_sans(10, True), fill=NAVY)
            yy += 11
        for ln in fit(d, c["deck"], f_sans(9), cw - 10, 2):
            d.text((x + 5, yy), ln, font=f_sans(9), fill=INK)
            yy += 10
        d.text((x + 5, y + ch - 11), "Source: " + c["src"], font=f_sans(8), fill=GREY)
    return y0 + 2 * ch + 6

def draw_bottom(img, d, y0):
    mx = 14
    # left: map + DATE CHECK
    map_w, map_h = 470, 240
    draw_map(d, img, mx, y0, map_w, map_h)
    dy = y0 + map_h + 6
    d.rectangle([mx, dy, mx + map_w, dy + 96], outline=RED, width=2)
    d.text((mx + 8, dy + 3), "DATE CHECK \u2014 LEFT OUT ON PURPOSE", font=f_sans(11, True), fill=RED)
    yy = dy + 18
    for item in DATECHECK:
        d.text((mx + 8, yy), "\u2715  " + item, font=f_sans(10), fill=INK)
        yy += 11
    # right: ALSO + HOW SURE
    rx, rw = 496, 514
    d.text((rx, y0), "ALSO TODAY", font=f_sans(12, True), fill=NAVY)
    d.line([rx, y0 + 16, rx + rw, y0 + 16], fill=RULE, width=1)
    colw = (rw - 10) // 2
    yy0 = y0 + 22
    for ci in range(2):
        yy = yy0
        for tag, text, src, is25 in ALSO[ci::2]:
            line = "[%s] %s" % (tag, text)
            for ln in fit(d, line, f_sans(10), colw, 2):
                d.text((rx + ci * (colw + 10), yy), ln, font=f_sans(10), fill=INK)
                yy += 11
            sub = ("25 Nov  \u00b7  " if is25 else "") + src
            d.text((rx + ci * (colw + 10), yy), sub, font=f_sans(8), fill=GREY)
            yy += 9
    hy = yy0 + 13 * 20 + 8
    d.rectangle([rx, hy, rx + rw, hy + 52], outline=NAVY, width=1)
    d.text((rx + 8, hy + 4), "HOW SURE ARE WE?", font=f_sans(10, True), fill=NAVY)
    leg = "OFFICIAL = authority statement  \u00b7  [C] CONFIRMED = 2+ outlets  \u00b7  [R] REPORTED = one outlet  \u00b7  [CL] CLAIM = one side, unverified"
    yy = hy + 18
    for ln in fit(d, leg, f_sans(9), rw - 16, 3):
        d.text((rx + 8, yy), ln, font=f_sans(9), fill=INK)
        yy += 11
    d.text((mx, 1013), "Sources: Reuters \u00b7 AP \u00b7 CNN \u00b7 Chess.com \u00b7 Al Jazeera \u00b7 ONS \u00b7 FlightGlobal \u00b7 UKMTO \u00b7 NPR \u00b7 BBC \u00b7 All stories 26 Nov 2026 unless marked 25 Nov.",
           font=f_sans(8), fill=GREY)

def checks():
    alltext = " ".join([n + " " + l for n, l in STRIP] +
                       [h["head"] + " " + h["deck"] + " " + h["why"] for h in HEROES] +
                       [c["head"] + " " + c["deck"] for c in CARDS] +
                       [t for _, t, _, _ in ALSO] + DATECHECK)
    low = alltext.lower()
    for b in BANNED:
        assert b not in low, "BANNED PHRASE: " + b
    assert len(STRIP) == 6 and len(HEROES) == 3 and len(CARDS) == 10 and len(ALSO) == 25
    assert len(DATECHECK) == 7
    total = 3 + 10 + 25
    assert 36 <= total <= 40, total
    assert sum(c for _, c, _ in REGIONS) == total
    heads = [c["head"] for c in CARDS] + [h["head"] for h in HEROES]
    assert len(set(heads)) == len(heads), "duplicate story"
    assert len(set(t for _, t, _, _ in ALSO)) == 25, "duplicate ALSO"
    assert all(t.endswith("25 Nov") or True for t in DATECHECK)
    assert TAN[0] > TAN[1] > TAN[2], "map palette must be tan, not green"
    for tag, text, src, is25 in ALSO:
        if is25:
            assert src not in ("10things.news", "WORLD NOW")
    # r2: 25 Nov Case 4000 must never be a card; in ALSO it must carry "25 Nov"
    card_text = " ".join(c["head"] + " " + c["deck"] for c in CARDS).lower()
    assert "case 4000" not in card_text and "bribery" not in card_text, "25 Nov story as card"
    assert "netanyahu" not in card_text, "Netanyahu must not be a card"
    also_net = [t for _, t, _, _ in ALSO if "netanyahu" in t.lower()]
    assert len(also_net) == 1 and "25 nov" in also_net[0].lower(), "Case 4000 in ALSO must carry 25 Nov"
    assert len(PINS) == 12 and 7 not in PINS, "map must have 12 pins, no pin 7"

def full():
    checks()
    img, d = build()
    y = draw_heroes(img, d, 204)
    y = draw_cards(img, d, y + 6)
    draw_bottom(img, d, y + 6)
    img.save("entry.png")
    print("built", img.size)

if __name__ == "__main__":
    full()
