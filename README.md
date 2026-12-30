![Voxel Forge Mechanical Design](assets/banner.png)

# Voxel Forge Mechanical Design

**English** · [Español](README.es.md) · [Installation](INSTALL.md) · [v0.1.1](CHANGELOG.md) · [Voxel Forge](https://voxelforge.org/)

Rebuild a replacement part from caliper measurements, preserve a parametric source and compare layer directions against the load.

**[Download Mechanical Design · v0.1.1 ZIP](https://github.com/VoxelForge3D/voxel-forge-mechanical-design/releases/download/v0.1.1/voxel-forge-mechanical-design-v0.1.1.zip)** · [Release notes](https://github.com/VoxelForge3D/voxel-forge-mechanical-design/releases/tag/v0.1.1) · [All skills](https://github.com/VoxelForge3D/voxel-forge-3d-printing-skills)

## What you can make

A parametric FreeCAD link with 42 mm pin spacing, 6 mm bores and a 60 × 18 × 6 mm envelope. The example reopens the STEP and changes pin spacing on a copy. Outputs include FCStd, STEP and STL.

![Example output from the included demo](assets/example.png)

Verify hidden dimensions, load cases and tolerances with a full-scale fit test.

## Install on Windows

The sample needs FreeCAD with an importable FreeCAD Python environment. Autodesk Fusion and Blender are optional for other workflows.

1. Install [Codex](https://developers.openai.com/codex/quickstart/) or [Antigravity](https://antigravity.google/download) and [uv](https://docs.astral.sh/uv/getting-started/installation/) or Python 3.10+ with pip. See the [full setup guide](INSTALL.md) for downloads and configuration.
2. Extract the skill ZIP outside your agent folders. Open PowerShell in the folder with `SKILL.md`. Internet access is needed to fetch dependencies.
3. Choose **one** command.

```powershell
.\install.cmd codex
.\install.cmd antigravity
.\install.cmd both
```

The installer creates a private Python environment for the skill. Both clients share it. Install CAD programs and slicers separately. Restart your client or open a new session after installation.

## Try it

```powershell
.\run.cmd doctor
.\run.cmd demo demo
.\run.cmd fit demo/link.stl --profile standard-04 --pose 0 0 0 --pose 90 0 0 --load 1 0 0 --out poses
```

Run these from the extracted skill folder. Expect `Dependencies OK`. The demo creates a new directory. Use a fresh output name on subsequent runs.

## Ask your agent

In Codex, start the prompt with `$voxel-forge-mechanical-design`. In Antigravity, mention the skill by name. Attach the relevant source files.

> Rebuild this link from the two photos. The holes are 42 mm apart. Use the caliper reading for thickness, keep the dimensions editable and compare two printing orientations under tension.

## Before printing

Run `.\run.cmd profiles` and adapt a copy of a JSON profile to your build volume, margins, nozzle, line width, material and clearance. Check orientation against actual loads. Inspect the sliced layers and test critical fits physically.

Automatic slicing supports compatible local Anycubic Slicer Next presets. OrcaSlicer, PrusaSlicer, Bambu Studio and Cura are detected for manual use. Fusion MCP is optional. The tools never submit a print job.

For an isolated installation test, run `python tests/smoke.py --demo`. See the [technical workflow](references/workflow.md) for commands, measurement methods and limits.

---

Software and instructions · [MIT](LICENSE) · [Brand assets](BRAND.md) · [Voxel Forge](https://voxelforge.org/) · Santa Cruz de la Sierra, Bolivia
