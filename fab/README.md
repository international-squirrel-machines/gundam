# Fab package — ISM Gundam control board (#46)

| File | Use |
|------|------|
| `ism-gundam-control-gerbers.zip` | Study Gerber + Excellon upload package |
| `ism-gundam-control-cpl.csv` | Board-specific centroid / pick-and-place |
| `BOM.csv` | SMT BOM stub (educational) |
| `generate_cpl.py` | Rebuild CPL from the PCB + BOM values |

## Scope limits (hard)

- Mecha actuator / SAFE-INHIBIT board only
- Stores = **mass / footprint / SAFE / INHIBIT** stubs — no seekers, guidance, munition propulsion, warheads, fuzing, or arming
- **No** live launch / fire sequences or engagement doctrine
- **No** ITAR/EAR weapon or fire-control designs
- **Not** a production fab release — study Gerbers for CI/fab-diff practice

## Regenerate

```bash
# Preferred (no KiCad CLI required): board-specific CPL from PCB + BOM
python3 fab/generate_cpl.py

PCB=kicad/ism-gundam-control.kicad_pcb
mkdir -p fab/gerbers_tmp
kicad-cli pcb export gerbers -o fab/gerbers_tmp/ \
  -l F.Cu,B.Cu,F.SilkS,B.SilkS,F.Mask,B.Mask,Edge.Cuts,F.Paste,B.Paste "$PCB"
kicad-cli pcb export drill -o fab/gerbers_tmp/ --format excellon --excellon-units mm "$PCB"
(cd fab/gerbers_tmp && zip -q ../ism-gundam-control-gerbers.zip *)
rm -rf fab/gerbers_tmp
```
