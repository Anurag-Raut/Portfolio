"""Draws the project images as original low-resolution pixel art.

Usage: python3 scripts/project-art.py <path to DotGothic16-Regular.ttf>
Font: https://fonts.google.com/specimen/DotGothic16 (OFL)
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H, SCALE = 360, 158, 4
BG, PANEL, DARK, MID, LIGHT, WHITE = "#1a1919", "#0b0b0b", "#33302f", "#5c5a58", "#929192", "#e7e4e0"
RED, DARK_RED, CYAN = "#ff2e2e", "#6e1414", "#0bade0"
OUT = Path(__file__).parent.parent / "public/images/projects"
FONT = ImageFont.truetype(sys.argv[1], 16)


def dither(img, shape, color, step=2):
    """Fills a polygon with a checkerboard of `color`, the low-resolution way to shade."""
    mask = Image.new("1", img.size)
    ImageDraw.Draw(mask).polygon(shape, fill=1)
    px, m = img.load(), mask.load()
    rgb = Image.new("RGB", (1, 1), color).getpixel((0, 0))
    for y in range(img.height):
        for x in range(img.width):
            if m[x, y] and (x + y) % step == 0 and (step == 2 or y % 2 == 0):
                px[x, y] = rgb


def box(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def text(img, xy, value, color, scale=1):
    """Draws unsmoothed 16px bitmap text, enlarged by a whole number."""
    left, top, right, bottom = FONT.getbbox(value)
    mask = Image.new("1", (right, bottom))
    ImageDraw.Draw(mask).text((0, 0), value, font=FONT, fill=1)
    mask = mask.crop((left, top, right, bottom)).resize(((right - left) * scale, (bottom - top) * scale), Image.NEAREST)
    img.paste(Image.new("RGB", mask.size, color), xy, mask)


def frame():
    """Returns the shared inspection-screen background: faint grid and plus marks."""
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    for x in range(0, W, 12):
        for y in range(1, H, 12):
            d.point((x, y), DARK)
    for x in (52, 180, 308):
        for y in (22, 136):
            d.line((x - 3, y, x + 3, y), LIGHT)
            d.line((x, y - 3, x, y + 3), LIGHT)
    return img, d


def acos():
    """A server rack of sealed cells. Each cell holds a phone, and one is running hot."""
    img, d = frame()
    # Cabinet: front, top and side faces
    d.polygon([(82, 34), (100, 20), (296, 20), (278, 34)], MID)
    d.polygon([(278, 34), (296, 20), (296, 122), (278, 136)], DARK)
    dither(img, [(278, 34), (296, 20), (296, 122), (278, 136)], PANEL)
    d.rectangle((82, 34, 278, 136), DARK, WHITE)
    for y in range(44, 118, 6):
        d.line((283, y, 291, y - 6), PANEL)
    for row in range(2):
        for col in range(6):
            x, y, hot = 88 + col * 31, 40 + row * 46, (row, col) == (0, 3)
            d.rectangle((x, y, x + 27, y + 38), PANEL, RED if hot else MID)
            d.rounded_rectangle((x + 6, y + 4, x + 21, y + 30), 2, WHITE if not hot else RED)
            d.rectangle((x + 8, y + 7, x + 19, y + 25), DARK if not hot else DARK_RED)
            if not hot:
                dither(img, box(x + 8, y + 7, x + 19, y + 16 + (col * 5 + row * 3) % 9), LIGHT)
            for line in range(3):
                d.line((x + 10, y + 10 + line * 4, x + 13 + (col + line * 2 + row) % 5, y + 10 + line * 4), WHITE)
            d.line((x + 12, y + 28, x + 15, y + 28), PANEL)
            d.rectangle((x + 3, y + 34, x + 5, y + 35), RED if hot else CYAN)
            d.line((x + 9, y + 35, x + 24, y + 35), MID)
    # Vent and nameplate
    d.rectangle((88, 131, 200, 133), PANEL)
    d.rectangle((256, 131, 272, 133), RED)
    # One shared cable instead of one machine per phone
    d.line([(82, 112), (62, 112), (62, 146), (30, 146)], RED, 2)
    d.rectangle((18, 141, 30, 151), DARK, WHITE)
    return img


def tori():
    """A rotary selector with three positions, and a quota gauge for each account."""
    img, d = frame()
    d.polygon([(66, 30), (76, 20), (302, 20), (292, 30)], MID)
    d.polygon([(292, 30), (302, 20), (302, 124), (292, 134)], DARK)
    dither(img, [(292, 30), (302, 20), (302, 124), (292, 134)], PANEL)
    d.rectangle((66, 30, 292, 134), DARK, WHITE)
    for x, y in ((72, 36), (286, 36), (72, 128), (286, 128)):
        d.ellipse((x - 2, y - 2, x + 2, y + 2), LIGHT)
        d.line((x - 1, y + 1, x + 1, y - 1), PANEL)
    # Knob
    cx, cy = 126, 90
    d.ellipse((cx - 36, cy - 36, cx + 36, cy + 36), PANEL, MID)
    d.ellipse((cx - 28, cy - 28, cx + 28, cy + 28), MID, WHITE)
    dither(img, [(cx - 20, cy + 6), (cx + 20, cy - 14), (cx + 22, cy + 14), (cx + 4, cy + 24), (cx - 14, cy + 20)], DARK)
    d.polygon([(cx - 14, cy + 20), (cx - 21, cy + 13), (cx + 15, cy - 23), (cx + 22, cy - 16)], RED, WHITE)
    d.line((cx + 11, cy - 11, cx + 17, cy - 17), WHITE)
    for (x, y), label, on in (((82, 42), "1", 0), ((120, 34), "2", 0), ((162, 42), "3", 1)):
        text(img, (x, y), label, RED if on else LIGHT)
    # Gauges
    for i, level in enumerate((5, 9, 14)):
        y, on = 44 + i * 29, i == 2
        d.rectangle((186, y, 282, y + 20), PANEL, RED if on else MID)
        for tick in range(15):
            x = 190 + tick * 6
            d.rectangle((x, y + 4, x + 3, y + 12), (RED if on else WHITE) if tick < level else DARK)
            d.point((x, y + 16), LIGHT)
        d.rectangle((272, y + 15, 279, y + 17), CYAN if on else DARK)
    return img


def gaten():
    """A loupe over a page of text. The word under the lens is lifted out and read."""
    img, d = frame()
    d.polygon([(60, 26), (214, 18), (222, 138), (68, 146)], DARK)
    d.polygon([(54, 20), (208, 12), (216, 132), (62, 140)], WHITE)
    for col in range(9):
        for row in range(9):
            if (col * 7 + row * 5) % 11 > 8:
                continue
            x, y = 66 + col * 16 + row // 2, 28 + row * 12 - col // 2 - (col % 2)
            d.rectangle((x, y, x + 7, y + 7), None, LIGHT)
            d.line((x + 1, y + 3, x + 6, y + 3), LIGHT)
            d.line((x + 3 + col % 3, y + 1, x + 3 + col % 3, y + 6), LIGHT)
    # Handle, then lens
    d.polygon([(214, 104), (222, 96), (268, 138), (258, 148)], MID, WHITE)
    dither(img, [(222, 110), (226, 106), (264, 141), (258, 147)], PANEL)
    d.polygon([(206, 96), (214, 88), (226, 99), (217, 108)], RED)
    cx, cy = 176, 66
    d.ellipse((cx - 50, cy - 50, cx + 50, cy + 50), MID, PANEL)
    d.ellipse((cx - 47, cy - 47, cx + 47, cy + 47), PANEL, WHITE)
    for y in range(cy - 40, cy + 41, 4):
        half = int((44**2 - (y - cy) ** 2) ** 0.5) if abs(y - cy) < 44 else 0
        d.line((cx - half, y, cx + half, y), BG)
    text(img, (cx - 30, cy - 31), "読", RED, 4)
    d.arc((cx - 42, cy - 42, cx + 42, cy + 42), 195, 235, LIGHT)
    # Reading and meaning, on a transcript plate
    d.line([(226, 50), (238, 40), (248, 40)], CYAN)
    d.rectangle((248, 28, 330, 80), PANEL, CYAN)
    d.rectangle((248, 28, 330, 33), CYAN)
    text(img, (256, 39), "よむ", WHITE)
    text(img, (256, 60), "to read", LIGHT)
    return img


def andb():
    """A tree of index drawers. The red path is one lookup, from the root down to a single row."""
    img, d = frame()
    levels = [[(180, 24)], [(96, 66), (180, 66), (264, 66)], [(60, 112), (108, 112), (156, 112), (204, 112), (252, 112), (300, 112)]]
    path = {(180, 24), (264, 66), (252, 112)}
    for upper, lower, fan in ((levels[0], levels[1], 3), (levels[1], levels[2], 2)):
        for i, (x, y) in enumerate(lower):
            px, py = upper[i // fan]
            hot = (x, y) in path
            mid = y - 7
            d.line([(px, py + 18), (px, mid), (x, mid), (x, y)], RED if hot else MID, 2 if hot else 1)
    # Draw the hot path last so grey lines do not cross it
    d.line([(180, 42), (180, 59), (264, 59), (264, 66)], RED, 2)
    d.line([(264, 84), (264, 105), (252, 105), (252, 112)], RED, 2)
    for row, half in zip(levels, (34, 32, 19)):
        for x, y in row:
            hot = (x, y) in path
            d.polygon([(x - half, y), (x - half + 4, y - 4), (x + half + 4, y - 4), (x + half, y)], MID)
            d.polygon([(x + half, y), (x + half + 4, y - 4), (x + half + 4, y + 14), (x + half, y + 18)], PANEL)
            d.rectangle((x - half, y, x + half, y + 18), DARK_RED if hot else DARK, RED if hot else WHITE)
            d.rectangle((x - half + 4, y + 3, x + half - 4, y + 8), WHITE if hot else LIGHT)
            d.line((x - 4, y + 13, x + 4, y + 13), WHITE)
    # The row that was found
    d.rectangle((240, 136, 264, 150), WHITE)
    for y in (139, 143, 147):
        d.line((243, y, 261 if y != 147 else 253, y), RED if y == 143 else MID)
    d.line((252, 130, 252, 136), RED, 2)
    return img


def better_redis():
    """A hash ring of storage bins around a hub. One full bin is splitting in two."""
    img, d = frame()
    cx, cy = 180, 79
    d.ellipse((cx - 104, cy - 62, cx + 104, cy + 62), None, MID)
    d.ellipse((cx - 98, cy - 57, cx + 98, cy + 57), None, DARK)
    spots = [(0, -57), (70, -41), (101, 0), (70, 41), (0, 57), (-70, 41), (-101, 0), (-70, -41)]
    for i, (dx, dy) in enumerate(spots):
        d.line((cx, cy, cx + dx, cy + dy), RED if i == 1 else DARK, 2 if i == 1 else 1)
    for i, (dx, dy) in enumerate(spots):
        x, y, hot = cx + dx, cy + dy, i == 1
        for shift in ((-14, 14) if hot else (0,)):
            left = x + shift - 12 + (4 if hot else 0)
            d.rectangle((left, y - 11, left + 23, y + 11), PANEL, RED if hot else WHITE)
            for slot in range(4):
                full = slot < (2 if hot else 1 + (i * 3) % 4)
                d.rectangle((left + 3, y + 6 - slot * 5, left + 20, y + 8 - slot * 5), (RED if hot else LIGHT) if full else DARK)
    d.ellipse((cx - 20, cy - 20, cx + 20, cy + 20), MID, WHITE)
    dither(img, box(cx - 12, cy, cx + 14, cy + 14), DARK)
    d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), PANEL, WHITE)
    d.rectangle((cx - 2, cy - 2, cx + 2, cy + 2), CYAN)
    return img


def interfiles():
    """A mast introduces four desktop terminals. Two of them then pass a file directly."""
    img, d = frame()
    d.polygon([(180, 14), (166, 80), (194, 80)], None, WHITE)
    for y in range(26, 80, 9):
        half = (y - 14) * 14 // 66
        d.line((180 - half, y, 180 + half, y), LIGHT)
    d.rectangle((158, 80, 202, 90), DARK, WHITE)
    d.rectangle((178, 9, 182, 13), CYAN)
    for r in (12, 20, 28):
        d.arc((180 - r, 11 - r, 180 + r, 11 + r), 150, 210, MID)
        d.arc((180 - r, 11 - r, 180 + r, 11 + r), -30, 30, MID)
    spots = [(74, 34), (286, 34), (74, 104), (286, 104)]
    for i, (x, y) in enumerate(spots):
        edge = x + 28 if x < 180 else x - 28
        for step in range(0, abs(180 - edge) - 24, 6):
            sx = edge + step if x < 180 else edge - step
            sy = y + 12 + (85 - y - 12) * step // max(1, abs(180 - edge))
            d.rectangle((sx, sy, sx + 2, sy), MID)
        hot = i > 1
        d.rectangle((x - 28, y - 12, x + 28, y + 22), DARK, WHITE)
        d.rectangle((x - 23, y - 8, x + 10, y + 16), PANEL, RED if hot else MID)
        for line in range(4):
            d.line((x - 20, y - 4 + line * 5, x - 12 + (line * 7 + i * 5) % 18, y - 4 + line * 5), RED if hot else LIGHT)
        for knob in range(3):
            d.rectangle((x + 16, y - 6 + knob * 8, x + 22, y - 3 + knob * 8), RED if hot and knob == 0 else MID)
        d.rectangle((x - 18, y + 22, x + 18, y + 25), MID)
    d.line((102, 118, 258, 118), RED, 2)
    d.polygon([(168, 106), (186, 106), (193, 113), (193, 131), (168, 131)], WHITE)
    d.polygon([(186, 106), (186, 113), (193, 113)], LIGHT)
    for y in (117, 121, 125):
        d.line((172, y, 188, y), RED if y == 117 else MID)
    return img


def smtp():
    """A pneumatic mail tube. A sealed capsule carries one letter past three check valves."""
    img, d = frame()
    d.rectangle((0, 58, W, 100), DARK)
    dither(img, box(0, 84, W, 100), PANEL)
    for y in (58, 100):
        d.line((0, y, W, y), WHITE)
    d.line((0, 63, W, 63), MID)
    for i, x in enumerate((38, 112, 318)):
        d.rectangle((x - 9, 50, x + 9, 108), MID, WHITE)
        for bolt in (55, 103):
            d.rectangle((x - 5, bolt - 1, x - 3, bolt + 1), PANEL)
            d.rectangle((x + 3, bolt - 1, x + 5, bolt + 1), PANEL)
        d.line((x, 50, x, 38), WHITE, 2)
        d.rectangle((x - 10, 33, x + 10, 38), RED if i == 2 else LIGHT)
        d.rectangle((x - 2, 76, x + 2, 80), CYAN if i < 2 else DARK)
    # Capsule and speed marks
    for y, length in ((70, 26), (79, 38), (88, 20)):
        d.line((150 - length // 2, y, 160, y), LIGHT)
    d.rounded_rectangle((168, 62, 284, 97), 8, PANEL, WHITE)
    d.rectangle((174, 62, 182, 97), RED)
    d.rectangle((270, 62, 278, 97), RED)
    d.rectangle((198, 67, 254, 92), WHITE)
    d.line([(198, 67), (226, 82), (254, 67)], MID)
    d.rectangle((222, 78, 230, 86), RED)
    return img


def streamvault():
    """An open-reel recorder. The caption strip prints a little after the picture."""
    img, d = frame()
    d.polygon([(74, 24), (84, 14), (296, 14), (286, 24)], MID)
    d.polygon([(286, 24), (296, 14), (296, 130), (286, 140)], DARK)
    dither(img, [(286, 24), (296, 14), (296, 130), (286, 140)], PANEL)
    d.rectangle((74, 24, 286, 140), DARK, WHITE)
    for cx, tape in ((122, 26), (238, 17)):
        cy = 62
        d.ellipse((cx - 32, cy - 32, cx + 32, cy + 32), PANEL, WHITE)
        d.ellipse((cx - tape, cy - tape, cx + tape, cy + tape), MID, LIGHT)
        for dx, dy in ((0, -9), (8, 5), (-8, 5)):
            d.ellipse((cx + dx - 4, cy + dy - 4, cx + dx + 4, cy + dy + 4), PANEL)
        d.rectangle((cx - 2, cy - 2, cx + 2, cy + 2), RED)
    d.line([(100, 85), (152, 104), (208, 104), (252, 78)], RED, 2)
    d.rectangle((160, 94, 200, 112), LIGHT, WHITE)
    d.rectangle((176, 99, 184, 107), PANEL)
    # Captions, printed in blocks
    d.rectangle((84, 119, 276, 134), PANEL, MID)
    x = 89
    for i, width in enumerate((14, 22, 9, 18, 26, 12, 16)):
        d.rectangle((x, 124, x + width, 129), WHITE if i < 5 else DARK)
        x += width + 6
    d.rectangle((266, 30, 278, 36), RED)
    return img


def gojs():
    """A tape reader. Punched source code goes in, and evaluated lamps light up."""
    img, d = frame()
    d.polygon([(0, 62), (150, 62), (150, 96), (0, 96)], WHITE)
    for x in range(6, 148, 9):
        d.point((x, 79), PANEL)
        for row, y in enumerate((67, 73, 85, 91)):
            if (x * (row + 3) + row * 7) % 5 < 3:
                d.rectangle((x - 1, y - 1, x + 2, y + 2), PANEL)
    d.polygon([(138, 34), (148, 24), (306, 24), (296, 34)], MID)
    d.polygon([(296, 34), (306, 24), (306, 120), (296, 130)], DARK)
    dither(img, [(296, 34), (306, 24), (306, 120), (296, 130)], PANEL)
    d.rectangle((138, 34, 296, 130), DARK, WHITE)
    d.rectangle((138, 56, 152, 102), PANEL, RED)
    d.line((145, 60, 145, 98), RED, 2)
    # Syntax tree on the display
    d.rectangle((164, 44, 226, 120), PANEL, MID)
    nodes = [(195, 54), (180, 76), (210, 76), (172, 100), (188, 100)]
    for a, b in ((0, 1), (0, 2), (1, 3), (1, 4)):
        d.line((*nodes[a], *nodes[b]), RED if (a, b) != (0, 2) else LIGHT)
    for i, (x, y) in enumerate(nodes):
        d.rectangle((x - 4, y - 4, x + 4, y + 4), WHITE if i == 2 else RED, WHITE)
    for row in range(5):
        for col in range(4):
            on = (row * 3 + col * 5) % 7 < 3
            x, y = 238 + col * 13, 48 + row * 15
            d.rectangle((x, y, x + 7, y + 7), (CYAN if (row, col) == (4, 3) else RED) if on or (row, col) == (4, 3) else PANEL, MID)
    return img


def skyline():
    """The hero silhouette: a radio station on a ridge, with a magpie on the wire. Transparent background."""
    img = Image.new("RGBA", (960, 90), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    ink = "#0b0b0d"
    ridge = [(0, 80), (90, 74), (210, 78), (330, 70), (470, 72), (600, 66), (720, 70), (840, 76), (960, 72)]
    d.polygon([(0, 90), *ridge, (960, 90)], ink)
    for x, w, h in ((40, 26, 18), (70, 14, 28), (250, 40, 14), (300, 16, 24), (610, 44, 20), (660, 18, 34), (684, 30, 14), (880, 34, 20)):
        d.rectangle((x, 76 - h, x + w, 90), ink)
    # The name and job title sit over x = 360-500, so nothing tall is drawn there.
    masts = ((40, 30), (150, 16), (540, 4), (780, 14), (930, 30))
    for x, top in masts:
        d.polygon([(x, top), (x - 7, 80), (x + 7, 80)], None, ink)
        for y in range(top + 10, 78, 8):
            half = max(1, (y - top) * 7 // (80 - top))
            d.line((x - half, y, x + half, y), ink)
            d.line((x - half, y, x + half, y + 8), ink)
        for arm in (4, 12):
            d.line((x - 9, top + arm, x + 9, top + arm), ink)
    for (x0, y0), (x1, y1) in (masts[:2], masts[2:4], masts[3:]):
        points = []
        for i in range(25):
            t = i / 24
            points.append((x0 + (x1 - x0) * t, y0 + 4 + (y1 - y0) * t + 4 * 14 * t * (1 - t)))
        d.line(points, ink)
    # Magpie: body, head, beak, long tail and one pale wing patch
    x, y = 660, 14
    d.ellipse((x - 5, y - 3, x + 4, y + 3), ink)
    d.ellipse((x + 2, y - 6, x + 7, y - 1), ink)
    d.line((x + 7, y - 4, x + 10, y - 3), ink)
    d.polygon([(x - 4, y), (x - 17, y + 7), (x - 14, y + 8), (x - 2, y + 3)], ink)
    d.line((x - 1, y - 1, x - 4, y + 1), "#e7e4e0")
    d.line((x, y + 3, x, y + 6), ink)
    return img


projects = {
    "acos": acos, "tori": tori, "gaten": gaten, "andb": andb, "better-redis": better_redis,
    "interfiles": interfiles, "smtp": smtp, "streamvault": streamvault, "gojs": gojs,
}
for name, draw in projects.items():
    draw().resize((W * SCALE, H * SCALE), Image.NEAREST).quantize(32).save(OUT / f"{name}.png", optimize=True)
# The browser enlarges this one with `image-rendering: pixelated`.
skyline().save(OUT.parent / "skyline.png", optimize=True)
