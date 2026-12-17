#!/usr/bin/env python3
"""Generate print.png + demo.gif (PIL only, offline). Reflects the dark UI."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = (56, 225, 255)
ACCENT2 = (139, 123, 255)
BG = (7, 11, 18); CARD = (18, 26, 38); LINE = (44, 58, 74)
TEXT = (238, 244, 248); MUTED = (157, 176, 189)
TITLE = 'Urban Mobility Atlas'; SUB = 'ARA 1062 · schematic coverage map · EN/PT/ES'; BIG = '0,18 /10 mil'; BIGLAB = 'City coverage — stations per 10k residents (demo)'
ROWS = [('Centro', '0,78 /10 mil', 1.0), ('Zona Oeste', '0,27 /10 mil', 0.34), ('Zona Norte', '0,21 /10 mil', 0.27), ('Periferia Sul', '0,02 /10 mil', 0.03)]  # (label, value_text, fraction 0..1)
STYLE = 'map'

def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for d in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/truetype/noto/"):
        p = d + name
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def rr(d, box, r, **kw):
    d.rounded_rectangle(box, radius=r, **kw)

def frame(progress):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img, "RGBA")
    for i in range(26):  # soft accent glow, top right
        d.ellipse([W-520+i*9, -340+i*9, W+180-i*9, 360-i*9], fill=ACCENT+(5,))
    rr(d, [48, 44, 118, 114], 18, fill=ACCENT)
    d.text((83, 79), '1062', font=font(26, True), fill=(6, 18, 26), anchor="mm")
    d.text((140, 52), TITLE, font=font(40, True), fill=TEXT)
    d.text((140, 102), SUB, font=font(20), fill=MUTED)
    for i, lg in enumerate(("EN", "PT", "ES")):
        x = 1000 + i*56
        rr(d, [x, 52, x+48, 88], 18, fill=ACCENT if i == 0 else CARD, outline=LINE)
        d.text((x+24, 70), lg, font=font(16, True), fill=(6,18,26) if i == 0 else MUTED, anchor="mm")
    # hero card
    rr(d, [48, 150, 1152, 700], 26, fill=CARD, outline=LINE, width=2)
    d.text((84, 182), BIGLAB, font=font(19), fill=MUTED)
    d.text((84, 214), BIG, font=font(74, True), fill=ACCENT)
    y = 330
    for label, val, frac in ROWS:
        d.text((84, y), label, font=font(21), fill=TEXT)
        d.text((1116, y), val, font=font(21, True), fill=TEXT, anchor="ra")
        rr(d, [84, y+34, 1116, y+48], 7, fill=(255, 255, 255, 28))
        wdt = max(14, int(1032 * min(1.0, frac) * progress))
        rr(d, [84, y+34, 84+wdt, y+48], 7, fill=ACCENT)
        y += 92
    if STYLE == "map":
        pts = [(220, 640), (430, 580), (640, 635), (850, 575), (1030, 630)]
        d.line(pts, fill=ACCENT2, width=5)
        for (x, yy) in pts:
            d.ellipse([x-13, yy-13, x+13, yy+13], fill=BG, outline=ACCENT, width=5)
    return img

def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(1.0).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(p) for p in (0.12, 0.35, 0.58, 0.8, 1.0, 1.0)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=420, loop=0)
    print("assets ok: print.png demo.gif")

if __name__ == "__main__":
    main()
