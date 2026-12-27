#!/usr/bin/env python3
"""Draws knowledge/interface.svg, the dimensioned interface for device makers, from geometry.toml (Python 3.11+)."""
import math
import tomllib
from pathlib import Path

ROOT = Path(__file__).parents[2]
G = tomllib.loads((ROOT / "geometry.toml").read_text())
PLATE, HOOKS, LATCH, OPENING = G["platine"], G["hooks"], G["latch"], G["connector_opening"]
W, H, T = PLATE["width"], PLATE["height"], PLATE["thickness"]
SCALE, DETAIL = 6, 22
FRONT = (330, 350)  # box centre, front view
STYLE = """text{font:13px sans-serif;fill:#222}.t{font-weight:bold;font-size:15px}.p{fill:#e9edf2;stroke:#222;stroke-width:1.5}
.c{fill:#fff;stroke:#222}.h{fill:#f4c27a;stroke:#222}.d{stroke:#1668b8;fill:none}.dt{fill:#1668b8}.x{stroke:#999;stroke-dasharray:8 4}
.s{stroke:#bbb;stroke-width:20;fill:none}"""


def fr(value):
    return f"{value:g}".replace(".", ",")


def text(x, y, content, css="", anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" class="{css}">{content}</text>'


def line(x1, y1, x2, y2, css="d"):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{css}"/>'


def rect(x, y, w, h, css, r=0):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" class="{css}"/>'


def polygon(points, css):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" class="{css}"/>'


def dimension(x1, y1, x2, y2, label):
    """Horizontal or vertical dimension line with end ticks."""
    if y1 == y2:
        ticks = [line(x, y1 - 5, x, y1 + 5) for x in (x1, x2)]
        return [line(x1, y1, x2, y2), *ticks, text((x1 + x2) / 2, y1 - 6, label, "dt")]
    ticks = [line(x1 - 5, y, x1 + 5, y) for y in (y1, y2)]
    return [line(x1, y1, x2, y2), *ticks, text(x1 + 8, (y1 + y2) / 2 + 4, label, "dt", "start")]


def front(x, y):
    return FRONT[0] + x * SCALE, FRONT[1] - y * SCALE


def screw_slot(angle):
    radius = G["box"]["screw_spacing"] / 2
    ends = [front(*(radius * f(math.radians(angle + side * 12)) for f in (math.cos, math.sin))) for side in (-1, 1)]
    (x1, y1), (x2, y2) = ends
    return f'<path d="M{x1:.1f} {y1:.1f}A{radius * SCALE} {radius * SCALE} 0 0 0 {x2:.1f} {y2:.1f}" class="s"/>'


def front_view():
    left, top = front(-W / 2, H / 2)
    right, bottom = front(W / 2, -H / 2)
    cx, cy = OPENING["center"]
    ox, oy = front(cx - OPENING["width"] / 2, cy + OPENING["height"] / 2)
    yield text(FRONT[0], 30, "Vue de face (depuis la pièce)", "t")
    yield rect(left, top, W * SCALE, H * SCALE, "p", PLATE["corner_radius"] * SCALE)
    yield from (screw_slot(angle) for angle in (0, 90, 180, 270))
    yield line(left - 10, FRONT[1], right + 10, FRONT[1], "x")
    yield line(FRONT[0], top - 10, FRONT[0], bottom + 10, "x")
    for x in HOOKS["x"]:
        hx, _ = front(x - HOOKS["width"] / 2, 0)
        yield rect(hx, top, HOOKS["width"] * SCALE, HOOKS["depth"] * SCALE, "h")
        yield text(front(x, 0)[0], top + 43, f"crochet {fr(HOOKS['width'])}, côté mur")
    for x in LATCH["x"]:
        yield f'<circle cx="{front(x, 0)[0]:.1f}" cy="{bottom:.1f}" r="{LATCH["diameter"] / 2 * SCALE:.1f}" class="h"/>'
    yield text(FRONT[0], bottom - 75, "verrou : 3 creux dans la tranche du bas")
    yield rect(ox, oy, OPENING["width"] * SCALE, OPENING["height"] * SCALE, "c")
    centre_x, centre_y = front(cx, cy)
    yield text(centre_x, centre_y - 10, "+5 V")
    yield text(centre_x, centre_y + 20, "masse")
    yield text(centre_x, oy + OPENING["height"] * SCALE + 18, f"ouverture {fr(OPENING['width'])} × {fr(OPENING['height'])}")
    yield from dimension(*front(HOOKS["x"][0], H / 2 + 3), *front(HOOKS["x"][1], H / 2 + 3), fr(HOOKS["x"][1] - HOOKS["x"][0]))
    yield from dimension(FRONT[0], oy - 14, centre_x, oy - 14, fr(cx))
    yield from dimension(*front(LATCH["x"][0], -H / 2 - 5), *front(LATCH["x"][1], -H / 2 - 5), fr(LATCH["x"][1] - LATCH["x"][0]))
    yield from dimension(*front(LATCH["x"][1], -H / 2 - 5), *front(LATCH["x"][2], -H / 2 - 5), fr(LATCH["x"][2] - LATCH["x"][1]))
    yield from dimension(left, bottom + 62, right, bottom + 62, fr(W))
    yield from dimension(right + 18, top, right + 18, bottom, fr(H))


def hook_detail(x, y):
    """Section through a hook notch: room on the left, wall on the right."""
    t, lip, depth = T * DETAIL, HOOKS["lip"] * DETAIL, HOOKS["depth"] * DETAIL
    yield text(x + t / 2, y - 45, "Coupe d'un crochet (haut)", "t")
    yield polygon([(x, y), (x + lip, y), (x + t, y + depth), (x + t, y + 150), (x, y + 150)], "p")
    yield from dimension(x, y - 12, x + lip, y - 12, fr(HOOKS["lip"]))
    yield from dimension(x + t + 14, y, x + t + 14, y + depth, fr(HOOKS["depth"]))
    yield from dimension(x, y + 175, x + t, y + 175, fr(T))
    yield text(x - 8, y + 90, "pièce", anchor="end")
    yield text(x + t + 14, y + 130, "mur", anchor="start")


def latch_detail(x, y):
    """Section through a latch dimple, on the bottom edge."""
    t, half, depth = T * DETAIL, LATCH["diameter"] / 2 * DETAIL, LATCH["depth"] * DETAIL
    radius = (half**2 + depth**2) / (2 * depth)
    yield text(x + t / 2, y - 20, "Coupe du verrou (bas)", "t")
    yield rect(x, y, t, 110, "p")
    yield f'<path d="M{x + t / 2 - half:.1f} {y + 110}a{radius:.1f} {radius:.1f} 0 0 1 {2 * half:.1f} 0z" class="c"/>'
    yield from dimension(x + t / 2 - half, y + 135, x + t / 2 + half, y + 135, f"Ø {fr(LATCH['diameter'])}")
    yield text(x + t / 2, y + 170, "calotte de sphère")
    yield text(x + t / 2, y + 188, f"profondeur {fr(round(LATCH['depth'], 2))}, rayon {fr(round(radius / DETAIL, 2))}")
    yield text(x - 8, y + 50, "pièce", anchor="end")
    yield text(x + t + 14, y + 50, "mur", anchor="start")


def connector_detail(x, y):
    """Section through the opening: the mated connector stays behind the front face."""
    scale = 14
    depth, height, wall = G["connector"]["board_depth"] * scale, OPENING["height"] * scale, OPENING["wall"] * scale
    yield text(x + depth / 2, y - 62, "Coupe de l'ouverture", "t")
    for top in (y - wall, y + height):
        yield rect(x, top, depth, wall, "p")
    for top, size in ((y - wall - 20, 20), (y + height + wall, 20)):
        yield rect(x, top, T * scale, size, "p")
    yield rect(x + depth, y - wall - 10, G["board"]["thickness"] * scale, height + 2 * wall + 20, "h")
    yield rect(x + 0.7 * scale, y + 2 * scale, 9.8 * scale, height - 4 * scale, "c")
    yield text(x + depth / 2, y + height / 2 - 4, "embase")
    yield text(x + depth / 2, y + height / 2 + 12, "+ fiche XH")
    yield text(x + depth + 30, y + height / 2, "carte", anchor="start")
    yield text(x - 8, y + height / 2, "pièce", anchor="end")
    yield from dimension(x, y + height + wall + 45, x + depth, y + height + wall + 45, fr(G["connector"]["board_depth"]))


def main():
    parts = [*front_view(), *hook_detail(720, 85), *latch_detail(980, 85), *connector_detail(800, 420)]
    body = "\n".join(parts)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1150 690" width="1150" height="690">\n<style>{STYLE}</style>\n<rect width="100%" height="100%" fill="#fff"/>\n{body}\n</svg>\n'
    (ROOT / "knowledge" / "interface.svg").write_text(svg)


if __name__ == "__main__":
    main()
