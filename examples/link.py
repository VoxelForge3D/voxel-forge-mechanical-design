import FreeCAD as App
import Part  # noqa: F401 - register Part features
import sys
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
from exportar_cad import exportar

doc = App.newDocument("Link")
p = doc.addObject("App::VarSet", "Dimensions")
for name, n in [("Centers", 42), ("Diameter", 18), ("Bore", 6), ("Thickness", 6), ("Width", 12)]:
    p.addProperty("App::PropertyLength", name, "Parameters").__setattr__(name, n)


def expr(obj, prop, value):
    obj.setExpression(prop, value)


D = "Dimensions.Diameter"
L = "Dimensions.Centers"
T = "Dimensions.Thickness"
W = "Dimensions.Width"


def cyl(name, r, x, y, cut=False):
    obj = doc.addObject("Part::Cylinder", name)
    expr(obj, "Radius", r)
    expr(obj, "Height", T + (" + 2 mm" if cut else ""))
    expr(obj, "Placement.Base.x", x)
    expr(obj, "Placement.Base.y", y)
    if cut:
        obj.Placement = App.Placement(App.Vector(0, 0, -1), App.Rotation())
    return obj


def boolean(a, b, name, kind="Cut"):
    f = doc.addObject("Part::" + kind, name)
    f.Base = a
    f.Tool = b
    f.Refine = True
    a.Visibility = b.Visibility = False
    return f


web = doc.addObject("Part::Box", "Web")
expr(web, "Length", L)
expr(web, "Width", D)
expr(web, "Height", T)
expr(web, "Placement.Base.y", "-" + D + " / 2")
f = web
for i, x in enumerate(["0 mm", L]):
    f = boolean(f, cyl("End" + str(i), D + " / 2", x, "0 mm"), "Union", "Fuse")
# Tangent reliefs along both edges.
R = "((" + L + " / 2)^2 / (" + D + " - " + W + ") - (" + D + " + " + W + ") / 4)"
for sign in ["", "-"]:
    f = boolean(f, cyl("Relief", R, L + " / 2", sign + "(" + R + " + " + W + " / 2)", True), "Waist")
for i, x in enumerate(["0 mm", L]):
    f = boolean(f, cyl("Drill" + str(i), "Dimensions.Bore / 2", x, "0 mm", True), "Bushing")
f.Label = "Link example"
doc.recompute()
print([(o.Name, o.State) for o in doc.Objects if "Invalid" in o.State])
print(f.Shape.BoundBox, f.Shape.Volume)
assert abs(f.Shape.BoundBox.XLength - 60) < 1e-5 and f.Shape.isValid()
assert all(not f.Shape.isInside(App.Vector(x, 0, 3), 1e-6, False) for x in (0, 42))
assert not f.Shape.isInside(App.Vector(21, 6.1, 3), 1e-6, False)
assert f.Shape.isInside(App.Vector(21, 5.9, 3), 1e-6, False)
name = f.Name
result = exportar(f, Path(sys.argv[2]) / "link")
print(result)
App.closeDocument(doc.Name)
d = App.openDocument(result["fcstd"])
d.recompute()
q = d.getObject(name)
assert abs(q.Shape.Volume - result["mm3"]) < 1e-4
d.Dimensions.Centers = 48
d.recompute()
assert abs(q.Shape.BoundBox.XLength - 66) < 1e-5 and q.Shape.isValid()
print("Parameter test passed. Pin centers 42 to 48 mm.")
App.closeDocument(d.Name)
