#!/usr/bin/env python3
"""NI06 v4 — build entry.png for news-image-20261206.

"THE WORLD IN ONE DAY: Sunday 6 December 2026 in one image."
Blind rewrite from the v4 prose spec (H-v4: craft density + map +
Sunday mids). Python 3 + Pillow only. Deterministic: no network,
no randomness, no time calls. Run: python3 build.py [outdir]
(default outdir: out, or $MAKEFUN_OUTPUT_DIR).
"""
import os
import sys
from typing import NamedTuple

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = "#f7f2e7"
INK = "#1a1a2e"
NAVY = "#14264d"
RED = "#b01e24"
CREAM = "#efe6cf"
SEA = "#cfe0ea"
GREY = "#5a5a66"
GREEN = "#1e7a34"
PURPLE = "#6a3fb5"
ORANGE = "#b26a00"
TEAL = "#0e6b6b"
DARKRED = "#8a1f2d"

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def _font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def SERIF_B(s):
    return _font("DejaVuSerif-Bold.ttf", s)


def SERIF(s):
    return _font("DejaVuSerif.ttf", s)


def SANS_B(s):
    return _font("DejaVuSans-Bold.ttf", s)


def SANS(s):
    return _font("DejaVuSans.ttf", s)


PILL_FILL = {
    "CLAIM": RED,
    "REPORTED": NAVY,
    "CONFIRMED": GREEN,
    "COUNTING": PURPLE,
    "TODAY": ORANGE,
    "SCHEDULED": TEAL,
    "ONGOING": DARKRED,
}


class Lead(NamedTuple):
    no: int
    kicker: str
    place_tag: str
    headline: str
    deck: str
    why: str
    pill: str
    source: str


class Mid(NamedTuple):
    no: int
    kicker: str
    headline: str
    deck: str
    pill: str
    source: str


class Brief(NamedTuple):
    no: int
    text: str
    tag: str


class Number(NamedTuple):
    big: str
    caption: str


class Beat(NamedTuple):
    time: str
    text: str


LEADS = [
    Lead(1, "1 · MIDDLE EAST — STRAIT OF HORMUZ", "STRAIT OF HORMUZ",
         "Iran says five oil tankers are on fire in Hormuz",
         "IRGC navy says the ships ran crude on \u201cunauthorised routes\u201d "
         "with tracking off. Not verified; UKMTO reported three struck. "
         "Desh Viraat hit off Fujairah.",
         "A fifth of the world\u2019s oil moves through the strait.",
         "CLAIM", "IRGC via Al Jazeera, IRNA"),
    Lead(2, "2 · MIDDLE EAST — ISRAEL", "JERUSALEM",
         "Eisenkot\u2019s deadline to oust Netanyahu",
         "Six of Bennett\u2019s MKs join his Yashar: 27 seats, level with "
         "Likud. He must show the president a coalition by midnight — or ask "
         "for more time.",
         "A deal could end Netanyahu\u2019s long rule.",
         "REPORTED", "Anadolu, Al Jazeera"),
    Lead(3, "3 · EUROPE — PORTUGAL", "SÃO MIGUEL",
         "Floods sweep cars through Azores streets",
         "Torrential rain swamps São Miguel island: 13 people lightly hurt, "
         "23 displaced, cars carried down streets in Lagoa, the hardest-hit "
         "town.",
         "Cars and streets swamped on the islands\u2019 main island.",
         "CONFIRMED", "Al Jazeera, RTP, Lusa"),
    Lead(4, "4 · AFRICA — THE GAMBIA", "BANJUL",
         "Gambia counts its marbles: result due",
         "One marble per voter, dropped in a drum per candidate. Barrow "
         "leads the early count with 49.0%; the electoral commission announces "
         "the result on Sunday.",
         "A Barrow win means 15 years in power.",
         "COUNTING", "The Alkamba Times"),
]

MIDS = [
    Mid(5, "INDIA", "7 states to ratify women\u2019s quota",
        "Seven states start ratifying the quota law from Monday; 33% of "
        "seats for women.", "SCHEDULED", "Times of India"),
    Mid(6, "AUSTRALIA", "South Australia bakes at 46°C",
        "South Australia hits 46°C on Sunday; heat tops 40°C across the "
        "mainland.", "CONFIRMED", "The Guardian, ABC News"),
    Mid(7, "CHINA", "US: China\u2019s space test \u2018brazen\u2019",
        "Paparo says China fired a weapon from orbit in October and tried "
        "to mask it.", "REPORTED", "Reuters"),
    Mid(8, "TECH", "AI models found encryption flaws",
        "Unreleased models at OpenAI and Anthropic found weak maths behind "
        "online encryption.", "CONFIRMED", "AP"),
    Mid(9, "INDIA–CANADA", "Modi to Ottawa, trade deal \u2018close\u2019",
        "Canada says a trade pact is \u2018very close\u2019 before Modi\u2019s visit "
        "on 11–12 December.", "REPORTED", "Times of India"),
    Mid(10, "ABU DHABI", "Hadjar on pole for F1 finale",
        "Hadjar\u2019s first pole; champion Antonelli starts beside him "
        "tonight.", "TODAY", "Reuters"),
    Mid(11, "RIYADH", "Missile at Riyadh intercepted",
        "Third straight night of attacks; coalition strikes Sanaa, vows a "
        "response.", "ONGOING", "Reuters, SPA"),
    Mid(12, "UKRAINE", "Putin: no deal before spring",
        "Ratcliffe: Russia will fight through winter before any Ukraine "
        "deal.", "REPORTED", "The Guardian"),
]

BRIEFS = [
    Brief(13, "GAZA — IDF says two Hamas operatives killed in Gaza.", "IDF"),
    Brief(14, "BEIRUT — Protests turn violent; 80+ security hurt.", "INN"),
    Brief(15, "SYDNEY — 41°C heatwave; Bondi curbs 3–10:30 p.m.", "ABC"),
    Brief(16, "INDIA — Modi at police chiefs\u2019 talks; KL Rahul ODI deputy.", "TOI"),
    Brief(17, "UNESCO — Henna named heritage; India now has 17.", "UNESCO"),
    Brief(18, "BALI — Indonesia shows a $194bn investment pipeline.", "ANTARA"),
    Brief(19, "WASHINGTON — Trump pardons jazz icon Billie Holiday.", "AP"),
    Brief(20, "CRIMEA — CLAIM: Partisans say they cut power to a base.", "KI"),
    Brief(21, "DOHA — Araghchi hints at a nuclear doctrine shift.", "AJ"),
    Brief(22, "THE HAGUE — Witness: Duterte ran Davao police killings.", "ICC"),
    Brief(23, "FOOTBALL — Chelsea beat 10-man Liverpool 3-0.", "BBC"),
    Brief(24, "US FOOTBALL — Indiana beats UCLA 31-21, wins Big Ten.", "ESPN"),
    Brief(25, "NEW YORK — Chef Liang Jie Cai dies after subway attack.", "NYT"),
    Brief(26, "LOS ANGELES — Roscoe\u2019s pauses Southern California ops.", "AP"),
    Brief(27, "NEW YORK — Pioneer Works cancels Press Play festival.", "NYT"),
    Brief(28, "PYONGYANG — Kim\u2019s China visit called \u201chistoric\u201d.", "TASS"),
    Brief(29, "WASHINGTON — CIA: Iran\u2019s oil revenue ends this month.", "NBC"),
    Brief(30, "GAZA — Winter storms flood tent camps again.", "AJ"),
    Brief(31, "F-16 — Friendly-fire probe; pilot saved by drone boat.", "JP"),
    Brief(32, "DOHA — Forum day 2: 6,750 people, 126 countries.", "QNA"),
    Brief(33, "JAPAN — M4.6 quake off Tatsug\u014d; no tsunami warning.", "USGS"),
]

NUMBERS = [
    Number("5", "tankers ablaze, Iran claims"),
    Number("49.0%", "Barrow leads Gambia count"),
    Number("13 · 23", "hurt, displaced in Azores"),
    Number("27–27", "Yashar level with Likud"),
    Number("46°C", "South Australia hits 46°C"),
    Number("7", "states to ratify women\u2019s quota"),
]

TIMELINE = [
    Beat("03:00", "Gambia: Barrow 49%"),
    Beat("03:40", "Azores floods hit"),
    Beat("05:35", "India quota: 7 states"),
    Beat("09:05", "AI flaws revealed"),
    Beat("13:00", "F1 finale lights out"),
    Beat("21:59", "Eisenkot deadline"),
]

DATE_CHECK = (
    "This page is SUNDAY 6 DECEMBER 2026. Big stories of 4–5 Dec, NOT "
    "Sunday news, so left out: Fort Hood firing-squad execution (Sat) · "
    "Reko Diq mine attack, 8 killed (Sat) · China Jikeng tunnel fire, "
    "26 dead (Fri) · Sarov nuclear-centre fire, 5 killed (Fri) · Machado "
    "convoy stoned (Sat)."
)

FOOTER = (
    "Every story above happened, was first reported, or is scheduled on "
    "Sunday 6 December 2026 (any time zone). Times are UTC. Tags: OFFICIAL = "
    "from the authority · CONFIRMED = several outlets · REPORTED = one "
    "outlet · CLAIM = as claimed, not verified · COUNTING = count under "
    "way · TODAY = happens today · SCHEDULED = set for a later date · "
    "ONGOING = still happening. "
    "Sources: Al Jazeera, IRNA, AP, Reuters, Anadolu Agency, RTP/Lusa, "
    "The Alkamba Times, Jerusalem Post, QNA, The Guardian, AFP, UKMTO, "
    "Times of India, ABC News, USGS. All drawings are original."
)

# Map pins: (story no, x, y) — hand-placed, pairwise >= 12 px apart.
MAP_PINS = [
    (1, 222, 820), (2, 188, 824), (3, 140, 816), (4, 150, 846),
    (5, 233, 837), (6, 298, 894), (7, 256, 820), (8, 80, 816),
    (9, 97, 807), (10, 210, 836), (11, 196, 842), (12, 192, 806),
]
# Zoom inset pins: (story no, x, y) — pairwise >= 14 px apart.
ZOOM_PINS = [(2, 206, 888), (11, 234, 904), (10, 256, 908), (1, 268, 890)]


# ---------------------------------------------------------------- helpers

def text_w(font, text):
    return font.getlength(text)


def wrap(font, text, maxw):
    """Greedy word wrap; every returned line fits maxw (asserted)."""
    words = text.split(" ")
    lines = []
    cur = ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_w(font, trial) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            if text_w(font, word) > maxw:
                raise AssertionError(
                    "single word too wide: %r (%0.1f > %d)"
                    % (word, text_w(font, word), maxw))
            cur = word
    if cur:
        lines.append(cur)
    for line in lines:
        assert text_w(font, line) <= maxw, (
            "wrapped line too wide: %r" % line)
    return lines


def draw_lines(d, x, y, lines, font, fill, leading):
    for i, line in enumerate(lines):
        d.text((x, y + i * leading), line, font=font, fill=fill)
    return y + len(lines) * leading


def draw_pill(d, x, y, label, font):
    """Coloured pill with white bold text; returns width used."""
    w = int(text_w(font, label)) + 12
    h = 14
    d.rounded_rectangle([x, y, x + w, y + h], radius=4,
                        fill=PILL_FILL[label])
    d.text((x + 6, y + 2), label, font=font, fill="white")
    return w


def check_pins(pins, min_dist, name, x0, y0, x1, y1):
    for (n, px, py) in pins:
        assert x0 <= px <= x1 and y0 <= py <= y1, (
            "%s pin %d outside panel: (%d,%d)" % (name, n, px, py))
    for i in range(len(pins)):
        for j in range(i + 1, len(pins)):
            dx = pins[i][1] - pins[j][1]
            dy = pins[i][2] - pins[j][2]
            dist = (dx * dx + dy * dy) ** 0.5
            assert dist >= min_dist, (
                "%s pins %d and %d only %0.1f px apart"
                % (name, pins[i][0], pins[j][0], dist))


def badge(d, cx, cy, r, number, font):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=NAVY,
              outline="white", width=1)
    txt = str(number)
    d.text((cx - text_w(font, txt) / 2, cy - 7), txt, font=font,
           fill="white")


def place_tag(d, x, y, label, font):
    """Small navy tag, bottom-left inside a scene."""
    w = int(text_w(font, label)) + 10
    d.rectangle([x, y, x + w, y + 13], fill=NAVY)
    d.text((x + 5, y + 2), label, font=font, fill="white")


# ---------------------------------------------------------------- top bands

def draw_top(d):
    d.rectangle([0, 0, W, 18], fill=NAVY)
    f = SANS_B(10)
    t = "THE WORLD ON ONE PAGE · EVERY ITEM DATED · NEWS OF SUNDAY, IN ANY TIME ZONE"
    assert text_w(f, t) <= 1014
    d.text(((W - text_w(f, t)) / 2, 4), t, font=f, fill="white")


def draw_masthead(d):
    f = SERIF_B(52)
    t = "Sunday 6 December 2026"
    assert text_w(f, t) <= 780, "masthead too wide"
    d.text((10, 24), t, font=f, fill=INK)
    d.rectangle([800, 22, 1014, 80], fill=NAVY)
    f1 = SANS_B(19)
    t1 = "33 DATED STORIES"
    assert text_w(f1, t1) <= 206, "masthead count too wide"
    d.text((907 - text_w(f1, t1) / 2, 32), t1, font=f1, fill="white")
    f2 = SANS(11)
    t2 = "6 CONTINENTS · 10 FIELDS"
    d.text((907 - text_w(f2, t2) / 2, 58), t2, font=f2, fill="white")
    f3 = SERIF(14)
    t3 = ("Iran claims five tankers ablaze · Eisenkot\u2019s midnight deadline · "
          "Azores floods · Gambia counts its marbles")
    assert text_w(f3, t3) <= 1014
    d.text(((W - text_w(f3, t3)) / 2, 86), t3, font=f3, fill=INK)


def draw_numbers(d):
    d.rectangle([10, 102, 1014, 148], fill=NAVY)
    bounds = [10 + round(i * 1004 / 6) for i in range(7)]
    assert bounds[0] == 10 and bounds[-1] == 1014
    f_big = SERIF_B(24)
    f_cap = SANS(10)
    for i, num in enumerate(NUMBERS):
        x0, x1 = bounds[i], bounds[i + 1]
        cx = (x0 + x1) / 2
        d.text((cx - text_w(f_big, num.big) / 2, 106), num.big,
               font=f_big, fill="white")
        assert text_w(f_big, num.big) <= (x1 - x0) - 8, (
            "number %r too wide for its cell" % num.big)
        lines = wrap(f_cap, num.caption, (x1 - x0) - 10)
        assert len(lines) == 1, "number caption wraps to 2 lines"
        d.text((cx - text_w(f_cap, lines[0]) / 2, 134), lines[0],
               font=f_cap, fill="#efe6cf")
        if i:
            d.line([x0, 108, x0, 142], fill="#efe6cf", width=1)


def draw_timeline(d):
    d.rectangle([10, 148, 1014, 174], fill=CREAM)
    d.line([10, 148, 1014, 148], fill=INK, width=1)
    d.line([10, 174, 1014, 174], fill=INK, width=1)
    f_lab = SANS_B(11)
    d.text((10, 156), "SUNDAY IN UTC", font=f_lab, fill=NAVY)
    bounds = [112 + round(i * 902 / 6) for i in range(7)]
    assert bounds[-1] == 1014
    f_t = SANS_B(11)
    f_x = SANS(10)
    for i, beat in enumerate(TIMELINE):
        x0 = bounds[i]
        total = text_w(f_t, beat.time + " ") + text_w(f_x, beat.text)
        assert total <= (bounds[i + 1] - bounds[i]) - 4, (
            "timeline beat too wide: %r" % (beat.time + " " + beat.text))
        d.text((x0, 156), beat.time + " ", font=f_t, fill=RED)
        d.text((x0 + text_w(f_t, beat.time + " "), 156), beat.text,
               font=f_x, fill=INK)


# ---------------------------------------------------------------- lead scenes
# Every scene function takes (d, x, y, w, h) and draws only inside it.

def scene_hormuz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + 64], fill="#0d1b3a")
    for (sx, sy) in [(30, 10), (120, 18), (200, 8), (70, 26), (160, 24)]:
        d.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2],
                  fill="white")
    d.ellipse([x + 205, y + 8, x + 223, y + 26], fill="#f2ead0")
    d.rectangle([x, y + 64, x + w, y + h], fill="#123a5c")
    for wy in (72, 84, 96):
        for wx in range(8, w - 8, 26):
            d.arc([x + wx, y + wy, x + wx + 16, y + wy + 8], 180, 360,
                  fill="#9fc0d8", width=2)
    # tanker hulls: (hx, hy, hw, funnel_x)
    for (hx, hy, hw, fx) in [(12, 58, 70, 55), (95, 52, 80, 140),
                             (180, 60, 55, 215)]:
        d.rectangle([x + hx, y + hy, x + hx + hw, y + hy + 14],
                    fill="#14141c", outline="#3a3a48")
        d.rectangle([x + hx, y + hy, x + hx + hw, y + hy + 4],
                    fill="#7a2a1a")
        d.rectangle([x + fx, y + hy - 12, x + fx + 10, y + hy],
                    fill="#2e2e3a", outline="#c8c8d8")
        for px in range(hx + 8, hx + hw - 6, 12):
            d.ellipse([x + px, y + hy + 6, x + px + 3, y + hy + 9],
                      fill="#ffd970")
    # flames + smoke above hulls 1 and 2
    for (fx, fy) in [(30, 58), (125, 52)]:
        d.polygon([(x + fx - 12, y + fy), (x + fx - 4, y + fy - 22),
                   (x + fx + 2, y + fy - 8), (x + fx + 8, y + fy - 26),
                   (x + fx + 14, y + fy - 6), (x + fx + 20, y + fy)],
                  fill="#ff7a1a")
        d.polygon([(x + fx - 5, y + fy), (x + fx, y + fy - 14),
                   (x + fx + 6, y + fy)], fill="#ffc21a")
        d.ellipse([x + fx - 8, y + fy - 38, x + fx + 8, y + fy - 22],
                  fill="#8a8a8a")
        d.ellipse([x + fx + 2, y + fy - 46, x + fx + 16, y + fy - 32],
                  fill="#6a6a6a")
        d.ellipse([x + fx - 4, y + fy + 16, x + fx + 24, y + fy + 24],
                  fill="#ff8c2a")


def scene_israel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + 52], fill="#a8c8e0")
    d.rectangle([x, y + 52, x + w, y + h], fill="#d7e5ee")
    d.rectangle([x, y + 88, x + w, y + h], fill="#c9b896")
    # Knesset: white building, navy outline, columns + dome + steps
    d.rectangle([x + 18, y + 38, x + 128, y + 88], fill="white",
                outline=NAVY, width=2)
    d.polygon([(x + 14, y + 38), (x + 73, y + 20), (x + 132, y + 38)],
              fill="white", outline=NAVY)
    d.pieslice([x + 58, y + 6, x + 88, y + 30], 180, 360, fill="white",
               outline=NAVY)
    for cx in (30, 50, 70, 90, 110):
        d.rectangle([x + cx, y + 44, x + cx + 8, y + 82], fill="white",
                    outline=NAVY)
    for sy in (88, 92, 96):
        d.line([x + 10, y + sy, x + 136, y + sy], fill=NAVY, width=1)
    # 27 / 27 bars
    d.rectangle([x + 150, y + 30, x + 176, y + 88], fill=NAVY)
    d.rectangle([x + 180, y + 30, x + 206, y + 88], fill=RED)
    f_b = SANS_B(12)
    for (bx, lab) in [(163, "27"), (193, "27")]:
        d.text((x + bx - text_w(f_b, lab) / 2, y + 36), lab, font=f_b,
               fill="white")
    f_s = SANS_B(7)
    for (bx, lab) in [(163, "YASHAR"), (193, "LIKUD")]:
        d.text((x + bx - text_w(f_s, lab) / 2, y + 91), lab, font=f_s,
               fill=INK)
    # midnight clock, top right
    d.ellipse([x + 214, y + 6, x + 236, y + 28], fill="white",
              outline=NAVY, width=2)
    d.line([x + 225, y + 17, x + 225, y + 10], fill=INK, width=2)
    d.ellipse([x + 223, y + 15, x + 227, y + 19], fill=INK)


def scene_azores(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill="#b8c4cc")
    d.ellipse([x + 10, y + 6, x + 70, y + 22], fill="#9aa8b4")
    d.ellipse([x + 150, y + 2, x + 215, y + 18], fill="#9aa8b4")
    d.polygon([(x, y + 52), (x + 80, y + 22), (x + 170, y + 48),
               (x + w, y + 40), (x + w, y + 76), (x, y + 76)],
              fill="#4a7a3a")
    d.polygon([(x, y + 66), (x + 110, y + 44), (x + w, y + 62),
               (x + w, y + 76), (x, y + 76)], fill="#6a9a4a")
    # 3 white houses, red roofs — y offsets RELATIVE to scene y
    for (hx, hy) in [(22, 34), (96, 28), (168, 36)]:
        d.rectangle([x + hx, y + hy + 10, x + hx + 40, y + hy + 30],
                    fill="white", outline=INK)
        d.polygon([(x + hx - 3, y + hy + 11), (x + hx + 20, y + hy - 4),
                   (x + hx + 43, y + hy + 11)], fill="#b01e24")
        d.rectangle([x + hx + 16, y + hy + 20, x + hx + 24, y + hy + 30],
                    fill="#3a2a1a")
    # flood band + red car half-sunk + rain
    d.rectangle([x, y + 76, x + w, y + h], fill="#7a5a34")
    for wy in (82, 92, 100):
        for wx in range(6, w - 6, 30):
            d.arc([x + wx, y + wy, x + wx + 20, y + wy + 7], 180, 360,
                  fill="#e8d8b8", width=2)
    d.polygon([(x + 100, y + 84), (x + 128, y + 78), (x + 146, y + 84),
               (x + 142, y + 92), (x + 104, y + 92)], fill="#c01e24")
    d.polygon([(x + 112, y + 79), (x + 126, y + 76), (x + 134, y + 80),
               (x + 132, y + 84), (x + 114, y + 84)], fill="#8a1a1a")
    d.ellipse([x + 108, y + 90, x + 116, y + 98], fill=INK)
    d.ellipse([x + 132, y + 90, x + 140, y + 98], fill=INK)
    for rx in range(4, w, 22):
        d.line([x + rx, y + 4, x + rx - 8, y + 30], fill="#7a8a9a",
               width=1)
        d.line([x + rx + 6, y + 40, x + rx - 2, y + 66], fill="#7a8a9a",
               width=1)


def scene_gambia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + 84], fill="#f2e3b3")
    d.ellipse([x + 206, y + 8, x + 228, y + 30], fill="#f2c14e")
    d.rectangle([x, y + 84, x + w, y + h], fill="#5a8a4a")
    # three drums: yellow, blue, red
    for (dx, col, dark) in [(20, "#f2c14e", "#c89a1e"),
                            (98, "#2a6ac8", "#1a4a8a"),
                            (176, "#c82a2a", "#8a1a1a")]:
        d.rectangle([x + dx, y + 40, x + dx + 44, y + 92], fill=col)
        d.ellipse([x + dx, y + 34, x + dx + 44, y + 46], fill=dark)
        d.ellipse([x + dx + 6, y + 36, x + dx + 38, y + 44], fill="white")
        for my in (58, 74):
            d.line([x + dx, y + my, x + dx + 44, y + my], fill=dark,
                   width=1)
        for mx in (28, 52):
            d.ellipse([x + dx + mx - 6, y + 26, x + dx + mx + 6,
                       y + 38], fill="white", outline=INK)
    # one marble mid-air above the blue drum
    d.ellipse([x + 116, y + 16, x + 128, y + 28], fill="white",
              outline=INK)
    d.ellipse([x + 112, y + 30, x + 116, y + 34], fill="white",
              outline=INK)
    f_t = SANS_B(9)
    tag = "1 MARBLE = 1 VOTE"
    tw = int(text_w(f_t, tag)) + 10
    d.rectangle([x + w - tw - 4, y + h - 16, x + w - 4, y + h - 3],
                fill=NAVY)
    d.text((x + w - tw + 1, y + h - 15), tag, font=f_t, fill="white")


LEAD_SCENES = [scene_hormuz, scene_israel, scene_azores, scene_gambia]


def draw_leads(d):
    for col, lead in enumerate(LEADS):
        x0 = 10 + col * 252
        LEAD_SCENES[col](d, x0, 174, 242, 104)
        place_tag(d, x0, 174 + 104 - 13, lead.place_tag, SANS_B(8))
        f_k = SANS_B(10)
        assert text_w(f_k, lead.kicker) <= 242
        d.text((x0, 282), lead.kicker, font=f_k, fill=RED)
        f_h = SERIF_B(17)
        hl = wrap(f_h, lead.headline, 242)
        assert len(hl) <= 3, "lead headline wraps to 4 lines"
        draw_lines(d, x0, 296, hl, f_h, INK, 20)
        f_de = SANS(11)
        dl = wrap(f_de, lead.deck, 242)
        assert len(dl) <= 4, "lead deck wraps to 5 lines"
        draw_lines(d, x0, 362, dl, f_de, INK, 13)
        f_wl = SANS_B(9)
        d.text((x0, 420), "WHY IT MATTERS", font=f_wl, fill=RED)
        f_w = SANS(10)
        wl = wrap(f_w, lead.why, 242)
        assert len(wl) <= 2, "why line wraps to 3 lines"
        draw_lines(d, x0, 432, wl, f_w, INK, 13)
        pw = draw_pill(d, x0, 462, lead.pill, SANS_B(9))
        f_s = SANS(9)
        assert text_w(f_s, lead.source) <= 242 - pw - 6, "lead source too wide"
        d.text((x0 + pw + 6, 464), lead.source, font=f_s, fill=GREY)
    assert 10 + 3 * 252 + 242 <= 1014, "lead grid overflows"


# ---------------------------------------------------------------- mid scenes
# All inside a 242x52 box; nothing may cross it.

def scene_india(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill="#f2e6cf")
    d.rectangle([x + 30, y + 18, x + 210, y + 42], fill="#b56a3a")
    d.pieslice([x + 108, y + 0, x + 132, y + 22], 180, 360,
               fill="#d88a4a", outline="#8a4a22")
    for cx in (48, 70, 92, 158, 180, 202):
        d.rectangle([x + cx, y + 22, x + cx + 6, y + 42], fill="#f2e6cf")
    d.rectangle([x + 20, y + 42, x + 220, y + 46], fill="#8a4a22")
    d.rectangle([x, y + 46, x + w, y + 49], fill="#ff9933")
    d.rectangle([x, y + 49, x + w, y + 52], fill="#138808")
    f_b = SANS_B(10)
    d.ellipse([x + 206, y + 4, x + 238, y + 20], fill=NAVY)
    d.text((x + 212, y + 7), "7/28", font=f_b, fill="white")


def scene_australia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill="#ffd9a0")
    d.ellipse([x + 10, y + 4, x + 38, y + 32], fill="#ff7a1a")
    d.ellipse([x + 18, y + 12, x + 30, y + 24], fill="#ffc21a")
    d.rectangle([x, y + 38, x + w, y + h], fill="#a03a1a")
    # thermometer
    d.rectangle([x + 180, y + 8, x + 188, y + 40], fill="white",
                outline=RED, width=1)
    d.rectangle([x + 182, y + 16, x + 186, y + 38], fill=RED)
    d.ellipse([x + 176, y + 36, x + 192, y + 50], fill=RED)
    f_t = SANS_B(11)
    d.text((x + 196, y + 22), "46°", font=f_t, fill=RED)
    # small flame + eucalyptus silhouette
    d.polygon([(x + 130, y + 38), (x + 136, y + 26), (x + 142, y + 38)],
              fill="#ff7a1a")
    d.polygon([(x + 222, y + 38), (x + 230, y + 14), (x + 238, y + 38)],
              fill="#2a4a2a")


def scene_china(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill="#0a0a18")
    for (sx, sy) in [(20, 8), (60, 16), (100, 6), (150, 12), (210, 6)]:
        d.ellipse([x + sx - 1, y + sy - 1, x + sx + 1, y + sy + 1],
                  fill="white")
    for i in range(0, 200, 8):
        d.ellipse([x + 20 + i, y + 34 - i // 12, x + 22 + i,
                   y + 36 - i // 12], fill="#9fc0d8")
    # satellite: body + solar panels, top right
    d.rectangle([x + 180, y + 8, x + 200, y + 20], fill="#c8c8d8",
                outline="white")
    d.rectangle([x + 162, y + 11, x + 180, y + 17], fill="#2a6ac8")
    d.rectangle([x + 200, y + 11, x + 218, y + 17], fill="#2a6ac8")
    # missile with flame trail, mid left
    d.polygon([(x + 52, y + 26), (x + 66, y + 30), (x + 52, y + 34)],
              fill="white")
    d.polygon([(x + 40, y + 30), (x + 52, y + 26), (x + 52, y + 34)],
              fill="#ff7a1a")
    d.ellipse([x + 34, y + 28, x + 40, y + 32], fill="#ffc21a")
    # Earth curve along the bottom
    d.pieslice([x + 40, y + 44, x + 200, y + 90], 180, 360,
               fill="#2a6ac8")


def scene_ai(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill="#101c3a")
    for (lx, ly, llen) in [(14, 12, 40), (14, 40, 30), (180, 10, 30),
                           (190, 38, 34)]:
        d.line([x + lx, y + ly, x + lx + llen, y + ly], fill="#19b8c8",
               width=1)
        d.ellipse([x + lx + llen - 2, y + ly - 2, x + lx + llen + 2,
                   y + ly + 2], fill="#19b8c8")
    # padlock with a crack
    d.arc([x + 104, y + 8, x + 136, y + 26], 180, 360, fill="#ffd970",
          width=4)
    d.rectangle([x + 96, y + 22, x + 144, y + 46], fill="#ffd970")
    d.line([x + 120, y + 22, x + 114, y + 34, x + 124, y + 38,
            x + 116, y + 46], fill=RED, width=2)
    d.ellipse([x + 116, y + 28, x + 124, y + 36], fill=NAVY)
    f_b = SANS_B(9)
    d.text((x + 8, y + 38), "01", font=f_b, fill="#19b8c8")
    d.text((x + 220, y + 38), "10", font=f_b, fill="#19b8c8")


def scene_modi(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill="#d7e5ee")
    # Peace Tower silhouette behind centre
    d.rectangle([x + 112, y + 10, x + 128, y + 48], fill="#5a6a7a")
    d.polygon([(x + 110, y + 10), (x + 120, y + 0), (x + 130, y + 10)],
              fill="#5a6a7a")
    d.rectangle([x + 118, y + 20, x + 122, y + 28], fill="#f7f2e7")
    # India flag, left pole
    d.line([x + 20, y + 4, x + 20, y + 48], fill=INK, width=2)
    d.rectangle([x + 20, y + 6, x + 62, y + 14], fill="#ff9933")
    d.rectangle([x + 20, y + 14, x + 62, y + 22], fill="white")
    d.rectangle([x + 20, y + 22, x + 62, y + 30], fill="#138808")
    d.ellipse([x + 38, y + 14, x + 44, y + 20], fill=NAVY)
    # Canada flag, right pole
    d.line([x + 222, y + 4, x + 222, y + 48], fill=INK, width=2)
    d.rectangle([x + 180, y + 6, x + 196, y + 30], fill=RED)
    d.rectangle([x + 196, y + 6, x + 206, y + 30], fill="white")
    d.rectangle([x + 206, y + 6, x + 222, y + 30], fill=RED)
    d.polygon([(x + 201, y + 12), (x + 198, y + 20), (x + 201, y + 26),
               (x + 204, y + 20)], fill=RED)
    f_t = SANS_B(8)
    tag = "11–12 DEC"
    d.rectangle([x + 140, y + 40, x + 140 + int(text_w(f_t, tag)) + 8,
                 y + 51], fill=NAVY)
    d.text((x + 144, y + 42), tag, font=f_t, fill="white")


def scene_f1(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + 30], fill="#8ab8d8")
    d.ellipse([x + 150, y + 4, x + 174, y + 28], fill="#ffd970")
    d.rectangle([x, y + 30, x + w, y + h], fill="#222222")
    for wx in range(6, w - 6, 30):
        d.rectangle([x + wx, y + 40, x + wx + 14, y + 43], fill="white")
    # race car, low body + 4 wheels + rear wing
    d.polygon([(x + 30, y + 34), (x + 60, y + 28), (x + 110, y + 28),
               (x + 130, y + 34), (x + 128, y + 40), (x + 32, y + 40)],
              fill="#c01e24")
    d.rectangle([x + 118, y + 22, x + 130, y + 30], fill="#8a1a1a")
    d.rectangle([x + 62, y + 24, x + 84, y + 28], fill="#7ac8e8")
    for wx in (40, 62, 96, 118):
        d.ellipse([x + wx, y + 38, x + wx + 12, y + 50], fill=INK,
                  outline="#888888")
    # P1 board, clear of the number badge (badge is top-left)
    f_p = SANS_B(11)
    d.rectangle([x + 36, y + 6, x + 62, y + 22], fill="white",
                outline=INK)
    d.text((x + 41, y + 8), "P1", font=f_p, fill=INK)
    # checkered flag on a pole, right
    d.line([x + 200, y + 6, x + 200, y + 34], fill="#888888", width=2)
    for r in range(2):
        for c in range(3):
            col = INK if (r + c) % 2 == 0 else "white"
            d.rectangle([x + 200 + c * 7, y + 6 + r * 7,
                         x + 207 + c * 7, y + 13 + r * 7], fill=col)


def scene_riyadh(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill="#0d1b3a")
    for (sx, sy) in [(30, 8), (90, 14), (180, 6), (220, 16)]:
        d.ellipse([x + sx - 1, y + sy - 1, x + sx + 1, y + sy + 1],
                  fill="white")
    # skyline: dark towers + one tall spire with a red tip light
    for (tx, tw, th) in [(16, 26, 26), (52, 20, 34), (90, 30, 22),
                         (140, 18, 30)]:
        d.rectangle([x + tx, y + h - th, x + tx + tw, y + h],
                    fill="#1a2440", outline="#3a4a6a")
        for wy in range(h - th + 5, h - 3, 8):
            d.rectangle([x + tx + 4, y + wy, x + tx + 8, y + wy + 3],
                        fill="#ffd970")
    d.rectangle([x + 170, y + 4, x + 178, y + h], fill="#1a2440",
                outline="#3a4a6a")
    d.ellipse([x + 171, y + 2, x + 177, y + 8], fill=RED)
    # missile trail arc, kept INSIDE the scene box
    d.arc([x + 120, y + 2, x + 220, y + 44], 200, 340, fill=RED,
          width=3)
    # intercept burst star where the arc meets the sky
    bx, by = x + 208, y + 12
    d.polygon([(bx, by - 8), (bx + 2, by - 2), (bx + 8, by),
               (bx + 2, by + 2), (bx, by + 8), (bx - 2, by + 2),
               (bx - 8, by), (bx - 2, by - 2)], fill="#ffd970")
    d.ellipse([bx - 3, by - 3, bx + 3, by + 3], fill="#ff7a1a")


def scene_ukraine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill="#e8eef4")
    for wy in (40, 46):
        d.line([x + 10, y + wy, x + 90, y + wy], fill="#b8c8d8",
               width=2)
    # bare dark tree, left
    d.line([x + 30, y + 50, x + 30, y + 18], fill="#2a2a2a", width=3)
    for (bx1, by1, bx2, by2) in [(30, 34, 16, 20), (30, 28, 44, 14),
                                 (30, 40, 20, 30), (30, 24, 40, 12)]:
        d.line([x + bx1, y + by1, x + bx2, y + by2], fill="#2a2a2a",
               width=2)
    # calendar page: SPRING crossed out, NO DEAL YET below, uncrossed
    d.rectangle([x + 120, y + 6, x + 226, y + 46], fill="white",
                outline=INK, width=1)
    d.rectangle([x + 120, y + 6, x + 226, y + 12], fill=RED)
    f_c = SANS_B(11)
    d.text((x + 173 - text_w(f_c, "SPRING") / 2, y + 15), "SPRING",
           font=f_c, fill=INK)
    d.line([x + 134, y + 22, x + 212, y + 22], fill=RED, width=2)
    f_n = SANS_B(9)
    d.text((x + 173 - text_w(f_n, "NO DEAL YET") / 2, y + 30),
           "NO DEAL YET", font=f_n, fill=RED)


MID_SCENES = [scene_india, scene_australia, scene_china, scene_ai,
              scene_modi, scene_f1, scene_riyadh, scene_ukraine]


def draw_mids(d):
    d.text((10, 482), "MORE ON SUNDAY — 8 MORE STORIES",
           font=SANS_B(12), fill=NAVY)
    for row in range(2):
        for col in range(4):
            mid = MIDS[row * 4 + col]
            x0 = 10 + col * 252
            ry = 496 + row * 128
            MID_SCENES[row * 4 + col](d, x0, ry, 242, 52)
            badge(d, x0 + 11, ry + 11, 10, mid.no, SANS_B(10))
            f_k = SANS_B(9)
            assert text_w(f_k, mid.kicker) <= 242
            d.text((x0, ry + 56), mid.kicker, font=f_k, fill=RED)
            f_h = SANS_B(12)
            assert text_w(f_h, mid.headline) <= 242, (
                "mid headline too wide: %r" % mid.headline)
            d.text((x0, ry + 70), mid.headline, font=f_h, fill=INK)
            f_de = SANS(10)
            dl = wrap(f_de, mid.deck, 242)
            assert len(dl) <= 2, "mid deck wraps to 3 lines"
            draw_lines(d, x0, ry + 87, dl, f_de, INK, 12)
            pw = draw_pill(d, x0, ry + 112, mid.pill, SANS_B(8))
            f_s = SANS(8)
            assert text_w(f_s, mid.source) <= 242 - pw - 6, (
                "mid source too wide: %r" % mid.source)
            d.text((x0 + pw + 6, ry + 113), mid.source, font=f_s,
                   fill=GREY)
    assert 10 + 3 * 252 + 242 <= 1014, "mid grid overflows"


# ---------------------------------------------------------------- map

# Continent polygons as (lon, lat) — equirectangular projection onto
# the map sea rect (x 14–332, y 774–930).
NA = [(-168, 66), (-165, 60), (-158, 58), (-152, 60), (-140, 60),
      (-135, 58), (-130, 54), (-125, 49), (-124, 42), (-120, 34),
      (-114, 29), (-110, 24), (-105, 20), (-97, 16), (-92, 15),
      (-86, 12), (-83, 9), (-80, 8), (-77, 8), (-80, 13), (-84, 16),
      (-87, 21), (-90, 21), (-91, 19), (-97, 26), (-93, 30), (-89, 30),
      (-84, 30), (-81, 26), (-80, 32), (-76, 35), (-74, 40), (-70, 42),
      (-66, 45), (-60, 47), (-65, 50), (-60, 52), (-64, 58), (-68, 58),
      (-72, 62), (-78, 62), (-85, 66), (-92, 66), (-95, 69), (-110, 68),
      (-125, 70), (-140, 70), (-155, 71), (-165, 68)]
SA = [(-77, 8), (-80, 4), (-81, -3), (-80, -6), (-77, -12), (-72, -18),
      (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -50),
      (-70, -54), (-66, -55), (-68, -50), (-65, -45), (-62, -41),
      (-58, -35), (-52, -32), (-48, -28), (-41, -23), (-35, -18),
      (-35, -9), (-40, -5), (-44, -3), (-50, 0), (-53, 4), (-58, 6),
      (-62, 9), (-68, 11), (-72, 12), (-76, 10)]
EU = [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (0, 50),
      (2, 51), (5, 53), (8, 57), (10, 59), (6, 60), (5, 62), (10, 64),
      (13, 66), (18, 69), (25, 71), (30, 70), (32, 68), (28, 65),
      (24, 60), (21, 55), (18, 54), (14, 54), (12, 50), (14, 45),
      (19, 42), (23, 40), (26, 38), (23, 36), (16, 38), (15, 40),
      (12, 42), (10, 44), (8, 44), (3, 43), (0, 40), (-2, 37),
      (-6, 36), (-9, 37)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-2, 57), (0, 53),
      (1, 51), (-2, 51), (-4, 50)]
ICELAND = [(-22, 64), (-18, 63), (-14, 64), (-15, 66), (-19, 66),
           (-22, 65)]
AF = [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-16, 12),
      (-13, 8), (-8, 5), (-4, 5), (2, 6), (6, 4), (9, 4), (9, 0),
      (12, -5), (13, -10), (12, -17), (14, -22), (16, -28), (19, -34),
      (25, -34), (28, -33), (32, -29), (35, -24), (40, -16), (40, -10),
      (42, -4), (46, 0), (51, 2), (51, 11), (46, 11), (43, 12),
      (40, 15), (39, 18), (37, 22), (35, 28), (33, 31), (30, 32),
      (25, 32), (20, 32), (15, 32), (10, 34), (6, 37), (0, 36)]
AS = [(27, 41), (30, 36), (36, 36), (35, 31), (39, 21), (43, 12),
      (45, 13), (48, 14), (52, 15), (55, 17), (57, 20), (59, 23),
      (57, 26), (54, 26), (52, 25), (50, 26), (48, 29), (48, 30),
      (56, 27), (58, 25), (61, 25), (66, 25), (68, 23), (70, 21),
      (72, 20), (73, 16), (75, 13), (77, 8), (80, 7), (80, 10),
      (80, 15), (83, 18), (86, 20), (89, 22), (92, 20), (94, 17),
      (97, 15), (98, 11), (99, 8), (101, 6), (103, 2), (104, 1),
      (103, 3), (101, 7), (100, 10), (100, 13), (103, 10), (105, 9),
      (106, 11), (109, 13), (109, 16), (106, 20), (108, 21), (110, 20),
      (112, 21), (114, 22), (116, 23), (118, 25), (120, 28), (121, 31),
      (120, 34), (122, 37), (124, 40), (127, 40), (130, 42), (132, 43),
      (135, 44), (138, 46), (141, 50), (142, 54), (141, 59), (137, 55),
      (135, 59), (130, 62), (125, 68), (120, 70), (115, 72), (110, 73),
      (105, 76), (100, 76), (95, 75), (90, 75), (85, 74), (80, 73),
      (75, 72), (70, 72), (68, 70), (66, 69), (62, 68), (58, 68),
      (55, 68), (50, 69), (45, 68), (40, 67), (35, 66), (32, 69),
      (30, 64), (28, 60), (30, 55), (32, 52), (35, 50), (38, 48),
      (40, 46), (42, 44), (40, 42), (36, 41), (33, 41), (30, 41)]
JP = [(130, 31), (132, 33), (134, 34), (136, 35), (138, 35), (140, 37),
      (141, 39), (141, 41), (143, 42), (141, 44), (140, 42), (139, 39),
      (137, 37), (135, 34), (133, 34), (131, 32)]
AU = [(113, -22), (114, -30), (115, -33), (118, -35), (124, -33),
      (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
      (142, -39), (146, -39), (148, -38), (150, -37), (150, -34),
      (153, -32), (153, -27), (150, -23), (146, -19), (142, -15),
      (142, -11), (137, -12), (135, -12), (132, -11), (130, -13),
      (126, -14), (122, -17), (118, -20), (114, -22)]
MADAGASCAR = [(44, -16), (47, -15), (50, -16), (50, -20), (48, -24),
              (45, -25), (43, -22)]
NZ = [(167, -45), (170, -43), (174, -41), (176, -38), (178, -38),
      (175, -40), (172, -43), (168, -46)]
SUMATRA = [(95, 5), (100, 0), (104, -3), (106, -6), (103, -5),
           (99, 0), (96, 4)]
BORNEO = [(109, 1), (113, 4), (117, 6), (119, 1), (117, -3),
          (113, -3), (110, -1)]
NEWGUINEA = [(131, -1), (136, -2), (141, -3), (141, -8), (136, -8),
             (132, -4)]
ARABIA = [(35, 31), (39, 21), (43, 12), (45, 13), (48, 14), (52, 15),
          (55, 17), (57, 20), (59, 23), (57, 26), (54, 26), (52, 25),
          (50, 26), (48, 29), (48, 30), (44, 29), (42, 25), (39, 29),
          (36, 32)]
LEVANT = [(34, 31), (36, 31), (36, 33), (34, 33)]


def project(lon, lat):
    return (14 + (lon + 170) / 360 * 318,
            774 + (75 - lat) / 130 * 156)


def draw_map(d):
    d.text((10, 756), "WHERE SUNDAY HAPPENED — pins = story nos.",
           font=SANS_B(11), fill=NAVY)
    d.rectangle([14, 774, 332, 930], fill=SEA)
    land = [(NA, "#d8c9a3"), (SA, "#d8c9a3"), (EU, "#b9c4a3"),
            (UK, "#b9c4a3"), (ICELAND, "#b9c4a3"), (AF, "#e0c48f"),
            (AS, "#d3b98a"), (JP, "#d3b98a"), (AU, "#c9b18a"),
            (MADAGASCAR, "#e0c48f"), (NZ, "#c9b18a"),
            (SUMATRA, "#d3b98a"), (BORNEO, "#d3b98a"),
            (NEWGUINEA, "#d3b98a")]
    for poly, tint in land:
        pts = [project(lon, lat) for (lon, lat) in poly]
        d.polygon(pts, fill=tint, outline="#8a7a55")
    check_pins(MAP_PINS, 12, "map", 14, 774, 332, 930)
    for (n, px, py) in MAP_PINS:
        badge(d, px, py, 8, n, SANS_B(9))
    # Middle East zoom inset (red border, like the top entries)
    d.rectangle([178, 856, 288, 928], fill="white", outline=RED,
                width=2)
    d.text((182, 859), "MIDDLE EAST ZOOM", font=SANS_B(8), fill=NAVY)
    d.rectangle([182, 870, 284, 924], fill=SEA)

    def zproject(lon, lat):
        return (182 + (lon - 25) / 40 * 102,
                870 + (42 - lat) / 30 * 56)

    for poly in (ARABIA, LEVANT):
        pts = [zproject(lon, lat) for (lon, lat) in poly]
        d.polygon(pts, fill="#d3b98a", outline="#8a7a55")
    check_pins(ZOOM_PINS, 14, "zoom", 182, 870, 284, 924)
    for (n, px, py) in ZOOM_PINS:
        badge(d, px, py, 7, n, SANS_B(8))


# ---------------------------------------------------------------- briefs

def draw_briefs(d):
    d.text((346, 756), "ALSO ON SUNDAY 6 DECEMBER — 21 MORE STORIES",
           font=SANS_B(11), fill=NAVY)
    f_place = SANS_B(10)
    f_text = SANS(10)
    f_tag = SANS_B(8)
    for i, brief in enumerate(BRIEFS):
        col = 0 if i < 11 else 1
        row = i if i < 11 else i - 11
        x0 = 346 if col == 0 else 684
        y = 774 + row * 15
        tagw = text_w(f_tag, brief.tag)
        assert text_w(f_place, brief.text.split(" — ")[0] + " — ") + \
            text_w(f_text, brief.text.split(" — ", 1)[1]) + tagw + 6 <= 330, (
            "brief too wide: %r" % brief.text)
        place, rest = brief.text.split(" — ", 1)
        d.text((x0, y), place + " — ", font=f_place, fill=INK)
        d.text((x0 + text_w(f_place, place + " — "), y), rest,
               font=f_text, fill=INK)
        d.text((x0 + 330 - tagw, y + 1), brief.tag, font=f_tag,
               fill=GREY)
    assert 774 + 10 * 15 + 10 <= 934, "briefs overflow the band"


# ---------------------------------------------------------------- bottom

def draw_date_check(d):
    d.rectangle([10, 936, 1014, 982], fill="white", outline=RED,
                width=2)
    f_lab = SANS_B(11)
    d.text((20, 944), "DATE CHECK", font=f_lab, fill=RED)
    f_t = SANS(11)
    lines = wrap(f_t, DATE_CHECK, 860)
    assert len(lines) <= 3, "DATE CHECK wraps to 4 lines"
    draw_lines(d, 140, 942, lines, f_t, INK, 13)


def draw_footer(d):
    f = SANS(9)
    lines = wrap(f, FOOTER, 1004)
    assert len(lines) <= 3, "footer wraps to 4 lines"
    draw_lines(d, 10, 984, lines, f, GREY, 10)
    assert 984 + len(lines) * 10 <= 1014, "footer overflows the page"


def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_top(d)
    draw_masthead(d)
    draw_numbers(d)
    draw_timeline(d)
    draw_leads(d)
    draw_mids(d)
    draw_map(d)
    draw_briefs(d)
    draw_date_check(d)
    draw_footer(d)
    return img


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(outdir, exist_ok=True)
    img = draw()
    path = os.path.join(outdir, "entry.png")
    img.save(path, "PNG")
    print("wrote %s" % path)


if __name__ == "__main__":
    main()
