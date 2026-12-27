#!/usr/bin/env python3
"""Everything generated from the 3D models and geometry.toml, into exports/ (needs solidcraft-cli and uv).

STL files to print, renders of the base with its board (exports/carte.step, from hardware/scripts/export.sh), guide drawings.
"""
import json
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).parent
ENCLOSURE, EXPORTS = HERE.parent, HERE.parents[1] / "exports"
STL_BODIES = {"platine": "Body1", "device": "Body2"}
CAMERAS = {"socle-face": {"target": [0, 0, 5], "yaw": 3.6, "pitch": -0.95, "distance": 120},
           "socle-dos": {"target": [0, 0, 8], "yaw": 0.6, "pitch": 0.6, "distance": 120}}
BOARD = [
    # KiCad page origin to the centre of the board, on the standoffs
    {"command": "file.insert_step", "params": {"path": str(EXPORTS / "carte.step"), "matrix": [1, 0, 0, -100, 0, 1, 0, 100, 0, 0, 1, 7]}},
    # The IRM-10-5 has no 3D model in KiCad: its envelope
    {"command": "solid.box", "params": {"length": 25.4, "width": 45.7, "height": 21.5, "corner": [-21.1, -22.85, 8.6],
                                        "operation": "new", "name": "IRM-10-5", "body_name": "IRM-10-5"}},
    {"command": "appearance.assign", "params": {"bodies": ["Body1"], "color": "#f2f0ea"}},
    {"command": "appearance.assign", "params": {"bodies": ["IRM-10-5"], "color": "#26282c"}}]


def solidcraft(action, model, commands, *arguments):
    with tempfile.NamedTemporaryFile("w", suffix=".json") as script:
        json.dump({"commands": commands}, script)
        script.flush()
        subprocess.run(["solidcraft-cli", action, script.name, "--in", ENCLOSURE / f"{model}.solidcraft", *arguments],
                       check=True, stdout=subprocess.DEVNULL)


def main():
    for model, body in STL_BODIES.items():
        export = {"command": "file.export_stl", "params": {"path": str(EXPORTS / f"{model}.stl"), "bodies": [body]}}
        solidcraft("run", model, [export], "--quiet")
    for name, camera in CAMERAS.items():
        solidcraft("snapshot", "platine", BOARD, "--out", EXPORTS / f"{name}.png", "--camera", json.dumps(camera),
                   "--width", "1400", "--height", "900", "--no-grid", "--no-axes")
    for drawing in ("interface-drawing.py", "device-sections.py"):
        subprocess.run([HERE / drawing], check=True)


if __name__ == "__main__":
    main()
