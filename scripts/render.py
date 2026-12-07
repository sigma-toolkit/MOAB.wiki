"""Render the MOAB gallery images from the meshes written by make_meshes.sh.

Usage: pvpython --force-offscreen-rendering render.py <work-dir> <output-dir>
Tested with ParaView 6.1.  Every colour choice is deterministic, so re-running gives the same pictures.
"""
import colorsys
import os
import sys

from paraview.simple import *  # noqa: F401,F403  (pvpython convention)

WORK, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
SIZE = [1600, 1200]
BG_TOP, BG_BOTTOM = [0.09, 0.12, 0.18], [0.01, 0.02, 0.04]


def view_for(size=SIZE):
    v = CreateView("RenderView")
    v.ViewSize = size
    v.OrientationAxesVisibility = 0
    v.UseColorPaletteForBackground = 0
    v.BackgroundColorMode = "Gradient"
    v.Background2 = BG_TOP  # top
    v.Background = BG_BOTTOM  # bottom
    v.EnableRenderOnInteraction = 0
    return v


def load(name):
    return LegacyVTKReader(registrationName=name, FileNames=[os.path.join(WORK, name + ".vtk")])


def categorical(n, seed_sat=(0.55, 0.75), seed_val=(0.85, 0.98)):
    """n well-separated colours: golden-ratio hue steps so that consecutive ids never look alike."""
    rgb, h = [], 0.11
    for i in range(n):
        h = (h + 0.61803398875) % 1.0
        s = seed_sat[i % 2]
        v = seed_val[(i // 2) % 2]
        rgb.append(colorsys.hsv_to_rgb(h, s, v))
    return rgb


def categorical_lut(array, n):
    lut = GetColorTransferFunction(array)
    lut.InterpretValuesAsCategories = 1
    lut.Annotations = [x for i in range(n) for x in (str(i), str(i))]
    lut.IndexedColors = [c for rgb in categorical(n) for c in rgb]
    return lut


def edges(src, view, color, width, scale=1.0015, opacity=1.0):
    """Draw a sphere mesh's edges slightly above the surface so they do not z-fight with it."""
    t = Transform(Input=src)
    t.Transform.Scale = [scale] * 3
    e = ExtractEdges(Input=t)
    d = Show(e, view)
    d.Representation = "Surface"
    ColorBy(d, None)
    d.AmbientColor = d.DiffuseColor = color
    d.LineWidth = width
    d.Opacity = opacity
    d.RenderLinesAsTubes = 1
    return d


def save(view, name, camera, parallel_scale=None):
    """parallel_scale: half the visible height for an orthographic view, so side-by-side globes look alike."""
    Render(view)  # the first render resets the camera, so place it afterwards
    view.CameraPosition, view.CameraFocalPoint, view.CameraViewUp = camera
    view.CameraParallelProjection = 1 if parallel_scale else 0
    if parallel_scale:
        view.CameraParallelScale = parallel_scale
    Render(view)
    SaveScreenshot(os.path.join(OUT, name), view, ImageResolution=view.ViewSize, TransparentBackground=0)
    print("wrote", name)
    Delete(view)


# 1. Overlap mesh: every polygon is the intersection of one cubed-sphere cell and one hexagon/pentagon.
v = view_for()
intx = load("intx")
calc = PythonCalculator(Input=intx, ArrayAssociation="Cell Data", ArrayName="pair",
                        Expression="numpy.mod(numpy.arange(SourceParent.size) * 0.61803398875, 1.0)")
d = Show(calc, v)
ColorBy(d, ("CELLS", "pair"))
lut = GetColorTransferFunction("pair")
lut.ApplyPreset("Spectral_lowBlue", True)
lut.RescaleTransferFunction(0.0, 1.0)
d.Ambient, d.Diffuse = 0.25, 0.8
d.SetScalarBarVisibility(v, False)
edges(load("cs12"), v, [1.0, 1.0, 1.0], 5.0, 1.002)
edges(load("icod10"), v, [0.04, 0.05, 0.1], 3.0, 1.003)
save(v, "moab-overlap-mesh.png", ([1.45, 1.3, 1.15], [0.45, 0.45, 0.4], [0, 0, 1]))

# 2. Remapped field: analytic source field on the cubed sphere and its conservative projection on the dual mesh.
v = view_for()
src = load("remapsv_src")
tgt = load("remapsv_tgt")
moved = Transform(Input=tgt)
moved.Transform.Translate = [0.0, 2.35, 0.0]
for obj, arr in ((src, "AnalyticalSolnSrcExact"), (moved, "ProjectedSolnTgt")):
    d = Show(obj, v)
    ColorBy(d, ("CELLS", arr))
    d.Representation = "Surface With Edges"
    d.EdgeColor = [0.05, 0.05, 0.08]
    d.EdgeOpacity = 0.35
    d.Ambient, d.Diffuse = 0.2, 0.85
    d.SetScalarBarVisibility(v, False)
for arr in ("AnalyticalSolnSrcExact", "ProjectedSolnTgt"):
    lut = GetColorTransferFunction(arr)
    lut.ApplyPreset("Turbo", True)
    src.UpdatePipeline()
    lut.RescaleTransferFunction(*src.CellData["AnalyticalSolnSrcExact"].GetRange())  # same scale on both globes
save(v, "moab-remap-vortex.png", ([5.0, 1.175, 1.4], [0.0, 1.175, 0.0], [0, 0, 1]), 1.75)

# 3. Partitions of the same mesh: Zoltan RCB in the gnomonic projection, and METIS k-way.
v = view_for()
rcb = load("icod40_rcb64")
kway = Transform(Input=load("icod40_kway64"))
kway.Transform.Translate = [0.0, 2.35, 0.0]
for obj in (rcb, kway):
    d = Show(obj, v)
    ColorBy(d, ("CELLS", "PARALLEL_PARTITION"))
    d.Representation = "Surface With Edges"
    d.EdgeColor = [0.05, 0.05, 0.08]
    d.EdgeOpacity = 0.25
    d.Ambient, d.Diffuse = 0.2, 0.85
    d.SetScalarBarVisibility(v, False)
categorical_lut("PARALLEL_PARTITION", 64)
save(v, "moab-partition-sphere.png", ([5.0, 1.175, 1.6], [0.0, 1.175, 0.0], [0, 0, 1]), 1.75)

# 4. 3D tetrahedral mesh in 16 parts, cut open to show how the parts fill the interior.
v = view_for()
bricks = load("bricks_kway16")
tets = ExtractCellsByType(Input=bricks)
tets.CellTypes = ["Tetrahedron"]
clip = Clip(Input=tets)
clip.ClipType = "Plane"
clip.Crinkleclip = 1
clip.Invert = 1
bricks.UpdatePipeline()
b = bricks.GetDataInformation().GetBounds()
centre = [(b[0] + b[1]) / 2, (b[2] + b[3]) / 2, (b[4] + b[5]) / 2]
clip.ClipType.Origin = centre
clip.ClipType.Normal = [1.0, 1.0, 0.6]
d = Show(clip, v)
ColorBy(d, ("CELLS", "PARALLEL_PARTITION"))
d.Representation = "Surface With Edges"
d.EdgeColor = [0.05, 0.05, 0.08]
d.EdgeOpacity = 0.5
d.Ambient, d.Diffuse = 0.25, 0.8
d.SetScalarBarVisibility(v, False)
categorical_lut("PARALLEL_PARTITION", 16)
span = max(b[1] - b[0], b[3] - b[2], b[5] - b[4])
save(v, "moab-partition-tets.png",
     ([centre[0] + 2.3 * span, centre[1] + 1.8 * span, centre[2] + 1.6 * span], centre, [0, 0, 1]))
