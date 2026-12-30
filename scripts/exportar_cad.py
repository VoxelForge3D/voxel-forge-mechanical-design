"""Export one final FreeCAD solid per manufacturing file."""

import FreeCAD as App  # noqa: F401 - initialize native modules first
import Part
import Mesh
import MeshPart
import math
from pathlib import Path


def exportar(objeto, ruta_base, flecha=0.02, angulo=0.12, error_volumen=0.002):
    """Use a path without extension, absolute deflection in mm and angle in radians. Resolve global placement."""
    doc = objeto.Document
    doc.recompute()
    s = objeto.Shape
    root = Path(ruta_base).resolve()
    root.parent.mkdir(exist_ok=True, parents=True)
    fc, step, stl = [Path(str(root) + ext) for ext in (".FCStd", ".step", ".stl")]
    if any(f.exists() for f in (fc, step, stl)):
        raise FileExistsError("Use a new revision to preserve the previous part")
    if not objeto.getGlobalPlacement().isSame(objeto.Placement, 1e-7):
        raise ValueError("Resolve the global placement of this subassembly")

    def revisar(shape):
        if shape.isNull() or not shape.isValid() or len(shape.Solids) != 1 or shape.Volume <= 0:
            raise ValueError("Expected one valid solid with positive volume")
        if len(shape.Faces) != len(shape.Solids[0].Faces) or len(shape.Edges) != len(
            shape.Solids[0].Edges
        ):
            raise ValueError("Loose geometry detected")
        return shape.Solids[0]

    if any("Invalid" in item.State for item in doc.Objects):
        raise ValueError("Failed features in the FreeCAD tree")
    s = revisar(s)
    if not (flecha > 0 and 0 < angulo < math.pi and 0 < error_volumen < 1):
        raise ValueError("Check the meshing parameters")
    doc.saveAs(str(fc))
    s.exportStep(str(step))
    check = revisar(Part.read(str(step)))
    if not math.isclose(s.Volume, check.Volume, rel_tol=1e-5, abs_tol=1e-5):
        raise ValueError("Volume changed on STEP reload")
    mesh = MeshPart.meshFromShape(
        Shape=s, LinearDeflection=flecha, AngularDeflection=angulo, Relative=False
    )
    mesh.write(str(stl))
    m = Mesh.Mesh(str(stl))
    if not m.isSolid() or not math.isclose(s.Volume, m.Volume, rel_tol=error_volumen, abs_tol=1e-6):
        raise ValueError("Open STL or excessive volume change. Check tessellation.")
    return dict(fcstd=str(fc), step=str(step), stl=str(stl), mm3=s.Volume, mm3_stl=m.Volume)
