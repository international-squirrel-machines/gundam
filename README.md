# ISM Gundam

**Program ID:** ISM-MS-1 (study name TBD)  
**Status:** design note → KiCad → structural → Gerbers/STL → BOM/assembly in-tree; polish / inquire still open.

This repository is the full educational Gundam mecha study. It preserves the tree from
[`squirelworks/international-squirrel-machines`](https://github.com/squirelworks/international-squirrel-machines/tree/1e7f6c93bb9fa88a6060b67d5cb8532861da5914/gundam)
at source revision [`1e7f6c93`](https://github.com/squirelworks/international-squirrel-machines/commit/1e7f6c93bb9fa88a6060b67d5cb8532861da5914)
(unchanged on current SW `main`). Layout matches other org device repos: `docs/`, `kicad/`,
`fab/`, `interfaces/`, `shell/`, and `mechanical/` live at the repository root.

Shared checkouts: pin flattened [`ism-kicad-library`](https://github.com/international-squirrel-machines/ism-kicad-library)
and [`ism-hardware-build-tools`](https://github.com/international-squirrel-machines/ism-hardware-build-tools),
then symlink their checkout roots as `common/` and `scripts/`. The study board keeps
project-local KiCad libraries under `kicad/` (same as SW).

## Weapons boundary (hard)

- Stores / hardpoints = **mass, footprint, SAFE/INHIBIT integration stubs** only
- **No** seekers, guidance, munition propulsion, warheads, fuzing, or arming codes
- **No** live launch / fire sequences or engagement doctrine
- **No** export-controlled (ITAR/EAR) weapon or fire-control designs
- Fab/STL/BOM outputs are **educational frame stubs** only

## Deliverables

| Path | Role |
|------|------|
| `docs/design-note.md` | Actuators, sensors, power, cockpit, stores stubs |
| `docs/structural.md` | Torso/limb spars + joint / armor study |
| `docs/fab-mechanical.md` | Gerber + STL notes |
| `docs/bom.md` | Educational master BOM |
| `docs/assembly.md` | Study assembly sequence |
| `docs/citations.yaml` | Open / public citations |
| `docs/balance_examples.py` | Teaching CG / limb-mass balance check |
| `interfaces/suit.yaml` | Machine-readable frame / power / actuator stubs |
| `interfaces/stores-placeholders.yaml` | Hardpoint mass/footprint + SAFE/INHIBIT only |
| `interfaces/control-board.yaml` | KiCad channel map |
| `interfaces/structural.yaml` | Structural member map |
| `kicad/ism-gundam-control.*` | Study KiCad control board |
| `fab/` | Study Gerbers + CPL + BOM stub |
| `shell/frame_study.scad` | Frame + ghost structure |
| `mechanical/frame_study.stl` | Exported study STL |

## Frame study

```bash
openscad -o mechanical/frame_study.stl shell/frame_study.scad
python3 docs/balance_examples.py
```

CI verifies the tracked tree against the SW source revision, regenerates the frame
study, runs the balance teaching check, and pins the shared library / build-tools
checkouts as `common/` and `scripts/`.

## Roadmap (#46) status

- [x] Design note (actuators, sensors, power, cockpit, weapons interfaces)
- [x] KiCad control and power boards
- [x] Mechanical / structural design (limbs, armor)
- [x] Gerbers + mechanical files
- [x] BOM / assembly
- [ ] Polish and inquire for release
