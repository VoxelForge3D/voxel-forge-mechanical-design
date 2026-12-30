"""Save an editable Blender source and an evaluated copy in millimeters."""

from pathlib import Path
import bpy
import bmesh
import math
from mathutils import Matrix


def exportar(objeto, ruta_base, mm_por_unidad=None):
    """One final mesh per part. Use the metric scene scale or specify mm per Blender unit."""
    scene = bpy.context.scene
    if objeto.type != "MESH" or objeto.mode != "OBJECT":
        raise ValueError("Select the final mesh in Object mode")
    if mm_por_unidad is None:
        if scene.unit_settings.system != "METRIC":
            raise ValueError("Specify mm_por_unidad when the scene has no metric scale")
        mm_por_unidad = 1000 * scene.unit_settings.scale_length
    if not math.isfinite(mm_por_unidad) or mm_por_unidad <= 0:
        raise ValueError("Check the units")
    root = Path(ruta_base).resolve()
    root.parent.mkdir(exist_ok=True, parents=True)
    blend, stl = [Path(str(root) + ext) for ext in (".blend", ".stl")]
    if blend.exists() or stl.exists():
        raise FileExistsError("Use a new revision")
    bpy.context.view_layer.update()
    graph = bpy.context.evaluated_depsgraph_get()
    ev = objeto.evaluated_get(graph)
    mesh = bpy.data.meshes.new_from_object(ev, depsgraph=graph)
    mesh.transform(Matrix.Scale(mm_por_unidad, 4) @ ev.matrix_world)
    bm = bmesh.new()
    temp = None
    selected = list(bpy.context.selected_objects)
    active = bpy.context.view_layer.objects.active
    try:
        bm.from_mesh(mesh)
        if not bm.faces or any(not e.is_manifold or not e.is_contiguous for e in bm.edges):
            raise ValueError("Open or non-manifold edges or inconsistent face winding")
        if any(not v.is_manifold for v in bm.verts) or any(f.calc_area() <= 1e-10 for f in bm.faces):
            raise ValueError("Check for non-manifold vertices or degenerate faces")
        if bm.calc_volume(signed=True) <= 0:
            raise ValueError("Nonpositive transformed volume. Check normals and scale")
        temp = bpy.data.objects.new("Copia_en_mm", mesh)
        scene.collection.objects.link(temp)
        bpy.ops.object.select_all(action="DESELECT")
        temp.select_set(True)
        bpy.context.view_layer.objects.active = temp
        bpy.context.view_layer.update()
        size = list(temp.dimensions)
        status = bpy.ops.wm.stl_export(
            filepath=str(stl),
            export_selected_objects=True,
            apply_modifiers=False,
            global_scale=1.0,
            use_scene_unit=False,
            forward_axis="Y",
            up_axis="Z",
            ascii_format=False,
            check_existing=False,
        )
        if "FINISHED" not in status or not stl.exists():
            raise ValueError("STL export failed")
    finally:
        bm.free()
        if temp:
            bpy.data.objects.remove(temp, do_unlink=True)
        bpy.data.meshes.remove(mesh)
        for ob in selected:
            ob.select_set(True)
        bpy.context.view_layer.objects.active = active
    if "FINISHED" not in bpy.ops.wm.save_as_mainfile(
        filepath=str(blend), copy=True, check_existing=False
    ):
        raise ValueError("Could not save the editable copy")
    return dict(blend=str(blend), stl=str(stl), size_mm=size)
