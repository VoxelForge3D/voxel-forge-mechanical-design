---
name: voxel-forge-mechanical-design
description: Design, reconstruct and validate functional FDM parts from measured photos, drawings or CAD. Use for replacement parts, linkages, housings, fits, mechanisms and dimensioned interfaces. Choose FreeCAD, Autodesk Fusion or Blender based on the job. Also for diseño mecánico, repuestos, cotas, calibre y tolerancias.
---

# Voxel Forge Mechanical Design

Use the user's language. Match the requested scope. For a build, deliver editable geometry and the requested manufacturing files. Preserve the original. Keep each revision in a new job folder. Use [the local workflow](references/workflow.md) for commands, scale and printer setup.

## Reconstruct the functional part

1. Identify contact faces, datums, hole centers, travel, visible edges, tool access and assembly direction. Separate wear, fractures and missing areas from the features to reproduce. Preserve intentional asymmetry and the reference silhouette.
2. Build a dimension table with units, source and confidence. Prefer direct caliper readings. Use planar calibration for photos with a ruler. Keep uncertain values editable. Request the most consequential missing measurement while progressing on independent features.
3. Identify how the part is supported and where forces act. Include bending, leverage, torque, cycling, heat and exposure. Label assumed load cases. Keep unverified fits provisional and avoid load ratings without appropriate testing.
4. Choose the application yourself after local discovery. Prefer FreeCAD for a dimension-driven model, parameter sweeps or reproducible replacements. Consider an authorized Fusion session for existing native history, joints or technical surfaces. Keep critical interfaces in CAD when Blender provides the freeform shell. Preserve the user's preferred native format whenever possible.

## Build and inspect

- Name functional dimensions and reference planes. Model in mm. Separate nominal size, manufacturing variation, running clearance and slicer compensation. For a sliding pin the worst-case diametral clearance equals minimum hole diameter minus maximum shaft diameter. The radial clearance is half that difference. Account for shrinkage, seam, first-layer expansion, layer resolution and hole compensation.
- Check fastener pitch, counterbores, insert depth, assembly tools and remaining walls. For gears check module, tooth count, center distance, pressure angle and backlash. Inspect clips, guides and hinges at endpoints and intermediate positions. Look for stress concentration and fatigue at roots.
- Compare orientations against load paths before optimizing support material and print time. Preserve continuous walls through critical sections. Check bridge spans and contact with the bed. Keep reinforcements that change the replica in a separate variant. For multipart delivery choose a concealed joint, design matching keyed seats with measured clearance and check the insertion path. Model Splitter is optional.
- For a FreeCAD root solid use [the example](examples/link.py) and [the exporter](scripts/exportar_cad.py). Supply the scripts folder as the first argument under FreeCAD Python. The helper saves FCStd, STEP and STL, checks solid validity and compares volumes after reopening. Check local tessellation at bores as well. Use native export for Fusion. If history is flattened include a parameterized generator.

## Deliver

Recompute the model, vary a principal parameter on a copy and remeasure the exported part. Verify contact, travel and interference in an assembly. Reopen the mesh, compare poses with `fit` and use `check` when available. Inspect actual slicer layers, especially hole roofs, joint roots and load-bearing walls. Include the editable source, requested neutral files, an oriented STL per part, useful views, print settings and remaining physical checks. For critical or uncalibrated fits provide a full-scale coupon with the real orientation and wall thickness.
