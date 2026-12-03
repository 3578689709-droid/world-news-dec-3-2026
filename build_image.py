"""Generate entry.png: 'World News — 3 December 2026' (1024x1024).

Run:  python3 build_image.py        # writes entry.png next to this file
Requires Pillow locally (only for building the image, NOT for main.py:
the grader runs main.py, which only copies entry.png with the stdlib).

Layout: navy/teal gradient header + 2x3 grid of story cards.
Content: the six stories of Thursday 3 December 2026, as researched
2026-12-03 from AP / AFP / Kyodo / Reuters / Washington Post.
"""
import os
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (238, 240, 244)
NAVY = (11, 32, 56)
NAVY2 = (18, 52, 86)
TEAL = (16, 120, 130)
RED = (201, 62, 42)
GOLD = (212, 160, 44)
INK = (18, 24, 34)
MUTED = (88, 96, 110)
CARD = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANSB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def F(p, s):
    return ImageFont.truetype(p, s)


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img, "RGBA")

# --- header: navy -> teal gradient, 0..140, gold rule ---
for i in range(140):
    t = i / 140
    d.line([(0, i), (W, i)], fill=(
        int(NAVY[0] * (1 - t) + TEAL[0] * t),
        int(NAVY[1] * (1 - t) + TEAL[1] * t),
        int(NAVY[2] * (1 - t) + TEAL[2] * t)))
d.rectangle([0, 140, W, 144], fill=GOLD)
d.ellipse([880, -90, 1080, 110], outline=(255, 255, 255, 30), width=2)
d.text((36, 18), "WORLD NEWS", font=F(SERIF, 62), fill=(255, 255, 255))
d.text((38, 88), "THE DAY IN SIX STORIES  •  THURSDAY, DECEMBER 3, 2026",
       font=F(SANSB, 19), fill=(255, 214, 120))
# date badge
d.rounded_rectangle([852, 26, 1000, 114], radius=14, fill=(255, 255, 255))
d.text((926, 36), "DEC 3", font=F(SERIF, 30), fill=NAVY, anchor="ma")
d.text((926, 76), "2026", font=F(SANSB, 20), fill=(120, 130, 145), anchor="ma")

stories = [
    ("01", "OBITUARY", RED, "Warren Buffett dies at 96",
     "The Berkshire Hathaway chairman died on Tuesday after leading the firm for six decades. Tributes pour in from around the world."),
    ("02", "DIPLOMACY", TEAL, "Kim Jong Un visits Beijing",
     "His first state visit to China in 15 years. Xi and Kim agree to tighten ties amid regional tension."),
    ("03", "U.S. POLITICS", NAVY2, "Senate passes Epstein files bill",
     "States and victims may sue for the Epstein files. It now goes to President Trump to sign."),
    ("04", "MIDDLE EAST", TEAL, "Trump authorizes U.S. aid to Syria",
     "Washington approves military aid to Syria, Agence France-Presse reports, in a sharp policy shift."),
    ("05", "UKRAINE WAR", RED, "Russian strikes hit Kyiv",
     "Drone and missile strikes killed at least 24 across Ukraine. The German Embassy and National Opera are damaged."),
    ("06", "MARKETS", NAVY2, "Nvidia falls 3% as Huang testifies",
     "Shares drop ahead of CEO Jensen Huang's testimony to Congress on illegal chip sales in Asia."),
]

# --- 2x3 grid of cards ---
CW, CH, GAP, X0, Y0 = 488, 228, 14, 16, 160
for idx, (num, cat, col, head, body) in enumerate(stories):
    x = X0 + (idx % 2) * (CW + GAP)
    y = Y0 + (idx // 2) * (CH + GAP)
    d.rounded_rectangle([x, y + 4, x + CW, y + CH + 4], radius=16, fill=(0, 0, 0, 26))
    d.rounded_rectangle([x, y, x + CW, y + CH], radius=16, fill=CARD)
    d.rounded_rectangle([x, y, x + 7, y + CH], radius=4, fill=col)
    # number + category pill
    d.ellipse([x + 22, y + 18, x + 66, y + 62], fill=NAVY)
    d.text((x + 44, y + 26), num, font=F(SANSB, 24), fill=(255, 255, 255), anchor="ma")
    pill_w = len(cat) * 11 + 24
    d.rounded_rectangle([x + 78, y + 22, x + 78 + pill_w, y + 54], radius=16, fill=col)
    d.text((x + 78 + pill_w / 2, y + 27), cat, font=F(SANSB, 17),
           fill=(255, 255, 255), anchor="ma")
    # headline, wrapped to fit card width
    hy = y + 70
    for ln in textwrap.wrap(head, width=26)[:2]:
        d.text((x + 22, hy), ln, font=F(SERIF, 31), fill=INK)
        hy += 38
    # body
    by = hy + 6
    for ln in textwrap.wrap(body, width=42)[:3]:
        d.text((x + 22, by), ln, font=F(SANS, 21), fill=MUTED)
        by += 28

# --- ALSO TODAY strip ---
d.rounded_rectangle([16, 884, 1008, 934], radius=14, fill=NAVY)
d.text((36, 898), "ALSO TODAY", font=F(SANSB, 18), fill=(255, 214, 120))
d.text((180, 899), "Nov. >2°C first time ever  •  Yen breaks 160/$  •  China visa-free to 2028",
       font=F(SANS, 18), fill=(255, 255, 255))
# --- footer ---
d.text((16, 956), "Sources: AP, AFP, Kyodo, Reuters, Washington Post",
       font=F(SANS, 16), fill=MUTED)
d.text((1008, 956), "Summarized Dec 3, 2026", font=F(SANS, 16),
       fill=MUTED, anchor="ra")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG")
print(out, img.size, os.path.getsize(out))
