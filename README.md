# ISM Gundam frame study

This repository preserves the educational OpenSCAD frame study and tracked STL from [source revision 98f5c51](https://github.com/squirelworks/international-squirrel-machines/tree/98f5c515602d6a5f3428cb543b7c2596f46ca887/gundam).

The rest of the Gundam tree (docs, KiCad, fab, interfaces, and related study material) stays in the SW monorepo at [`squirelworks/international-squirrel-machines`](https://github.com/squirelworks/international-squirrel-machines/tree/main/gundam).

Run `openscad -o frame_study.stl shell/frame_study.scad` to regenerate the model. CI verifies the two tracked files against the original revision and regenerates the frame side by side from both checkouts.
