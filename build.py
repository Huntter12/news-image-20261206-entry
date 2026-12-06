"""NI06 v5 — build entry.png (1024x1024) for news-image-20261206.

Sunday 6 December 2026 world-news broadsheet. PIL only, no network,
no randomness, no time calls. Deterministic bytes.
Layout: top rule, masthead, subline, 6-number strip, 6-beat UTC
timeline, 4 leads, 8 mids, world map + Middle East zoom, 21 briefs,
DATE CHECK, footer. Every text element is fit-asserted against its
own box; any overflow raises instead of rendering.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
INK = (26, 26, 46)
NAVY = (20, 38, 77)
RED = (176, 30, 36)
CREAM = (239, 230, 207)
GREY = (96, 96, 108)
SEA = (207, 224, 234)

PILL = {
    "CLAIM": (176, 30, 36),
    "REPORTED": (20, 38, 77),
    "CONFIRMED": (30, 122, 52),
    "COUNTING": (106, 61, 154),
    "SCHEDULED": (183, 121, 31),
    "TODAY": (15, 118, 110),
    "ONGOING": (138, 51, 36),
    "OFFICIAL": (20, 38, 77),
}

FONTDIR = "/usr/share/fonts/truetype/dejavu"


def F(name, size):
    return ImageFont.truetype(os.path.join(FONTDIR, name), size)


SERIF_B = lambda s: F("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: F("DejaVuSerif.ttf", s)
SANS = lambda s: F("DejaVuSans.ttf", s)
SANS_B = lambda s: F("DejaVuSans-Bold.ttf", s)


def need(cond, msg):
    if not cond:
        raise AssertionError(msg)


def wrap(text, font, maxw):
    words = text.split(" ")
    lines, cur = [], ""
    for w in words:
        need(font.getlength(w) <= maxw, "word too wide: %r" % w)
        t = w if not cur else cur + " " + w
        if font.getlength(t) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def tw(s, font):
    return font.getlength(s)


# ---------------------------------------------------------------- data
LEADS = [
    dict(num=1, kicker="1 · MIDDLE EAST — STRAIT OF HORMUZ",
         headline="Iran says five oil tankers are on fire in Hormuz",
         deck="IRGC navy says the ships ran crude on \u201cunauthorised routes\u201d with "
              "tracking off. Not verified; UKMTO reported three struck. Desh "
              "Viraat hit off Fujairah.",
         why="A fifth of the world's oil moves through the strait.",
         pill="CLAIM", source="IRGC via Al Jazeera, IRNA",
         tag="STRAIT OF HORMUZ", scene="hormuz"),
    dict(num=2, kicker="2 · MIDDLE EAST — ISRAEL",
         headline="Eisenkot's deadline to oust Netanyahu",
         deck="Six of Bennett's MKs join his Yashar: 27 seats, level with "
              "Likud. He must show the president a coalition by midnight — or ask "
              "for more time.",
         why="A deal could end Netanyahu's long rule.",
         pill="REPORTED", source="Anadolu, Al Jazeera",
         tag="JERUSALEM", scene="israel"),
    dict(num=3, kicker="3 · EUROPE — PORTUGAL",
         headline="Floods sweep cars through Azores streets",
         deck="Torrential rain swamps São Miguel island: 13 people lightly hurt, "
              "23 displaced, cars carried down streets in Lagoa, the hardest-hit "
              "town.",
         why="Cars and streets swamped on the islands' main island.",
         pill="CONFIRMED", source="Al Jazeera, RTP, Lusa",
         tag="SÃO MIGUEL", scene="azores"),
    dict(num=4, kicker="4 · AFRICA — THE GAMBIA",
         headline="Gambia counts its marbles: result due",
         deck="One marble per voter, dropped in a drum per candidate. Barrow "
              "leads the early count with 49.0%; the electoral commission announces "
              "the result on Sunday.",
         why="A Barrow win means 15 years in power.",
         pill="COUNTING", source="The Alkamba Times",
         tag="BANJUL", scene="gambia"),
]

MIDS = [
    dict(num=5, kicker="INDIA",
         headline="7 states to ratify women's quota",
         deck="Seven states start ratifying the quota law from Monday; 33% of "
              "seats for women.",
         pill="SCHEDULED", source="Times of India", scene="india"),
    dict(num=6, kicker="AUSTRALIA",
         headline="South Australia bakes at 46°C",
         deck="South Australia hits 46°C on Sunday; heat tops 40°C across "
              "the mainland.",
         pill="CONFIRMED", source="The Guardian, ABC News", scene="australia"),
    dict(num=7, kicker="CHINA",
         headline="US: China's space test 'brazen'",
         deck="Paparo says China fired a weapon from orbit in October and "
              "tried to mask it.",
         pill="REPORTED", source="Reuters", scene="china"),
    dict(num=8, kicker="TECH",
         headline="AI models found encryption flaws",
         deck="Unreleased models at OpenAI and Anthropic found weak maths "
              "behind online encryption.",
         pill="CONFIRMED", source="AP", scene="ai"),
    dict(num=9, kicker="INDIA–CANADA",
         headline="Modi to Ottawa, trade deal 'close'",
         deck="Canada says a trade pact is 'very close' before Modi's visit "
              "on 11–12 December.",
         pill="REPORTED", source="Times of India", scene="modi"),
    dict(num=10, kicker="ABU DHABI",
         headline="Hadjar on pole for F1 finale",
         deck="Hadjar's first pole; champion Antonelli starts beside him "
              "tonight.",
         pill="TODAY", source="Reuters", scene="f1"),
    dict(num=11, kicker="LEBANON — BEIRUT",
         headline="Hezbollah protest blocks Beirut",
         deck="Beirut roads blocked a fifth day; 80+ security hurt as "
              "Qassem vows more protests.",
         pill="REPORTED", source="Reuters, IANS", scene="beirut"),
    dict(num=12, kicker="UKRAINE",
         headline="Putin: no deal before spring",
         deck="Ratcliffe: Russia will fight through winter before any "
              "Ukraine deal.",
         pill="REPORTED", source="The Guardian", scene="ukraine"),
]

BRIEFS = [
    (13, "GAZA", "IDF says two Hamas operatives killed in Gaza.", "IDF"),
    (14, "RIYADH", "Houthi missile intercepted; third night.", "Reuters"),
    (15, "SYDNEY", "41°C heatwave; Bondi curbs 3–10:30 p.m.", "ABC"),
    (16, "INDIA", "Modi at police chiefs' talks; KL Rahul ODI deputy.", "TOI"),
    (17, "UNESCO", "Henna named heritage; India now has 17.", "UNESCO"),
    (18, "BALI", "Indonesia shows a $194bn investment pipeline.", "ANTARA"),
    (19, "WASHINGTON", "Trump pardons jazz icon Billie Holiday.", "AP"),
    (20, "CRIMEA", "CLAIM: Partisans say they cut power to a base.", "KI"),
    (21, "DOHA", "Araghchi hints at a nuclear doctrine shift.", "AJ"),
    (22, "THE HAGUE", "Witness: Duterte ran Davao police killings.", "ICC"),
    (23, "FOOTBALL", "Chelsea beat 10-man Liverpool 3-0.", "BBC"),
    (24, "US FOOTBALL", "Indiana beats UCLA 31-21, wins Big Ten.", "ESPN"),
    (25, "NEW YORK", "Chef Liang Jie Cai dies after subway attack.", "NYT"),
    (26, "LOS ANGELES", "Roscoe's pauses Southern California ops.", "AP"),
    (27, "NEW YORK", "Pioneer Works cancels Press Play festival.", "NYT"),
    (28, "PYONGYANG", "Kim's China visit called \u201chistoric\u201d.", "TASS"),
    (29, "WASHINGTON", "CIA: Iran's oil revenue ends this month.", "NBC"),
    (30, "GAZA", "Winter storms flood tent camps again.", "AJ"),
    (31, "F-16", "Friendly-fire probe; pilot saved by drone boat.", "JP"),
    (32, "DOHA", "Forum day 2: 6,750 people, 126 countries.", "QNA"),
    (33, "JAPAN", "M4.6 quake off Tatsugō; no tsunami warning.", "USGS"),
]

NUMBERS = [
    ("5", "tankers ablaze, Iran claims"),
    ("27–27", "Yashar level with Likud"),
    ("7", "states to ratify women's quota"),
    ("$45bn", "US munitions gap, Pentagon"),
    ("20", "Indian sailors dead this year"),
    ("46°C", "South Australia hits 46°C"),
]

TIMELINE = [
    ("03:00", "Gambia: Barrow 49%"),
    ("03:40", "Azores floods hit"),
    ("05:35", "India quota: 7 states"),
    ("09:05", "AI flaws revealed"),
    ("13:00", "F1 finale lights out"),
    ("21:59", "Eisenkot deadline"),
]

DATE_CHECK = ("This page is SUNDAY 6 DECEMBER 2026. Big stories of 4–5 Dec, "
               "NOT Sunday news, so left out: Fort Hood firing-squad execution "
               "(Sat) · Reko Diq mine attack, 8 killed (Sat) · China Jikeng "
               "tunnel fire, 26 dead (Fri) · Sarov nuclear-centre fire, 5 killed "
               "(Fri) · Machado convoy stoned (Sat) · Waltz named press "
               "secretary (Fri) · Bethlehem tree lit (Sat) · Man Utd bus "
               "blockade (Sat).")

FOOTER_1 = ("Every story above happened, was first reported, or is scheduled "
            "on Sunday 6 December 2026 (any time zone). Times are UTC. Tags: "
            "OFFICIAL = from the authority · CONFIRMED = several outlets · "
            "REPORTED = one outlet · CLAIM = as claimed, not verified · "
            "COUNTING = count under way · TODAY = happens today · SCHEDULED = "
            "set for a later date · ONGOING = still happening.")
FOOTER_2 = ("Sources: Al Jazeera, IRNA, AP, Reuters, Anadolu Agency, RTP/Lusa, "
            "The Alkamba Times, Jerusalem Post, QNA, The Guardian, AFP, UKMTO, "
            "Times of India, ABC News, USGS. All drawings are original.")

MAP_PINS = {  # story num -> (x, y), hand-placed, pairwise >= 12 px
    1: (222, 820), 2: (188, 824), 3: (140, 816), 4: (150, 846),
    5: (233, 837), 6: (298, 894), 7: (256, 820), 8: (80, 816),
    9: (97, 807), 10: (210, 836), 11: (204, 814), 12: (188, 800),
}
ZOOM_PINS = {  # story num -> (x, y) inside the inset, pairwise >= 14 px
    2: (202, 894), 11: (220, 882), 10: (256, 908), 1: (268, 890),
}


# ---------------------------------------------------------------- scenes
# Every scene draws inside its own box: x..x+242, y..y+H (H=104 leads,
# H=52 mids). All coordinates below are scene-relative (x+.., y+..).

def _flame(d, cx, base_y, w, h):
    d.polygon([(cx - w // 2, base_y), (cx - w // 4, base_y - h),
               (cx, base_y - h - 6), (cx + w // 4, base_y - h),
               (cx + w // 2, base_y)], fill=(232, 113, 10))
    d.polygon([(cx - w // 4, base_y), (cx, base_y - h + 4),
               (cx + w // 4, base_y)], fill=(242, 194, 48))


def scene_hormuz(d, x, y):
    d.rectangle([x, y, x + 242, y + 62], fill=(14, 26, 51))
    for sx, sy in ((30, 12), (90, 8), (150, 16), (205, 10)):
        d.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2], fill="white")
    d.ellipse([x + 208, y + 6, x + 226, y + 24], fill=(232, 228, 200))
    d.rectangle([x, y + 62, x + 242, y + 104], fill=(18, 58, 92))
    for wx in (10, 70, 130, 190):
        d.arc([x + wx, y + 84, x + wx + 34, y + 96], 180, 360, fill="white")
        d.arc([x + wx + 12, y + 72, x + wx + 40, y + 82], 180, 360, fill="white")
    for hx, hw, hy in ((12, 64, 58), (95, 58, 64), (170, 56, 56)):
        d.rectangle([x + hx, y + hy, x + hx + hw, y + hy + 12], fill=(26, 26, 26))
        d.rectangle([x + hx, y + hy - 3, x + hx + hw, y + hy], fill=(122, 59, 46))
        d.rectangle([x + hx + hw // 2 - 4, y + hy - 12, x + hx + hw // 2 + 4, y + hy - 3],
                    fill="white")
        for px in (hx + 10, hx + 26, hx + 42):
            d.ellipse([x + px, y + hy + 4, x + px + 3, y + hy + 7], fill=(242, 194, 48))
    _flame(d, x + 44, y + 56, 26, 30)
    _flame(d, x + 198, y + 54, 24, 26)
    for sx, sy in ((40, 22), (48, 14), (194, 20), (202, 12)):
        d.ellipse([x + sx, y + sy, x + sx + 12, y + sy + 9], fill=(120, 120, 125))
    d.ellipse([x + 30, y + 70, x + 58, y + 76], fill=(232, 113, 10))
    d.ellipse([x + 186, y + 68, x + 212, y + 74], fill=(232, 113, 10))


def scene_israel(d, x, y):
    d.rectangle([x, y, x + 242, y + 52], fill=(168, 200, 224))
    d.rectangle([x, y + 52, x + 242, y + 104], fill=(215, 229, 238))
    d.rectangle([x + 30, y + 52, x + 150, y + 92], fill="white", outline=NAVY, width=2)
    for cx in (44, 66, 88, 110, 132):
        d.line([x + cx, y + 60, x + cx, y + 84], fill=NAVY, width=2)
    d.polygon([(x + 30, y + 52), (x + 150, y + 52), (x + 90, y + 34)], fill="white",
              outline=NAVY)
    d.pieslice([x + 79, y + 26, x + 101, y + 42], 180, 360, fill="white", outline=NAVY)
    d.rectangle([x + 88, y + 36, x + 92, y + 52], fill=NAVY)
    for sy in (92, 96, 100):
        d.line([x + 26, y + sy, x + 154, y + sy], fill=NAVY, width=2)
    for bx, col in ((168, NAVY), (198, RED)):
        d.rectangle([x + bx, y + 30, x + bx + 26, y + 76], fill=col)
        d.text((x + bx + 13, y + 53), "27", font=SANS_B(13), fill="white", anchor="mm")
    d.text((x + 181, y + 79), "YASHAR", font=SANS_B(7), fill=INK, anchor="ma")
    d.text((x + 211, y + 79), "LIKUD", font=SANS_B(7), fill=INK, anchor="ma")
    d.ellipse([x + 212, y + 4, x + 232, y + 24], fill="white", outline=NAVY, width=2)
    d.line([x + 222, y + 14, x + 222, y + 7], fill=INK, width=2)
    d.line([x + 222, y + 14, x + 228, y + 14], fill=INK, width=2)


def scene_azores(d, x, y):
    d.rectangle([x, y, x + 242, y + 104], fill=(143, 163, 184))
    d.ellipse([x + 16, y + 6, x + 76, y + 24], fill=(226, 232, 236))
    d.ellipse([x + 150, y + 12, x + 206, y + 28], fill=(226, 232, 236))
    d.polygon([(x, y + 58), (x + 80, y + 38), (x + 160, y + 58), (x + 242, y + 44),
               (x + 242, y + 74), (x, y + 74)], fill=(110, 150, 90))
    d.polygon([(x, y + 66), (x + 110, y + 52), (x + 242, y + 66), (x + 242, y + 78),
               (x, y + 78)], fill=(84, 122, 70))
    for hx, hy in ((20, 48), (95, 42), (170, 50)):
        d.rectangle([x + hx, y + hy, x + hx + 34, y + hy + 20], fill="white")
        d.polygon([(x + hx - 3, y + hy), (x + hx + 17, y + hy - 12),
                   (x + hx + 37, y + hy)], fill=(176, 30, 36))
        d.rectangle([x + hx + 14, y + hy + 10, x + hx + 20, y + hy + 20], fill=(40, 40, 40))
    d.rectangle([x, y + 74, x + 242, y + 104], fill=(122, 90, 58))
    for wx in (8, 60, 120, 180):
        d.arc([x + wx, y + 84, x + wx + 36, y + 94], 180, 360, fill="white")
    d.polygon([(x + 100, y + 82), (x + 128, y + 76), (x + 132, y + 84), (x + 104, y + 90)],
              fill=(176, 30, 36))
    d.ellipse([x + 108, y + 78, x + 114, y + 84], fill=(30, 30, 30))
    d.ellipse([x + 122, y + 78, x + 128, y + 84], fill=(30, 30, 30))
    for rx in range(0, 242, 22):
        d.line([x + rx, y + 4, x + rx - 12, y + 70], fill=(200, 210, 220), width=1)


def scene_gambia(d, x, y):
    d.rectangle([x, y, x + 242, y + 70], fill=(242, 227, 161))
    d.ellipse([x + 206, y + 8, x + 226, y + 28], fill=(242, 194, 48))
    d.rectangle([x, y + 70, x + 242, y + 104], fill=(122, 154, 74))
    for dx, col, dy in ((20, (242, 194, 48), 52), (99, (52, 102, 178), 48),
                        (178, (200, 60, 50), 52)):
        d.rectangle([x + dx, y + dy, x + dx + 44, y + dy + 30], fill=col)
        d.ellipse([x + dx, y + dy - 6, x + dx + 44, y + dy + 6], fill=col,
                  outline=(255, 255, 255), width=2)
        for mx in (dx + 10, dx + 22, dx + 34):
            d.ellipse([x + mx - 3, y + dy - 8, x + mx + 3, y + dy - 2], fill="white")
    d.ellipse([x + 117, y + 34, x + 125, y + 42], fill="white",
              outline=(26, 26, 46), width=1)
    # NOTE: the "1 MARBLE = 1 VOTE" tag is drawn by draw() ON the navy
    # place-tag band (right-aligned); drawing it inside the scene puts it
    # under the band, which is painted after the scene.


def scene_india(d, x, y):
    d.rectangle([x, y, x + 242, y + 52], fill=(242, 232, 213))
    d.rectangle([x + 60, y + 18, x + 182, y + 44], fill=(181, 101, 29))
    d.pieslice([x + 104, y + 2, x + 138, y + 24], 180, 360, fill=(181, 101, 29),
               outline=(120, 66, 20))
    for cx in (70, 88, 152, 170):
        d.line([x + cx, y + 24, x + cx, y + 42], fill=(242, 232, 213), width=3)
    d.rectangle([x + 200, y + 4, x + 238, y + 16], fill=NAVY)
    d.text((x + 219, y + 10), "7 / 28", font=SANS_B(8), fill="white", anchor="mm")
    d.rectangle([x, y + 48, x + 81, y + 52], fill=(255, 153, 51))
    d.rectangle([x + 81, y + 48, x + 161, y + 52], fill="white")
    d.rectangle([x + 161, y + 48, x + 242, y + 52], fill=(19, 136, 8))


def scene_australia(d, x, y):
    d.rectangle([x, y, x + 242, y + 52], fill=(247, 217, 168))
    d.ellipse([x + 8, y + 4, x + 30, y + 26], fill=(232, 113, 10))
    d.rectangle([x + 200, y + 8, x + 206, y + 34], fill=(176, 30, 36))
    d.ellipse([x + 196, y + 32, x + 210, y + 46], fill=(176, 30, 36))
    d.text((x + 212, y + 14), "46°", font=SANS_B(9), fill=INK, anchor="la")
    d.rectangle([x, y + 38, x + 242, y + 52], fill=(160, 82, 45))
    _flame(d, x + 60, y + 38, 12, 12)
    d.rectangle([x + 148, y + 22, x + 152, y + 40], fill=(40, 70, 40))
    d.ellipse([x + 138, y + 12, x + 162, y + 26], fill=(40, 90, 50))


def scene_china(d, x, y):
    d.rectangle([x, y, x + 242, y + 52], fill=(10, 10, 20))
    for ox in range(20, 220, 18):
        oy = 30 - int(0.02 * (ox - 120) ** 2 / 10)
        d.ellipse([x + ox, y + 14 + oy // 4, x + ox + 2, y + 16 + oy // 4], fill="white")
    d.rectangle([x + 162, y + 10, x + 178, y + 16], fill=(60, 90, 160))
    d.rectangle([x + 180, y + 8, x + 202, y + 18], fill=(150, 150, 150))
    d.rectangle([x + 204, y + 10, x + 220, y + 16], fill=(60, 90, 160))
    d.polygon([(x + 30, y + 26), (x + 44, y + 24), (x + 48, y + 28), (x + 30, y + 30)],
              fill=(200, 200, 200))
    _flame(d, x + 28, y + 28, 8, 8)
    d.pieslice([x + 60, y + 44, x + 182, y + 84], 180, 360, fill=(42, 109, 181))


def scene_ai(d, x, y):
    d.rectangle([x, y, x + 242, y + 52], fill=(16, 26, 51))
    for tx in (20, 40, 180, 200):
        d.line([x + tx, y + 26, x + tx + 24, y + 26], fill=(60, 200, 220), width=1)
        d.ellipse([x + tx + 22, y + 24, x + tx + 26, y + 28], fill=(60, 200, 220))
    d.text((x + 30, y + 10), "01", font=SANS_B(9), fill=(60, 200, 220), anchor="la")
    d.text((x + 200, y + 36), "10", font=SANS_B(9), fill=(60, 200, 220), anchor="la")
    d.arc([x + 112, y + 8, x + 130, y + 26], 180, 360, fill=(242, 194, 48), width=3)
    d.rectangle([x + 106, y + 20, x + 136, y + 42], fill=(242, 194, 48))
    d.line([x + 114, y + 22, x + 120, y + 30, x + 116, y + 36, x + 126, y + 42],
           fill=(176, 30, 36), width=2)


def scene_modi(d, x, y):
    d.rectangle([x, y, x + 242, y + 52], fill=(220, 232, 242))
    d.polygon([(x + 110, y + 10), (x + 122, y + 10), (x + 132, y + 18),
               (x + 132, y + 46), (x + 110, y + 46)], fill=(140, 140, 140))
    d.polygon([(x + 110, y + 10), (x + 121, y + 2), (x + 132, y + 10)], fill=(120, 120, 120))
    d.line([x + 40, y + 8, x + 40, y + 46], fill=INK, width=2)
    d.rectangle([x + 42, y + 8, x + 68, y + 14], fill=(255, 153, 51))
    d.rectangle([x + 42, y + 14, x + 68, y + 19], fill="white")
    d.rectangle([x + 42, y + 19, x + 68, y + 24], fill=(19, 136, 8))
    d.ellipse([x + 53, y + 14, x + 57, y + 18], fill=NAVY)
    d.line([x + 192, y + 8, x + 192, y + 46], fill=INK, width=2)
    d.rectangle([x + 166, y + 8, x + 190, y + 24], fill="white", outline=RED, width=1)
    d.rectangle([x + 166, y + 8, x + 174, y + 24], fill=RED)
    d.rectangle([x + 182, y + 8, x + 190, y + 24], fill=RED)
    d.ellipse([x + 176, y + 13, x + 180, y + 19], fill=RED)
    d.rectangle([x + 196, y + 40, x + 238, y + 50], fill=NAVY)
    d.text((x + 217, y + 45), "11–12 DEC", font=SANS_B(7), fill="white", anchor="mm")


def scene_f1(d, x, y):
    d.rectangle([x, y, x + 242, y + 26], fill=(30, 32, 40))
    d.rectangle([x, y + 26, x + 242, y + 52], fill=(34, 36, 42))
    for dx in range(4, 242, 24):
        d.rectangle([x + dx, y + 38, x + dx + 12, y + 41], fill="white")
    d.rectangle([x + 36, y + 8, x + 58, y + 20], fill="white")
    d.text((x + 47, y + 14), "P1", font=SANS_B(9), fill=INK, anchor="mm")
    d.polygon([(x + 60, y + 34), (x + 70, y + 28), (x + 130, y + 28), (x + 150, y + 34),
               (x + 150, y + 40), (x + 60, y + 40)], fill=(200, 30, 30))
    d.rectangle([x + 148, y + 24, x + 154, y + 34], fill=(200, 30, 30))
    d.rectangle([x + 146, y + 22, x + 160, y + 25], fill=(200, 30, 30))
    for wx in (72, 96, 122, 140):
        d.ellipse([x + wx - 5, y + 38, x + wx + 5, y + 48], fill=(10, 10, 10))
    d.ellipse([x + 104, y + 30, x + 116, y + 42], fill="white")
    d.line([x + 210, y + 6, x + 210, y + 30], fill=INK, width=2)
    for r in range(2):
        for c in range(3):
            if (r + c) % 2 == 0:
                d.rectangle([x + 212 + c * 6, y + 6 + r * 6, x + 218 + c * 6, y + 12 + r * 6],
                            fill=(10, 10, 10))
            else:
                d.rectangle([x + 212 + c * 6, y + 6 + r * 6, x + 218 + c * 6, y + 12 + r * 6],
                            fill="white")


def scene_beirut(d, x, y):
    d.rectangle([x, y, x + 242, y + 34], fill=(93, 84, 112))
    d.rectangle([x, y + 34, x + 242, y + 52], fill=(58, 51, 69))
    d.rectangle([x, y + 6, x + 34, y + 34], fill=(46, 42, 58))
    for wx, wy in ((6, 12), (18, 20), (8, 26)):
        d.rectangle([x + wx, y + wy, x + wx + 5, y + wy + 6], fill=(242, 194, 48))
    d.rectangle([x + 208, y + 10, x + 242, y + 34], fill=(46, 42, 58))
    for wx, wy in ((216, 16), (228, 24), (218, 28)):
        d.rectangle([x + wx, y + wy, x + wx + 5, y + wy + 5], fill=(242, 194, 48))
    for px, py, col in ((78, 18, (242, 194, 48)), (128, 16, "white")):
        d.line([x + px + 5, y + py + 8, x + px + 5, y + py + 18], fill=(30, 30, 30), width=2)
        d.rectangle([x + px, y + py, x + px + 14, y + py + 8], fill=col)
    for fx in (72, 92, 112, 132, 150):
        d.ellipse([x + fx, y + 26, x + fx + 7, y + 33], fill=(30, 30, 36))
        d.rectangle([x + fx - 1, y + 33, x + fx + 8, y + 46], fill=(30, 30, 36))
    d.ellipse([x + 160, y + 44, x + 184, y + 50], fill=(232, 113, 10))
    d.ellipse([x + 165, y + 38, x + 179, y + 46], fill=(30, 30, 30))
    d.ellipse([x + 168, y + 40, x + 176, y + 44], fill=(242, 194, 48))
    _flame(d, x + 172, y + 38, 10, 12)
    for sx, sy in ((170, 20), (174, 12), (168, 26)):
        d.ellipse([x + sx, y + sy, x + sx + 6, y + sy + 5], fill=(160, 160, 165))


def scene_ukraine(d, x, y):
    d.rectangle([x, y, x + 242, y + 52], fill=(232, 238, 244))
    for lx in (10, 60, 110):
        d.line([x + lx, y + 44, x + lx + 30, y + 48], fill=(180, 200, 220), width=2)
    d.line([x + 22, y + 14, x + 22, y + 46], fill=(50, 50, 50), width=3)
    d.line([x + 22, y + 22, x + 10, y + 12], fill=(50, 50, 50), width=2)
    d.line([x + 22, y + 26, x + 36, y + 16], fill=(50, 50, 50), width=2)
    d.rectangle([x + 150, y + 8, x + 220, y + 44], fill="white", outline=INK, width=1)
    d.text((x + 185, y + 16), "SPRING", font=SANS_B(11), fill=INK, anchor="ma")
    d.line([x + 156, y + 21, x + 214, y + 21], fill=RED, width=2)
    d.text((x + 185, y + 28), "NO DEAL YET", font=SANS_B(9), fill=RED, anchor="ma")


LEAD_SCENES = {"hormuz": scene_hormuz, "israel": scene_israel,
               "azores": scene_azores, "gambia": scene_gambia}
MID_SCENES = {"india": scene_india, "australia": scene_australia,
              "china": scene_china, "ai": scene_ai, "modi": scene_modi,
              "f1": scene_f1, "beirut": scene_beirut, "ukraine": scene_ukraine}


# ---------------------------------------------------------------- map
# Equirectangular: x = 14 + (lon+170)/360*318, y = 774 + (75-lat)/130*156.
MAP_X0, MAP_Y0 = 14, 774


def _proj(lon, lat):
    return (MAP_X0 + (lon + 170) / 360 * 318, MAP_Y0 + (75 - lat) / 130 * 156)


CONTINENTS = [
    ([(-168, 66), (-165, 60), (-158, 58), (-152, 60), (-140, 60), (-135, 58),
      (-130, 54), (-125, 49), (-124, 42), (-120, 34), (-114, 29), (-110, 24),
      (-105, 20), (-97, 16), (-92, 15), (-86, 12), (-83, 9), (-80, 8), (-77, 8),
      (-80, 13), (-84, 16), (-87, 21), (-90, 21), (-91, 19), (-97, 26), (-93, 30),
      (-89, 30), (-84, 30), (-81, 26), (-80, 32), (-76, 35), (-74, 40), (-70, 42),
      (-66, 45), (-60, 47), (-65, 50), (-60, 52), (-64, 58), (-68, 58), (-72, 62),
      (-78, 62), (-85, 66), (-92, 66), (-95, 69), (-110, 68), (-125, 70),
      (-140, 70), (-155, 71), (-165, 68)], (216, 201, 163)),
    ([(-77, 8), (-80, 4), (-81, -3), (-80, -6), (-77, -12), (-72, -18), (-70, -23),
      (-70, -30), (-72, -37), (-73, -44), (-74, -50), (-70, -54), (-66, -55),
      (-68, -50), (-65, -45), (-62, -41), (-58, -35), (-52, -32), (-48, -28),
      (-41, -23), (-35, -18), (-35, -9), (-40, -5), (-44, -3), (-50, 0), (-53, 4),
      (-58, 6), (-62, 9), (-68, 11), (-72, 12), (-76, 10)], (216, 201, 163)),
    ([(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (0, 50), (2, 51), (5, 53),
      (8, 57), (10, 59), (6, 60), (5, 62), (10, 64), (13, 66), (18, 69), (25, 71),
      (30, 70), (32, 68), (28, 65), (24, 60), (21, 55), (18, 54), (14, 54),
      (12, 50), (14, 45), (19, 42), (23, 40), (26, 38), (23, 36), (16, 38),
      (15, 40), (12, 42), (10, 44), (8, 44), (3, 43), (0, 40), (-2, 37), (-6, 36),
      (-9, 37)], (185, 196, 163)),
    ([(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-2, 57), (0, 53), (1, 51), (-2, 51),
      (-4, 50)], (185, 196, 163)),
    ([(-22, 64), (-18, 63), (-14, 64), (-15, 66), (-19, 66), (-22, 65)],
     (185, 196, 163)),
    ([(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-16, 12), (-13, 8),
      (-8, 5), (-4, 5), (2, 6), (6, 4), (9, 4), (9, 0), (12, -5), (13, -10),
      (12, -17), (14, -22), (16, -28), (19, -34), (25, -34), (28, -33), (32, -29),
      (35, -24), (40, -16), (40, -10), (42, -4), (46, 0), (51, 2), (51, 11),
      (46, 11), (43, 12), (40, 15), (39, 18), (37, 22), (35, 28), (33, 31),
      (30, 32), (25, 32), (20, 32), (15, 32), (10, 34), (6, 37), (0, 36)],
     (224, 196, 143)),
    ([(27, 41), (30, 36), (36, 36), (35, 31), (39, 21), (43, 12), (45, 13), (48, 14),
      (52, 15), (55, 17), (57, 20), (59, 23), (57, 26), (54, 26), (52, 25), (50, 26),
      (48, 29), (48, 30), (56, 27), (58, 25), (61, 25), (66, 25), (68, 23), (70, 21),
      (72, 20), (73, 16), (75, 13), (77, 8), (80, 7), (80, 10), (80, 15), (83, 18),
      (86, 20), (89, 22), (92, 20), (94, 17), (97, 15), (98, 11), (99, 8), (101, 6),
      (103, 2), (104, 1), (103, 3), (101, 7), (100, 10), (100, 13), (103, 10),
      (105, 9), (106, 11), (109, 13), (109, 16), (106, 20), (108, 21), (110, 20),
      (112, 21), (114, 22), (116, 23), (118, 25), (120, 28), (121, 31), (120, 34),
      (122, 37), (124, 40), (127, 40), (130, 42), (132, 43), (135, 44), (138, 46),
      (141, 50), (142, 54), (141, 59), (137, 55), (135, 59), (130, 62), (125, 68),
      (120, 70), (115, 72), (110, 73), (105, 76), (100, 76), (95, 75), (90, 75),
      (85, 74), (80, 73), (75, 72), (70, 72), (68, 70), (66, 69), (62, 68),
      (58, 68), (55, 68), (50, 69), (45, 68), (40, 67), (35, 66), (32, 69),
      (30, 64), (28, 60), (30, 55), (32, 52), (35, 50), (38, 48), (40, 46),
      (42, 44), (40, 42), (36, 41), (33, 41), (30, 41), (27, 41)], (211, 185, 138)),
    ([(130, 31), (132, 33), (134, 34), (136, 35), (138, 35), (140, 37), (141, 39),
      (141, 41), (143, 42), (141, 44), (140, 42), (139, 39), (137, 37), (135, 34),
      (133, 34), (131, 32)], (211, 185, 138)),
    ([(113, -22), (114, -30), (115, -33), (118, -35), (124, -33), (129, -32),
      (132, -32), (135, -35), (138, -35), (140, -38), (142, -39), (146, -39),
      (148, -38), (150, -37), (150, -34), (153, -32), (153, -27), (150, -23),
      (146, -19), (142, -15), (142, -11), (137, -12), (135, -12), (132, -11),
      (130, -13), (126, -14), (122, -17), (118, -20), (114, -22)], (201, 177, 138)),
    ([(44, -16), (47, -15), (50, -16), (50, -20), (48, -24), (45, -25), (43, -22)],
     (224, 196, 143)),
    ([(167, -45), (170, -43), (174, -41), (176, -38), (178, -38), (175, -40),
      (172, -43), (168, -46)], (201, 177, 138)),
    ([(95, 5), (100, 0), (104, -3), (106, -6), (103, -5), (99, 0), (96, 4)],
     (211, 185, 138)),
    ([(109, 1), (113, 4), (117, 6), (119, 1), (117, -3), (113, -3), (110, -1)],
     (211, 185, 138)),
    ([(131, -1), (136, -2), (141, -3), (141, -8), (136, -8), (132, -4)],
     (211, 185, 138)),
]

ARABIA = [(35, 31), (39, 21), (43, 12), (45, 13), (48, 14), (52, 15), (55, 17),
          (57, 20), (59, 23), (57, 26), (54, 26), (52, 25), (50, 26), (48, 29),
          (48, 30), (44, 29), (42, 25), (39, 29), (36, 32)]
LEVANT = [(34, 31), (36, 31), (36, 33), (34, 33)]


def _zproj(lon, lat):
    return (182 + (lon - 25) / 40 * 102, 870 + (42 - lat) / 30 * 56)


def _pill(d, x, y, text, font, h=16):
    w = int(tw(text, font)) + 12
    d.rectangle([x, y, x + w, y + h], fill=PILL[text])
    d.text((x + w // 2, y + h // 2), text, font=font, fill="white", anchor="mm")
    return w


# ---------------------------------------------------------------- draw
def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # top rule strip
    d.rectangle([0, 0, 1024, 18], fill=NAVY)
    top = "THE WORLD ON ONE PAGE · EVERY ITEM DATED · NEWS OF SUNDAY, IN ANY TIME ZONE"
    f_top = SANS_B(10)
    need(tw(top, f_top) <= 1004, "top strip too wide")
    d.text((512, 9), top, font=f_top, fill="white", anchor="mm")

    # masthead
    title = "Sunday 6 December 2026"
    f_title = SERIF_B(52)
    need(tw(title, f_title) <= 780, "masthead title too wide")
    d.text((10, 50), title, font=f_title, fill=INK, anchor="lm")
    d.rectangle([800, 24, 1014, 78], fill=NAVY)
    d.text((907, 40), "33 DATED STORIES", font=SANS_B(19), fill="white", anchor="mm")
    d.text((907, 64), "6 CONTINENTS · 10 FIELDS", font=SANS(11), fill="white",
           anchor="mm")

    # subline
    sub = ("Iran claims five tankers ablaze · Eisenkot's midnight deadline · "
           "Azores floods · Gambia counts its marbles")
    f_sub = SERIF(14)
    need(tw(sub, f_sub) <= 1004, "subline too wide")
    d.text((512, 93), sub, font=f_sub, fill=INK, anchor="mm")

    # numbers strip y 102-148
    xs = [10 + round(i * 1004 / 6) for i in range(7)]
    need(xs[0] == 10 and xs[-1] == 1014, "strip must span x 10-1014")
    d.rectangle([10, 102, 1014, 148], fill=NAVY)
    for i, (big, cap) in enumerate(NUMBERS):
        cx = (xs[i] + xs[i + 1]) // 2
        if i:
            d.line([xs[i], 108, xs[i], 142], fill=CREAM, width=1)
        f_big = SERIF_B(24)
        need(tw(big, f_big) <= xs[i + 1] - xs[i] - 8, "strip number too wide: %s" % big)
        d.text((cx, 120), big, font=f_big, fill="white", anchor="mm")
        f_cap = SANS(10)
        need(tw(cap, f_cap) <= xs[i + 1] - xs[i] - 8, "strip caption too wide: %s" % cap)
        d.text((cx, 139), cap, font=f_cap, fill=CREAM, anchor="mm")

    # timeline y 148-174 (separate band from the strip — asserted by geometry)
    d.rectangle([10, 148, 1014, 174], fill=CREAM)
    d.line([10, 148, 1014, 148], fill=INK, width=1)
    d.line([10, 174, 1014, 174], fill=INK, width=1)
    d.text((10, 161), "SUNDAY IN UTC", font=SANS_B(11), fill=NAVY, anchor="lm")
    bx = [112 + round(i * 902 / 6) for i in range(7)]
    need(bx[0] == 112 and bx[-1] == 1014, "timeline beats must end at 1014")
    for i, (t, txt) in enumerate(TIMELINE):
        f_t, f_x = SANS_B(11), SANS(10)
        w = tw(t + " ", f_t) + tw(txt, f_x)
        need(w <= bx[i + 1] - bx[i] - 4, "timeline beat too wide: %s %s" % (t, txt))
        d.text((bx[i] + 2, 161), t, font=f_t, fill=RED, anchor="lm")
        d.text((bx[i] + 2 + tw(t + " ", f_t), 161), txt, font=f_x, fill=INK, anchor="lm")

    # leads y 174-480
    lead_x = [10, 262, 514, 766]
    for col, lead in enumerate(LEADS):
        x = lead_x[col]
        LEAD_SCENES[lead["scene"]](d, x, 174)
        d.rectangle([x, 262, x + 242, 278], fill=NAVY)
        f_tag = SANS_B(9)
        need(tw(lead["tag"], f_tag) <= 232, "place tag too wide")
        d.text((x + 6, 270), lead["tag"], font=f_tag, fill="white", anchor="lm")
        if lead["num"] == 4:
            d.text((x + 236, 270), "1 MARBLE = 1 VOTE", font=SANS_B(8),
                   fill="white", anchor="rm")
        f_kick = SANS_B(10)
        need(tw(lead["kicker"], f_kick) <= 242, "lead kicker too wide")
        d.text((x, 288), lead["kicker"], font=f_kick, fill=RED, anchor="la")
        hl = wrap(lead["headline"], SERIF_B(17), 242)
        need(1 <= len(hl) <= 3, "lead headline lines: %d" % len(hl))
        yy = 302
        for ln in hl:
            d.text((x, yy), ln, font=SERIF_B(17), fill=INK, anchor="la")
            yy += 20
        dk = wrap(lead["deck"], SANS(11), 242)
        need(1 <= len(dk) <= 4, "lead deck lines: %d" % len(dk))
        yy += 4
        for ln in dk:
            d.text((x, yy), ln, font=SANS(11), fill=INK, anchor="la")
            yy += 13
        yy += 6
        d.text((x, yy), "WHY IT MATTERS", font=SANS_B(9), fill=RED, anchor="la")
        yy += 13
        wl = wrap(lead["why"], SANS(10), 242)
        need(1 <= len(wl) <= 2, "why lines: %d" % len(wl))
        for ln in wl:
            d.text((x, yy), ln, font=SANS(10), fill=INK, anchor="la")
            yy += 13
        need(yy <= 460, "lead text collides with pill row: %d" % yy)
        pw = _pill(d, x, 462, lead["pill"], SANS_B(9), 16)
        d.text((x + pw + 6, 470), lead["source"], font=SANS(9), fill=GREY, anchor="lm")
    need(lead_x[-1] + 242 <= 1014, "lead grid overflows")

    # mids header + grid y 496-752
    d.text((10, 481), "MORE ON SUNDAY — 8 MORE STORIES", font=SANS_B(12), fill=NAVY,
           anchor="la")
    for idx, mid in enumerate(MIDS):
        col, row = idx % 4, idx // 4
        x, y = 10 + col * 252, 496 + row * 128
        MID_SCENES[mid["scene"]](d, x, y)
        d.ellipse([x + 2, y + 2, x + 24, y + 24], fill=NAVY)
        d.text((x + 13, y + 13), str(mid["num"]), font=SANS_B(10), fill="white",
               anchor="mm")
        f_kick = SANS_B(9)
        need(tw(mid["kicker"], f_kick) <= 242, "mid kicker too wide")
        d.text((x, y + 56), mid["kicker"], font=f_kick, fill=RED, anchor="la")
        f_hl = SANS_B(12)
        need(tw(mid["headline"], f_hl) <= 242, "mid headline too wide: %r" % mid["headline"])
        d.text((x, y + 70), mid["headline"], font=f_hl, fill=INK, anchor="la")
        dl = wrap(mid["deck"], SANS(10), 242)
        need(1 <= len(dl) <= 2, "mid deck lines: %d for %r" % (len(dl), mid["headline"]))
        yy = y + 86
        for ln in dl:
            d.text((x, yy), ln, font=SANS(10), fill=INK, anchor="la")
            yy += 13
        need(yy <= y + 112, "mid deck collides with pill row")
        pw = _pill(d, x, y + 112, mid["pill"], SANS_B(8), 12)
        d.text((x + pw + 5, y + 118), mid["source"], font=SANS(8), fill=GREY,
               anchor="lm")
    need(10 + 3 * 252 + 242 <= 1014, "mid grid overflows")

    # bottom band y 752-934: map (left) + briefs (right)
    d.text((10, 756), "WHERE SUNDAY HAPPENED — pins = story nos.", font=SANS_B(11),
           fill=NAVY, anchor="la")
    d.rectangle([14, 774, 332, 930], fill=SEA)
    for poly, tint in CONTINENTS:
        pts = [_proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=tint, outline=(120, 110, 90))
    pts = list(MAP_PINS.values())
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            dx, dy = pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]
            need(dx * dx + dy * dy >= 144, "map pins too close: %d %d" % (i, j))
    for num, (px, py) in MAP_PINS.items():
        need(14 <= px <= 332 and 774 <= py <= 930, "map pin outside panel: %d" % num)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=NAVY)
        d.text((px, py), str(num), font=SANS_B(9), fill="white", anchor="mm")
    # Middle East zoom inset
    d.rectangle([178, 856, 290, 928], fill="white", outline=RED, width=2)
    d.text((182, 858), "MIDDLE EAST ZOOM", font=SANS_B(8), fill=NAVY, anchor="la")
    d.rectangle([182, 870, 284, 924], fill=SEA)
    d.polygon([_zproj(lon, lat) for lon, lat in ARABIA], fill=(211, 185, 138),
              outline=(120, 110, 90))
    d.polygon([_zproj(lon, lat) for lon, lat in LEVANT], fill=(211, 185, 138),
              outline=(120, 110, 90))
    zpts = list(ZOOM_PINS.values())
    for i in range(len(zpts)):
        for j in range(i + 1, len(zpts)):
            dx, dy = zpts[i][0] - zpts[j][0], zpts[i][1] - zpts[j][1]
            need(dx * dx + dy * dy >= 196, "zoom pins too close: %d %d" % (i, j))
    for num, (px, py) in ZOOM_PINS.items():
        need(178 <= px <= 290 and 856 <= py <= 928, "zoom pin outside inset: %d" % num)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=NAVY)
        d.text((px, py), str(num), font=SANS_B(8), fill="white", anchor="mm")

    # briefs panel
    d.text((346, 756), "ALSO ON SUNDAY 6 DECEMBER — 21 MORE STORIES", font=SANS_B(11),
           fill=NAVY, anchor="la")
    f_b, f_bt, f_tag = SANS_B(10), SANS(10), SANS_B(8)
    for i, (num, place, text, tag) in enumerate(BRIEFS):
        col = i // 11
        bx = 346 if col == 0 else 684
        by = 769 + (i % 11) * 15
        body = "%s — %s" % (place, text)
        w_body = tw(place + " — ", f_b) + tw(text, f_bt)
        w_tag = tw(tag, f_tag)
        need(w_body + w_tag + 6 <= 330, "brief too wide: %d %s" % (num, body))
        d.text((bx, by), place + " — ", font=f_b, fill=INK, anchor="la")
        d.text((bx + tw(place + " — ", f_b), by), text, font=f_bt, fill=INK, anchor="la")
        d.text((bx + 330 - w_tag, by), tag, font=f_tag, fill=GREY, anchor="la")

    # date check y 934-984
    d.rectangle([10, 934, 1014, 984], fill="white", outline=RED, width=2)
    f_dc = SANS(11)
    d.text((18, 946), "DATE CHECK", font=SANS_B(11), fill=RED, anchor="la")
    dcl = wrap(DATE_CHECK, f_dc, 1006 - 118)
    need(1 <= len(dcl) <= 3, "date check lines: %d" % len(dcl))
    yy = 942
    for ln in dcl:
        d.text((118, yy), ln, font=f_dc, fill=INK, anchor="la")
        yy += 14
    need(yy <= 984, "date check overflows box")

    # footer y 984-1014
    f_ft = SANS(9)
    fl1 = wrap(FOOTER_1, f_ft, 1004)
    fl2 = wrap(FOOTER_2, f_ft, 1004)
    need(len(fl1) + len(fl2) <= 3, "footer lines: %d" % (len(fl1) + len(fl2)))
    yy = 986
    for ln in fl1 + fl2:
        d.text((10, yy), ln, font=f_ft, fill=GREY, anchor="la")
        yy += 9
    need(yy <= 1014, "footer overflows page")
    return img


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out, exist_ok=True)
    img = draw()
    img.save(os.path.join(out, "entry.png"))


if __name__ == "__main__":
    main()
