# ISM Gundam

**Program ID:** ISM-MS-1 (study name TBD)  
**Status:** design note → KiCad → structural → Gerbers/STL → BOM/assembly in-tree; polish / inquire still open.

Educational Gundam mecha study. Layout matches other org device repos: `docs/`,
`kicad/`, `fab/`, `interfaces/`, `shell/`, and `mechanical/` live at the repository
root.

Device brief: [`docs/device-brief.md`](docs/device-brief.md) · handbook:
[`devices/gundam.md`](https://github.com/international-squirrel-machines/ism-hardware-handbook/blob/main/devices/gundam.md).

Shared checkouts: pin flattened [`ism-kicad-library`](https://github.com/international-squirrel-machines/ism-kicad-library)
(`03ef129`), [`ism-hardware-build-tools`](https://github.com/international-squirrel-machines/ism-hardware-build-tools)
(`c3c0c61`), and [`ism-cad-verifier`](https://github.com/international-squirrel-machines/ism-cad-verifier)
(`69b12c0`) as `common/`, `scripts/`, and `tools/`.
KiCad lib tables resolve `ISM` through `common/kicad/`.

## Weapons boundary (hard)

- Stores / hardpoints = **mass, footprint, SAFE/INHIBIT integration stubs** only
- **No** seekers, guidance, munition propulsion, warheads, fuzing, or arming codes
- **No** live launch / fire sequences or engagement doctrine
- **No** export-controlled (ITAR/EAR) weapon or fire-control designs
- Fab/STL/BOM outputs are **educational frame stubs** only

## Deliverables

| Path | Role |
|------|------|
| `docs/device-brief.md` | Handbook device brief (local copy) |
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
| `fab/` | Study Gerbers + board CPL + BOM stub |
| `shell/frame_study.scad` | Frame + ghost structure |
| `mechanical/frame_study.stl` | Exported study STL |

## Frame study

```bash
openscad -o mechanical/frame_study.stl shell/frame_study.scad
python3 docs/balance_examples.py
python3 fab/generate_cpl.py
```

CI pins the shared library / build-tools checkouts as `common/` and `scripts/`,
checks the board-specific CPL, enforces the weapons boundary, runs the balance
teaching check, and regenerates the frame study against the tracked STL.

## Roadmap (#46) status

- [x] Design note (actuators, sensors, power, cockpit, stores / SAFE-INHIBIT stubs)
- [x] KiCad control and power boards
- [x] Mechanical / structural design (limbs, armor)
- [x] Gerbers + mechanical files
- [x] BOM / assembly
- [ ] Polish and inquire for release
