"""Draws public/images/gate.svg: a black stone gate on steps and rubble, turned to the left.

Usage: python3 scripts/gate-art.py
The scene is made of 3D boxes. Change TURN to rotate all of it.
"""
import random
from math import cos, radians, sin
from pathlib import Path

TURN = 42  # Degrees. 0 faces the viewer, 90 faces left.
CAMERA_HEIGHT, CAMERA_DISTANCE = 78, 900
CENTER_X, GROUND_Y = 440, 276
BLACK, TOP, INNER, EDGE = "#000", "#1d0405", "#360607", "#4d0809"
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
    return CENTER_X + screen_x * scale, horizon - (y - CAMERA_HEIGHT) * scale, away


# Gate: two pillars, a crossbar and a heavy lintel
BASE = 60
box(-27, 0, BASE, 19, 13, 104, inner=True)
box(27, 0, BASE, 19, 13, 104)
box(0, 0, BASE + 92, 36, 5, 5)
box(0, 0, BASE + 104, 84, 19, 17)
# Mound in rough layers, then steps that come down from the opening
for width, depth, height in ((86, 40, 60), (118, 74, 44), (156, 112, 28), (200, 150, 12)):
    box(0, 14, 0, width, depth, height)
for step in range(9):
    box(random.uniform(-2, 2), -20 - step * 13, 0, 50 + step * 3, 15, BASE - 3 - step * 6.6, turn=random.uniform(-2, 2))
# Rubble: tall leaning slabs near the gate, low blocks further out. The steps stay clear.
for side in (-1, 1):
    for i in range(15):
        out = 40 + i * 6.5 + random.uniform(-4, 4)
        height = max(9, 86 - i * 5.5 + random.uniform(-14, 10))
        box(side * out, random.uniform(-75, 45), 0, random.uniform(10, 17), random.uniform(8, 13), height,
            turn=random.uniform(-35, 35), lean=random.uniform(-9, 9))

shapes = []
for x, z, y, width, depth, height, turn, lean, inner in boxes:
    a = radians(turn)
    corners = [(-width / 2, -depth / 2), (width / 2, -depth / 2), (width / 2, depth / 2), (-width / 2, depth / 2)]
    floor = [(x + u * cos(a) - v * sin(a), z + u * sin(a) + v * cos(a)) for u, v in corners]
    low = [project(px, y, pz) for px, pz in floor]
    high = [project(px + lean, y + height, pz) for px, pz in floor]
    faces = [([low[i], low[(i + 1) % 4], high[(i + 1) % 4], high[i]], INNER if inner and i == 1 else BLACK) for i in range(4)]
    faces.append((high, BLACK if width > 84 else TOP))  # The mound stays black
    visible = []
    for points, color in faces:
        area = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(points, points[1:] + points[:1]))
        if area < 0:
            visible.append((points, color))
    # One edge of each front face catches the red light
    shapes.append((sum(p[2] for p in low) / 4, visible, (high[0], high[1])))

lines = ['<svg xmlns="http://www.w3.org/2000/svg" width="620" height="300" viewBox="0 0 620 300">', "  <!-- Made by scripts/gate-art.py -->"]
for _, faces, edge in sorted(shapes, key=lambda shape: -shape[0]):
    for points, color in faces:
        lines.append(f'  <polygon fill="{color}" points="{" ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in points)}"/>')
    lines.append(f'  <path stroke="{EDGE}" stroke-width=".8" d="M{edge[0][0]:.1f} {edge[0][1]:.1f}L{edge[1][0]:.1f} {edge[1][1]:.1f}"/>')
(Path(__file__).parent.parent / "public/images/gate.svg").write_text("\n".join([*lines, "</svg>"]) + "\n")
