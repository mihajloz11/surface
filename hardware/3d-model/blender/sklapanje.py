"""Blender animacija sklapanja Surface 50x70.
Pokretanje (Mac): /Applications/Blender.app/Contents/MacOS/Blender -b -P sklapanje.py -- ../GLB/surface_sklop.glb ../video BLENDER_EEVEE
             argumenti: <glb> <izlazni_folder> [BLENDER_EEVEE|CYCLES] [zadnji_kadar, 0 = svi] [--no-render]
ili: python sklapanje.py ... (bpy modul).
Pravi: surface_sklapanje.mp4 (1280x720, 30 fps, ~35 s, natpisi za svaki korak), surface_sklapanje.blend, captions.json
"""
import bpy, sys, json, math, os
from mathutils import Vector, Matrix

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
GLB = argv[0]
OUT = argv[1]
ENGINE = argv[2] if len(argv) > 2 else "BLENDER_EEVEE"
LIMIT = int(argv[3]) if len(argv) > 3 else 0
os.makedirs(os.path.join(OUT, "frames"), exist_ok=True)

FPS = 30
MOVE, HOLD = 40, 26

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=GLB)
scn = bpy.context.scene

# --- sve mreže direktno pod jedan "rig" u originalnim koordinatama modela (m): X desno, Y gore, Z ka sobi
root = bpy.data.objects["surface_50x70"]
root_inv = root.matrix_world.inverted()
meshes = [o for o in bpy.data.objects if o.type == "MESH"]
# uvoz daje sklop okrenut 180° oko X; Rx(-90) ga uspravi: lice ogledala ka -Y, pozadina ka +Y, gore = +Z
bpy.context.view_layer.update()
base = {o.name: o.matrix_world.copy() for o in meshes}

def span(name, M):
    o = [m for m in meshes if m.name.endswith(name)][0]
    pts = [M @ base[o.name] @ Vector(v) for v in o.bound_box]
    return [min(p[i] for p in pts) for i in range(3)], [max(p[i] for p in pts) for i in range(3)]

# nađi rotaciju (oko X/Y/Z, korak 90°) i razmjeru tako da: staklo uspravno (visina po Z),
# gornja letva gore (+Z), poleđina pozadi (+Y), lice ka -Y
best = None
for sc in (1.0, 0.001):
    for ax in "XYZ":
        for k in range(4):
            for bx in "XYZ":
                for j in range(4):
                    M = Matrix.Rotation(math.radians(90 * j), 4, bx) @ Matrix.Rotation(math.radians(90 * k), 4, ax) @ Matrix.Scale(sc, 4)
                    g0, g1 = span("staklo", M)
                    if not (0.69 < g1[2] - g0[2] < 0.71 and 0.49 < g1[0] - g0[0] < 0.51):
                        continue
                    t0, t1 = span("letva_top", M); b0, b1 = span("poledjina", M)
                    if t0[2] > 0.3 and b0[1] > g1[1]:
                        best = M
if best is None:
    raise SystemExit("orijentacija nije nađena")
mws = {o.name: best @ base[o.name] for o in meshes}
for o in meshes:
    o.parent = None
    o.matrix_world = mws[o.name]
for o in [o for o in bpy.data.objects if o.type == "EMPTY"]:
    bpy.data.objects.remove(o)

def short(o):
    return o.name.split("/")[-1].split(".")[0]

# --- materijali: staklo providno, sve malo hrapavije
for o in meshes:
    for slot in o.material_slots:
        m = slot.material
        if not m or not m.use_nodes:
            continue
        bsdf = m.node_tree.nodes.get("Principled BSDF")
        if not bsdf:
            continue
        if short(o) == "staklo":
            m = m.copy(); slot.material = m
            bsdf = m.node_tree.nodes.get("Principled BSDF")
            bsdf.inputs["Base Color"].default_value = (0.55, 0.68, 0.75, 1)
            bsdf.inputs["Alpha"].default_value = 0.22
            bsdf.inputs["Roughness"].default_value = 0.05
            try:
                m.surface_render_method = "BLENDED"
            except Exception:
                m.blend_method = "BLEND"
        elif short(o) == "aktivna_zona":
            bsdf.inputs["Emission Color"].default_value = (0.2, 0.55, 0.9, 1)
            bsdf.inputs["Emission Strength"].default_value = 1.5

STEPS = [
    (["letva_"], "radial", 0.45, "1. Drveni ram: 4 letve 45×45, spoj pod 45°"),
    (["podmetac_stakla", "staklo"], "back", 0.55, "2. Filc, podmetači, staklo premazom ka sobi"),
    (["drzac_stakla"], "back", 0.25, "3. 8 držača stakla, vijci 3,5×30 u zid falca"),
    (["nosac_ekrana"], "back", 0.30, "4. Nosač ekrana (3D print) na staklo, VHB traka"),
    (["lcd", "aktivna_zona", "pcb", "esp32_s3_modul", "usb_c"], "back", 0.30, "5. Ekran Waveshare ESP32-S3-LCD-7 licem u nosač"),
    (["stezaljka_ekrana"], "back", 0.25, "6. 2 stezaljke + EVA pjena, M3×10 u inserte"),
    (["nosac_radara", "hmmd_"], "back", 0.30, "7. Radar HMMD u nosač, pa u džep gornje letve"),
    (["nosac_dht11", "dht11_"], "back", 0.30, "8. DHT11 u kutiju preko rupa u donjoj letvi"),
    (["kopca_kabla"], "back", 0.20, "9. Kopče za kablove: DHT11 → GPIO6, radar → GPIO44"),
    (["okvir_otvora"], "back", 0.30, "10. Okvir servisnog otvora, M3 matice u ležištima"),
    (["poledjina"], "back", 0.45, "11. Poleđina HDF 4 mm, 14 vijaka 3×16"),
    (["poklopac_otvora", "uvodnica_usb"], "back", 0.30, "12. Servisni poklopac i uvodnica USB kabla"),
    (["letvica_ogledalo", "odstojnik_zid"], "back", 0.30, "13. Francuska letvica i odstojnici od zida"),
    (["letvica_zid"], "back", 0.35, "14. Letvica na zid, ogledalo se spusti na nju"),
]

def match(o, pats):
    n = short(o)
    return any(n.startswith(p) or n == p for p in pats)

def ease(fc):
    for kp in fc.keyframe_points:
        kp.interpolation = "BEZIER"; kp.easing = "EASE_OUT"

captions = []
f = 20
used = set()
for pats, mode, dist, text in STEPS:
    parts = [o for o in meshes if match(o, pats) and o.name not in used]
    used.update(o.name for o in parts)
    start, end = f, f + MOVE
    for o in parts:
        final = o.location.copy()
        if mode == "radial":
            bb = [o.matrix_world @ Vector(v) for v in o.bound_box]
            cc = sum(bb, Vector()) / 8
            off = Vector((cc.x, 0, cc.z)).normalized() * dist
        else:
            off = Vector((0, dist, 0))
        o.location = final + off
        o.keyframe_insert("location", frame=start)
        o.location = final
        o.keyframe_insert("location", frame=end)
        for attr in ("hide_render", "hide_viewport"):
            setattr(o, attr, True); o.keyframe_insert(attr, frame=0)
            setattr(o, attr, False); o.keyframe_insert(attr, frame=start)
        if o.animation_data and o.animation_data.action:
            act = o.animation_data.action
            fcs = act.fcurves if hasattr(act, "fcurves") else [fc for l in act.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves]
            for fc in fcs:
                if fc.data_path == "location":
                    ease(fc)
    captions.append({"from": start, "to": end + HOLD, "text": text})
    f = end + HOLD

left = [o.name for o in meshes if o.name not in used]
print("NEUPOTREBLJENO:", left)

# --- kamera: kruži iza, na kraju obiđe na prednju stranu
FINAL_TURN = 75
END = f + FINAL_TURN + 45
pivot = bpy.data.objects.new("pivot", None); scn.collection.objects.link(pivot)
pivot.location = (0, 0.02, 0)
cam_data = bpy.data.cameras.new("cam"); cam_data.lens = 42
cam = bpy.data.objects.new("cam", cam_data); scn.collection.objects.link(cam)
cam.parent = pivot
cam.location = (0, 2.2, 0.28)
con = cam.constraints.new("TRACK_TO"); con.target = pivot
scn.camera = cam
pivot.rotation_euler = (0, 0, math.radians(-38)); pivot.keyframe_insert("rotation_euler", frame=0)
pivot.rotation_euler = (0, 0, math.radians(28)); pivot.keyframe_insert("rotation_euler", frame=f)
pivot.rotation_euler = (0, 0, math.radians(180 + 18)); pivot.keyframe_insert("rotation_euler", frame=f + FINAL_TURN)
pivot.rotation_euler = (0, 0, math.radians(180 - 8)); pivot.keyframe_insert("rotation_euler", frame=END)
captions.append({"from": f, "to": END, "text": "Gotovo: ogledalo sprijeda, ekran svijetli kroz staklo"})
glass_o = [o for o in meshes if short(o) == "staklo"][0]
gb = glass_o.material_slots[0].material.node_tree.nodes["Principled BSDF"]
for inp, a, b in (("Alpha", 0.22, 0.93), ("Metallic", 0.0, 1.0), ("Roughness", 0.05, 0.03)):
    gb.inputs[inp].default_value = a; gb.inputs[inp].keyframe_insert("default_value", frame=f + 20)
    gb.inputs[inp].default_value = b; gb.inputs[inp].keyframe_insert("default_value", frame=f + FINAL_TURN)
gb.inputs["Base Color"].default_value = (0.75, 0.8, 0.85, 1)
scr = [o for o in meshes if short(o) == "aktivna_zona"][0]
sb = scr.material_slots[0].material.node_tree.nodes["Principled BSDF"]
sb.inputs["Emission Strength"].default_value = 1.5; sb.inputs["Emission Strength"].keyframe_insert("default_value", frame=f + 20)
sb.inputs["Emission Strength"].default_value = 12.0; sb.inputs["Emission Strength"].keyframe_insert("default_value", frame=f + FINAL_TURN)

# --- svjetlo i okruženje
world = bpy.data.worlds.new("w"); scn.world = world
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.012, 0.016, 0.02, 1); bg.inputs["Strength"].default_value = 1.0
def light(name, kind, loc, energy, size=1.0, color=(1, 1, 1)):
    d = bpy.data.lights.new(name, kind); d.energy = energy; d.color = color
    if kind == "AREA": d.size = size
    o = bpy.data.objects.new(name, d); o.location = loc; scn.collection.objects.link(o)
    o.visible_camera = False
    t = o.constraints.new("TRACK_TO"); t.target = pivot
    return o
light("key", "AREA", (1.4, 1.6, 2.3), 500, 1.5)
light("fill", "AREA", (-2.0, -1.5, 1.0), 300, 2.0, (0.85, 0.9, 1))
light("rim", "AREA", (0.0, -2.0, 2.0), 250, 1.5)
light("back", "AREA", (-1.2, 2.2, 0.8), 250, 1.5)
# pod
bpy.ops.mesh.primitive_plane_add(size=8, location=(0, 0, -0.42))
floor = bpy.context.active_object
fm = bpy.data.materials.new("pod"); fm.use_nodes = True
fm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.008, 0.009, 0.011, 1)
fm.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.5
floor.data.materials.append(fm)

# --- render
scn.frame_start, scn.frame_end = 0, END if not LIMIT else min(END, LIMIT)
scn.render.fps = FPS
scn.render.resolution_x, scn.render.resolution_y = 1280, 720
scn.render.engine = ENGINE
if ENGINE == "CYCLES":
    scn.cycles.samples = 12; scn.cycles.use_denoising = True; scn.cycles.device = "CPU"
else:
    try: scn.eevee.taa_render_samples = 32
    except Exception: pass
scn.view_settings.view_transform = "Standard"
scn.render.image_settings.file_format = "PNG"
scn.render.filepath = os.path.join(OUT, "frames", "")
json.dump({"fps": FPS, "end": END, "captions": captions}, open(os.path.join(OUT, "captions.json"), "w"), ensure_ascii=False, indent=1)
scn.name = "Sklop"
vid = bpy.data.scenes.new("Video")
vid.render.resolution_x, vid.render.resolution_y = 1280, 720
vid.render.fps = FPS
vid.frame_start, vid.frame_end = scn.frame_start, scn.frame_end
ed = vid.sequence_editor_create()
coll = ed.strips if hasattr(ed, "strips") else ed.sequences
st = coll.new_scene("sklop", scn, 1, 0)
st.frame_final_end = scn.frame_end + 1
for i, c in enumerate(captions):
    t = coll.new_effect(f"t{i}", "TEXT", 2 + (i % 2), frame_start=c["from"], length=max(1, c["to"] - c["from"]))
    t.text = c["text"]; t.font_size = 28
    t.location = (0.5, 0.07); t.anchor_x = "CENTER"; t.anchor_y = "BOTTOM"
    t.color = (1, 1, 1, 1); t.use_box = True; t.box_color = (0.06, 0.08, 0.1, 0.85)
    try: t.box_margin = 0.012
    except Exception: pass
title = coll.new_effect("naslov", "TEXT", 4, frame_start=0, length=60)
title.text = "Surface 50 × 70 – kako se sklapa"; title.font_size = 54
title.location = (0.04, 0.9); title.anchor_x = "LEFT"; title.anchor_y = "CENTER"; title.color = (1, 0.85, 0.29, 1)
for _s in [x for x in coll if x.type == "TEXT" and x.name != "naslov"]:
    for _a, _v in (("align_x", "CENTER"), ("wrap_width", 1.0)):
        try: setattr(_s, _a, _v)
        except Exception: pass
VIDEO_OK = True
try:
    try:
        vid.render.image_settings.media_type = "VIDEO"
    except Exception:
        pass
    vid.render.image_settings.file_format = "FFMPEG"
except Exception as e:
    VIDEO_OK = False
    print("Nema FFMPEG izlaza u ovom Blenderu, renderujem PNG kadrove:", e)
    vid.render.image_settings.file_format = "PNG"
try:
    vid.render.ffmpeg.format = "MPEG4"; vid.render.ffmpeg.codec = "H264"
    vid.render.ffmpeg.constant_rate_factor = "HIGH"
except Exception as e:
    print("ffmpeg postavke:", e)
vid.render.filepath = os.path.join(OUT, "surface_sklapanje.mp4") if VIDEO_OK else os.path.join(OUT, "frames", "")
if bpy.context.window:
    bpy.context.window.scene = vid
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "surface_sklapanje.blend"))
print("END", END)
if "--no-render" not in argv:
    bpy.ops.render.render(animation=True, scene="Video")
