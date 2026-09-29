"""Generate PS5-style controller glyphs for the OPL PS5 theme.

Modern PlayStation face buttons are MONOCHROME white outlines -- that is the
single biggest visual difference from the PS2 icons OPL ships, which are filled
and colour-coded. Everything here is drawn as a stroke, no fills.

Drawn at 8x and downsampled with LANCZOS: OPL renders these at roughly 20 px
tall on a CRT, so clean antialiased edges matter far more than resolution.
"""
from PIL import Image, ImageDraw
import math
import os

OUT = os.path.dirname(__file__)  # writes straight into the theme folder
S = 8           # supersample factor
SIZE = 64       # final edge, px
C = SIZE * S    # canvas edge
WHITE = (255, 255, 255, 255)


def canvas():
    img = Image.new("RGBA", (C, C), (255, 255, 255, 0))
    return img, ImageDraw.Draw(img)


def save(img, name):
    img = img.resize((SIZE, SIZE), Image.LANCZOS)
    path = os.path.join(OUT, name + ".png")
    img.save(path)
    print("%-12s %s" % (name, img.size))


def circle():
    img, d = canvas()
    w = 5 * S
    pad = 12 * S
    d.ellipse([pad, pad, C - pad, C - pad], outline=WHITE, width=w)
    save(img, "circle")


def cross():
    img, d = canvas()
    w = 5 * S
    pad = 15 * S
    d.line([pad, pad, C - pad, C - pad], fill=WHITE, width=w)
    d.line([C - pad, pad, pad, C - pad], fill=WHITE, width=w)
    # round the four tips so the strokes do not end in hard chisels
    r = w // 2
    for x, y in ((pad, pad), (C - pad, pad), (pad, C - pad), (C - pad, C - pad)):
        d.ellipse([x - r, y - r, x + r, y + r], fill=WHITE)
    save(img, "cross")


def triangle():
    img, d = canvas()
    w = 5 * S
    pad = 12 * S
    # Equilateral, optically centred: the centroid of a triangle sits low, so
    # the shape is nudged down a touch to look centred in the box.
    h = (C - 2 * pad) * math.sqrt(3) / 2
    top = (C / 2, (C - h) / 2 + 2 * S)
    left = (pad, top[1] + h)
    right = (C - pad, top[1] + h)
    d.line([top, left, right, top], fill=WHITE, width=w, joint="curve")
    save(img, "triangle")


def square():
    img, d = canvas()
    w = 5 * S
    pad = 13 * S
    d.rectangle([pad, pad, C - pad, C - pad], outline=WHITE, width=w)
    save(img, "square")


def start():
    """OPL's START maps to the modern OPTIONS button: three stacked bars."""
    img, d = canvas()
    w = 5 * S
    pad = 14 * S
    gap = 9 * S
    mid = C / 2
    for y in (mid - gap, mid, mid + gap):
        d.line([pad, y, C - pad, y], fill=WHITE, width=w)
    save(img, "start")


def select():
    """OPL's SELECT maps to CREATE: a rounded pill split down the middle,
    echoing the touchpad the button sits beside."""
    img, d = canvas()
    w = 5 * S
    padx = 11 * S
    pady = 17 * S
    d.rounded_rectangle([padx, pady, C - padx, C - pady],
                        radius=6 * S, outline=WHITE, width=w)
    d.line([C / 2, pady, C / 2, C - pady], fill=WHITE, width=w)
    save(img, "select")


# --- Game sources ---------------------------------------------------------
# SourceTabs draws menu->item->icon_id at 20x20. The internal ones are 256x64
# banners with a label baked in, which squash into a smudge at that size, so
# the theme ships square line glyphs under the same names. Drawn on a 24-unit
# grid like the prototype's SVGs; U() maps a grid unit to canvas pixels.

def U(v):
    return v * C / 24


def pts(*xy):
    return [(U(x), U(y)) for x, y in zip(xy[::2], xy[1::2])]


LW = int(1.7 * C / 24)


def rect(d, x0, y0, x1, y1, r=0):
    d.rounded_rectangle([U(x0), U(y0), U(x1), U(y1)], radius=U(r), outline=WHITE, width=LW)


def dot(d, x, y, r, fill=False):
    box = [U(x - r), U(y - r), U(x + r), U(y + r)]
    d.ellipse(box, fill=WHITE if fill else None, outline=WHITE, width=LW)


def poly(d, *xy):
    d.line(pts(*xy), fill=WHITE, width=LW, joint="curve")


def src_usb(d):
    poly(d, 12, 3, 12, 18)
    poly(d, 12, 8, 8, 11, 8, 13)
    poly(d, 12, 11, 16, 13, 16, 15)
    rect(d, 6.5, 12.5, 9.5, 15.5)
    dot(d, 16, 16, 1.4)
    dot(d, 12, 19.5, 1.8, fill=True)


def src_ilink(d):
    poly(d, 6, 4, 18, 4, 18, 10)
    d.arc([U(6), U(4), U(18), U(16)], 0, 180, fill=WHITE, width=LW)
    poly(d, 6, 4, 6, 10)
    poly(d, 9.5, 4, 9.5, 8)
    poly(d, 14.5, 4, 14.5, 8)
    poly(d, 12, 16, 12, 21)


def src_mx4sio(d):
    poly(d, 8, 3, 15, 3, 19, 7, 19, 21, 8, 21, 8, 3)
    poly(d, 11, 6, 11, 9)
    poly(d, 13.5, 6, 13.5, 9)
    poly(d, 16, 8, 16, 9)


def src_hdd(d):
    rect(d, 3, 7, 21, 17, 2)
    poly(d, 7, 12, 13, 12)
    dot(d, 17, 12, 1, fill=True)


def src_eth(d):
    rect(d, 9, 3, 15, 8, 1)
    rect(d, 3, 16, 9, 21, 1)
    rect(d, 15, 16, 21, 21, 1)
    poly(d, 12, 8, 12, 12)
    poly(d, 6, 16, 6, 12, 18, 12, 18, 16)


def src_apps(d):
    for x, y in ((4, 4), (13, 4), (4, 13), (13, 13)):
        rect(d, x, y, x + 7, y + 7, 1.5)


SOURCES = {
    "usb": src_usb,      # BDM_ICON: a BDM device of no known kind (UDPBD, ...)
    "usb_bd": src_usb,
    "ilk_bd": src_ilink,
    "m4s_bd": src_mx4sio,
    "hdd_bd": src_hdd,   # an exFAT drive through BDM: same box as APA
    "hdd": src_hdd,
    "eth": src_eth,
    "app": src_apps,
}


def sources():
    for name, draw in SOURCES.items():
        img, d = canvas()
        draw(d)
        save(img, name)


# --- Info page badges -----------------------------------------------------
# The info page picks these by the game's attribute value. For a theme loaded
# from a folder (not the internal one), drawAttributeImage() asks the cache for
# <theme>/<value>_<attribute>.png -- bdmGetImage() builds "%s%s_%s". So
# #Format=ISO wants "ISO_#Format.png" and Rating=rating/4 wants
# "rating/4_Rating.png", in a subfolder. The internal names (Rating_4) are only
# looked up for the internal theme.


def out(rel):
    path = os.path.join(OUT, rel + ".png")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    return path

FONT = os.path.join(OUT, "TitilliumWeb-SemiBold.ttf")


def badge(name, label, w=64, h=32):
    """Outlined chip with a label, the look of the prototype's info tags."""
    from PIL import ImageFont
    img = Image.new("RGBA", (w * S, h * S), (255, 255, 255, 0))
    d = ImageDraw.Draw(img)
    lw = 2 * S
    d.rounded_rectangle([lw, lw, w * S - lw, h * S - lw], radius=6 * S, outline=WHITE, width=lw)
    font = ImageFont.truetype(FONT, 17 * S)
    d.text((w * S / 2, h * S / 2), label, font=font, fill=WHITE, anchor="mm")
    img = img.resize((w, h), Image.LANCZOS)
    img.save(out(name))
    print("%-20s %s" % (name, img.size))


BADGES = {
    "ISO_#Format": "ISO", "ZSO_#Format": "ZSO", "UL_#Format": "UL",
    "HDL_#Format": "HDL", "ELF_#Format": "ELF",
    "CD_#Media": "CD", "DVD_#Media": "DVD",
    "vmode/ntsc_Vmode": "NTSC", "vmode/pal_Vmode": "PAL", "vmode/multi_Vmode": "MULTI",
    "aspect/s_Aspect": "4:3", "aspect/w_Aspect": "16:9",
    "aspect/w1_Aspect": "16:9", "aspect/w2_Aspect": "16:9",
}


def star_path(cx, cy, r):
    out = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        out.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return out


def ratings():
    """rating/N_Rating: five stars, the first N filled, the rest faint."""
    w, h = 128, 32
    for n in range(6):
        img = Image.new("RGBA", (w * S, h * S), (255, 255, 255, 0))
        d = ImageDraw.Draw(img)
        for i in range(5):
            fill = WHITE if i < n else (255, 255, 255, 70)
            d.polygon(star_path((12 + i * 25) * S, h * S / 2, 11 * S), fill=fill)
        img = img.resize((w, h), Image.LANCZOS)
        img.save(out("rating/%d_Rating" % n))
        print("%-20s %s" % ("rating/%d_Rating" % n, img.size))


def players():
    """device/N_Device: a controller outline and the player count."""
    from PIL import ImageFont
    w, h = 64, 32
    font = ImageFont.truetype(FONT, 18 * S)
    for label in ("1", "2", "3", "4", "5", "6", "all"):
        img = Image.new("RGBA", (w * S, h * S), (255, 255, 255, 0))
        d = ImageDraw.Draw(img)
        lw = 2 * S
        # the pad: a rounded body with two grips
        d.rounded_rectangle([3 * S, 9 * S, 33 * S, 25 * S], radius=7 * S, outline=WHITE, width=lw)
        d.line([10 * S, 14 * S, 10 * S, 20 * S], fill=WHITE, width=lw)
        d.line([7 * S, 17 * S, 13 * S, 17 * S], fill=WHITE, width=lw)
        d.text((48 * S, h * S / 2), "+" if label == "all" else label, font=font, fill=WHITE, anchor="mm")
        img = img.resize((w, h), Image.LANCZOS)
        img.save(out("device/%s_Device" % label))
        print("%-20s %s" % ("device/%s_Device" % label, img.size))


def veil_left():
    """Info page: dark on the left where the text sits, clear on the right.
    256x16 and stretched to 640x480 by the theme: 16 KiB of VRAM, not 1.2 MiB."""
    w, h = 256, 16
    img = Image.new("RGBA", (w, h))
    for x in range(w):
        t = x / (w - 1)
        a = int(210 - 170 * t) if t < 0.6 else int(108 - 70 * (t - 0.6) / 0.4)
        for y in range(h):
            img.putpixel((x, y), (4, 6, 14, a))
    img.save(os.path.join(OUT, "veil_left.png"))
    print("%-12s %s" % ("veil_left", img.size))


def play():
    """The white "X Jugar" pill. Decorative: X already runs the game."""
    from PIL import ImageFont
    w, h = 112, 34
    img = Image.new("RGBA", (w * S, h * S), (255, 255, 255, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w * S - 1, h * S - 1], radius=h * S // 2, fill=WHITE)
    ink = (16, 16, 24, 255)
    cx, cy, r = 26 * S, h * S / 2, 6 * S
    d.line([cx - r, cy - r, cx + r, cy + r], fill=ink, width=3 * S)
    d.line([cx + r, cy - r, cx - r, cy + r], fill=ink, width=3 * S)
    d.text((40 * S, cy), "Jugar", font=ImageFont.truetype(FONT, 19 * S), fill=ink, anchor="lm")
    img = img.resize((w, h), Image.LANCZOS)
    img.save(os.path.join(OUT, "play.png"))
    print("%-12s %s" % ("play", img.size))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    circle()
    cross()
    triangle()
    square()
    start()
    select()
    sources()
    for name, label in BADGES.items():
        badge(name, label)
    ratings()
    players()
    veil_left()
    play()
