# Blender 4.2 headless: blender -b -P tools/blender/osgb_test.py -- <frames_dir> <font_path>
import bpy, sys, math, random
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:]
OUT, FONT = argv[0], argv[1]
FRAMES = int(argv[2]) if len(argv) > 2 else 192
FSTART = int(argv[3]) if len(argv) > 3 else 1
FEND = int(argv[4]) if len(argv) > 4 else FRAMES
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
sc.cycles.samples = 24; sc.cycles.use_denoising = True
try: sc.cycles.denoiser = "OPENIMAGEDENOISE"
except Exception: pass
sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 2; sc.cycles.transmission_bounces = 2
sc.render.use_persistent_data = True
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, 100
sc.render.fps = 24; sc.frame_start = FSTART; sc.frame_end = FEND
sc.render.image_settings.file_format = "PNG"; sc.render.filepath = OUT.rstrip("/") + "/f_"
sc.view_settings.view_transform = "AgX"
try: sc.view_settings.look = "AgX - Medium High Contrast"
except Exception: pass

def hexc(h, a=1.0):
    h = h.lstrip("#"); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x / 12.92) if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in c) + (a,)
def mat(name, col, rough=0.5, metal=0.0, emit=None, es=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = hexc(col); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = hexc(emit); b.inputs["Emission Strength"].default_value = es
    return m
def add(obj, m): obj.data.materials.append(m); return obj

# world
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = hexc("#06183A"); w.node_tree.nodes["Background"].inputs[1].default_value = 0.6

M_GROUND = mat("ground", "#0A1A33", rough=0.25)
M_SLAB = mat("slab", "#D9DDE3", rough=0.6)
M_WIN = mat("win", "#1B2A44", rough=0.1, metal=0.2, emit="#FFC977", es=1.6)
M_RED = mat("red", "#C8102E", rough=0.22, metal=0.1)
M_BLACK = mat("black", "#111111", rough=0.4)
M_METAL = mat("metal", "#C9CCD1", rough=0.2, metal=1.0)
M_WHITE = mat("white", "#F2F2F2", rough=0.5)
M_ORANGE = mat("orange", "#F28C0F", rough=0.3, emit="#F28C0F", es=2.5)
M_EMBER = mat("ember", "#FF7A1A", emit="#FF8A2A", es=12)

bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0)); add(bpy.context.object, M_GROUND)

# building rising floor by floor
BX = -1.7; FLOORS = 10; FH = 0.62
for i in range(FLOORS):
    z = i * FH
    bpy.ops.mesh.primitive_cube_add(location=(BX, 0, z + 0.06)); s = bpy.context.object; s.scale = (1.15, 1.15, 0.06); add(s, M_SLAB)
    bpy.ops.mesh.primitive_cube_add(location=(BX, 0, z + 0.06 + FH / 2)); g = bpy.context.object; g.scale = (1.0, 1.0, FH / 2 - 0.06); add(g, M_WIN)
    f0 = 2 + i * 4; f1 = f0 + 10
    for o in (s, g):
        o.keyframe_insert("scale", frame=f1)
        o.scale = (o.scale[0], o.scale[1], 0.0001); o.keyframe_insert("scale", frame=f0)
        o.location.z += 0.0; 
bpy.ops.mesh.primitive_cube_add(location=(BX, 0, FLOORS * FH + 0.08)); r = bpy.context.object; r.scale = (1.15, 1.15, 0.08); add(r, M_SLAB)
r.keyframe_insert("scale", frame=2 + FLOORS * 4 + 10); r.scale = (1.15, 1.15, 0.0001); r.keyframe_insert("scale", frame=2 + FLOORS * 4)

# fire extinguisher
EX = 1.5; parts = []
bpy.ops.mesh.primitive_cylinder_add(radius=0.5, depth=2.2, location=(EX, 0, 1.1), vertices=64); parts.append(add(bpy.context.object, M_RED))
bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.5, location=(EX, 0, 2.2), segments=64, ring_count=32); o = bpy.context.object; o.scale.z = 0.55; parts.append(add(o, M_RED)); bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_cylinder_add(radius=0.505, depth=0.7, location=(EX, 0, 1.15), vertices=64); parts.append(add(bpy.context.object, M_WHITE)); bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_cylinder_add(radius=0.14, depth=0.35, location=(EX, 0, 2.6), vertices=32); parts.append(add(bpy.context.object, M_METAL)); bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_cube_add(location=(EX + 0.15, 0, 2.85)); o = bpy.context.object; o.scale = (0.45, 0.07, 0.04); o.rotation_euler.y = math.radians(-12); parts.append(add(o, M_BLACK))
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.12, location=(EX, -0.12, 2.42)); parts.append(add(bpy.context.object, M_METAL)); bpy.ops.object.shade_smooth()
cu = bpy.data.curves.new("hose", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.045; cu.bevel_resolution = 6
sp = cu.splines.new("BEZIER"); sp.bezier_points.add(2)
for bp, co in zip(sp.bezier_points, [(EX - 0.1, -0.05, 2.55), (EX - 0.75, -0.2, 2.0), (EX - 0.62, -0.25, 0.9)]):
    bp.co = co; bp.handle_left_type = bp.handle_right_type = "AUTO"
ho = bpy.data.objects.new("hose", cu); sc.collection.objects.link(ho); ho.data.materials.append(M_BLACK); parts.append(ho)
bpy.ops.object.empty_add(location=(EX, 0, 0)); piv = bpy.context.object
for p in parts:
    p.parent = piv; p.matrix_parent_inverse = piv.matrix_world.inverted()
piv.scale = (0.0001,) * 3; piv.keyframe_insert("scale", frame=20)
piv.scale = (1.08, 1.08, 1.08); piv.keyframe_insert("scale", frame=34)
piv.scale = (1, 1, 1); piv.keyframe_insert("scale", frame=40)
piv.rotation_euler.z = math.radians(-35); piv.keyframe_insert("rotation_euler", frame=20)
piv.rotation_euler.z = math.radians(25); piv.keyframe_insert("rotation_euler", frame=FRAMES)

# orange glowing ring on ground
bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.025, location=(EX, 0, 0.02)); add(bpy.context.object, M_ORANGE)

# 3D text
fnt = bpy.data.fonts.load(FONT)
def text(body, size, z, f0):
    bpy.ops.object.text_add(location=(0, -1.6, z)); t = bpy.context.object
    t.data.body = body; t.data.font = fnt; t.data.size = size; t.data.align_x = "CENTER"; t.data.align_y = "CENTER"
    t.data.extrude = 0.07; t.data.bevel_depth = 0.012; t.data.bevel_resolution = 3
    t.rotation_euler.x = math.radians(90); add(t, M_ORANGE if size > 0.6 else M_WHITE)
    t.scale = (1, 1, 1); t.keyframe_insert("scale", frame=f0 + 14)
    t.scale = (0.0001,) * 3; t.keyframe_insert("scale", frame=f0)
    return t
text("YANGIN", 1.15, 8.6, 46)
text("GÜVENLİĞİ", 0.95, 7.55, 54)
text("Binan hazır mı?", 0.42, 6.85, 66)

# embers
for k in range(40):
    x = random.uniform(-3.2, 3.2); y = random.uniform(-1.0, 2.5); s0 = random.randint(1, FRAMES - 60)
    bpy.ops.mesh.primitive_ico_sphere_add(radius=random.uniform(0.018, 0.04), subdivisions=1, location=(x, y, -0.2)); e = bpy.context.object; add(e, M_EMBER)
    e.keyframe_insert("location", frame=s0)
    e.location = (x + random.uniform(-0.6, 0.6), y, random.uniform(5, 10)); e.keyframe_insert("location", frame=min(FRAMES, s0 + random.randint(70, 140)))

# lights
def area(loc, energy, col, size, rot):
    bpy.ops.object.light_add(type="AREA", location=loc); l = bpy.context.object
    l.data.energy = energy; l.data.color = hexc(col)[:3]; l.data.size = size; l.rotation_euler = [math.radians(a) for a in rot]
area((5, -7, 9), 1800, "#FFFFFF", 6, (55, 0, 35))
area((-6, 4, 5), 900, "#F28C0F", 4, (70, 0, -130))
area((0, 6, 3), 500, "#3A6BC8", 6, (90, 0, 180))

# camera orbit + dolly
bpy.ops.object.empty_add(location=(0, 0, 4.2)); tgt = bpy.context.object
tgt.keyframe_insert("location", frame=1); tgt.location = (0, 0, 4.8); tgt.keyframe_insert("location", frame=FRAMES)
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 35
c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
for fr, ang, dist, h in [(1, -28, 15.5, 2.2), (FRAMES // 2, -8, 14.0, 3.6), (FRAMES, 14, 13.2, 4.6)]:
    a = math.radians(ang); cam.location = (dist * math.sin(a), -dist * math.cos(a), h); cam.keyframe_insert("location", frame=fr)
cam.data.dof.use_dof = True; cam.data.dof.focus_object = tgt; cam.data.dof.aperture_fstop = 4.0

for ob in bpy.data.objects:
    if ob.animation_data and ob.animation_data.action:
        for fc in ob.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = "BEZIER"
bpy.ops.render.render(animation=True)
