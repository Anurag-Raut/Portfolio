"""Draws the hero background: desert.svg (distant buried pillars) and gate.svg (a ruined gate, sunk in sand).

Usage: python3 scripts/hero-art.py
The gate is made of 3D boxes. Change TURN to rotate all of it.
"""
import random
from math import cos, pi, radians, sin
from pathlib import Path

TURN = 42  # Degrees. 0 faces the viewer, 90 faces left.
CAMERA_HEIGHT, CAMERA_DISTANCE = 78, 900
CENTER_X, GROUND_Y = 440, 304
SINK = 5  # Degrees. The ruin leans because one side sank deeper.
BLACK, TOP, INNER, EDGE = "#000", "#0c0203", "#0f0203", "#2a0506"
SAND = "#0b0b0d"  # The page colour
OUT = Path(__file__).parent.parent / "public/images"
random.seed(12)
boxes = []


def box(x, z, y, width, depth, height, turn=0, lean=0, inner=False):
    """Adds a box. x is across the gate, z is behind it, y is the base height. Lean moves the top sideways."""
    boxes.append((x, z, y, width, depth, height, turn, lean, inner))


def project(x, y, z):
    """Turns a scene point to the left and returns its place on the screen and its distance."""
    angle = radians(TURN)
    screen_x, away = x * cos(angle) + z * sin(angle), -x * sin(angle) + z * cos(angle)
    scale = CAMERA_DISTANCE / (CAMERA_DISTANCE + away)
    horizon = GROUND_Y - CAMERA_HEIGHT
    dx, dy, sink = screen_x * scale, horizon - (y - CAMERA_HEIGHT) * scale - GROUND_Y, radians(SINK)
    return CENTER_X + dx * cos(sink) - dy * sin(sink), GROUND_Y + dx * sin(sink) + dy * cos(sink), away


# Gate: two pillars, a crossbar and a heavy lintel
BASE = 60
box(-27, 0, BASE, 19, 13, 104, inner=True)
box(27, 0, BASE, 19, 13, 101, lean=2)
box(0, 0, BASE + 92, 36, 5, 5)
box(0, 0, BASE + 104, 84, 19, 17)
# Mound in rough layers, then steps that come down from the opening
for width, depth, height in ((86, 40, 60), (118, 74, 44), (156, 112, 28), (200, 150, 12)):
    box(0, 14, 0, width, depth, height)
for step in range(9):
    box(random.uniform(-2, 2), -20 - step * 13, 0, 50 + step * 3, 15, BASE - 3 - step * 6.6, turn=random.uniform(-2, 2))
# Rubble: tall leaning slabs near the gate, low blocks further out. The steps stay clear.
for side in (-1, 1):
    for i in range(22):
        out = 38 + i * 7 + random.uniform(-4, 4)
        height = max(16, 84 - i * 4 + random.uniform(-26, 12))
        box(side * out, random.uniform(-85, 45), 0, random.uniform(7, 19), random.uniform(8, 13), height,
            turn=random.uniform(-35, 35), lean=random.uniform(-15, 15))

shapes = []
for x, z, y, width, depth, height, turn, lean, inner in boxes:
    a = radians(turn)
    corners = [(-width / 2, -depth / 2), (width / 2, -depth / 2), (width / 2, depth / 2), (-width / 2, depth / 2)]
    floor = [(x + u * cos(a) - v * sin(a), z + u * sin(a) + v * cos(a)) for u, v in corners]
    low = [project(px, y, pz) for px, pz in floor]
    # Worn corners: no stone has a perfect top
    high = [project(px + lean, y + height + random.uniform(-3, 1), pz) for px, pz in floor]
    faces = [([low[i], low[(i + 1) % 4], high[(i + 1) % 4], high[i]], INNER if inner and i == 1 else BLACK) for i in range(4)]
    faces.append((high, BLACK if width > 84 else TOP))  # The mound stays black
    visible = []
    for points, color in faces:
        area = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(points, points[1:] + points[:1]))
        if area < 0:
            visible.append((points, color))
    # One edge of each front face catches the red light
    shapes.append((sum(p[2] for p in low) / 4, visible, (high[0], high[1])))

lines = ['<svg xmlns="http://www.w3.org/2000/svg" width="620" height="300" viewBox="0 0 620 300">', "  <!-- Made by scripts/hero-art.py -->"]
for _, faces, edge in sorted(shapes, key=lambda shape: -shape[0]):
    for points, color in faces:
        lines.append(f'  <polygon fill="{color}" points="{" ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in points)}"/>')
    if random.random() < 0.45:  # Most edges are lost in the dark
        lines.append(f'  <path stroke="{EDGE}" stroke-width=".7" d="M{edge[0][0]:.1f} {edge[0][1]:.1f}L{edge[1][0]:.1f} {edge[1][1]:.1f}"/>')
# Sand drifts over the lower steps and the rubble
drift = [(190, 300), (235, 288), (280, 279), (318, 273), (352, 275), (388, 268), (420, 260), (452, 263), (486, 254), (520, 262), (556, 274), (592, 285), (620, 296)]
lines.append(f'  <path fill="{SAND}" d="M{" ".join(f"{x} {y + random.uniform(-2, 2):.1f}" for x, y in drift)} 620 300Z"/>')
for x, y, width, height, lean in ((262, 284, 10, 12, 4), (402, 268, 13, 9, -5), (470, 262, 9, 13, 3), (540, 270, 15, 9, 6), (578, 282, 9, 10, -4)):
    lines.append(f'  <polygon fill="{SAND}" points="{x + lean},{y - height} {x + lean + width},{y - height + 3} {x + width + 2},{y + 6} {x - 2},{y + 6}"/>')
(OUT / "gate.svg").write_text("\n".join([*lines, "</svg>"]) + "\n")


def ridge(x):
    """The height of the far dune. It repeats after 2400, the width of the image."""
    t = 2 * pi * x / 2400
    return 220 + 9 * sin(2 * t) + 5 * sin(5 * t + 1) + 2 * sin(13 * t)


# Distant pillars, faint in the haze. The dune in front buries the foot of each one.
lines = ['<svg xmlns="http://www.w3.org/2000/svg" width="2400" height="344" viewBox="0 0 2400 344">', "  <!-- Made by scripts/hero-art.py -->",
         '  <linearGradient id="dune" x2="0" y2="1"><stop stop-color="#3a0707"/><stop offset=".6" stop-color="#1a0405"/></linearGradient>']
for x, width, height, lean, opacity in ((130, 24, 96, -14, 0.4), (300, 10, 40, 3, 0.25), (430, 18, 74, 13, 0.35), (780, 11, 44, -4, 0.25), (1236, 16, 78, -15, 0.35),
                                        (1312, 9, 30, -2, 0.22), (1384, 18, 62, 18, 0.35), (1452, 8, 20, 2, 0.2), (1800, 13, 50, -6, 0.25), (1965, 20, 84, -13, 0.35), (2110, 9, 30, 3, 0.2), (2250, 22, 70, 15, 0.35)):
    foot, top = ridge(x) + 8, ridge(x) - height
    lines.append(f'  <polygon opacity="{opacity}" points="{x + lean},{top:.0f} {x + lean + width},{top + width * 0.2:.0f} {x + width},{foot:.0f} {x},{foot:.0f}"/>')
crest = " ".join(f"{x} {ridge(x):.1f}" for x in range(0, 2401, 40))
lines.append(f'  <path fill="url(#dune)" d="M{crest} 2400 344 0 344Z"/>')
(OUT / "desert.svg").write_text("\n".join([*lines, "</svg>"]) + "\n")
