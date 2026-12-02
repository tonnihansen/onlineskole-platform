"""Bygger en spilleterning i Blender og eksporterer den som GLB.

Terningen er 2 x 2 x 2 enheder med afrundede kanter og fordybede øjne.
Modsatte sider giver altid 7. Sidernes placering (i glTF/three.js-akser, Y op):
  1: +Y   6: -Y   3: +X   4: -X   2: +Z   5: -Z
"""
import bpy, bmesh, math, sys
from mathutils import Vector

OUT = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "/home/claude/pakkeleg/blender/die.glb"
PREVIEW = OUT.replace(".glb", "_preview.png")

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

def mat(name, rgb, rough, spec=0.5):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    return m

def srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]

body_mat = mat("Elfenben", srgb("#f7f2e7"), 0.32)
pip_mat = mat("Oejne", srgb("#1b1b22"), 0.55)

# --- krop: terning med afrundede kanter
bpy.ops.mesh.primitive_cube_add(size=2)
die = bpy.context.active_object
die.name = "Terning"
bev = die.modifiers.new("Bevel", "BEVEL")
bev.width = 0.2
bev.segments = 5
bev.limit_method = "NONE"
bpy.ops.object.modifier_apply(modifier="Bevel")
die.data.materials.append(body_mat)

# --- øjne: kugler der skæres ud af overfladen
# Blender-akser (Z op). Eksporten laver Blender (x,y,z) -> glTF (x,z,-y)
# så glTF +Y = Blender +Z, glTF +Z = Blender -Y.
FACES = {
    1: (Vector((0, 0, 1)), Vector((1, 0, 0)), Vector((0, 1, 0))),
    6: (Vector((0, 0, -1)), Vector((1, 0, 0)), Vector((0, -1, 0))),
    3: (Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1))),
    4: (Vector((-1, 0, 0)), Vector((0, -1, 0)), Vector((0, 0, 1))),
    2: (Vector((0, -1, 0)), Vector((1, 0, 0)), Vector((0, 0, 1))),
    5: (Vector((0, 1, 0)), Vector((-1, 0, 0)), Vector((0, 0, 1))),
}
GRID = {1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)],
        4: [(-1, 1), (1, 1), (-1, -1), (1, -1)],
        5: [(-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)],
        6: [(-1, 1), (1, 1), (-1, 0), (1, 0), (-1, -1), (1, -1)]}
STEP, R, DEPTH = 0.5, 0.17, 0.075

bm = bmesh.new()
for v, (n, u, w) in FACES.items():
    for gu, gw in GRID[v]:
        r = R * (1.25 if v == 1 else 1)  # 1'eren er lidt større, som på rigtige terninger
        c = n * (1 + r - DEPTH * (1.3 if v == 1 else 1)) + u * (gu * STEP) + w * (gw * STEP)
        bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=r,
                                  matrix=__import__("mathutils").Matrix.Translation(c))
cut_mesh = bpy.data.meshes.new("Oejne")
bm.to_mesh(cut_mesh)
bm.free()
cutter = bpy.data.objects.new("Oejne", cut_mesh)
scene.collection.objects.link(cutter)
cut_mesh.materials.append(pip_mat)

boo = die.modifiers.new("Oejne", "BOOLEAN")
boo.operation = "DIFFERENCE"
boo.solver = "EXACT"
boo.object = cutter
boo.material_mode = "TRANSFER"
bpy.context.view_layer.objects.active = die
bpy.ops.object.modifier_apply(modifier="Oejne")
bpy.data.objects.remove(cutter)

# blød skygge på de runde kanter, skarpe kanter ved øjnene
bpy.ops.object.select_all(action="DESELECT")
die.select_set(True)
bpy.context.view_layer.objects.active = die
try:
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(35))
except Exception:
    bpy.ops.object.shade_smooth()

bpy.ops.export_scene.gltf(filepath=OUT, export_format="GLB", use_selection=True,
                          export_apply=True, export_yup=True, export_normals=True,
                          export_texcoords=False, export_materials="EXPORT")
print("faces", len(die.data.polygons), "->", OUT)

# --- forhåndsvisning (Cycles på CPU)
if "--preview" in sys.argv:
    die.rotation_euler = (math.radians(-28), math.radians(18), math.radians(-35))
    bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, -1.9))
    floor = bpy.context.active_object
    floor.data.materials.append(mat("Filt", srgb("#1d5b45"), 0.95))
    cam = bpy.data.objects.new("Kamera", bpy.data.cameras.new("Kamera"))
    scene.collection.objects.link(cam)
    cam.location = (4.2, -5.2, 4.4)
    cam.rotation_euler = (math.radians(58), 0, math.radians(39))
    cam.data.lens = 58
    scene.camera = cam
    sun = bpy.data.objects.new("Sol", bpy.data.lights.new("Sol", "SUN"))
    sun.data.energy = 3.2
    sun.data.angle = math.radians(12)
    sun.rotation_euler = (math.radians(35), math.radians(15), math.radians(-30))
    scene.collection.objects.link(sun)
    world = bpy.data.worlds.new("Verden")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.5, 0.55, 0.6, 1)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.6
    scene.world = world
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 48
    scene.cycles.device = "CPU"
    scene.render.resolution_x = scene.render.resolution_y = 560
    scene.render.filepath = PREVIEW
    bpy.ops.render.render(write_still=True)
    print("preview ->", PREVIEW)
