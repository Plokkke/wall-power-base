#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["trimesh", "shapely", "numpy", "scipy", "networkx", "rtree", "matplotlib"]
# ///
"""Draws the device side of the guide from device.solidcraft (needs solidcraft-cli): knowledge/device-sections.svg and device-bevel.svg.

Shapes are true to the model; the dimensions written on them are not computed: check them after a change.
"""
import json
import math
import subprocess
import tempfile
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import trimesh
from matplotlib.patches import PathPatch
from matplotlib.path import Path as Outline
from matplotlib.transforms import Affine2D
from shapely.geometry import Polygon

ROOT = Path(__file__).parents[1]
KNOWLEDGE = ROOT.parent / "knowledge"
PLATINE, DEVICE = "wall-power-base", "Body2"  # body names in the model
PARTS = {PLATINE: ("#cfd6de", "#333333"), DEVICE: ("#f4c27a", "#8a5a10")}


def meshes():
    with tempfile.TemporaryDirectory() as folder:
        path = lambda name: f"{folder}/{name}.stl"
        steps = [{"command": "file.export_stl", "params": {"path": path(n), "bodies": [n], "quality": "finest"}} for n in PARTS]
        script = Path(folder, "export.json")
        script.write_text(json.dumps({"commands": steps}))
        subprocess.run(["solidcraft-cli", "run", script, "--in", ROOT / "device.solidcraft", "--quiet"], check=True, capture_output=True)
        return {name: trimesh.load(path(name)) for name in PARTS}


def section(mesh, axis, value, across, up):
    cut = mesh.section(plane_origin=np.eye(3)[axis] * value, plane_normal=np.eye(3)[axis])
    shape = Polygon()
    for loop in cut.discrete if cut else ():
        shape = shape.symmetric_difference(Polygon(loop[:, [across, up]]).buffer(0))
    return [s for s in getattr(shape, "geoms", [shape]) if s.area > 1e-3]


def fill(ax, shape, face, line, pose=None, **style):
    rings = [np.array(r.coords) for r in (shape.exterior, *shape.interiors)]
    codes = [c for r in rings for c in [Outline.MOVETO] + [Outline.LINETO] * (len(r) - 2) + [Outline.CLOSEPOLY]]
    outline = Outline(np.vstack(rings), codes)
    ax.add_patch(PathPatch(outline.transformed(pose) if pose else outline, fc=face, ec=line, lw=1.2, **style))


def frame(ax, window, title, wall=False):
    x0, x1, y0, y1 = window
    if wall:
        ax.axvspan(x0, 0, color="#e8e2d8")
        ax.text(x0 / 2, y0 + 0.3, "mur", rotation=90, ha="center", va="bottom", color="#666666")
    ax.set(xlim=(x0, x1), ylim=(y0, y1), aspect="equal", xticks=[], yticks=[])
    ax.set_title(title, fontsize=11, weight="bold", loc="left")


def draw(ax, parts, plane, window, title, wall=False):
    for name, colours in PARTS.items():
        for shape in section(parts[name], *plane):
            fill(ax, shape, *colours)
    frame(ax, window, title, wall)


def dimension(ax, start, end, label, at):
    ax.annotate("", start, end, arrowprops={"arrowstyle": "<->", "color": "#1668b8", "shrinkA": 0, "shrinkB": 0})
    ax.annotate(label, ((start[0] + end[0]) / 2, (start[1] + end[1]) / 2), at, color="#1668b8", fontsize=10, va="center",
                arrowprops={"arrowstyle": "-", "color": "#1668b8", "lw": 0.6})


def note(ax, point, label, at):
    ax.annotate(label, point, at, color="#b3261e", fontsize=10, va="center", arrowprops={"arrowstyle": "->", "color": "#b3261e"})


def save(figure, name):
    figure.savefig(KNOWLEDGE / name, metadata={"Date": None})


def sections(parts):
    figure, axes = plt.subplot_mosaic([["hook", "latch"], ["blade", "blade"]], figsize=(15, 13), layout="constrained")
    hook, latch, blade = (axes[name] for name in ("hook", "latch", "blade"))
    draw(hook, parts, (0, 17.01, 2, 1), (-1.5, 11.5, 31, 41), "A. Haut : la languette dans l'encoche", wall=True)
    dimension(hook, (2.75, 37.0), (3.5, 37.0), "appui 0,75", (7, 38.6))
    dimension(hook, (2.666, 37.054), (1.58, 35.375), "pente 2 mm, jeu 0,1", (7, 33.4))
    dimension(hook, (1.58, 35.375), (0.451, 33.925), "1,8 mm à 5°", (7, 32.2))
    note(hook, (0.4, 39), "bord à 0,4 mm du mur", (7, 40.2))
    draw(latch, parts, (0, 0.01, 2, 1), (-1.5, 11.5, -41, -31), "B. Bas : la bosse dans le creux", wall=True)
    dimension(latch, (1.75, -37.0), (1.75, -36.4375), "prise 0,56", (7, -33.4))
    dimension(latch, (0.6, -38.4), (0.6, -37.2), "lame 1,2 mm", (7, -37.6))
    dimension(latch, (2.4, -39.2), (2.4, -38.4), "débattement 0,8 mm", (7, -38.6))
    note(latch, (3.3, -37.7), "0,4 mm entre la lame et le fond", (7, -36.6))
    draw(blade, parts, (2, 1.75, 0, 1), (-4, 14, -41.5, -34), "C. Bas, vu en coupe parallèle au mur : la lame souple")
    dimension(blade, (0, -37.6), (12, -37.6), "12 mm", (5.5, -35))
    dimension(blade, (-1.725, -37.6), (-1.225, -37.6), "0,5 mm", (-3.7, -35))
    for ax in (hook, latch):
        ax.text(1.7, 32.2 if ax is hook else -34.6, "platine", ha="center")
        ax.text(5, 36 if ax is hook else -39.8, "device", ha="center")
    save(figure, "device-sections.svg")


def bevel(parts):
    """A case taller than the platine, hooked at the top then clipped: its back must leave room to tilt."""
    height, angle, tilt = 40, 3, 2.3
    rise = 0.4 + height * math.tan(math.radians(angle))
    case = Polygon([(0.4, 40.2), (rise, 40.2 + height), (24, 40.2 + height), (24, -40.2), (6.5, -40.2), (6.5, 40.2)])
    hooked = Affine2D().rotate_deg_around(2.75, 37, tilt).translate(0.33, 0.48)  # on the way in, clear of the platine
    figure, axes = plt.subplots(1, 2, figsize=(12, 12.5), layout="constrained")
    for ax, pose, title in zip(axes, (hooked, None), ("1. Accroché en haut, bas écarté du mur", "2. Rabattu et clipsé")):
        fill(ax, case, "#fbe6c8", "#8a5a10", pose, ls="--")
        for shape in section(parts[DEVICE], 0, 17.01, 2, 1):
            fill(ax, shape, *PARTS[DEVICE], pose)
        for shape in section(parts[PLATINE], 0, 17.01, 2, 1):
            fill(ax, shape, *PARTS[PLATINE])
        frame(ax, (-8, 56, -48, 88), title, wall=True)
        ax.text(14, 0, "boîtier", ha="center")
    first, second = axes
    note(first, (1.1, 80.2), "le haut du dos s'approche du mur", (6, 85))
    note(first, (3.6, -40.5), "bas écarté d'au moins 2,3°", (12, -45))
    second.plot([0.4, 0.4], [40.2, 40.2 + height], color="#1668b8", ls=":", lw=1)
    note(second, (1.6, 64), "biseau de 3°", (27, 64))
    note(second, (0.4, 40.2), "départ : haut du cadre", (27, 40.2))
    save(figure, "device-bevel.svg")


def main():
    plt.rcParams["svg.hashsalt"] = "wall-power-base"
    parts = meshes()
    sections(parts)
    bevel(parts)


if __name__ == "__main__":
    main()
