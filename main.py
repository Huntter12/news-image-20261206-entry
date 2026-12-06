#!/usr/bin/env python3
"""THE WORLD IN ONE DAY - Sunday 6 December 2026.

Draws a one-day newspaper front page summing up the verified world news of
Sunday 6 December 2026. Pure Python 3.13 stdlib + Pillow. Deterministic: no
randomness, no clock, no network. Writes 1024x1024 PNG to $MAKEFUN_OUTPUT_DIR.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")

PAPER = (248, 244, 233)
INK = (22, 35, 63)
NAVY = (27, 58, 92)
NAVY_D = (16, 36, 60)
RED = (176, 42, 48)
GOLD = (200, 162, 74)
GREY = (92, 96, 104)
LIGHT = (233, 228, 214)
GREEN = (31, 122, 66)
AMBER = (176, 120, 20)
BLUE = (43, 108, 178)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def fit_font(draw, text, path, start, max_w, floor=8):
    """Largest font size (<= start) at which text fits max_w on one line."""
    size = start
    while size > floor:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 1
    return font(path, floor)


def wrap(draw, text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def pill(d, x, y, text, bg, fg, size=10):
    f = font(SANS_B, size)
    tw = d.textlength(text, font=f)
    w = int(tw) + 12
    d.rounded_rectangle([x, y, x + w, y + 17], radius=8, fill=bg)
    d.text((x + 6, y + 3), text, font=f, fill=fg)
    return w


PILL_STYLE = {
    "RESOLVED": (GREEN, (255, 255, 255)),
    "ONGOING": (AMBER, (255, 255, 255)),
    "CLAIM": (BLUE, (255, 255, 255)),
    "COUNTING": (NAVY, (255, 255, 255)),
    "REPORTED": (GREY, (255, 255, 255)),
}

LEADS = [
    {
        "num": 1, "scene": "squad", "pill": "RESOLVED",
        "kicker": "FORT HOOD, TEXAS  |  USA",
        "headline": "FIRING SQUAD ENDS 17-YEAR WAIT",
        "deck": [
            "Ex-Army Maj. Nidal Hasan, 56, was executed by a 14-soldier",
            "firing squad at 1:17 p.m. Saturday — the first US military",
            "firing squad since World War II. He killed 13 people at",
            "Fort Hood in 2009; 55 victims and relatives watched.",
        ],
    },
    {
        "num": 2, "scene": "mine", "pill": "RESOLVED",
        "kicker": "REKO DIQ, BALOCHISTAN  |  PAKISTAN",
        "headline": "EIGHT HOSTAGES EXECUTED AT MINE",
        "deck": [
            "Gunmen stormed Barrick's copper-gold mine camp and seized",
            "about 30 workers. Eight hostages — one Australian, two",
            "South Africans, five Pakistanis — were executed. All seven",
            "attackers were killed; the rest were rescued.",
        ],
    },
    {
        "num": 3, "scene": "tunnel", "pill": "RESOLVED",
        "kicker": "FUJIAN  |  CHINA",
        "headline": "26 DIE IN TUNNEL INFERNO",
        "deck": [
            "A truck tyre caught fire in the 2.4 km Jikeng tunnel late",
            "Friday, filling it with thick smoke. All 26 dead were",
            "passengers on the bus trapped behind the truck; 10 more",
            "were hurt. Five people detained; the toll is confirmed.",
        ],
    },
]

MIDS = [
    {"num": 4, "scene": "jet", "pill": "ONGOING", "badge": "HORMUZ",
     "headline": "F-16 DOWN, PILOT SAVED BY DRONE BOAT",
     "why": "Cause disputed: US probes shootdown or friendly fire; Iran blames another US jet."},
    {"num": 5, "scene": "ukraine", "pill": "CLAIM", "badge": "UKRAINE",
     "headline": "MI6: 600,000 RUSSIAN TROOPS KILLED",
     "why": "Chief Metreweli puts total Russian casualties at 1.6m, 50,000 a month."},
    {"num": 6, "scene": "riyadh", "pill": "ONGOING", "badge": "RIYADH",
     "headline": "MISSILE AT RIYADH INTERCEPTED",
     "why": "Third straight night of Houthi attacks; coalition vows a 'decisive response'."},
    {"num": 7, "scene": "space", "pill": "REPORTED", "badge": "SPACE",
     "headline": "CHINA FIRED A WEAPON FROM ORBIT",
     "why": "Satellite tried to intercept an Earth missile; US admiral calls it 'brazen'."},
    {"num": 8, "scene": "gambia", "pill": "COUNTING", "badge": "THE GAMBIA",
     "headline": "GAMBIA VOTES WITH MARBLES",
     "why": "Polls closed; Barrow seeks a third term. 1.1m voters, results expected Sunday."},
    {"num": 9, "scene": "court", "pill": "RESOLVED", "badge": "WASHINGTON",
     "headline": "BOLTON JAILED; WALTZ TO PODIUM",
     "why": "Bolton gets 6 months + $2.25m fine; Waltz named press secretary from 1 January."},
    {"num": 10, "scene": "chip", "pill": "RESOLVED", "badge": "MARKETS",
     "headline": "NVIDIA DELAYS FILING, SHARES -7.8%",
     "why": "Chipmaker admits 'material weaknesses' in its financial controls; probe widens."},
    {"num": 11, "scene": "sarov", "pill": "RESOLVED", "badge": "RUSSIA",
     "headline": "FIRE AT NUCLEAR CENTRE KILLS FIVE",
     "why": "Blaze at Russia's main nuclear weapons research centre in Sarov, east of Moscow."},
    {"num": 12, "scene": "hk", "pill": "RESOLVED", "badge": "HONG KONG",
     "headline": "ABBY CHOI KILLERS JAILED FOR LIFE",
     "why": "Ex-husband and two in-laws convicted of murder; judge called it 'slaughter'."},
    {"num": 13, "scene": "brasil", "pill": "RESOLVED", "badge": "BRAZIL",
     "headline": "BOLSONARO LEAVES HOSPITAL",
     "why": "Ex-president, 71, goes home to house arrest while serving a 27-year sentence."},
]

BRIEFS = [
    ("G20", "Putin unlikely at Florida summit, 14–15 Dec", "Russia to send FM Lavrov instead — Trump"),
    ("SHUTDOWN", "Democrats seek leverage over Iran war", "in US government funding talks"),
    ("CALIFORNIA", "Trump renames forest for John Wayne", "San Bernardino forest + Santiago Peak renamed"),
    ("NEW YORK", "Mangione lawyers ask 25-year maximum", "in sentencing filing"),
    ("ATHENS", "Greece tax site briefly offline", "after a cyber-attack"),
    ("BEIRUT", "Hezbollah launches political movement", "to defend its existence, it says"),
    ("GENEVA", "UN: Israel, Hezbollah may have committed", "war crimes in the Lebanon conflict"),
    ("VATICAN", "Report: nuns and friars abused", "by superiors, Vatican inquiry finds"),
    ("AI", "AI needs swift government action", "warns DeepMind backer Jaan Tallinn"),
    ("SINGAPORE", "Australia–Singapore AI testing pact", "plus cross-border data flows"),
    ("SYDNEY", "Heatwave hits 41°C; Bondi air curbs today", "restrictions 3–10:30 p.m. local"),
    ("MELBOURNE", "Monash IVF patient data stolen", "in a cyber attack, clinic confirms"),
    ("AUSTRALIA", "Woolworths rewards hacked", "details of 14m Australians exposed"),
    ("INDIA", "Modi at police chiefs' talks in Tirupati", "KL Rahul named ODI vice-captain"),
    ("UNESCO", "Henna named Intangible Heritage", "taking India's total to 17"),
    ("CHESS", "Gukesh draws game 8 vs Sindarov", "at the World Chess Championship"),
    ("CRICKET", "Sixers win third WBBL title", "beat Perth Scorchers by one wicket"),
    ("FOOTBALL", "Man Utd 3–1 Coventry", "protest delayed kick-off 95 minutes"),
    ("BALI", "Indonesia shows $194bn pipeline", "at the inaugural New Asia Forum"),
]

STATS = [
    ("600,000+", "Russian troops killed, MI6 says"),
    ("26", "killed in China tunnel fire"),
    ("8", "hostages executed in Pakistan"),
    ("1.1m", "voters in Gambia's marble ballot"),
    ("5", "killed in Sarov nuclear fire"),
]

TIMELINE = [
    ("FRI 23:50", "Fujian tunnel fire starts"),
    ("SAT 08:00", "Gambia polls open"),
    ("SAT 13:17", "Hasan executed, Fort Hood"),
    ("SAT 17:00", "Gambia polls close"),
    ("SAT NIGHT", "Saudi 'decisive response'"),
]

PINS = [  # lon, lat, story number, dx, dy (px nudge to keep pins legible)
    (-97.8, 31.1, 1, 0, 0), (62.0, 29.0, 2, 0, 0), (119.5, 27.3, 3, 0, 0),
    (56.5, 26.5, 4, 4, 12), (30.5, 50.4, 5, -6, -10), (46.7, 24.7, 6, -10, 2),
    (116.4, 39.9, 7, 8, -4), (-16.6, 13.5, 8, 0, 0), (-77.0, 38.9, 9, 0, 0),
    (-121.9, 37.4, 10, 0, 0), (43.3, 54.9, 11, 10, -8), (114.2, 22.3, 12, 0, 0),
    (-47.9, -15.8, 13, 0, 0),
]

# ---------------------------------------------------------------- scenes
def _sky(d, x, y, w, h, top, bot):
    for i in range(h):
        t = i / max(1, h - 1)
        c = tuple(int(top[j] + (bot[j] - top[j]) * t) for j in range(3))
        d.line([(x, y + i), (x + w, y + i)], fill=c)


def _label(d, x, y, w, text, bg=INK):
    if not SHOW_LABEL[0]:
        return
    f = font(SANS_B, 10)
    tw = d.textlength(text, font=f)
    d.rectangle([x, y, x + tw + 10, y + 15], fill=bg)
    d.text((x + 5, y + 2), text, font=f, fill=(255, 255, 255))


def scene_squad(d, x, y, w, h):
    _sky(d, x, y, w, h, (214, 196, 160), (150, 120, 90))
    d.rectangle([x, y + h - 52, x + w, y + h], fill=(120, 96, 72))
    d.rectangle([x, y + h - 52, x + w, y + h - 46], fill=(90, 70, 50))
    for i in range(3):  # firing squad
        fx = x + 24 + i * 34
        d.ellipse([fx, y + h - 108, fx + 14, y + h - 94], fill=(60, 48, 38))
        d.rectangle([fx + 2, y + h - 94, fx + 12, y + h - 56], fill=(74, 62, 50))
        d.line([(fx + 12, y + h - 82), (fx + 46, y + h - 88)], fill=(40, 32, 26), width=4)
    cx = x + w - 78  # seated figure, hooded
    d.ellipse([cx, y + h - 100, cx + 16, y + h - 84], fill=(240, 236, 224))
    d.rectangle([cx + 1, y + h - 84, cx + 15, y + h - 54], fill=(52, 52, 58))
    d.rectangle([cx - 6, y + h - 54, cx + 22, y + h - 48], fill=(52, 52, 58))
    _label(d, x + 6, y + 6, w, "FORT HOOD")


def scene_mine(d, x, y, w, h):
    _sky(d, x, y, w, h, (176, 204, 228), (226, 214, 190))
    d.polygon([(x, y + h), (x + w * 0.30, y + 18), (x + w * 0.55, y + h)], fill=(150, 122, 88))
    d.polygon([(x + w * 0.42, y + h), (x + w * 0.72, y + 8), (x + w, y + h)], fill=(132, 104, 74))
    d.polygon([(x + w * 0.30, y + h), (x + w * 0.55, y + 40), (x + w * 0.80, y + h)],
              fill=(96, 78, 58))
    for i, ty in enumerate((0, 14, 28)):
        d.line([(x + w * 0.36, y + h - 46 + ty), (x + w * 0.74, y + h - 46 + ty)],
               fill=(70, 56, 42), width=3)
    d.rectangle([x + w - 66, y + h - 34, x + w - 18, y + h - 14], fill=(176, 42, 48))
    d.rectangle([x + w - 62, y + h - 30, x + w - 48, y + h - 20], fill=(240, 236, 224))
    d.rectangle([x + w - 40, y + h - 30, x + w - 24, y + h - 20], fill=(240, 236, 224))
    d.ellipse([x + w - 60, y + h - 12, x + w - 52, y + h - 4], fill=(30, 30, 30))
    d.ellipse([x + w - 30, y + h - 12, x + w - 22, y + h - 4], fill=(30, 30, 30))
    _label(d, x + 6, y + 6, w, "REKO DIQ")


def scene_tunnel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 38, 44))
    d.pieslice([x + 8, y + 6, x + w - 8, y + h + 30], 180, 360, fill=(84, 84, 92))
    d.pieslice([x + 26, y + 22, x + w - 26, y + h + 22], 180, 360, fill=(24, 24, 28))
    d.rectangle([x + w * 0.30, y + h - 58, x + w * 0.72, y + h - 26], fill=(52, 92, 150))
    for i in range(4):
        d.rectangle([x + w * 0.33 + i * 26, y + h - 52, x + w * 0.33 + i * 26 + 16,
                     y + h - 40], fill=(180, 214, 240))
    for fx, fy, r in ((0.42, 0.62, 16), (0.52, 0.55, 20), (0.62, 0.64, 14)):
        d.ellipse([x + w * fx - r, y + h * fy - r, x + w * fx + r, y + h * fy + r],
                  fill=(240, 120, 20))
        d.ellipse([x + w * fx - r // 2, y + h * fy - r // 2, x + w * fx + r // 2,
                   y + h * fy + r // 2], fill=(250, 200, 60))
    d.ellipse([x + w * 0.80, y + 12, x + w * 0.86, y + 24], fill=(120, 120, 126))
    d.ellipse([x + w * 0.88, y + 22, x + w * 0.95, y + 36], fill=(100, 100, 106))
    _label(d, x + 6, y + 6, w, "FUJIAN TUNNEL")


def scene_jet(d, x, y, w, h):
    _sky(d, x, y, w, h, (150, 186, 220), (222, 232, 238))
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(44, 96, 140))
    for i in range(4):
        d.arc([x - 20 + i * 52, y + h - 40, x + 30 + i * 52, y + h - 18],
              200, 340, fill=(255, 255, 255), width=3)
    jx, jy = x + w * 0.42, y + h * 0.34
    d.polygon([(jx, jy - 6), (jx + 66, jy + 2), (jx, jy + 10)], fill=(70, 78, 88))
    d.polygon([(jx + 8, jy - 6), (jx + 22, jy - 26), (jx + 30, jy - 6)], fill=(70, 78, 88))
    d.polygon([(jx + 8, jy + 8), (jx + 22, jy + 26), (jx + 30, jy + 8)], fill=(70, 78, 88))
    d.ellipse([jx + 62, jy - 3, jx + 72, jy + 7], fill=(240, 120, 20))
    d.rectangle([x + w - 62, y + h - 26, x + w - 14, y + h - 16], fill=(240, 236, 224))
    d.rectangle([x + w - 52, y + h - 34, x + w - 46, y + h - 26], fill=(240, 236, 224))
    _label(d, x + 6, y + 6, w, "STRAIT OF HORMUZ")


def scene_ukraine(d, x, y, w, h):
    _sky(d, x, y, w, h, (80, 140, 200), (140, 180, 220))
    d.rectangle([x, y + h - 40, x + w, y + h], fill=(232, 196, 60))
    for i in range(9):
        wx = x + 12 + i * 20
        d.line([(wx, y + h - 40), (wx + 4, y + h - 58)], fill=(200, 160, 30), width=2)
    d.ellipse([x + w - 52, y + 10, x + w - 20, y + 42], fill=(250, 220, 90))
    d.polygon([(x + 16, y + 14), (x + 44, y + 14), (x + 44, y + 52),
               (x + 30, y + 66), (x + 16, y + 52)], fill=(27, 58, 92))
    d.text((x + 26, y + 26), "*", font=font(SANS_B, 22), fill=(250, 220, 90))
    _label(d, x + 56, y + 6, w, "KYIV")


def scene_riyadh(d, x, y, w, h):
    _sky(d, x, y, w, h, (30, 42, 66), (90, 96, 120))
    for i in range(30):
        sx = x + (i * 37) % w
        sy = y + (i * 23) % (h - 40)
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    base = y + h - 30
    d.rectangle([x + 12, base - 66, x + 34, base], fill=(16, 24, 44))
    d.rectangle([x + 44, base - 88, x + 66, base], fill=(16, 24, 44))
    d.polygon([(x + 44, base - 88), (x + 55, base - 108), (x + 66, base - 88)],
              fill=(16, 24, 44))
    d.rectangle([x + 76, base - 54, x + 96, base], fill=(16, 24, 44))
    d.rectangle([x + w - 46, base - 74, x + w - 22, base], fill=(16, 24, 44))
    for wx in (18, 50, 82, w - 40):
        d.rectangle([x + wx, base - 60, x + wx + 4, base - 52], fill=(250, 220, 90))
    d.line([(x + w * 0.55, y + 8), (x + w * 0.42, y + h * 0.55)], fill=(240, 120, 20), width=3)
    d.ellipse([x + w * 0.36, y + h * 0.48, x + w * 0.48, y + h * 0.62], fill=(250, 200, 60))
    d.ellipse([x + w * 0.40, y + h * 0.52, x + w * 0.44, y + h * 0.58], fill=(255, 255, 255))
    _label(d, x + 6, y + 6, w, "RIYADH")


def scene_space(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 14, 28))
    for i in range(36):
        sx = x + (i * 53) % w
        sy = y + (i * 29) % h
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    d.arc([x - w // 2, y + h - 26, x + w // 2 + 40, y + h + 60], 270, 360,
          fill=(70, 130, 190), width=14)
    cx, cy = x + w * 0.62, y + h * 0.34
    d.rectangle([cx - 12, cy - 8, cx + 12, cy + 8], fill=(180, 186, 196))
    d.rectangle([cx - 34, cy - 5, cx - 12, cy + 5], fill=(43, 108, 178))
    d.rectangle([cx + 12, cy - 5, cx + 34, cy + 5], fill=(43, 108, 178))
    d.line([(cx, cy + 8), (cx - 26, cy + 40)], fill=(250, 200, 60), width=3)
    d.ellipse([cx - 32, cy + 36, cx - 20, cy + 48], fill=(240, 120, 20))
    _label(d, x + 6, y + 6, w, "ORBIT")


def scene_gambia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 236, 224))
    d.rectangle([x, y, x + w, y + h * 0.30], fill=(206, 40, 44))
    d.rectangle([x, y + h * 0.30, x + w, y + h * 0.44], fill=(43, 108, 178))
    d.rectangle([x, y + h * 0.44, x + w, y + h * 0.58], fill=(31, 122, 66))
    dx, dy = x + w * 0.5, y + h * 0.72
    d.rectangle([dx - 26, dy - 6, dx + 26, dy + 22], fill=(120, 122, 128))
    d.ellipse([dx - 26, dy - 12, dx + 26, dy + 2], fill=(90, 92, 98))
    d.ellipse([dx - 5, dy - 34, dx + 5, dy - 24], fill=(176, 42, 48))
    d.line([(dx, dy - 24), (dx, dy - 12)], fill=(120, 120, 120), width=2)
    if SCENE_TARGET[0] > 200:
        d.text((x + 8, y + h - 18), "1.1m VOTERS  •  MARBLES IN DRUMS",
               font=font(SANS_B, 9), fill=INK)
    _label(d, x + 6, y + 6, w, "BANJUL")


def scene_court(d, x, y, w, h):
    _sky(d, x, y, w, h, (226, 220, 204), (200, 190, 170))
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(120, 110, 96))
    d.polygon([(x + w * 0.5, y + 8), (x + w - 12, y + 34), (x + 12, y + 34)],
              fill=(240, 236, 224))
    d.rectangle([x + 12, y + 34, x + w - 12, y + 42], fill=(220, 214, 200))
    for i in range(4):
        cx = x + 26 + i * 46
        d.rectangle([cx, y + 42, cx + 12, y + h - 18], fill=(240, 236, 224))
    d.rectangle([x + w - 52, y + h - 44, x + w - 14, y + h - 34], fill=(120, 82, 40))
    d.rectangle([x + w - 46, y + h - 56, x + w - 20, y + h - 44], fill=(96, 64, 32))
    _label(d, x + 6, y + 6, w, "WASHINGTON")


def scene_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 36, 60))
    for i in range(5):
        gy = y + 14 + i * 16
        d.line([(x + 8, gy), (x + w - 8, gy)], fill=(40, 64, 96), width=1)
    pts = [(x + 10, y + 18), (x + w * 0.35, y + 22), (x + w * 0.55, y + 16),
           (x + w * 0.72, y + 44), (x + w - 12, y + h - 16)]
    d.line(pts, fill=(240, 80, 60), width=4, joint="curve")
    d.ellipse([pts[-1][0] - 4, pts[-1][1] - 4, pts[-1][0] + 4, pts[-1][1] + 4],
              fill=(240, 80, 60))
    d.rectangle([x + 12, y + h - 34, x + 44, y + h - 8], fill=(43, 108, 178))
    d.rectangle([x + 18, y + h - 28, x + 38, y + h - 14], fill=(120, 180, 230))
    d.text((x + 52, y + h - 30), "-7.8%", font=font(SANS_B, 16), fill=(240, 120, 90))
    _label(d, x + 6, y + 6, w, "NASDAQ")


def scene_sarov(d, x, y, w, h):
    _sky(d, x, y, w, h, (150, 160, 170), (200, 200, 196))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(96, 100, 96))
    d.rectangle([x + 18, y + h - 66, x + w - 18, y + h - 26], fill=(200, 198, 190))
    d.pieslice([x + w * 0.32, y + h - 92, x + w * 0.68, y + h - 26], 180, 360,
               fill=(150, 148, 140))
    for i in range(6):
        fx = x + 24 + i * 28
        d.line([(fx, y + h - 26), (fx, y + h - 8)], fill=(60, 60, 60), width=2)
    for fx, fy, r in ((0.30, 0.42, 10), (0.38, 0.36, 13), (0.46, 0.44, 9)):
        d.ellipse([x + w * fx - r, y + h * fy - r, x + w * fx + r, y + h * fy + r],
                  fill=(240, 120, 20))
    _label(d, x + 6, y + 6, w, "SAROV")


def scene_hk(d, x, y, w, h):
    _sky(d, x, y, w, h, (250, 196, 120), (220, 120, 80))
    base = y + h - 22
    for bx, bw, bh in ((8, 22, 52), (34, 16, 74), (54, 26, 60), (84, 18, 84),
                       (106, 24, 66), (134, 16, 48)):
        d.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(60, 52, 60))
        for wy in range(base - bh + 8, base - 6, 12):
            d.rectangle([x + bx + 4, wy, x + bx + 9, wy + 5], fill=(250, 220, 90))
    d.rectangle([x, base, x + w, y + h], fill=(40, 60, 90))
    d.rectangle([x + w - 44, y + 8, x + w - 40, y + 30], fill=(200, 162, 74))
    d.rectangle([x + w - 58, y + 30, x + w - 26, y + 34], fill=(200, 162, 74))
    d.rectangle([x + w - 48, y + 34, x + w - 36, y + 44], fill=(200, 162, 74))
    _label(d, x + 6, y + 6, w, "HONG KONG")


def scene_brasil(d, x, y, w, h):
    _sky(d, x, y, w, h, (140, 200, 230), (220, 232, 220))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(90, 140, 90))
    d.rectangle([x + 16, y + h - 78, x + w - 16, y + h - 30], fill=(240, 236, 224))
    d.rectangle([x + 16, y + h - 78, x + w - 16, y + h - 66], fill=(176, 42, 48))
    d.rectangle([x + w * 0.44, y + h - 62, x + w * 0.56, y + h - 30], fill=(43, 108, 178))
    d.rectangle([x + w * 0.44, y + h - 56, x + w * 0.56, y + h - 44], fill=(255, 255, 255))
    d.polygon([(x + w * 0.5, y + 8), (x + w - 10, y + 30), (x + 10, y + 30)],
              fill=(31, 122, 66))
    d.ellipse([x + w * 0.42, y + 16, x + w * 0.58, y + 28], fill=(250, 220, 60))
    _label(d, x + 6, y + 6, w, "BRASILIA")


SCENES = {
    "squad": scene_squad, "mine": scene_mine, "tunnel": scene_tunnel,
    "jet": scene_jet, "ukraine": scene_ukraine, "riyadh": scene_riyadh,
    "space": scene_space, "gambia": scene_gambia, "court": scene_court,
    "chip": scene_chip, "sarov": scene_sarov, "hk": scene_hk,
    "brasil": scene_brasil,
}

# ---------------------------------------------------------------- layout
SHOW_LABEL = [True]
SCENE_TARGET = [322]  # target width of the scene being drawn (for captions)


def draw_scene(img, key, x, y, w, h):
    """Draw a scene on a fixed 320x120 canvas, then resize to the target box.

    Keeps every scene's geometry identical at any size and deterministic.
    """
    tmp = Image.new("RGB", (320, 120), PAPER)
    td = ImageDraw.Draw(tmp)
    SCENE_TARGET[0] = w
    SCENES[key](td, 0, 0, 320, 120)
    tmp = tmp.resize((w, h), Image.LANCZOS)
    img.paste(tmp, (x, y))


def _label2(d, x, y, w, text, bg=INK):
    if not SHOW_LABEL[0]:
        return
    _label(d, x, y, w, text, bg)


CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 80), (-82, 76),
     (-76, 62), (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-76, 36),
     (-81, 26), (-84, 30), (-90, 21), (-97, 16), (-92, 15), (-86, 12),
     (-80, 9), (-83, 9), (-90, 14), (-95, 17), (-105, 20), (-112, 24),
     (-117, 33), (-124, 40), (-125, 49), (-135, 58), (-152, 58), (-165, 60)],
    [(-79, 9), (-77, 3), (-80, -4), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-70, -32), (-73, -42), (-73, -50), (-68, -54), (-65, -47),
     (-62, -40), (-57, -34), (-50, -30), (-42, -23), (-35, -9), (-35, -5),
     (-42, 0), (-50, 0), (-54, 6), (-60, 8), (-68, 11), (-75, 10)],
    [(-10, 36), (-9, 43), (-2, 48), (-5, 50), (2, 51), (4, 53), (8, 57),
     (6, 58), (10, 59), (5, 60), (12, 56), (18, 56), (21, 55), (24, 58),
     (21, 59), (18, 60), (10, 62), (14, 66), (20, 70), (28, 71), (31, 69),
     (30, 65), (28, 61), (24, 59), (21, 57), (18, 55), (14, 54), (8, 54),
     (4, 52), (0, 50), (-4, 48), (-8, 44), (-10, 38)],
    [(-17, 15), (-16, 21), (-10, 31), (-6, 35), (10, 37), (11, 34), (20, 32),
     (30, 31), (32, 31), (34, 27), (36, 22), (38, 18), (40, 15), (44, 11),
     (48, 11), (51, 10), (46, 5), (42, 0), (40, -5), (39, -12), (36, -18),
     (33, -26), (28, -33), (20, -35), (16, -29), (13, -18), (12, -10),
     (9, -1), (9, 4), (-8, 4), (-13, 8), (-17, 12)],
    [(30, 36), (35, 38), (40, 41), (45, 42), (50, 44), (55, 46), (60, 47),
     (65, 50), (70, 55), (75, 60), (80, 66), (85, 70), (90, 73), (95, 75),
     (100, 76), (105, 77), (110, 76), (115, 73), (120, 72), (125, 71),
     (130, 71), (135, 70), (140, 71), (145, 70), (150, 70), (155, 69),
     (160, 69), (165, 68), (170, 67), (178, 66), (178, 64), (172, 62),
     (165, 60), (158, 58), (150, 59), (145, 58), (142, 52), (141, 48),
     (138, 45), (135, 43), (132, 42), (130, 38), (127, 38), (126, 40),
     (122, 38), (120, 35), (118, 32), (116, 28), (114, 22), (111, 20),
     (109, 18), (108, 12), (106, 9), (104, 2), (101, 3), (99, 8), (97, 12),
     (95, 16), (93, 18), (91, 22), (89, 22), (87, 21), (85, 19), (83, 17),
     (81, 14), (80, 9), (78, 8), (76, 10), (74, 14), (72, 19), (70, 23),
     (67, 25), (64, 25), (61, 25), (58, 26), (56, 27), (54, 28), (52, 29),
     (50, 30), (48, 32), (46, 35), (44, 37), (42, 39), (40, 41), (38, 40),
     (36, 38), (34, 36), (32, 36)],
    [(113, -22), (114, -30), (115, -34), (118, -35), (124, -33), (130, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -23), (146, -19), (142, -15), (142, -11),
     (140, -17), (136, -15), (135, -12), (132, -11), (130, -13), (126, -14),
     (122, -17), (118, -20), (114, -21)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 35), (140, 38),
     (141, 41), (142, 44), (144, 44), (143, 42), (141, 39), (140, 36),
     (137, 34), (134, 34), (131, 33)],
    [(167, -45), (170, -43), (173, -41), (175, -38), (177, -38), (174, -41),
     (171, -44), (168, -46)],
    [(44, -16), (47, -15), (50, -16), (49, -20), (47, -24), (44, -25),
     (43, -21)],
]


def draw_map(d, mx, my, mw, mh):
    def px(lon, lat):
        return mx + (lon + 180) / 360 * mw, my + (75 - lat) / 135 * mh
    for lon in range(-180, 181, 60):
        x = mx + (lon + 180) / 360 * mw
        d.line([(x, my), (x, my + mh)], fill=(228, 224, 210), width=1)
    for lat in (-30, 0, 30, 60):
        y = my + (75 - lat) / 135 * mh
        d.line([(mx, y), (mx + mw, y)], fill=(228, 224, 210), width=1)
    for poly in CONTINENTS:
        d.polygon([px(lon, lat) for lon, lat in poly], fill=(205, 198, 178),
                  outline=(150, 144, 128))
    for lon, lat in ((95, -5), (105, -6), (115, -7), (125, -8), (135, -4), (140, -8)):
        ex, ey = px(lon, lat)
        d.ellipse([ex - 4, ey - 2, ex + 4, ey + 2], fill=(205, 198, 178))
    for lon, lat, num, dx, dy in PINS:
        x, y = px(lon, lat)
        x += dx
        y += dy
        d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=RED, outline=(255, 255, 255), width=2)
        f = font(SANS_B, 9)
        t = str(num)
        d.text((x - d.textlength(t, font=f) / 2, y - 6), t, font=f, fill=(255, 255, 255))


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 16
    CW = W - 2 * M

    # ---- masthead
    title = "THE WORLD IN ONE DAY"
    tf = fit_font(d, title, SERIF, 52, CW)
    d.text(((W - d.textlength(title, font=tf)) / 2, 8), title, font=tf, fill=INK)
    d.line([(M, 66), (W - M, 66)], fill=INK, width=2)
    dateline = "SUNDAY 6 DECEMBER 2026  •  32 STORIES  •  13 PICTURES"
    df = fit_font(d, dateline, SANS_B, 19, CW)
    d.text(((W - d.textlength(dateline, font=df)) / 2, 72), dateline, font=df, fill=RED)
    legend = [("RESOLVED", GREEN), ("ONGOING", AMBER), ("CLAIM", BLUE),
              ("COUNTING", NAVY), ("REPORTED", GREY)]
    lf = font(SANS, 10)
    parts, total = [], 0
    for text, _c in legend:
        parts.append((text, d.textlength(text, font=lf)))
        total += d.textlength(text, font=lf) + 26
    total += d.textlength("STATUS: ", font=font(SANS_B, 10)) + 8
    x = (W - total) / 2
    d.text((x, 96), "STATUS:", font=font(SANS_B, 10), fill=INK)
    x += d.textlength("STATUS: ", font=font(SANS_B, 10)) + 4
    for text, col in legend:
        d.ellipse([x, 99, x + 8, 107], fill=col)
        x += 12
        d.text((x, 96), text, font=lf, fill=GREY)
        x += d.textlength(text, font=lf) + 14

    # ---- numbers strip
    sy, sh = 112, 46
    d.rectangle([M, sy, W - M, sy + sh], fill=NAVY_D)
    seg = CW / 5
    for i, (big, label) in enumerate(STATS):
        cx = M + seg * i + seg / 2
        bf = fit_font(d, big, SANS_B, 20, seg - 12)
        d.text((cx - d.textlength(big, font=bf) / 2, sy + 3), big, font=bf,
               fill=(255, 255, 255))
        lf2 = fit_font(d, label, SANS, 10, seg - 8)
        d.text((cx - d.textlength(label, font=lf2) / 2, sy + 28), label, font=lf2,
               fill=(200, 208, 220))
        if i:
            d.line([(M + seg * i, sy + 6), (M + seg * i, sy + sh - 6)], fill=(60, 80, 110))

    # ---- leads
    ly = 166
    colw, gap = 322, 13
    for ci, lead in enumerate(LEADS):
        x0 = M + ci * (colw + gap)
        kf = fit_font(d, lead["kicker"], SANS_B, 10, colw - 70)
        d.text((x0, ly), lead["kicker"], font=kf, fill=RED)
        bg, fg = PILL_STYLE[lead["pill"]]
        pill(d, x0 + colw - 74, ly - 2, lead["pill"], bg, fg, size=9)
        draw_scene(img, lead["scene"], x0, ly + 18, colw, 124)
        d.rectangle([x0, ly + 18, x0 + colw - 1, ly + 141], outline=INK, width=1)
        hf = fit_font(d, lead["headline"], SERIF, 19, colw)
        d.text((x0, ly + 148), lead["headline"], font=hf, fill=INK)
        deck = " ".join(lead["deck"])
        lines = wrap(d, deck, font(SANS, 11), colw)[:4]
        yy = ly + 168
        for ln in lines:
            d.text((x0, yy), ln, font=font(SANS, 11), fill=(40, 44, 52))
            yy += 12

    # ---- timeline
    ty = 430
    d.text((M, 396), "THE DAY IN FIVE MOMENTS", font=font(SANS_B, 10), fill=GREY)
    d.line([(M, ty), (W - M, ty)], fill=INK, width=2)
    for i, (tm, ev) in enumerate(TIMELINE):
        cx = M + 60 + i * 223
        d.ellipse([cx - 6, ty - 6, cx + 6, ty + 6], fill=RED, outline=PAPER, width=2)
        tf2 = font(SANS_B, 11)
        d.text((cx - d.textlength(tm, font=tf2) / 2, ty - 18), tm, font=tf2, fill=INK)
        ef = font(SANS, 9)
        d.text((cx - d.textlength(ev, font=ef) / 2, ty + 10), ev, font=ef, fill=GREY)

    # ---- mid cards: 5 rows x 2 cols
    my = 456
    cardw, cardh, cgap, rgap = 488, 50, 16, 5
    for ri in range(5):
        for ci in range(2):
            mid = MIDS[ri * 2 + ci]
            x0 = M + ci * (cardw + cgap)
            y0 = my + ri * (cardh + rgap)
            d.rectangle([x0, y0, x0 + cardw - 1, y0 + cardh - 1], fill=(255, 255, 255),
                        outline=(200, 194, 178))
            SHOW_LABEL[0] = False
            draw_scene(img, mid["scene"], x0 + 1, y0 + 1, 104, cardh - 2)
            SHOW_LABEL[0] = True
            d.rectangle([x0 + 1, y0 + 1, x0 + 104, y0 + cardh - 2], outline=INK, width=1)
            tx = x0 + 112
            tw = cardw - 120
            bf2 = fit_font(d, mid["badge"], SANS_B, 9, 120)
            d.text((tx, y0 + 2), mid["badge"], font=bf2, fill=RED)
            bg, fg = PILL_STYLE[mid["pill"]]
            pill(d, tx + tw - 66, y0 + 2, mid["pill"], bg, fg, size=8)
            hf2 = fit_font(d, mid["headline"], SERIF, 13, tw)
            d.text((tx, y0 + 16), mid["headline"], font=hf2, fill=INK)
            wf = fit_font(d, mid["why"], SANS, 9, tw, floor=7)
            d.text((tx, y0 + 33), mid["why"], font=wf, fill=GREY)

    # ---- bottom: map + briefs
    by = 732
    d.text((M, by), "WHERE IT HAPPENED", font=font(SANS_B, 11), fill=INK)
    d.text((360, by), "IN BRIEF — 19 MORE STORIES", font=font(SANS_B, 11), fill=INK)
    d.line([(M, by + 16), (W - M, by + 16)], fill=INK, width=1)
    draw_map(d, M, by + 22, 336, 210)
    d.text((M, by + 236), "Pins 1–13 match the pictured stories above.",
           font=font(SANS, 9), fill=GREY)
    bx0, bcolw, bcolgap = 360, 318, 12
    for bi, (tag, head, detail) in enumerate(BRIEFS):
        col = bi // 10
        row = bi % 10
        x0 = bx0 + col * (bcolw + bcolgap)
        y0 = by + 22 + row * 22
        line1 = tag + " — " + head
        f1 = fit_font(d, line1, SANS_B, 10, bcolw)
        d.text((x0, y0), line1, font=f1, fill=INK)
        f2 = fit_font(d, detail, SANS, 9, bcolw)
        d.text((x0, y0 + 12), detail, font=f2, fill=GREY)

    # ---- footer: double date check
    fy = 982
    d.line([(M, fy - 4), (W - M, fy - 4)], fill=RED, width=2)
    l1 = ("DATE CHECK  ✓  This paper is SUNDAY 6 DECEMBER 2026 — NOT 5 DECEMBER. "
          "Every story above was reported on 6 December.")
    f1 = fit_font(d, l1, SANS_B, 11, CW)
    d.text((M, fy), l1, font=f1, fill=RED)
    l2 = ("EXCLUDED — other days, not shown as today's news: Nepal flood toll declared "
          "(3 Dec)  •  Cuba leaflet plane (2 Dec)  •  Estonia border closure (30 Nov)  •  "
          "Ecuador floods (30 Nov).")
    f2 = fit_font(d, l2, SANS, 9, CW)
    d.text((M, fy + 15), l2, font=f2, fill=GREY)
    l3 = ("Sources: Reuters  •  AP  •  CNN  •  Wall Street Journal  •  Xinhua / CCTV  •  "
          "SPA  •  BBC  •  RTHK  •  AFP     —     32 stories, 13 pictured, 12 regions.")
    f3 = fit_font(d, l3, SANS, 9, CW)
    d.text((M, fy + 27), l3, font=f3, fill=GREY)
    return img


def main():
    img = build()
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "entry.png")
    img.save(path, format="PNG")
    print("wrote", path, img.size)


if __name__ == "__main__":
    main()
