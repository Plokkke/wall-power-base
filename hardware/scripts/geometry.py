"""Applies ../geometry.toml to the board: outline, output connector, mounting and tooling holes. The rest is drawn in KiCad.

geometry.toml is in front view (from the room, y up); the board is drawn from its top, the component side that
faces the back of the box. The output connector is on the bottom side, facing the platine.

Run with KiCad's Python (pcbnew), from hardware/: geometry.py wall-power-base.kicad_pcb
"""
import json
import math
import subprocess
import sys
from pathlib import Path

import pcbnew

HARDWARE = Path(__file__).parent.parent
# KiCad bundles Python 3.9, without tomllib: the system Python (3.11+) reads the TOML
TOML_TO_JSON = "import json, sys, tomllib; print(json.dumps(tomllib.load(open(sys.argv[1], 'rb'))))"
GEOMETRY = json.loads(subprocess.run(["python3", "-c", TOML_TO_JSON, str(HARDWARE.parent / "geometry.toml")],
                                     check=True, capture_output=True, text=True).stdout)
CENTRE = (100.0, 100.0)  # board centre in KiCad coordinates
CONNECTOR, CONNECTOR_ANGLE = "J2", -90
KICAD_FOOTPRINTS = Path("/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints")
# (library, footprint, reference prefix, list in geometry.toml [board])
HOLES = (
    (KICAD_FOOTPRINTS / "MountingHole.pretty", "MountingHole_2.7mm_M2.5", "H", "mounting_holes"),
    (HARDWARE / "wall-power-base.pretty", "ToolingHole_JLCPCB_1.152mm", "TH", "tooling_holes"),
)


def to_board(x, y):
    """Front view (from the room) to KiCad top view: mirrored left-right, y down."""
    return pcbnew.VECTOR2I_MM(CENTRE[0] - x, CENTRE[1] - y)


def outline():
    """Circle cut on each box screw axis, where the box bosses come within boss_clearance / 2 of the centre.

    One (start, middle, end) arc per quadrant and three segments per notch: true arcs, which board houses measure
    reliably."""
    radius = GEOMETRY["board"]["diameter"] / 2
    inner = GEOMETRY["box"]["boss_clearance"] / 2 - GEOMETRY["board"]["boss_margin"]
    half = GEOMETRY["board"]["notch_width"] / 2
    edge = math.sqrt(radius ** 2 - half ** 2)
    diagonal = radius / math.sqrt(2)
    turn = lambda x, y, quarter: [(x, y), (-y, x), (-x, -y), (y, -x)][quarter]
    for quarter in range(4):
        yield [turn(*p, quarter) for p in ((edge, half), (diagonal, diagonal), (half, edge))]
        notch = [turn(*p, quarter) for p in ((half, edge), (half, inner), (-half, inner), (-half, edge))]
        yield from zip(notch, notch[1:])


def draw_outline(board):
    for points in outline():
        shape = pcbnew.PCB_SHAPE(board, pcbnew.SHAPE_T_ARC if len(points) == 3 else pcbnew.SHAPE_T_SEGMENT)
        shape.SetLayer(pcbnew.Edge_Cuts)
        shape.SetWidth(pcbnew.FromMM(0.1))
        if len(points) == 3:
            shape.SetArcGeometry(*(to_board(*p) for p in points))
        else:
            shape.SetStart(to_board(*points[0]))
            shape.SetEnd(to_board(*points[1]))
        board.Add(shape)


def housing_centre(fp):
    """Centre of the connector housing: its outline on the fabrication layer (the pin row is off-centre)."""
    box = pcbnew.BOX2I()
    for item in fp.GraphicalItems():
        if item.GetLayer() == pcbnew.B_Fab and isinstance(item, pcbnew.PCB_SHAPE):
            box.Merge(item.GetBoundingBox())
    return box.GetCenter()


def place_connector(board):
    """Output connector on the bottom side, pins one above the other, housing centred in the platine opening."""
    fp = board.FindFootprintByReference(CONNECTOR)
    if not fp.IsFlipped():
        fp.Flip(fp.GetPosition(), pcbnew.FLIP_DIRECTION_LEFT_RIGHT)
    fp.SetOrientationDegrees(CONNECTOR_ANGLE)
    fp.Move(to_board(*GEOMETRY["connector_opening"]["center"]) - housing_centre(fp))


def place_holes(board, library, name, prefix, centres):
    for number, (x, y) in enumerate(centres, 1):
        fp = pcbnew.FootprintLoad(str(library), name)
        fp.SetReference(f"{prefix}{number}")
        fp.Reference().SetLayer(pcbnew.F_Fab)
        fp.SetAttributes(fp.GetAttributes() | pcbnew.FP_BOARD_ONLY | pcbnew.FP_EXCLUDE_FROM_BOM)
        fp.SetPosition(to_board(x, y))
        board.Add(fp)


def main(path):
    board = pcbnew.LoadBoard(path)
    place_connector(board)
    # Listed before any removal: pcbnew returns unusable objects after the first Remove()
    replaced = [d for d in board.GetDrawings() if d.GetLayer() == pcbnew.Edge_Cuts]
    replaced += [f for f in board.GetFootprints() if f.GetReference().startswith(tuple(h[2] for h in HOLES))]
    for item in replaced:
        board.Remove(item)
    draw_outline(board)
    for library, name, prefix, key in HOLES:
        place_holes(board, library, name, prefix, GEOMETRY["board"][key])
    board.Save(path)


if __name__ == "__main__":
    main(sys.argv[1])
