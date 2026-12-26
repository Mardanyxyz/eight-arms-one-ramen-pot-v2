#!/usr/bin/env python3
"""Build-time renderer: overhead radial octopus ramen kitchen.

Eight arms radiate from the chef at the centre to eight different kitchen
stations on a circular counter, so the whole multitasking story reads in
one glance. Rendered at 2x and downscaled to 1024x1024.
"""
import math
import random
from PIL import Image, ImageDraw, ImageFilter

S = 2
W = 1024 * S
CX = CY = W // 2
random.seed(9180970)

BG = (43, 22, 26)
WOOD = (166, 96, 48)
WOOD_D = (128, 68, 34)
MAT = (24, 78, 82)
CORAL = (244, 114, 92)
CORAL_D = (196, 72, 62)
CREAM = (255, 243, 220)
BROTH = (247, 178, 74)
GOLD = (255, 205, 92)
INK = (58, 30, 32)


def pt(angle_deg, radius, cx=CX, cy=CY):
    a = math.radians(angle_deg)
    return (cx + radius * math.cos(a), cy + radius * math.sin(a))


def circle(d, cx, cy, r, fill, outline=None, width=1):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill,
              outline=outline, width=width)


STEAM_LAYER = None


def steam(d, cx, cy, scale=1.0, alpha=150):
    # Drawn on a separate layer and blurred before compositing, so the
    # translucent strokes do not band into rope-like segments.
    sd = ImageDraw.Draw(STEAM_LAYER)
    for i, dx in enumerate((-46, 0, 46)):
        pts = []
        for t in range(41):
            f = t / 40
            x = cx + dx * S * scale + math.sin(f * 5.2 + i * 1.7) * 20 * S * scale
            y = cy - f * 118 * S * scale
            pts.append((x, y))
        sd.line(pts, fill=(255, 250, 238, alpha), width=int(13 * S * scale),
                joint="curve")


def bowl(d, cx, cy, r, rim=(196, 52, 48)):
    circle(d, cx + 8 * S, cy + 12 * S, r, (0, 0, 0, 70))
    circle(d, cx, cy, r, rim)
    circle(d, cx, cy, r * 0.88, CREAM)
    circle(d, cx, cy, r * 0.78, BROTH)
    for k in range(5):
        rr = r * (0.22 + 0.11 * k)
        d.arc([cx - rr, cy - rr * 0.92, cx + rr, cy + rr * 0.92],
              start=20 + k * 55, end=300 + k * 55,
              fill=(255, 226, 150), width=int(7 * S))
    # narutomaki
    nx, ny = cx - r * 0.38, cy - r * 0.3
    circle(d, nx, ny, r * 0.2, (255, 252, 246))
    d.arc([nx - r * 0.12, ny - r * 0.12, nx + r * 0.12, ny + r * 0.12],
          0, 300, fill=(240, 110, 140), width=int(6 * S))
    # nori + green onion
    d.rounded_rectangle([cx + r * 0.28, cy - r * 0.62, cx + r * 0.62, cy - r * 0.2],
                        radius=int(8 * S), fill=(28, 58, 52))
    for _ in range(14):
        a, rr = random.uniform(0, 6.28), random.uniform(0, r * 0.62)
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        circle(d, x, y, 5 * S, (84, 176, 92))


def arm(d, angle, end_r, bend):
    """Tapered curved arm from the body out to a station, with suckers."""
    p0 = pt(angle, 128 * S)
    p2 = pt(angle, end_r)
    mid = pt(angle + bend, (128 * S + end_r) / 2)
    pts = []
    for t in range(51):
        f = t / 50
        x = (1 - f) ** 2 * p0[0] + 2 * (1 - f) * f * mid[0] + f ** 2 * p2[0]
        y = (1 - f) ** 2 * p0[1] + 2 * (1 - f) * f * mid[1] + f ** 2 * p2[1]
        pts.append((x, y, f))
    for x, y, f in pts:
        r = (46 - 24 * f) * S
        circle(d, x, y, r + 5 * S, CORAL_D)
    for x, y, f in pts:
        r = (46 - 24 * f) * S
        circle(d, x, y, r, CORAL)
    for x, y, f in pts[6::7]:
        circle(d, x, y, (11 - 5 * f) * S, (255, 205, 180))
    return p2


def main():
    img = Image.new("RGB", (W, W), BG)
    glow = Image.new("RGB", (W, W), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for r in range(520 * S, 0, -20 * S):
        v = int(120 * (1 - r / (520 * S)))
        circle(gd, CX, CY, r, (v, int(v * 0.55), int(v * 0.22)))
    img = Image.fromarray(
        __import__("numpy").clip(
            __import__("numpy").array(img, dtype=int)
            + __import__("numpy").array(glow, dtype=int), 0, 255).astype("uint8"))
    d = ImageDraw.Draw(img, "RGBA")

    # lantern glows in the corners
    for x, y in [(120, 120), (904, 120), (120, 904), (904, 904)]:
        circle(d, x * S, y * S, 58 * S, (255, 170, 70, 60))
        circle(d, x * S, y * S, 34 * S, (255, 196, 96))
        d.line([x * S, (y - 34) * S, x * S, (y + 34) * S],
               fill=(214, 120, 52), width=4 * S)
        d.line([(x - 34) * S, y * S, (x + 34) * S, y * S],
               fill=(214, 120, 52), width=4 * S)

    # circular wooden counter with plank rings, teal mat inside
    circle(d, CX, CY + 14 * S, 478 * S, (0, 0, 0, 90))
    circle(d, CX, CY, 478 * S, WOOD)
    for r in (452, 408, 364):
        d.ellipse([CX - r * S, CY - r * S, CX + r * S, CY + r * S],
                  outline=WOOD_D, width=5 * S)
    for a in range(0, 360, 15):
        x1, y1 = pt(a, 356 * S)
        x2, y2 = pt(a, 476 * S)
        d.line([x1, y1, x2, y2], fill=(146, 82, 40), width=3 * S)
    circle(d, CX, CY, 352 * S, MAT)
    d.ellipse([CX - 352 * S, CY - 352 * S, CX + 352 * S, CY + 352 * S],
              outline=(16, 54, 58), width=8 * S)
    for a in range(0, 360, 30):
        x, y = pt(a + 8, 322 * S)
        circle(d, x, y, 7 * S, (255, 205, 92, 140))

    stations = [-90, -45, 0, 45, 90, 135, 180, 225]
    ends = {}
    for i, a in enumerate(stations):
        ends[a] = arm(d, a, 398 * S, bend=16 if i % 2 == 0 else -16)

    # --- stations (clockwise from top) ---
    x, y = ends[-90]  # giant stock pot
    circle(d, x, y, 96 * S, (52, 54, 64))
    circle(d, x, y, 82 * S, (240, 150, 62))
    for _ in range(16):
        a, rr = random.uniform(0, 6.28), random.uniform(0, 62 * S)
        circle(d, x + rr * math.cos(a), y + rr * math.sin(a),
               random.uniform(6, 14) * S, (255, 196, 110))
    d.line([x, y, x + 66 * S, y - 78 * S], fill=(90, 60, 40), width=13 * S)
    circle(d, x + 72 * S, y - 84 * S, 20 * S, (120, 84, 52))

    x, y = ends[-45]  # noodle pull
    bowl(d, x, y + 26 * S, 78 * S)
    for k in range(-2, 3):
        pts = [(x + k * 13 * S + math.sin(t / 9 + k) * 8 * S,
                y + 10 * S - t * S) for t in range(0, 118, 6)]
        d.line(pts, fill=(255, 228, 158), width=8 * S)
    d.line([x - 18 * S, y - 116 * S, x + 86 * S, y - 140 * S],
           fill=(110, 66, 36), width=10 * S)
    d.line([x - 6 * S, y - 104 * S, x + 96 * S, y - 122 * S],
           fill=(140, 86, 46), width=10 * S)

    x, y = ends[0]  # halved eggs on a plate
    circle(d, x, y, 72 * S, (240, 236, 226))
    circle(d, x, y, 58 * S, (214, 206, 192))
    for dx, dy in [(-28, -18), (30, 6), (-6, 34)]:
        d.ellipse([x + (dx - 30) * S, y + (dy - 23) * S,
                   x + (dx + 30) * S, y + (dy + 23) * S], fill=(255, 252, 244))
        circle(d, x + dx * S, y + dy * S, 15 * S, (248, 150, 44))

    x, y = ends[45]  # finished bowl being served, red rim
    bowl(d, x, y, 84 * S)

    x, y = ends[90][0], ends[90][1] - 34 * S  # service bell, kept inside frame
    circle(d, x, y + 16 * S, 66 * S, (120, 84, 40))
    d.pieslice([x - 58 * S, y - 58 * S, x + 58 * S, y + 58 * S],
               180, 360, fill=GOLD)
    d.rectangle([x - 58 * S, y - 2 * S, x + 58 * S, y + 14 * S], fill=GOLD)
    circle(d, x, y - 62 * S, 15 * S, (214, 150, 52))
    for a in (-50, -90, -130):
        x1, y1 = pt(a, 84 * S, x, y)
        x2, y2 = pt(a, 108 * S, x, y)
        d.line([x1, y1, x2, y2], fill=(255, 220, 130), width=8 * S)

    x, y = ends[135]  # order ticket
    d.rounded_rectangle([x - 52 * S, y - 72 * S, x + 52 * S, y + 72 * S],
                        radius=10 * S, fill=(255, 250, 236))
    for i in range(5):
        d.line([x - 36 * S, y + (-44 + i * 22) * S,
                x + (36 - (i % 3) * 14) * S, y + (-44 + i * 22) * S],
               fill=(150, 140, 150), width=7 * S)
    circle(d, x + 30 * S, y + 48 * S, 16 * S, (210, 60, 54))

    x, y = ends[180]  # chashu / topping bowl
    bowl(d, x, y, 80 * S, rim=(36, 90, 96))
    for dx, dy in [(-30, -22), (26, -30), (0, 26)]:
        circle(d, x + dx * S, y + dy * S, 24 * S, (238, 170, 150))
        circle(d, x + dx * S, y + dy * S, 13 * S, (248, 205, 185))

    x, y = ends[225]  # ladle of broth over a small bowl
    bowl(d, x, y + 30 * S, 70 * S, rim=(52, 70, 140))
    d.line([x + 8 * S, y - 66 * S, x + 84 * S, y - 128 * S],
           fill=(90, 60, 40), width=12 * S)
    circle(d, x, y - 58 * S, 34 * S, (70, 72, 84))
    circle(d, x, y - 58 * S, 26 * S, BROTH)
    d.line([x - 4 * S, y - 26 * S, x - 4 * S, y + 8 * S],
           fill=(247, 178, 74), width=9 * S)

    # --- the chef, centre, looking up at the viewer ---
    circle(d, CX, CY + 12 * S, 168 * S, (0, 0, 0, 80))
    d.ellipse([CX - 168 * S, CY - 178 * S, CX + 168 * S, CY + 168 * S],
              fill=CORAL, outline=CORAL_D, width=7 * S)
    for dx, dy, r in [(-108, 66, 17), (116, 44, 13), (-66, 118, 11), (84, 108, 15)]:
        circle(d, CX + dx * S, CY + dy * S, r * S, (250, 150, 128))
    # headband with knot tails
    d.pieslice([CX - 170 * S, CY - 190 * S, CX + 170 * S, CY + 60 * S],
               180, 360, fill=CREAM)
    d.rectangle([CX - 170 * S, CY - 72 * S, CX + 170 * S, CY - 40 * S], fill=CREAM)
    d.line([CX - 170 * S, CY - 40 * S, CX + 170 * S, CY - 40 * S],
           fill=(214, 196, 170), width=5 * S)
    circle(d, CX, CY - 104 * S, 34 * S, (210, 60, 54))
    d.polygon([(CX + 150 * S, CY - 96 * S), (CX + 232 * S, CY - 140 * S),
               (CX + 206 * S, CY - 58 * S)], fill=CREAM)
    d.polygon([(CX + 156 * S, CY - 70 * S), (CX + 240 * S, CY - 62 * S),
               (CX + 192 * S, CY - 18 * S)], fill=(248, 236, 210))
    # determined eyes, brows, open grin, cheeks, sweat drop
    for sgn in (-1, 1):
        ex = CX + sgn * 62 * S
        d.ellipse([ex - 30 * S, CY - 8 * S, ex + 30 * S, CY + 52 * S], fill=(255, 255, 255))
        circle(d, ex, CY + 20 * S, 16 * S, INK)
        circle(d, ex + 6 * S, CY + 13 * S, 6 * S, (255, 255, 255))
        d.line([ex - 34 * S, CY - 26 * S, ex + 30 * S, CY - 12 * S],
               fill=INK, width=11 * S)
        circle(d, CX + sgn * 112 * S, CY + 66 * S, 24 * S, (252, 140, 128, 190))
    d.pieslice([CX - 44 * S, CY + 52 * S, CX + 44 * S, CY + 128 * S],
               15, 165, fill=(122, 44, 44))
    d.rectangle([CX - 44 * S, CY + 52 * S, CX + 44 * S, CY + 84 * S], fill=CORAL)
    d.arc([CX - 44 * S, CY + 48 * S, CX + 44 * S, CY + 128 * S],
          15, 165, fill=INK, width=8 * S)
    # one flying sweat drop: the rush is real, the grin stays
    d.polygon([(CX - 198 * S, CY - 44 * S), (CX - 178 * S, CY + 6 * S),
               (CX - 218 * S, CY + 6 * S)], fill=(140, 210, 240))
    circle(d, CX - 198 * S, CY + 8 * S, 21 * S, (140, 210, 240))
    circle(d, CX - 206 * S, CY + 2 * S, 7 * S, (220, 244, 255))

    # steam over the hot stations, drawn last so it floats
    global STEAM_LAYER
    STEAM_LAYER = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    steam(d, *ends[-90], scale=1.15)
    steam(d, ends[45][0], ends[45][1] - 30 * S, scale=0.8, alpha=120)
    steam(d, ends[180][0], ends[180][1] - 26 * S, scale=0.75, alpha=110)
    steam(d, ends[225][0], ends[225][1] + 6 * S, scale=0.7, alpha=110)

    img = Image.alpha_composite(
        img.convert("RGBA"),
        STEAM_LAYER.filter(ImageFilter.GaussianBlur(4 * S))).convert("RGB")
    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
