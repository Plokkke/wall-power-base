#!/usr/bin/env bash
# Everything generated from the KiCad project (KiCad 10 kicad-cli):
#   fabrication/  Gerbers and drill, LCSC cart (hand-soldered/), JLCPCB BOM and CPL (jlcpcb-assembly/); not versioned
#   ../exports/   renders (with parts, and -nue without), schematic, STEP model for the enclosure
# The JLCPCB scripts are those of viessmann-optolink-esphome, cloned next to this repository.
set -euo pipefail

cd "$(dirname "$0")/.."
BOARD=wall-power-base
FAB=fabrication
EXPORTS=../exports
JLCPCB_SCRIPTS=${JLCPCB_SCRIPTS:-../../viessmann-optolink-esphome/hardware/scripts}
KICAD_PYTHON=${KICAD_PYTHON:-/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3}

rm -rf "$FAB" && mkdir -p "$FAB/gerbers" "$FAB/hand-soldered" "$FAB/jlcpcb-assembly" "$EXPORTS"
kicad-cli sch erc --severity-all --exit-code-violations -o "$FAB/erc.rpt" "$BOARD.kicad_sch"
kicad-cli pcb drc --schematic-parity --severity-all --exit-code-violations -o "$FAB/drc.rpt" "$BOARD.kicad_pcb"
kicad-cli pcb export gerbers --layers F.Cu,B.Cu,F.SilkS,B.SilkS,F.Mask,B.Mask,Edge.Cuts \
  --subtract-soldermask --no-protel-ext -o "$FAB/gerbers" "$BOARD.kicad_pcb"
kicad-cli pcb export drill --format excellon --excellon-separate-th \
  -o "$FAB/gerbers" "$BOARD.kicad_pcb"
(cd "$FAB/gerbers" && zip -q "../$BOARD-gerbers.zip" ./*.gbr ./*.drl)

TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
kicad-cli sch export bom --fields 'Value,Reference,Footprint,LCSC,${QUANTITY}' \
  --labels "Comment,Designator,Footprint,LCSC Part #,Quantity" --group-by "LCSC,Value,Footprint" \
  --ref-range-delimiter "" --exclude-dnp -o "$TMP/bom.csv" "$BOARD.kicad_sch"
"$KICAD_PYTHON" "$JLCPCB_SCRIPTS/placements.py" "$BOARD.kicad_pcb" "$TMP/pos.csv"
"$JLCPCB_SCRIPTS/jlcpcb-files.py" "$TMP/bom.csv" "$TMP/pos.csv" "$FAB/hand-soldered/$BOARD-lcsc-cart.csv" \
  "$FAB/jlcpcb-assembly/$BOARD-bom.csv" "$FAB/jlcpcb-assembly/$BOARD-cpl.csv"

perl -0pe 's/\(model (?:"[^"]*"|[^()"]++|(\((?:"[^"]*"|[^()"]++|(?1))*\)))*\)//g' "$BOARD.kicad_pcb" > "$TMP/bare.kicad_pcb"  # no 3D models
for view in top:dessus bottom:dessous; do
  side=${view%:*} name=carte-${view#*:}
  kicad-cli pcb render --side "$side" --width 1100 --height 1000 -o "$EXPORTS/$name-nue.png" "$TMP/bare.kicad_pcb"
  kicad-cli pcb render --side "$side" --width 1600 --height 1000 -o "$EXPORTS/$name.png" "$BOARD.kicad_pcb"
done
kicad-cli pcb export step --force -o "$EXPORTS/carte.step" "$BOARD.kicad_pcb"
kicad-cli sch export svg -o "$TMP" "$BOARD.kicad_sch"
mv "$TMP/$BOARD.svg" "$EXPORTS/carte-schema.svg"
