# draw.py - builds entry.png for news-image-20261126 (v17).
# Loose broadsheet: big serif type, one readable line of context per story,
# no map - the space goes to type size instead. 41 stories, all broke or
# developed on Thursday 26 November 2026, every figure from the verified set.
from PIL import Image, ImageDraw, ImageFont
import math

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIFB = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIFI = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"

W = H = 1024
BG = (247, 242, 231)
INK = (26, 24, 20)
RED = (178, 34, 28)
BLUE = (30, 70, 140)
GREY = (110, 104, 92)
DETAIL = (62, 58, 50)
BOXLINE = (120, 112, 96)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def F(path, size):
    return ImageFont.truetype(path, size)

def tw(s, font):
    return d.textlength(s, font=font)

def text(x, y, s, font, color=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=color, anchor=anchor)

def fit(s, path, size, maxw, minsize=10):
    while size > minsize and tw(s, F(path, size)) > maxw:
        size -= 1
    return F(path, size)

def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def rule(y, x0=16, x1=1008, color=INK, width=2):
    d.line([(x0, y), (x1, y)], fill=color, width=width)

def chip(x_right, y, label, color):
    fnt = F(SERIFB, 11)
    w = tw(label, fnt) + 12
    d.rectangle([x_right - w, y, x_right, y + 17], outline=color, width=1)
    text(x_right - w + 6, y + 2, label, fnt, color)
    return w

def badge(x, y, n):
    d.ellipse([x, y, x + 28, y + 28], fill=RED)
    text(x + 14, y + 5, str(n), F(SERIFB, 16), (255, 252, 244), anchor="ma")

REGIONS = {"AM": (178, 34, 28), "AS": (30, 110, 60), "EU": (30, 70, 140),
           "AF": (198, 128, 30), "ME": (122, 62, 152), "OC": (18, 128, 138)}

# ---------- Masthead ----------
rule(14, width=3)
text(512, 22, "THE WORLD ON THURSDAY", fit("THE WORLD ON THURSDAY", SERIFB, 54, 980), INK, anchor="ma")
rule(84, width=3)
text(512, 90, "THURSDAY 26 NOVEMBER 2026", F(SERIFB, 17), INK, anchor="ma")
sf = "Tariff shock rolls into Asia, India keeps two anniversaries on one date, and a storm threatens New York's 100th Thanksgiving parade."
for i, ln in enumerate(wrap(sf, F(SERIFI, 15), 940)):
    text(512, 112 + i * 19, ln, F(SERIFI, 15), DETAIL, anchor="ma")

# ---------- Stat strip ----------
SY = 156
boxes = [("41", "STORIES"), ("6", "REGIONS"), ("5", "AGENCIES")]
for i, (num, lab) in enumerate(boxes):
    bx = 16 + i * 333
    d.rectangle([bx, SY, bx + 325, SY + 34], outline=BOXLINE, width=1)
    text(bx + 14, SY + 5, num, F(SERIFB, 24), RED)
    text(bx + 14 + tw(num, F(SERIFB, 24)) + 8, SY + 11, lab, F(SERIFB, 15), INK)
seg = [("AM", 9), ("AS", 15), ("EU", 9), ("AF", 4), ("ME", 3), ("OC", 1)]
sx = 16
for reg, n in seg:
    wseg = 992 * n / 41
    d.rectangle([sx, SY + 42, sx + wseg, SY + 52], fill=REGIONS[reg])
    sx += wseg
tally = "AMERICAS 9  -  ASIA 15  -  EUROPE 9  -  AFRICA 4  -  MIDDLE EAST 3  -  OCEANIA 1  =  41 STORIES"
text(512, SY + 57, tally, F(SERIF, 13), GREY, anchor="ma")

# ---------- Lead scenes ----------
LY = 236
LW = 325
LX = [16, 349, 682]
SH = 118

def scene_parade(x):
    y0, y1 = LY, LY + SH
    d.rectangle([x, y0, x + LW, y1], fill=(38, 48, 74), outline=INK, width=2)
    for bx, bw, bh in [(4, 34, 58), (44, 26, 80), (76, 30, 50), (238, 28, 70), (272, 24, 52), (300, 21, 64)]:
        d.rectangle([x + bx, y1 - bh, x + bx + bw, y1], fill=(16, 20, 34))
        for wy in range(y1 - bh + 6, y1 - 6, 12):
            for wx in range(x + bx + 4, x + bx + bw - 3, 9):
                d.rectangle([wx, wy, wx + 3, wy + 5], fill=(250, 220, 130))
    d.ellipse([x + 128, y0 + 14, x + 208, y0 + 74], fill=(238, 234, 220), outline=INK, width=2)
    d.ellipse([x + 158, y0 + 34, x + 168, y0 + 44], fill=INK)
    d.ellipse([x + 172, y0 + 34, x + 182, y0 + 44], fill=INK)
    d.polygon([(x + 164, y0 + 52), (x + 176, y0 + 52), (x + 170, y0 + 60)], fill=RED)
    for ly_ in (22, 38, 54):
        d.line([(x + 216, y0 + ly_), (x + 268, y0 + ly_ - 6)], fill=(170, 190, 220), width=3)
    d.rectangle([x, y1 - 22, x + 138, y1], fill=RED)
    text(x + 8, y1 - 18, "WINDS RISING", F(SERIFB, 13), (255, 252, 244))

def scene_india(x):
    y0, y1 = LY, LY + SH
    d.rectangle([x, y0, x + LW, y1], fill=(250, 240, 220), outline=INK, width=2)
    d.rectangle([x, y0, x + LW, y0 + 34], fill=(232, 140, 50))
    d.rectangle([x, y0 + 68, x + LW, y1], fill=(40, 110, 62))
    d.ellipse([x + 146, y0 + 38, x + 178, y0 + 64], outline=BLUE, width=3)
    for r in range(2):
        for i in range(9):
            cx = x + 16 + i * 34 + (r % 2) * 10
            cy = y0 + 82 + r * 17
            d.rectangle([cx + 3, cy, cx + 6, cy + 12], fill=(250, 246, 230))
            d.polygon([(cx + 4.5, cy - 5), (cx + 2, cy + 1), (cx + 7, cy + 1)], fill=(250, 180, 60))

def scene_chess(x):
    y0, y1 = LY, LY + SH
    d.rectangle([x, y0, x + LW, y1], fill=(34, 52, 40), outline=INK, width=2)
    sq = 14
    for r in range(6):
        for c in range(6):
            if (r + c) % 2 == 0:
                d.rectangle([x + 14 + c * sq, y0 + 16 + r * sq, x + 14 + (c + 1) * sq, y0 + 16 + (r + 1) * sq], fill=(232, 226, 204))
    d.rectangle([x + 122, y0 + 24, x + 198, y0 + 70], fill=(240, 238, 230), outline=INK, width=2)
    text(x + 160, y0 + 34, "1:32", F(SERIFB, 26), INK, anchor="ma")
    d.rectangle([x + 214, y0 + 24, x + 290, y0 + 70], fill=(240, 238, 230), outline=INK, width=2)
    text(x + 252, y0 + 34, "1:32", F(SERIFB, 26), RED, anchor="ma")
    d.rectangle([x + 214, y0 + 80, x + 290, y0 + 102], fill=RED)
    text(x + 252, y0 + 85, "GAME 3", F(SERIFB, 13), (255, 252, 244), anchor="ma")
    text(x + 122, y0 + 84, "GENEVA", F(SERIFB, 13), (240, 238, 230))

def lead(i, headline, context, source, badge_label, scene):
    x = LX[i]
    scene(x)
    badge(x + 8, LY + 8, i + 1)
    yy = LY + SH + 8
    for ln in wrap(headline, F(SERIFB, 23), LW - 4):
        text(x, yy, ln, F(SERIFB, 23), INK)
        yy += 28
    for ln in wrap(context, F(SERIF, 16), LW - 4):
        text(x, yy + 2, ln, F(SERIF, 16), DETAIL)
        yy += 21
    text(x, 490, "SOURCE: " + source, F(SERIF, 12), GREY)
    chip(x + LW, 488, badge_label, RED if badge_label == "CLAIM" else BLUE)

lead(0, "Storm winds threaten Macy's 100th parade",
     "A nor'easter brings gusts to New York as the parade steps off; a high-wind warning follows in the afternoon.",
     "REUTERS", "OFFICIAL", scene_parade)
lead(1, "India marks Constitution Day in New Delhi",
     "President Murmu leads Samvidhan Divas for the 1949 adoption; Mumbai marks 18 years since 26/11.",
     "ANI", "OFFICIAL", scene_india)
lead(2, "Gukesh meets Sindarov in Game 3 in Geneva",
     "The world title match is level after two draws; Game 3 is played today with Sindarov holding the white pieces.",
     "REUTERS", "OFFICIAL", scene_chess)
rule(504, width=1)

# ---------- Tiles (stories 4-13) ----------
TY = 510
TW_ = 193
TH = 114

def tile_scene(kind, x, y, w):
    h = 48
    if kind == "chart":
        d.rectangle([x, y, x + w, y + h], fill=(243, 226, 206), outline=INK, width=1)
        pts = [(x + 6, y + 12), (x + 50, y + 8), (x + 94, y + 18), (x + 138, y + 14), (x + 168, y + 30), (x + w - 8, y + 38)]
        d.line(pts, fill=RED, width=4, joint="curve")
    elif kind == "candles":
        d.rectangle([x, y, x + w, y + h], fill=(52, 58, 48), outline=INK, width=1)
        for r in range(2):
            for i in range(7):
                cx = x + 12 + i * 25 + (r % 2) * 8
                cy = y + 8 + r * 18
                d.rectangle([cx + 3, cy, cx + 6, cy + 13], fill=(238, 234, 220))
                d.polygon([(cx + 4.5, cy - 4), (cx + 2, cy + 2), (cx + 7, cy + 2)], fill=(250, 180, 60))
    elif kind == "orbit":
        d.rectangle([x, y, x + w, y + h], fill=(24, 28, 52), outline=INK, width=1)
        d.ellipse([x + w - 62, y + 6, x + w - 14, y + 42], fill=(168, 164, 158), outline=(90, 88, 84), width=1)
        d.arc([x + 20, y - 6, x + w - 30, y + h + 8], start=200, end=330, fill=(250, 205, 60), width=3)
        d.rectangle([x + 18, y + 19, x + 38, y + 27], fill=(200, 204, 214))
    elif kind == "bolt":
        d.rectangle([x, y, x + w, y + h], fill=(44, 52, 68), outline=INK, width=1)
        d.polygon([(x + w // 2 + 8, y + 4), (x + w // 2 - 8, y + 27), (x + w // 2 + 1, y + 27), (x + w // 2 - 4, y + 44), (x + w // 2 + 16, y + 21), (x + w // 2 + 6, y + 21)], fill=(250, 205, 60))
    elif kind == "env":
        d.rectangle([x, y, x + w, y + h], fill=(240, 236, 224), outline=INK, width=1)
        d.rectangle([x + 30, y + 8, x + w - 30, y + 40], outline=INK, width=2)
        d.line([(x + 30, y + 8), (x + w // 2, y + 25), (x + w - 30, y + 8)], fill=INK, width=2)
        d.ellipse([x + w - 52, y + 27, x + w - 40, y + 39], fill=RED)
    elif kind == "drop":
        d.rectangle([x, y, x + w, y + h], fill=(190, 214, 232), outline=INK, width=1)
        d.polygon([(x + 40, y + 40), (x + 58, y + 6), (x + 76, y + 40)], outline=INK, width=3)
        d.polygon([(x + w - 60, y + 12), (x + w - 52, y + 27), (x + w - 54, y + 33), (x + w - 42, y + 33), (x + w - 40, y + 27)], fill=(250, 205, 60))
    elif kind == "bank":
        d.rectangle([x, y, x + w, y + h], fill=(190, 214, 232), outline=INK, width=1)
        d.polygon([(x + w // 2, y + 4), (x + 30, y + 16), (x + w - 30, y + 16)], fill=(240, 238, 230), outline=INK, width=1)
        for i in range(4):
            d.rectangle([x + 40 + i * 26, y + 20, x + 48 + i * 26, y + 38], fill=(240, 238, 230), outline=INK, width=1)
    elif kind == "burst":
        d.rectangle([x, y, x + w, y + h], fill=(70, 60, 52), outline=INK, width=1)
        cx, cy = x + w // 2, y + h // 2
        pts = []
        for k in range(16):
            ang = k * math.pi / 8
            r = 17 if k % 2 == 0 else 8
            pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
        d.polygon(pts, fill=(250, 160, 60))
    elif kind == "pct":
        d.rectangle([x, y, x + w, y + h], fill=(243, 226, 206), outline=INK, width=1)
        d.ellipse([x + 40, y + 6, x + 62, y + 28], outline=RED, width=4)
        d.ellipse([x + w - 62, y + 18, x + w - 40, y + 40], outline=RED, width=4)
        d.line([(x + w - 56, y + 8), (x + 48, y + 38)], fill=RED, width=5)
    elif kind == "sat":
        d.rectangle([x, y, x + w, y + h], fill=(24, 28, 52), outline=INK, width=1)
        d.ellipse([x + w - 70, y + 16, x + w - 6, y + 46], fill=(90, 140, 90), outline=(60, 100, 60), width=1)
        d.rectangle([x + 30, y + 17, x + 52, y + 27], fill=(200, 204, 214))
        d.rectangle([x + 12, y + 13, x + 28, y + 31], fill=(90, 120, 190))
        d.rectangle([x + 54, y + 13, x + 70, y + 31], fill=(90, 120, 190))

TILES = [
    (4, "chart", "Tariff shock rolls into Asia", "REUTERS", "OFFICIAL"),
    (5, "candles", "Russia's war toll nears 500,000", "BBC", "CLAIM"),
    (6, "sat", "Pakistani astronaut joins Tiangong", "REUTERS", "OFFICIAL"),
    (7, "orbit", "BepiColombo makes its close Mercury pass", "ESA/JPL", "OFFICIAL"),
    (8, "pct", "China hit with an extra 20% US tariff", "REUTERS", "OFFICIAL"),
    (9, "bolt", "Fresh strikes hit Ukraine energy sites", "REUTERS", "WIRE"),
    (10, "env", "Britain writes to 100,000 reservists", "BBC", "OFFICIAL"),
    (11, "drop", "Petrobras sets out a $122bn plan", "REUTERS", "OFFICIAL"),
    (12, "bank", "Venezuela's debt stock put at $237.5bn", "REUTERS", "DATA"),
    (13, "burst", "Israeli strike kills Hamas chief in Gaza", "REUTERS", "WIRE"),
]
for i, (num, kind, head, src, bd) in enumerate(TILES):
    tx = 16 + (i % 5) * 200
    ty = TY + (i // 5) * (TH + 8)
    tile_scene(kind, tx, ty, TW_)
    badge(tx + 5, ty + 5, num)
    yy = ty + 54
    for ln in wrap(head, F(SERIFB, 15), TW_ - 2):
        text(tx, yy, ln, F(SERIFB, 15), INK)
        yy += 18
    text(tx, ty + TH - 15, src, F(SERIF, 11), GREY)
    chip(tx + TW_, ty + TH - 17, bd, RED if bd == "CLAIM" else BLUE)
rule(TY + 2 * TH + 14, width=1)

# ---------- The day in UTC ----------
text(16, 762, "THE DAY IN UTC", F(SERIFB, 14), RED)
TL = [
    ("ALL DAY", "US markets shut for Thanksgiving"),
    ("ALL DAY", "India marks Constitution Day"),
    ("13:30 UTC", "Macy's parade steps off, New York"),
    ("14:00 UTC", "Chess Game 3 begins in Geneva"),
    ("15:00 UTC", "New York high-wind warning begins"),
    ("15:48 UTC", "BepiColombo passes over Mercury"),
]
for i, (tm, ev) in enumerate(TL):
    tx = 16 + (i % 3) * 333
    ty = 782 + (i // 3) * 21
    text(tx, ty, tm, F(SERIFB, 13), RED)
    text(tx + tw(tm, F(SERIFB, 13)) + 7, ty, ev, fit(ev, SERIF, 13, 325 - tw(tm, F(SERIFB, 13)) - 8), INK)
rule(826, width=1)

# ---------- And also (stories 14-41) ----------
text(16, 834, "AND ALSO - STORIES 14-41", F(SERIFB, 13), INK)
ALSO = [
    "Sudan drone strikes kill 19 - Reuters",
    "Cairo tanker fire kills 30 - Reuters",
    "Colombia frees 20 hostages - AP",
    "Mississippi plane crash kills six - AP",
    "Lebanon opens a second airport - Reuters",
    "Ramaphosa wins his court case - BBC",
    "N. Korea expels Swiss envoy - AP",
    "Malaysia sues Google for $146m - Reuters",
    "Gold mine flood kills nine - Reuters",
    "US consumer mood brightens - Reuters",
    "Fed officials split on inflation - Reuters",
    "Canada holds its inflation line - AP",
    "Ireland neutrality fight grows - BBC",
    "UK nurses seek legal protection - BBC",
    "Solomon-Australia security pact - AP",
    "Vietnam farms go green - Reuters",
    "South Korea boosts electric cars - AP",
    "Suez Canal income recovers - AP",
    "Hardship deepens across Iran - Reuters",
    "France pushes key minerals - Reuters",
    "Poland sounds airspace alert - AP",
    "Asteroid crater images released - AP",
    "Justice Lalit reads the Preamble - ANI",
    "Constitution out in 22 languages - ANI",
    "MyGov Preamble reading, 23 languages - ANI",
    "Youth samvad in 786 districts - ANI",
    "NSG vigil at Gateway of India - ANI",
    "Amit Shah leads 26/11 tributes - ANI",
]
for i, s in enumerate(ALSO):
    col = 0 if i < 10 else (1 if i < 19 else 2)
    row = i if i < 10 else (i - 10 if i < 19 else i - 19)
    ax = 16 + col * 336
    ay = 854 + row * 15.5
    text(ax, ay, f"{i + 14}.", F(SERIFB, 14), RED)
    text(ax + 34, ay, s, fit(s, SERIF, 14, 296, minsize=11), INK)

# ---------- Footer ----------
lg = "HOW SURE: OFFICIAL = announced by the authority - DATA = figures released today - CLAIM = one side's own count - WIRE = agency report of an event"
text(512, 1006, lg, fit(lg, SERIF, 9, 992), GREY, anchor="ma")

img.save("/home/hatch/workspace/makefun/news-image-20261126/repo-v6/entry.png")
print("saved entry.png")
