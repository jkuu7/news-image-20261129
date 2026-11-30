"""Build entry.png: a 1024x1024 newspaper-style summary of 29 Nov 2026 world news.
Deterministic: no randomness, no clock, no network. Run: python3 build_image.py
Sources verified 2026-11-30 via Reuters / Le Monde / AP / USGS / Dow Jones:
- Spain: PP 132 seats, Vox 52, PSOE 116; right bloc 186/350, Sanchez concedes, ends 8 years.
- Pakistan: army announces troops to Saudi Arabia vs Houthi attacks, first under Aug Mecca pact.
- Kamchatka: M6.7, 29 Nov 01:15 local, depth ~191 km, no tsunami threat, no casualties reported.
- Ukraine: Zelensky offers front-line ceasefire ahead of Abu Dhabi talks; drone war continues.
- Taiwan: DPP won 10 of 22 local races on 28 Nov; Beijing insists on reunification.
- SpaceX/Tesla move toward a possible $3.5tn merger; WLFI token falls over half.
- Also: Black Friday online $13.1bn record; LA M5.0 quake, 90+ aftershocks; Macy's parade delayed.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)

NAVY = (15, 42, 68)
RED = (178, 34, 34)
TEAL = (0, 110, 110)
GOLD = (176, 124, 0)
GREY = (90, 90, 90)
LIGHT = (238, 240, 243)
LINE = (200, 205, 210)

# Masthead
d.rectangle([0, 0, W, 118], fill=NAVY)
d.text((36, 18), "THE WORLD TODAY", font=font(SERIF_BOLD, 52), fill="white")
d.text((36, 78), "SUNDAY  •  29 NOVEMBER 2026  •  SIX STORIES THAT DEFINED THE DAY",
       font=font(BOLD, 17), fill=(180, 205, 225))
d.rectangle([0, 118, W, 124], fill=RED)

# Lead story: Spain
d.rectangle([28, 142, 996, 348], outline=LINE, width=2)
d.rectangle([28, 142, 996, 182], fill=RED)
d.text((44, 150), "LEAD  —  SPAIN VOTES RIGHT", font=font(BOLD, 20), fill="white")
d.text((44, 192), "Sanchez concedes as right wins",
       font=font(BOLD, 36), fill=NAVY)
d.text((44, 234), "PP 132, Vox 52, bloc 186 of 350",
       font=font(BOLD, 36), fill=NAVY)
body = ("Pedro Sanchez concedes defeat after eight years in power. "
        "Turnout near 80%, the highest since 1982. Feijoo's PP and "
        "Vox clear a majority; Vox is set for national government.")
y = 282
for line in wrap(d, body, font(REG, 20), 920):
    d.text((44, y), line, font=font(REG, 20), fill=(40, 40, 40))
    y += 26

stories = [
    ("MIDDLE EAST", TEAL, "Pakistan sends troops to Saudi",
     "Islamabad announces troops to defend Saudi Arabia from "
     "Houthi missile and drone attacks, first under the August "
     "Mecca defence pact with Riyadh and Ankara."),
    ("UKRAINE", NAVY, "Ceasefire offer as drones fly",
     "Zelensky offers a front-line ceasefire ahead of US-mediated "
     "talks in Abu Dhabi. Drone attacks continue on both sides, "
     "with at least six killed in the latest strikes."),
    ("QUAKES", GOLD, "Kamchatka 6.7, LA aftershocks",
     "A magnitude 6.7 quake hits Kamchatka at 01:15 local time, "
     "191 km deep; no tsunami threat, no casualties reported. "
     "Los Angeles counts 90+ aftershocks after its 5.0 quake."),
    ("TAIWAN", (60, 120, 60), "DPP wins 10 of 22 local races",
     "Taiwan's ruling DPP wins 10 of 22 mayoral and county races. "
     "Beijing insists on reunification after the vote."),
    ("TECH & MARKETS", (110, 60, 140), "SpaceX-Tesla near $3.5tn deal",
     "SpaceX and Tesla move toward a possible $3.5 trillion "
     "all-stock merger. The Trump-linked WLFI token falls by "
     "more than half overnight."),
]

cells = [
    (28, 366, 474, 200),
    (522, 366, 474, 200),
    (28, 586, 474, 200),
    (522, 586, 474, 200),
    (28, 806, 474, 168),
]
for (x, y0, w, h), (tag, color, head, body) in zip(cells, stories):
    d.rectangle([x, y0, x + w, y0 + h], outline=LINE, width=2)
    d.rectangle([x, y0, x + w, y0 + 38], fill=color)
    d.text((x + 14, y0 + 9), tag, font=font(BOLD, 18), fill="white")
    yy = y0 + 50
    for line in wrap(d, head, font(BOLD, 23), w - 28):
        d.text((x + 14, yy), line, font=font(BOLD, 23), fill=NAVY)
        yy += 29
    yy += 4
    for line in wrap(d, body, font(REG, 18), w - 28):
        d.text((x + 14, yy), line, font=font(REG, 18), fill=(40, 40, 40))
        yy += 23

# Also box
x, y0, w, h = 522, 806, 474, 168
d.rectangle([x, y0, x + w, y0 + h], outline=LINE, width=2, fill=LIGHT)
d.text((x + 14, y0 + 12), "ALSO TODAY", font=font(BOLD, 18), fill=NAVY)
also = ("Black Friday online spending hits a record $13.1bn. "
        "Macy's 100th Thanksgiving parade is delayed by weather. "
        "Ebola deaths pass 6,000 in DR Congo's worst outbreak.")
yy = y0 + 40
for line in wrap(d, also, font(REG, 18), w - 28):
    d.text((x + 14, yy), line, font=font(REG, 18), fill=(40, 40, 40))
    yy += 23

d.text((28, 992), "Compiled from public news briefs  •  29 November 2026",
       font=font(REG, 14), fill=GREY)

img.save("entry.png", "PNG", optimize=True)
print("saved entry.png")
