#!/usr/bin/env python3
"""NI06 v3 — build entry.png: Sunday 6 December 2026 in one image.

H-v3: WHY IT MATTERS lines on all 4 heroes + 8 bigger mids in rows of
4 with 2-line decks + Middle East zoom inset on the map + 33 stories
(3 new verified Sunday briefs). Python 3 + PIL only. Deterministic:
no timestamps, no randomness, no network.
"""
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = "#f7f2e7"
INK = "#1a1a2e"
NAVY = "#14264d"
RED = "#b01e24"
CREAM = "#efe6cf"
SEA = "#cfe0ea"
LAND = "#d8c9a3"
GREY = "#6b6b72"

FDIR = "/usr/share/fonts/truetype/dejavu"
LDIR = "/usr/share/fonts/truetype/liberation"


def font(path, size):
    return ImageFont.truetype(path, size)


SERIF_B = lambda s: font(FDIR + "/DejaVuSerif-Bold.ttf", s)
SERIF_I = lambda s: font(LDIR + "/LiberationSerif-Italic.ttf", s)
SANS = lambda s: font(FDIR + "/DejaVuSans.ttf", s)
SANS_B = lambda s: font(FDIR + "/DejaVuSans-Bold.ttf", s)

PILL_FILL = {
    "CLAIM": "#b01e24",
    "REPORTED": "#3d4a6b",
    "CONFIRMED": "#1e7a34",
    "COUNTING": "#5b3a9e",
    "TODAY": "#c25e00",
    "ONGOING": "#6b7a1e",
}


def wrap(text, fnt, max_w):
    """Greedy word wrap; returns list of lines, each fitting max_w."""
    words = text.split(" ")
    lines = []
    cur = ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def assert_lines(lines, fnt, max_w, what, max_n=None, exact_n=None):
    for ln in lines:
        w = fnt.getlength(ln)
        assert w <= max_w + 0.5, "%s line too wide: %.1f > %.1f: %r" % (
            what, w, max_w, ln)
    if max_n is not None:
        assert len(lines) <= max_n, "%s has %d lines, max %d: %r" % (
            what, len(lines), max_n, lines)
    if exact_n is not None:
        assert len(lines) == exact_n, "%s has %d lines, need %d: %r" % (
            what, len(lines), exact_n, lines)


# ---------------------------------------------------------------- data
class Lead:
    def __init__(self, num, place, kicker, headline, deck, why, pill,
                 source, scene):
        self.num, self.place, self.kicker = num, place, kicker
        self.headline, self.deck, self.why = headline, deck, why
        self.pill, self.source, self.scene = pill, source, scene


class Mid:
    def __init__(self, num, place, headline, deck, pill, scene):
        self.num, self.place = num, place
        self.headline, self.deck, self.pill = headline, deck, pill
        self.scene = scene


LEADS = [
    Lead(1, "STRAIT OF HORMUZ", "MIDDLE EAST — STRAIT OF HORMUZ",
         "Iran says five oil tankers are on fire in Hormuz",
         "IRGC navy says the ships ran crude on “unauthorised routes” "
         "and switched off tracking. Not verified; UKMTO reported "
         "three vessels struck.",
         "A fifth of the world’s oil moves through the strait.",
         "CLAIM", "IRGC via Al Jazeera, IRNA", "hormuz"),
    Lead(2, "JERUSALEM", "MIDDLE EAST — ISRAEL",
         "Eisenkot’s deadline to oust Netanyahu",
         "Six of Bennett’s MKs join his Yashar: 27 seats, level with "
         "Likud. He must show the president a coalition by midnight "
         "— or ask for more time.",
         "A deal could end Netanyahu’s long rule.",
         "REPORTED", "Anadolu, Al Jazeera", "israel"),
    Lead(3, "SÃO MIGUEL", "EUROPE — PORTUGAL",
         "Floods sweep cars through Azores streets",
         "Torrential rain swamps São Miguel island: 13 people lightly "
         "hurt, 23 displaced, cars carried down streets in Lagoa, "
         "the hardest-hit town.",
         "Cars and streets swamped on the islands’ main island.",
         "CONFIRMED", "Al Jazeera, RTP, Lusa", "azores"),
    Lead(4, "BANJUL", "AFRICA — THE GAMBIA",
         "Gambia counts its marbles: result due",
         "One marble per voter, dropped in a drum per candidate. "
         "Barrow leads the early count with 49.0%; the electoral "
         "commission announces the result on Sunday.",
         "A Barrow win means 15 years in power.",
         "COUNTING", "The Alkamba Times", "gambia"),
]

MIDS = [
    Mid(5, "HORMUZ", "F-16 down: friendly fire probed",
        "Pentagon weighs friendly fire; the pilot was saved by a "
        "drone boat.", "REPORTED", "f16"),
    Mid(6, "DOHA", "Doha Forum: trust on the table",
        "Day 2: 6,750 people, 126 countries; Guterres takes the "
        "Forum Award.", "REPORTED", "doha"),
    Mid(7, "UKRAINE", "Putin: no deal before spring",
        "Ratcliffe: Russia will fight through winter before any "
        "Ukraine deal.", "REPORTED", "ukraine"),
    Mid(8, "FUJAIRAH", "Tanker hit off Fujairah",
        "Tanker struck by a projectile; fire out. Desh Viraat also "
        "hit.", "CONFIRMED", "fujairah"),
    Mid(9, "ABU DHABI", "Hadjar on pole for F1 finale",
        "Hadjar’s first pole; champion Antonelli starts beside him "
        "tonight.", "TODAY", "f1"),
    Mid(10, "GENEVA", "Gukesh must win game 10",
        "Gukesh, with White, trails Sindarov 5.5–3.5 after 9 of 14 "
        "games.", "TODAY", "chess"),
    Mid(11, "RIYADH", "Missile at Riyadh intercepted",
        "Third straight night of attacks; coalition strikes Sanaa, "
        "vows a response.", "ONGOING", "riyadh"),
    Mid(12, "SPACE", "Gaia maps 2 billion stars",
        "ESA releases half of Gaia’s 11-year data: about two billion "
        "stars mapped.", "CONFIRMED", "gaia"),
]

# (number, place, text) — each renders as exactly one line.
BRIEFS = [
    (13, "GAZA", "IDF says two Hamas operatives killed in Gaza."),
    (14, "BEIRUT", "Protests turn violent; 80+ security hurt."),
    (15, "SYDNEY", "Heatwave hits 41°C; Bondi curbs 3–10:30 p.m."),
    (16, "INDIA", "Modi at police chiefs’ talks; KL Rahul ODI deputy."),
    (17, "UNESCO", "Henna named heritage; India’s total reaches 17."),
    (18, "BALI", "Indonesia shows a $194bn investment pipeline."),
    (19, "WASHINGTON", "Trump pardons jazz icon Billie Holiday."),
    (20, "CRIMEA", "CLAIM: Partisans say they cut power to a base."),
    (21, "DOHA", "Araghchi hints at a nuclear doctrine shift."),
    (22, "THE HAGUE", "Witness: Duterte ran Davao police killings."),
    (23, "FOOTBALL", "Chelsea beat 10-man Liverpool 3-0."),
    (24, "US FOOTBALL", "Indiana beats UCLA 31-21, wins Big Ten."),
    (25, "NEW YORK", "Chef Liang Jie Cai dies after subway attack."),
    (26, "LOS ANGELES", "Roscoe’s pauses Southern California ops."),
    (27, "NEW YORK", "Pioneer Works cancels Press Play festival."),
    (28, "PYONGYANG", "Kim’s China visit called “historic”."),
    (29, "WASHINGTON", "CIA: Iran’s oil revenue ends this month."),
    (30, "GAZA", "Winter storms flood tent camps again."),
    (31, "INDIA", "Seven states begin ratifying the women’s quota law."),
    (32, "AUSTRALIA", "South Australia hits 46°C; fire risk spikes."),
    (33, "JAPAN", "M4.6 quake off Tatsugō; no tsunami warning."),
]

NUMBERS = [
    ("5", "tankers ablaze, Iran claims"),
    ("49.0%", "Barrow leads Gambia count"),
    ("13 · 23", "hurt, displaced in Azores floods"),
    ("27–27", "Yashar level with Likud"),
    ("2bn", "stars in ESA’s Gaia map"),
]

TIMELINE = [
    ("03:00", "Gambia: Barrow 49.0%"),
    ("03:40", "Azores floods reported"),
    ("13:00", "F1 finale lights out"),
    ("14:00", "Chess game 10"),
    ("21:59", "Eisenkot deadline"),
]

DATE_CHECK = ("This page is SUNDAY 6 DECEMBER 2026. Big stories of "
               "4–5 Dec, NOT Sunday news, so left out: Fort Hood "
               "firing-squad execution (Sat) · Reko Diq mine attack, "
               "8 killed (Sat) · China Jikeng tunnel fire, 26 dead "
               "(Fri) · Sarov nuclear-centre fire, 5 killed (Fri).")

FOOTER = ("Every story above happened, was first reported, or is "
          "scheduled on Sunday 6 December 2026 (any time zone). "
          "Times are UTC. Tags: OFFICIAL = from the authority · "
          "CONFIRMED = several outlets · REPORTED = one outlet · "
          "CLAIM = as claimed, not verified · COUNTING = count under "
          "way · TODAY = happens today · SCHEDULED = set for a later "
          "date. Sources: Al Jazeera, IRNA, AP, Reuters, Anadolu "
          "Agency, RTP/Lusa, The Alkamba Times, Jerusalem Post, QNA, "
          "The Guardian, Chess.com, AFP, UKMTO, Times of India, ABC "
          "News, USGS. All drawings are original.")

# Map pins (pixels, inside map panel x 14–332, y 776–930).
MAP_PINS = [(3, 95, 812), (4, 150, 849), (7, 192, 807), (10, 169, 810)]
# Middle East zoom inset pins (inside inset x 212–330, y 870–928).
ZOOM_PINS = [(2, 220, 882), (11, 238, 902), (6, 254, 888), (1, 270, 894),
             (5, 262, 910), (8, 284, 902), (9, 278, 918)]


# ---------------------------------------------------------------- scenes
def _clip_check(name, x, y, w, h):
    assert 0 <= x and 0 <= y and x + w <= W and y + h <= H, (
        "scene %s outside canvas" % name)


def scene_hormuz(d, x, y, w, h):
    _clip_check("hormuz", x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill="#101d3d")
    d.rectangle([x, y + 30, x + w, y + 62], fill="#1b3260")
    d.rectangle([x, y + 62, x + w, y + h], fill="#0a1428")
    d.ellipse([x + w - 34, y + 6, x + w - 18, y + 22], fill="white")
    for hx, hw in ((x + 8, 62), (x + 92, 70), (x + 176, 56)):
        d.rectangle([hx, y + 62, hx + hw, y + 82], fill="#05070f")
        d.rectangle([hx + hw - 18, y + 50, hx + hw - 8, y + 62],
                    fill="#05070f")
    for fx in (x + 30, x + 118):
        d.polygon([(fx, y + 52), (fx - 10, y + 28), (fx + 10, y + 28)],
                  fill="#e8721c")
        d.polygon([(fx, y + 50), (fx - 5, y + 34), (fx + 5, y + 34)],
                  fill="#f5c518")
        d.ellipse([fx - 12, y + 12, fx + 2, y + 26], fill="#6b7280")
        d.ellipse([fx + 2, y + 4, fx + 14, y + 16], fill="#8a919c")


def scene_israel(d, x, y, w, h):
    _clip_check("israel", x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill="#d7e5ee")
    d.rectangle([x + 18, y + 52, x + 118, y + 88], fill="#fbf6ea",
                outline="#c9b98f", width=1)
    for cx in range(5):
        d.rectangle([x + 26 + cx * 18, y + 58, x + 34 + cx * 18, y + 88],
                    fill="white", outline="#c9b98f")
    d.pieslice([x + 48, y + 30, x + 88, y + 62], 180, 360, fill="#fbf6ea")
    d.rectangle([x + 18, y + 88, x + 118, y + 94], fill="#d8c9a3")
    for bx, bh, col, lab in ((x + 140, 52, NAVY, "27"),
                             (x + 176, 52, RED, "27")):
        d.rectangle([bx, y + 88 - bh, bx + 28, y + 88], fill=col)
        d.text((bx + 6, y + 88 - bh - 16), lab, font=SANS_B(13), fill=INK)
    d.text((x + 140, y + 90), "YASHAR · LIKUD", font=SANS_B(8), fill=INK)
    d.ellipse([x + w - 34, y + 8, x + w - 10, y + 32], outline=INK, width=2)
    d.line([x + w - 22, y + 20, x + w - 22, y + 12], fill=INK, width=2)
    d.line([x + w - 22, y + 20, x + w - 14, y + 20], fill=INK, width=2)


def scene_azores(d, x, y, w, h):
    _clip_check("azores", x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill="#bcd8e8")
    d.polygon([(x, y + 62), (x + 80, y + 28), (x + 170, y + 56),
               (x + w, y + 40), (x + w, y + h), (x, y + h)], fill="#5d8a4a")
    d.polygon([(x, y + 76), (x + 110, y + 48), (x + w, y + 66),
               (x + w, y + h), (x, y + h)], fill="#4a7a3e")
    for hx, hy in ((x + 22, y + 52), (x + 96, y + 44), (x + 168, y + 54)):
        d.rectangle([hx, hy, hx + 34, hy + 20], fill="white")
        d.polygon([(hx - 3, hy), (hx + 17, hy - 12), (hx + 37, hy)],
                  fill="#b01e24")
    d.rectangle([x, y + 74, x + w, y + h], fill="#8a6d4b")
    # Red car, tilted, half-sunk in the flood band.
    d.polygon([(x + 118, y + 82), (x + 148, y + 76), (x + 156, y + 86),
               (x + 126, y + 92)], fill="#b01e24")
    d.polygon([(x + 128, y + 78), (x + 144, y + 75), (x + 148, y + 82),
               (x + 130, y + 84)], fill="#8a1a1e")
    d.ellipse([x + 126, y + 88, x + 132, y + 94], fill="#22242e")
    d.ellipse([x + 144, y + 84, x + 150, y + 90], fill="#22242e")
    for rx in range(6):
        d.line([x + 14 + rx * 40, y + 6, x + 4 + rx * 40, y + 30],
               fill="#7a9ab0", width=1)


def scene_gambia(d, x, y, w, h):
    _clip_check("gambia", x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill="#f3e9d2")
    for dx, col in ((x + 22, "#e8b800"), (x + 96, "#2b5ea8"),
                    (x + 170, "#b01e24")):
        d.rectangle([dx, y + 44, dx + 56, y + 88], fill=col)
        d.ellipse([dx, y + 36, dx + 56, y + 50], fill="white",
                  outline=INK, width=1)
        d.ellipse([dx + 20, y + 22, dx + 36, y + 38], fill="white",
                  outline=INK, width=1)
    d.ellipse([x + 116, y + 8, x + 130, y + 22], fill="white",
              outline=INK, width=1)
    d.text((x + 62, y + 90), "1 MARBLE = 1 VOTE", font=SANS_B(9),
           fill=NAVY)


def scene_f16(d, x, y, w, h):
    _clip_check("f16", x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill="#9fc3e0")
    d.rectangle([x, y + 38, x + w, y + h], fill="#2b5ea8")
    d.pieslice([x + 96, y + 2, x + 146, y + 26], 180, 360, fill="white")
    d.line([x + 104, y + 14, x + 118, y + 30], fill="white", width=1)
    d.line([x + 138, y + 14, x + 124, y + 30], fill="white", width=1)
    d.polygon([(x + 40, y + 24), (x + 185, y + 27), (x + 198, y + 31),
               (x + 40, y + 34)], fill="#3a4048")
    d.polygon([(x + 95, y + 20), (x + 132, y + 24), (x + 116, y + 32),
               (x + 90, y + 30)], fill="#3a4048")
    d.polygon([(x + 150, y + 25), (x + 180, y + 21), (x + 182, y + 30),
               (x + 152, y + 32)], fill="#3a4048")
    d.rectangle([x + 196, y + 40, x + 226, y + 47], fill="white")
    d.line([x + 210, y + 40, x + 210, y + 32], fill=INK, width=1)


def scene_doha(d, x, y, w, h):
    _clip_check("doha", x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill="#cfe0ea")
    for tx, th, col in ((x + 12, 34, "#3d4a6b"), (x + 62, 44, "#5b6b8c"),
                        (x + 116, 38, "#2b3a5c"), (x + 168, 30, "#4a5a7c")):
        d.rectangle([tx, y + h - th, tx + 40, y + h], fill=col)
    d.ellipse([x + 66, y + h - 50, x + 80, y + h - 40], fill="#f5c518")
    d.rectangle([x + 8, y + h - 8, x + w - 8, y + h], fill="#8a6d4b")
    for fx, col in ((x + 20, RED), (x + 120, "#1e7a34"),
                    (x + 200, NAVY)):
        d.line([fx, y + h - 14, fx, y + h - 26], fill=INK, width=1)
        d.rectangle([fx, y + h - 26, fx + 12, y + h - 20], fill=col)


def scene_ukraine(d, x, y, w, h):
    _clip_check("ukraine", x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill="#f4f6f8")
    d.polygon([(x, y + h), (x + 60, y + 30), (x + 130, y + h)],
              fill="#dbe4ee")
    d.line([x + 34, y + h, x + 34, y + 14], fill="#3a2a1a", width=3)
    d.line([x + 34, y + 26, x + 12, y + 12], fill="#3a2a1a", width=2)
    d.line([x + 34, y + 30, x + 56, y + 16], fill="#3a2a1a", width=2)
    d.line([x + 34, y + 36, x + 16, y + 28], fill="#3a2a1a", width=2)
    d.rectangle([x + 150, y + 6, x + 226, y + 44], fill="white",
                outline=INK, width=1)
    d.text((x + 168, y + 10), "SPRING", font=SANS_B(12), fill=INK)
    d.line([x + 160, y + 24, x + 222, y + 8], fill=RED, width=3)
    d.text((x + 160, y + 30), "NO DEAL YET", font=SANS_B(8), fill=RED)


def scene_fujairah(d, x, y, w, h):
    _clip_check("fujairah", x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill="#7fb0d0")
    d.rectangle([x, y + 34, x + w, y + h], fill="#2b5ea8")
    d.rectangle([x + 24, y + 26, x + 130, y + 38], fill="#05070f")
    d.rectangle([x + 108, y + 18, x + 120, y + 26], fill="#05070f")
    d.polygon([(x + 66, y + 24), (x + 58, y + 8), (x + 74, y + 8)],
              fill="#e8721c")
    d.ellipse([x + 76, y + 2, x + 92, y + 14], fill="#6b7280")
    d.rectangle([x + 168, y + 36, x + 210, y + 46], fill="white")
    d.arc([x + 176, y + 22, x + 226, y + 44], 200, 340, fill="#9fc3e0",
          width=2)


def scene_f1(d, x, y, w, h):
    _clip_check("f1", x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill="#dfe3ea")
    d.rectangle([x, y + 30, x + w, y + h], fill="#22242e")
    d.rectangle([x + 60, y + 26, x + 170, y + 36], fill="#c8102e")
    d.polygon([(x + 170, y + 26), (x + 188, y + 30), (x + 170, y + 36)],
              fill="#c8102e")
    d.rectangle([x + 186, y + 18, x + 192, y + 36], fill="#111111")
    for wx in (x + 72, x + 96, x + 140, x + 164):
        d.ellipse([wx, y + 34, wx + 12, y + 46], fill="#111111")
    d.line([x + 200, y + 8, x + 200, y + 34], fill=INK, width=2)
    for r in range(3):
        for c in range(4):
            col = "#111111" if (r + c) % 2 == 0 else "white"
            d.rectangle([x + 202 + c * 5, y + 8 + r * 5,
                         x + 207 + c * 5, y + 13 + r * 5], fill=col)
    d.rectangle([x + 36, y + 6, x + 62, y + 22], fill="white",
                outline=INK, width=1)
    d.text((x + 41, y + 8), "P1", font=SANS_B(11), fill=INK)


def scene_chess(d, x, y, w, h):
    _clip_check("chess", x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill="#efe6cf")
    bs, ox, oy = 11, x + 18, y + 3
    for r in range(4):
        for c in range(4):
            col = "#efe6cf" if (r + c) % 2 == 0 else NAVY
            d.rectangle([ox + c * bs, oy + r * bs,
                         ox + (c + 1) * bs, oy + (r + 1) * bs], fill=col)
    d.ellipse([ox + 6, oy + 6, ox + 16, oy + 16], fill="white",
              outline=INK, width=1)
    d.polygon([(ox + 7, oy + 5), (ox + 11, oy - 1), (ox + 15, oy + 5)],
              fill="white", outline=INK)
    d.ellipse([ox + 28, oy + 28, ox + 38, oy + 38], fill="#22242e")
    d.polygon([(ox + 29, oy + 27), (ox + 33, oy + 21), (ox + 37, oy + 27)],
              fill="#22242e")
    d.text((x + 96, y + 8), "5.5–3.5", font=SANS_B(12), fill=INK)
    d.text((x + 96, y + 26), "GAME 10", font=SANS_B(9), fill=RED)


def scene_riyadh(d, x, y, w, h):
    _clip_check("riyadh", x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill="#101d3d")
    for tx, th in ((x + 12, 26), (x + 48, 34), (x + 88, 22),
                   (x + 150, 30), (x + 190, 24)):
        d.rectangle([tx, y + h - th, tx + 28, y + h], fill="#05070f")
    d.rectangle([x + 118, y + 6, x + 126, y + h], fill="#05070f")
    d.polygon([(x + 114, y + 6), (x + 122, y + 2), (x + 130, y + 6)],
              fill="#05070f")
    d.arc([x + 60, y + 2, x + 200, y + 44], 200, 330, fill=RED, width=2)
    cx, cy = x + 168, y + 14
    d.polygon([(cx, cy - 9), (cx + 3, cy - 2), (cx + 9, cy), (cx + 3, cy + 2),
               (cx, cy + 9), (cx - 3, cy + 2), (cx - 9, cy), (cx - 3, cy - 2)],
              fill="#f5c518")


def scene_gaia(d, x, y, w, h):
    _clip_check("gaia", x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill="#05070f")
    for i in range(48):
        dx = x + 6 + (i * 37) % 230
        dy = y + 3 + (i * 53) % 44
        r = 1 if i % 3 else 2
        col = "#9fc3e0" if i % 4 == 0 else "white"
        d.ellipse([dx, dy, dx + r, dy + r], fill=col)
    cx, cy = x + 170, y + 25
    for k in range(26):
        ang = k * 0.55
        rr = 2 + k * 0.7
        px = cx + int(rr * math.cos(ang))
        py = cy + int(rr * math.sin(ang) * 0.6)
        d.ellipse([px, py, px + 2, py + 2], fill="#f5c518")
    d.rectangle([x + 18, y + 20, x + 30, y + 28], fill="white")
    d.rectangle([x + 8, y + 22, x + 18, y + 26], fill="#9fc3e0")
    d.rectangle([x + 30, y + 22, x + 40, y + 26], fill="#9fc3e0")


SCENES = {
    "hormuz": scene_hormuz, "israel": scene_israel,
    "azores": scene_azores, "gambia": scene_gambia,
    "f16": scene_f16, "doha": scene_doha, "ukraine": scene_ukraine,
    "fujairah": scene_fujairah, "f1": scene_f1, "chess": scene_chess,
    "riyadh": scene_riyadh, "gaia": scene_gaia,
}

# Rough continent outlines in (lon, lat).
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 72), (-80, 70), (-75, 60),
     (-80, 45), (-75, 35), (-80, 25), (-85, 20), (-90, 15), (-95, 18),
     (-100, 25), (-110, 28), (-120, 35), (-125, 45), (-140, 60),
     (-160, 58)],
    [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-40, -10), (-35, -20),
     (-45, -30), (-55, -35), (-65, -45), (-70, -55), (-75, -40),
     (-75, -20), (-80, -5)],
    [(-10, 36), (-5, 44), (0, 50), (5, 55), (10, 58), (20, 60),
     (25, 65), (30, 70), (40, 68), (35, 60), (30, 55), (25, 50),
     (20, 45), (15, 40), (10, 38), (0, 36)],
    [(-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28),
     (40, 20), (45, 12), (50, 10), (45, 0), (40, -10), (35, -20),
     (30, -30), (20, -35), (15, -25), (12, -15), (10, -5), (5, 0),
     (0, 5), (-8, 5), (-15, 10), (-17, 15), (-15, 25)],
    [(40, 70), (60, 72), (80, 73), (100, 75), (120, 73), (140, 72),
     (160, 70), (170, 66), (160, 60), (155, 55), (140, 50), (130, 45),
     (125, 40), (120, 30), (110, 20), (105, 10), (100, 5), (95, 10),
     (90, 20), (85, 25), (80, 15), (75, 10), (70, 20), (60, 25),
     (55, 25), (50, 30), (45, 30), (40, 35), (40, 45), (45, 55)],
    [(113, -22), (120, -15), (130, -12), (140, -15), (145, -20),
     (150, -25), (150, -35), (140, -38), (130, -32), (120, -35),
     (113, -30)],
]


def map_xy(lon, lat):
    """Map panel x 14–332, y 776–930."""
    return (14 + (lon + 170) * 318.0 / 360.0,
            776 + (75 - lat) * 154.0 / 130.0)


def draw_pin(d, cx, cy, num, r=7, fs=9):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=NAVY, outline="white",
              width=1)
    t = str(num)
    f = SANS_B(fs)
    tw = f.getlength(t)
    d.text((cx - tw / 2, cy - fs / 2 - 1), t, font=f, fill="white")


def draw_pill(d, x, y, label, fs=9):
    f = SANS_B(fs)
    tw = f.getlength(label)
    w = tw + 12
    h = fs + 7
    d.rounded_rectangle([x, y, x + w, y + h], radius=4,
                        fill=PILL_FILL[label])
    d.text((x + 6, y + 3), label, font=f, fill="white")
    return w, h


# ---------------------------------------------------------------- draw
def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Top strip.
    d.rectangle([0, 0, W, 18], fill=NAVY)
    f = SANS_B(10)
    t = "THE WORLD ON ONE PAGE · EVERY ITEM DATED · NEWS OF SUNDAY, IN ANY TIME ZONE"
    assert f.getlength(t) <= W - 20, "top strip too wide"
    d.text(((W - f.getlength(t)) / 2, 4), t, font=f, fill="white")

    # Masthead.
    f = SERIF_B(52)
    d.text((10, 24), "Sunday 6 December 2026", font=f, fill=INK)
    assert f.getlength("Sunday 6 December 2026") <= 780
    d.rectangle([800, 22, 1014, 80], fill=NAVY)
    f = SANS_B(19)
    t = "33 DATED STORIES"
    assert f.getlength(t) <= 214 - 8, "masthead count too wide"
    d.text((800 + (214 - f.getlength(t)) / 2, 30), t, font=f, fill="white")
    f = SANS(11)
    t = "6 CONTINENTS · 10 FIELDS"
    d.text((800 + (214 - f.getlength(t)) / 2, 58), t, font=f, fill="white")

    # Subline.
    f = SERIF_I(14)
    t = ("Iran claims five tankers ablaze · Eisenkot’s midnight deadline "
         "· Azores floods · Gambia counts its marbles")
    assert f.getlength(t) <= 1004, "subline too wide"
    d.text(((W - f.getlength(t)) / 2, 86), t, font=f, fill=INK)

    # Numbers strip.
    d.rectangle([10, 102, 1014, 148], fill=NAVY)
    cw = (1014 - 10) / 5.0
    for i, (num, cap) in enumerate(NUMBERS):
        cx = 10 + i * cw
        if i:
            d.line([cx, 108, cx, 142], fill=CREAM, width=1)
        f = SERIF_B(26)
        assert f.getlength(num) <= cw - 8, "number too wide: %s" % num
        d.text((cx + (cw - f.getlength(num)) / 2, 106), num, font=f,
               fill="white")
        f = SANS(10)
        assert f.getlength(cap) <= cw - 8, "caption too wide: %s" % cap
        d.text((cx + (cw - f.getlength(cap)) / 2, 134), cap, font=f,
               fill=CREAM)

    # Timeline band.
    d.rectangle([10, 148, 1014, 174], fill=CREAM)
    d.line([10, 148, 1014, 148], fill=INK, width=1)
    d.line([10, 174, 1014, 174], fill=INK, width=1)
    f = SANS_B(11)
    d.text((10, 156), "SUNDAY IN UTC", font=f, fill=NAVY)
    assert f.getlength("SUNDAY IN UTC") <= 118
    bx = 132
    for tm, txt in TIMELINE:
        ft, fx = SANS_B(11), SANS(10.5)
        beat_w = ft.getlength(tm) + 4 + fx.getlength(txt)
        assert beat_w <= 176, "timeline beat too wide: %s %s" % (tm, txt)
        d.text((bx, 156), tm, font=ft, fill=RED)
        d.text((bx + ft.getlength(tm) + 4, 156), txt, font=fx, fill=INK)
        bx += 176
    assert bx - 176 + 176 <= 1014

    # Leads.
    for i, ld in enumerate(LEADS):
        x0 = 10 + i * 252
        assert x0 + 242 <= 1014, "lead col outside margin"
        SCENES[ld.scene](d, x0, 174, 242, 100)
        # Place tag inside scene, bottom-left.
        f = SANS_B(9)
        tw = f.getlength(ld.place)
        d.rectangle([x0, 274 - 16, x0 + tw + 10, 274], fill=NAVY)
        d.text((x0 + 5, 274 - 13), ld.place, font=f, fill="white")
        y = 280
        f = SANS_B(10.5)
        kick = "%d · %s" % (ld.num, ld.kicker)
        assert f.getlength(kick) <= 242, "kicker too wide: %s" % kick
        d.text((x0, y), kick, font=f, fill=RED)
        y += 16
        f = SERIF_B(17)
        hl = wrap(ld.headline, f, 242)
        assert_lines(hl, f, 242, "lead %d headline" % ld.num, max_n=3)
        for ln in hl:
            d.text((x0, y), ln, font=f, fill=INK)
            y += 20
        y += 4
        f = SANS(11)
        dk = wrap(ld.deck, f, 242)
        assert_lines(dk, f, 242, "lead %d deck" % ld.num, max_n=4)
        for ln in dk:
            d.text((x0, y), ln, font=f, fill=INK)
            y += 13.5
        y += 5
        f = SANS_B(9)
        d.text((x0, y), "WHY IT MATTERS", font=f, fill=RED)
        y += 12
        f = SERIF_I(10.5)
        wl = wrap(ld.why, f, 242)
        assert_lines(wl, f, 242, "lead %d why" % ld.num, max_n=2)
        for ln in wl:
            d.text((x0, y), ln, font=f, fill=INK)
            y += 13
        assert y <= 460, "lead %d content ends %.1f, pill at 460" % (
            ld.num, y)
        # Pill row, fixed y.
        pw, _ = draw_pill(d, x0, 460, ld.pill, 9)
        f = SANS(9)
        sw = f.getlength(ld.source)
        assert x0 + pw + 6 + sw <= x0 + 242, "lead %d source overflows" % (
            ld.num)
        d.text((x0 + pw + 6, 463), ld.source, font=f, fill=GREY)

    # Mids header.
    f = SANS_B(12)
    d.text((10, 482), "MORE ON SUNDAY — 8 MORE STORIES", font=f, fill=NAVY)

    # Mids.
    for r in range(2):
        for c in range(4):
            md = MIDS[r * 4 + c]
            x0 = 10 + c * 252
            y0 = 500 + r * 128
            assert x0 + 242 <= 1014, "mid col outside margin"
            SCENES[md.scene](d, x0, y0, 242, 50)
            # Number badge on the scene.
            bx, by = x0 + 11, y0 + 11
            d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=NAVY,
                      outline="white", width=1)
            f = SANS_B(10)
            t = str(md.num)
            d.text((bx - f.getlength(t) / 2, by - 6), t, font=f,
                   fill="white")
            y = y0 + 54
            f = SANS_B(9.5)
            assert f.getlength(md.place) <= 242
            d.text((x0, y), md.place, font=f, fill=RED)
            y += 13
            f = SANS_B(12.5)
            assert f.getlength(md.headline) <= 242, (
                "mid %d headline too wide: %r" % (md.num, md.headline))
            d.text((x0, y), md.headline, font=f, fill=INK)
            y += 16
            f = SANS(10.5)
            dk = wrap(md.deck, f, 242)
            assert_lines(dk, f, 242, "mid %d deck" % md.num, max_n=2)
            for ln in dk:
                d.text((x0, y), ln, font=f, fill=INK)
                y += 12.5
            draw_pill(d, x0, y0 + 110, md.pill, 8)

    d.line([10, 752, 1014, 752], fill=INK, width=1)

    # Map panel.
    f = SANS_B(11)
    d.text((10, 758), "WHERE SUNDAY HAPPENED — pins = story nos.",
           font=f, fill=NAVY)
    d.rectangle([14, 776, 332, 930], fill=SEA)
    for poly in CONTINENTS:
        pts = [map_xy(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND)
    # Dashed zoom box around Arabia.
    for k in range(0, 34, 6):
        d.line([190 + k, 820, 190 + k + 3, 820], fill=NAVY, width=1)
        d.line([190 + k, 854, 190 + k + 3, 854], fill=NAVY, width=1)
    for k in range(0, 34, 6):
        d.line([190, 820 + k, 190, 820 + k + 3], fill=NAVY, width=1)
        d.line([224, 820 + k, 224, 820 + k + 3], fill=NAVY, width=1)
    for num, px, py in MAP_PINS:
        assert 14 <= px <= 332 and 776 <= py <= 930, "map pin outside"
        draw_pin(d, px, py, num)
    for (n1, x1, y1) in MAP_PINS:
        for (n2, x2, y2) in MAP_PINS:
            if n1 < n2:
                assert math.hypot(x1 - x2, y1 - y2) >= 12, (
                    "map pins %d/%d too close" % (n1, n2))
    # Middle East zoom inset.
    d.rectangle([210, 856, 332, 930], fill="white", outline=NAVY, width=1)
    f = SANS_B(8)
    d.text((214, 859), "MIDDLE EAST ZOOM", font=f, fill=NAVY)
    d.rectangle([212, 870, 330, 928], fill=SEA)
    arabia = [(218, 928), (218, 902), (228, 884), (244, 876), (262, 872),
              (282, 876), (296, 888), (300, 906), (292, 920), (270, 928)]
    d.polygon(arabia, fill=LAND)
    d.polygon([(218, 884), (224, 880), (228, 886), (222, 892)], fill=LAND)
    for num, px, py in ZOOM_PINS:
        assert 212 <= px <= 330 and 870 <= py <= 928, "zoom pin outside"
        draw_pin(d, px, py, num, r=6, fs=8)
    for (n1, x1, y1) in ZOOM_PINS:
        for (n2, x2, y2) in ZOOM_PINS:
            if n1 < n2:
                assert math.hypot(x1 - x2, y1 - y2) >= 14, (
                    "zoom pins %d/%d too close" % (n1, n2))

    # Briefs panel.
    f = SANS_B(11)
    d.text((346, 758), "ALSO ON SUNDAY 6 DECEMBER — 21 MORE STORIES",
           font=f, fill=NAVY)
    assert len(BRIEFS) == 21
    for i, (num, place, text) in enumerate(BRIEFS):
        col = 0 if i < 11 else 1
        row = i if i < 11 else i - 11
        bx = 346 + col * 338
        by = 772 + row * 14
        fb, ft = SANS_B(10), SANS(10)
        head = "%d %s — " % (num, place)
        w = fb.getlength(head) + ft.getlength(text)
        assert w <= 330, "brief %d too wide: %.1f: %r" % (num, w, text)
        d.text((bx, by), head, font=fb, fill=INK)
        d.text((bx + fb.getlength(head), by), text, font=ft, fill=INK)

    # DATE CHECK box.
    d.rectangle([10, 934, 1014, 982], fill="white", outline=RED, width=2)
    f = SANS_B(11)
    d.text((22, 948), "DATE CHECK", font=f, fill=RED)
    f = SANS(11)
    lines = wrap(DATE_CHECK, f, 1014 - 140 - 12)
    assert_lines(lines, f, 1014 - 140 - 12, "date check", max_n=2)
    y = 946
    for ln in lines:
        d.text((140, y), ln, font=f, fill=INK)
        y += 14
    assert y <= 982, "date check overflows box"

    # Footer.
    f = SANS(9.5)
    lines = wrap(FOOTER, f, 1004)
    assert_lines(lines, f, 1004, "footer", max_n=3)
    y = 984
    for ln in lines:
        d.text((10, y), ln, font=f, fill=GREY)
        y += 10
    assert y <= 1014, "footer overflows canvas"
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out, exist_ok=True)
    img = draw()
    path = os.path.join(out, "entry.png")
    img.save(path, format="PNG")
    import hashlib
    data = open(path, "rb").read()
    print("entry.png %d bytes md5 %s" % (
        len(data), hashlib.md5(data).hexdigest()))


if __name__ == "__main__":
    main()
