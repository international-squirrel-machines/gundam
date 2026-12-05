#!/usr/bin/env python3
"""Generate the Gundam control-board CPL from the KiCad PCB + BOM values.

Produces a board-specific centroid file (not the shared 521-byte military
placeholder). Values come from fab/BOM.csv so connectors keep LEG/ARM/SAFE/
INHIBIT labels. PosY follows KiCad `pcb export pos` (board Y negated).
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PCB_PATH = ROOT / "kicad" / "ism-gundam-control.kicad_pcb"
BOM_PATH = ROOT / "fab" / "BOM.csv"
OUT_PATH = ROOT / "fab" / "ism-gundam-control-cpl.csv"

FOOTPRINT_RE = re.compile(
    r'\n  \(footprint "([^"]+)"(.*?)\n  \)',
    re.S,
)
REF_RE = re.compile(r'\(property "Reference" "([^"]+)"')
VAL_RE = re.compile(r'\(property "Value" "([^"]+)"')
AT_RE = re.compile(r"\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)")
LAYER_RE = re.compile(r'\(layer "(F|B)\.Cu"\)')
REF_KEY_RE = re.compile(r"^([A-Za-z]+)(\d+)$")


def load_bom_values(path: Path) -> dict[str, str]:
    with path.open(newline="", encoding="utf-8") as handle:
        return {row["Ref"]: row["Value"] for row in csv.DictReader(handle)}


def ref_sort_key(ref: str) -> tuple[str, int]:
    match = REF_KEY_RE.match(ref)
    if not match:
        return (ref, 0)
    return (match.group(1), int(match.group(2)))


def footprints(pcb_text: str, bom_values: dict[str, str]) -> list[tuple]:
    rows: list[tuple] = []
    for name, body in FOOTPRINT_RE.findall(pcb_text):
        ref_m = REF_RE.search(body)
        at_m = AT_RE.search(body)
        if not ref_m or not at_m:
            continue
        ref = ref_m.group(1)
        val_m = VAL_RE.search(body)
        pkg = name.split(":", 1)[-1]
        x = float(at_m.group(1))
        y = float(at_m.group(2))
        rot = float(at_m.group(3) or 0.0)
        layer_m = LAYER_RE.search(body)
        side = "bottom" if layer_m and layer_m.group(1) == "B" else "top"
        val = bom_values.get(ref) or (val_m.group(1) if val_m else ref)
        # KiCad position files use a negated board Y.
        rows.append((ref, val, pkg, x, -y, rot, side))
    rows.sort(key=lambda row: ref_sort_key(row[0]))
    return rows


def render(rows: list[tuple]) -> str:
    lines = ["Ref,Val,Package,PosX,PosY,Rot,Side"]
    for ref, val, pkg, x, y, rot, side in rows:
        lines.append(
            f'"{ref}","{val}","{pkg}",{x:.6f},{y:.6f},{rot:.6f},{side}'
        )
    return "\n".join(lines) + "\n"


def main(argv: list[str]) -> int:
    check = "--check" in argv
    bom_values = load_bom_values(BOM_PATH)
    rows = footprints(PCB_PATH.read_text(encoding="utf-8"), bom_values)
    if not rows:
        raise SystemExit(f"no footprints parsed from {PCB_PATH}")
    text = render(rows)
    if check:
        current = OUT_PATH.read_text(encoding="utf-8")
        if current != text:
            raise SystemExit(
                f"{OUT_PATH.relative_to(ROOT)} is stale; run fab/generate_cpl.py"
            )
        print(f"ok {OUT_PATH.relative_to(ROOT)} ({len(rows)} placements)")
        return 0
    OUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {OUT_PATH.relative_to(ROOT)} ({len(rows)} placements)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
