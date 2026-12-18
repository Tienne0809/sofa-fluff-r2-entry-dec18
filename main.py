#!/usr/bin/env python3
"""Sofa Fluff Denial - procedural 1024x1024 scene.

An orange tabby bursts out of a torn sofa cushion in an explosion of
stuffing, one paw raised in a 'stop, wasn't me' gesture, eyes sliding
sideways. Speech bubble: IT WAS LIKE THIS.

Renders with Pillow when available; otherwise copies the bundled
entry.png to /output. Read-only safe: every write is guarded.
"""
import math
import os
import random
import shutil
import sys

S = 2            # oversample factor
W = H = 1024 * S
RNG = random.Random(48346)


def fallback():
    here = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.getcwd()
    for src in (os.path.join(here, "entry.png"), os.path.join(os.getcwd(), "entry.png"), "entry.png"):
        if os.path.isfile(src):
            for dst_dir in ("/output", os.path.join(os.getcwd(), "output"), os.getcwd()):
                try:
                    os.makedirs(dst_dir, exist_ok=True)
                    dst = os.path.join(dst_dir, "entry.png")
                    if os.path.abspath(src) != os.path.abspath(dst):
                        shutil.copyfile(src, dst)
                    return dst
                except Exception:
                    continue
    return None


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def render():
    from PIL import Image, ImageDraw, ImageFilter, ImageFont

    img = Image.new("RGB", (W, H), (238, 222, 196))
    d = ImageDraw.Draw(img, "RGBA")

    def font(size, bold=True):
        names = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
            else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf" if bold
            else "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
        ]
        for n in names:
            try:
                return ImageFont.truetype(n, size * S)
            except Exception:
                pass
        return ImageFont.load_default()

    def rr(box, rad, **kw):
        d.rounded_rectangle([v * S for v in box], radius=rad * S, **kw)

    def ell(box, **kw):
        d.ellipse([v * S for v in box], **kw)

    def poly(pts, **kw):
        d.polygon([(x * S, y * S) for x, y in pts], **kw)

    def line(pts, fill, width=3):
        d.line([(x * S, y * S) for x, y in pts], fill=fill, width=max(1, int(width * S)), joint="curve")

    def shadow(box, rad=40, alpha=90, blur=18):
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay).rounded_rectangle(
            [v * S for v in box], radius=rad * S, fill=(40, 25, 15, alpha))
        img.paste(Image.alpha_composite(img.convert("RGBA"), lay.filter(ImageFilter.GaussianBlur(blur * S))).convert("RGB"), (0, 0))

    # ---------- room: warm wall, window light, floor ----------
    for y in range(0, 1024, 4):
        t = y / 1024
        c = lerp((246, 231, 205), (224, 196, 158), t) if y < 760 else lerp((166, 116, 72), (128, 84, 48), (y - 760) / 264)
        d.rectangle([0, y * S, W, (y + 4) * S], fill=c)
    # window light shaft from upper left
    poly([(0, 0), (430, 0), (240, 760), (0, 760)], fill=(255, 248, 220, 52))
    poly([(60, 0), (300, 0), (150, 760), (0, 760)], fill=(255, 250, 228, 40))
    # picture frame, crooked (someone has been busy)
    d.save() if hasattr(d, "save") else None
    frame = Image.new("RGBA", (300 * S, 220 * S), (0, 0, 0, 0))
    fd = ImageDraw.Draw(frame)
    fd.rounded_rectangle([0, 0, 300 * S, 220 * S], radius=10 * S, fill=(110, 72, 42), outline=(80, 50, 28), width=6 * S)
    fd.rectangle([22 * S, 22 * S, 278 * S, 198 * S], fill=(188, 216, 222))
    fd.ellipse([180 * S, 40 * S, 245 * S, 105 * S], fill=(250, 214, 110))
    fd.polygon([(22 * S, 198 * S), (110 * S, 110 * S), (190 * S, 198 * S)], fill=(96, 140, 96))
    fd.polygon([(120 * S, 198 * S), (210 * S, 125 * S), (278 * S, 198 * S)], fill=(74, 118, 80))
    # claw scratches across the picture
    for i in range(3):
        fd.line([(70 + i * 26) * S, 60 * S, (120 + i * 26) * S, 165 * S], fill=(255, 255, 255, 190), width=5 * S)
    img.paste(frame.rotate(6, resample=Image.BICUBIC, expand=True), (58 * S, 52 * S),
              frame.rotate(6, resample=Image.BICUBIC, expand=True))
    d = ImageDraw.Draw(img, "RGBA")
    # floor boards
    for i, y in enumerate(range(770, 1024, 42)):
        line([(0, y), (1024, y)], (105, 68, 38, 160), 3)
        for x in range((i * 173) % 300, 1024, 300):
            line([(x, y), (x - 14, y + 42)], (105, 68, 38, 120), 3)
    # rug
    ell([90, 880, 950, 1040], fill=(158, 62, 58))
    ell([130, 898, 910, 1030], fill=(182, 82, 72))
    ell([185, 918, 855, 1020], fill=(205, 118, 96))
    for x in range(220, 830, 46):
        ell([x, 950, x + 18, 966], fill=(238, 205, 160, 200))

    # ---------- sofa ----------
    shadow([70, 800, 970, 950], rad=60, alpha=110, blur=22)
    d = ImageDraw.Draw(img, "RGBA")
    TEAL, TEAL_D, TEAL_L = (38, 118, 122), (24, 84, 92), (66, 152, 154)
    # backrest
    rr([105, 330, 935, 720], 70, fill=TEAL_D)
    rr([125, 345, 915, 700], 62, fill=TEAL)
    # back cushions (three, centre one will be torn)
    for i, x0 in enumerate((150, 405, 660)):
        rr([x0, 365, x0 + 235, 650], 46, fill=lerp(TEAL, TEAL_L, 0.35) if i != 1 else TEAL)
        rr([x0 + 14, 378, x0 + 221, 520], 38, fill=(255, 255, 255, 26))
        for bx in (x0 + 62, x0 + 118, x0 + 174):
            for by in (455, 555):
                if i == 1 and 430 < by < 600:
                    continue
                ell([bx - 9, by - 9, bx + 9, by + 9], fill=TEAL_D)
                ell([bx - 4, by - 5, bx + 3, by + 2], fill=(120, 190, 190))
    # arms
    for x0 in (78, 822):
        rr([x0, 500, x0 + 128, 880], 52, fill=TEAL_D)
        rr([x0 + 12, 512, x0 + 116, 868], 44, fill=TEAL)
        ell([x0 + 14, 492, x0 + 114, 580], fill=TEAL_L)
        ell([x0 + 30, 505, x0 + 92, 552], fill=(150, 210, 205, 120))
    # seat base + seat cushions
    rr([150, 640, 890, 905], 40, fill=TEAL_D)
    for x0 in (168, 410, 652):
        rr([x0, 648, x0 + 228, 800], 34, fill=lerp(TEAL, TEAL_L, 0.22))
        rr([x0 + 16, 660, x0 + 212, 716], 26, fill=(255, 255, 255, 30))
        line([(x0 + 18, 782), (x0 + 210, 782)], TEAL_D + (170,), 4)
    rr([150, 792, 890, 905], 34, fill=TEAL)
    line([(170, 812), (870, 812)], TEAL_D + (160,), 4)
    # wooden feet
    for x0 in (180, 800):
        poly([(x0, 898), (x0 + 44, 898), (x0 + 36, 952), (x0 + 8, 952)], fill=(96, 60, 34))
    # fabric noise
    for _ in range(9000):
        x, y = RNG.uniform(90, 950), RNG.uniform(340, 900)
        c = RNG.choice([(255, 255, 255, 16), (0, 40, 45, 22), (140, 220, 215, 14)])
        d.point((x * S, y * S), fill=c)
    # throw pillows: one intact, one murdered on the floor
    rr([196, 540, 330, 680], 30, fill=(232, 164, 60))
    rr([212, 554, 314, 620], 24, fill=(255, 220, 150, 90))
    for i in range(4):
        line([(222 + i * 26, 560), (222 + i * 26, 660)], (190, 118, 34, 150), 5)
    shadow([640, 905, 880, 985], rad=30, alpha=80, blur=12)
    d = ImageDraw.Draw(img, "RGBA")
    rr([655, 888, 862, 972], 28, fill=(196, 84, 78))
    poly([(700, 905), (760, 888), (745, 945), (690, 950)], fill=(140, 52, 48))
    # ---------- torn centre cushion + stuffing explosion (behind cat) ----------
    def fluff(cx, cy, r, n=16, seed=1):
        r_ = random.Random(seed)
        for _ in range(n):
            a, dist = r_.uniform(0, 6.283), r_.uniform(0, r * 0.72)
            x, y = cx + math.cos(a) * dist, cy + math.sin(a) * dist * 0.78
            rad = r_.uniform(r * 0.34, r * 0.62)
            ell([x - rad, y - rad * 0.8 + 7, x + rad, y + rad * 0.8 + 7], fill=(206, 198, 182))
            ell([x - rad, y - rad * 0.82, x + rad, y + rad * 0.82], fill=(252, 248, 238))
            ell([x - rad * 0.55, y - rad * 0.62, x + rad * 0.3, y + rad * 0.1], fill=(255, 255, 250))
        for _ in range(n * 2):
            a, dist = r_.uniform(0, 6.283), r_.uniform(0, r)
            x, y = cx + math.cos(a) * dist, cy + math.sin(a) * dist * 0.8
            line([(x, y), (x + r_.uniform(-16, 16), y + r_.uniform(-10, 10))], (224, 216, 198, 170), 2)

    # jagged dark hole in centre back cushion
    hole = [(512 + 205 * math.cos(a) * (0.82 + 0.28 * abs(math.sin(a * 3.5))),
             545 + 168 * math.sin(a) * (0.82 + 0.24 * abs(math.cos(a * 2.5))))
            for a in [i * 6.283 / 26 for i in range(26)]]
    poly(hole, fill=(16, 42, 46))
    poly([(x * 0.06 + 512 * 0.94, y * 0.06 + 545 * 0.94) for x, y in hole], fill=(8, 26, 30))
    # torn fabric flaps peeling outward
    for pts in ([(330, 470), (405, 520), (318, 585)], [(695, 455), (620, 525), (712, 580)],
                [(420, 385), (500, 450), (400, 470)], [(610, 390), (540, 455), (640, 475)]):
        poly(pts, fill=TEAL_L, outline=TEAL_D)
    fluff(512, 560, 215, n=26, seed=11)
    fluff(345, 600, 95, n=14, seed=12)
    fluff(685, 595, 95, n=14, seed=13)
    fluff(512, 665, 150, n=18, seed=14)

    # ---------- the cat: buried to the chest, denying everything ----------
    ORANGE, ORANGE_D, ORANGE_L, CREAM = (238, 138, 52), (196, 96, 30), (252, 178, 96), (255, 236, 205)
    # tail escaping from the left seat cushion, fluff stuck to it
    for i in range(26):
        t = i / 25
        x = 330 - 150 * math.sin(t * 2.4)
        y = 735 - 130 * t + 26 * math.sin(t * 6)
        rad = 30 - 9 * t
        ell([x - rad, y - rad, x + rad, y + rad], fill=ORANGE if (i // 4) % 2 == 0 else ORANGE_D)
    fluff(196, 622, 42, n=9, seed=21)
    # chest / shoulders emerging from the hole
    ell([372, 470, 652, 730], fill=ORANGE)
    ell([420, 545, 604, 725], fill=CREAM)
    for _ in range(420):
        a, dist = RNG.uniform(0, 6.283), RNG.uniform(0, 1) ** 0.6
        x, y = 512 + math.cos(a) * dist * 128, 600 + math.sin(a) * dist * 112
        if y < 520:
            continue
        c = RNG.choice([ORANGE_D, ORANGE_L, (255, 246, 226)])
        line([(x, y), (x + RNG.uniform(-7, 7), y + RNG.uniform(9, 18))], c + (150,), 2.4)
    # left paw gripping the cushion edge, claws out, fluff under them
    ell([300, 615, 420, 700], fill=ORANGE)
    for i, x in enumerate((322, 352, 382)):
        ell([x, 648, x + 34, 700], fill=ORANGE_L)
        poly([(x + 8, 696), (x + 26, 696), (x + 17, 722)], fill=(250, 246, 238))
    fluff(352, 700, 55, n=11, seed=22)
    # raised right paw: palm-out STOP gesture with pink toe beans
    line([(610, 600), (712, 500)], ORANGE, 74)
    line([(610, 600), (712, 500)], ORANGE_L, 46)
    for i in range(4):
        x = 668 + i * 34
        ell([x, 392 - (18 if i in (1, 2) else 0), x + 42, 478], fill=ORANGE)
        ell([x + 9, 404 - (18 if i in (1, 2) else 0), x + 33, 442 - (18 if i in (1, 2) else 0)], fill=(244, 150, 158))
    ell([652, 438, 812, 566], fill=ORANGE)
    ell([688, 472, 778, 548], fill=(246, 158, 166))          # main pad
    ell([704, 486, 762, 530], fill=(252, 182, 188))
    for _ in range(160):
        x, y = RNG.uniform(660, 805), RNG.uniform(400, 560)
        line([(x, y), (x + RNG.uniform(-6, 6), y + RNG.uniform(7, 14))], ORANGE_D + (120,), 2)
    fluff(800, 560, 40, n=8, seed=23)

    # ears flattened sideways (guilt aeroplane ears)
    poly([(405, 318), (252, 330), (338, 425)], fill=ORANGE_D)
    poly([(398, 332), (292, 344), (346, 405)], fill=(244, 158, 166))
    poly([(619, 318), (772, 330), (686, 425)], fill=ORANGE_D)
    poly([(626, 332), (732, 344), (678, 405)], fill=(244, 158, 166))
    # head
    ell([338, 262, 686, 590], fill=ORANGE)
    ell([372, 292, 560, 470], fill=(255, 205, 140, 90))      # window-light side
    ell([410, 440, 614, 592], fill=CREAM)                    # muzzle / chin
    # tabby stripes: forehead M + cheeks
    for x, tilt in ((452, -14), (490, -5), (512, 0), (534, 5), (572, 14)):
        line([(x, 282), (x + tilt, 348)], ORANGE_D, 13)
    for sgn in (-1, 1):
        for i, y in enumerate((430, 468, 505)):
            line([(512 + sgn * 168, y), (512 + sgn * (112 - i * 8), y + 14)], ORANGE_D, 11)
    # fur strokes all over the head
    for _ in range(1500):
        a, dist = RNG.uniform(0, 6.283), RNG.uniform(0, 1) ** 0.55
        x, y = 512 + math.cos(a) * dist * 166, 426 + math.sin(a) * dist * 156
        if 430 < y < 585 and 415 < x < 610:
            continue
        c = RNG.choice([ORANGE_D, ORANGE_L, (255, 214, 160)])
        line([(x, y), (x + RNG.uniform(-8, 8), y + RNG.uniform(8, 17))], c + (135,), 2.2)
    # fluff stuck on head and chin (the evidence)
    fluff(408, 300, 46, n=10, seed=31)
    fluff(618, 318, 38, n=9, seed=32)
    fluff(512, 588, 52, n=11, seed=33)
    # huge guilty eyes, pupils slid hard to the side
    for cx in (442, 582):
        ell([cx - 52, 372, cx + 52, 478], fill=(255, 252, 244))
        ell([cx - 52, 372, cx + 52, 478], outline=(120, 62, 24), width=5 * S)
        ell([cx - 46, 380, cx + 8, 470], fill=(74, 168, 84))          # iris, shifted left
        ell([cx - 46, 380, cx + 8, 470], outline=(34, 96, 44), width=4 * S)
        ell([cx - 30, 398, cx - 8, 452], fill=(18, 22, 18))           # pupil
        ell([cx - 40, 392, cx - 22, 414], fill=(255, 255, 255))       # catchlight
        line([(cx - 52, 392), (cx + 52, 380)], ORANGE_D, 9)           # heavy lid
    # raised worried brows
    line([(396, 356), (478, 338)], ORANGE_D, 10)
    line([(628, 356), (546, 338)], ORANGE_D, 10)
    # nose + flat denial mouth
    poly([(488, 492), (536, 492), (512, 520)], fill=(232, 110, 126))
    ell([496, 488, 528, 504], fill=(248, 150, 162))
    line([(512, 520), (512, 536)], (150, 84, 60), 5)
    line([(512, 536), (478, 530)], (150, 84, 60), 6)
    line([(512, 536), (546, 530)], (150, 84, 60), 6)
    # whiskers, one bent, one with fluff on it
    for sgn in (-1, 1):
        for i, dy in enumerate((-16, 2, 20)):
            x0, y0 = 512 + sgn * 58, 512 + dy
            bend = 26 if (sgn == 1 and i == 0) else 0
            line([(x0, y0), (x0 + sgn * 120, y0 + dy * 0.7 - 8),
                  (x0 + sgn * 205, y0 + dy * 1.15 + bend)], (255, 252, 244, 225), 3.4)
    fluff(858, 452, 26, n=7, seed=34)

    # ---------- foreground fluff: seat, floor, mid-air ----------
    fluff(430, 712, 120, n=20, seed=41)
    fluff(640, 720, 105, n=18, seed=42)
    fluff(255, 760, 70, n=13, seed=43)
    fluff(790, 765, 66, n=13, seed=44)
    for cx, cy, r, sd in ((300, 880, 62, 51), (500, 915, 80, 52), (700, 885, 58, 53),
                          (410, 845, 40, 54), (610, 850, 44, 55), (180, 930, 46, 56)):
        fluff(cx, cy, r, n=12, seed=sd)
    for cx, cy, r, sd in ((250, 400, 34, 61), (790, 360, 30, 62), (180, 560, 26, 63),
                          (855, 540, 28, 64), (330, 250, 24, 65), (700, 225, 22, 66),
                          (120, 720, 24, 67), (905, 700, 26, 68)):
        fluff(cx, cy, r, n=8, seed=sd)
    # drifting single fibres in the light
    for _ in range(240):
        x, y = RNG.uniform(60, 970), RNG.uniform(180, 900)
        line([(x, y), (x + RNG.uniform(-14, 14), y + RNG.uniform(-6, 6))], (255, 252, 240, 130), 2)

    # ---------- speech bubble ----------
    shadow([598, 52, 982, 252], rad=46, alpha=70, blur=14)
    d = ImageDraw.Draw(img, "RGBA")
    poly([(700, 238), (640, 330), (790, 244)], fill=(255, 255, 255), outline=(52, 40, 34))
    rr([598, 44, 982, 252], 46, fill=(255, 255, 255), outline=(52, 40, 34), width=7)
    f1 = font(64)
    d.text((790 * S, 104 * S), "IT WAS", font=f1, fill=(40, 32, 28), anchor="mm")
    d.text((790 * S, 176 * S), "LIKE THIS.", font=f1, fill=(196, 62, 48), anchor="mm")

    # ---------- grade: vignette, grain, downscale ----------
    vig = Image.new("L", (W, H), 0)
    ImageDraw.Draw(vig).ellipse([-260 * S, -260 * S, 1284 * S, 1284 * S], fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(180 * S))
    img = Image.composite(img, Image.new("RGB", (W, H), (58, 38, 26)), vig)
    px = img.load()
    for _ in range(26000):
        x, y = RNG.randrange(W), RNG.randrange(H)
        r, g, b = px[x, y]
        n = RNG.randint(-11, 11)
        px[x, y] = (max(0, min(255, r + n)), max(0, min(255, g + n)), max(0, min(255, b + n)))
    return img.resize((1024, 1024), Image.LANCZOS)


def main():
    try:
        img = render()
    except Exception:
        dst = fallback()
        print("fallback:", dst)
        return 0 if dst else 1
    for dst_dir in ("/output", os.path.join(os.getcwd(), "output"), os.getcwd()):
        try:
            os.makedirs(dst_dir, exist_ok=True)
            dst = os.path.join(dst_dir, "entry.png")
            img.save(dst, "PNG", optimize=True)
            print("wrote", dst, img.size)
            return 0
        except Exception:
            continue
    print("no writable output directory", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
