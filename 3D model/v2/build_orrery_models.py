"""Build the original and proposed Surface review models (Blender, metric units).
Run: Blender -b -P build_orrery_models.py -- <existing GLB> <output directory>.
The V2 is a packaging concept: the used monitor enclosure is an estimated envelope.
"""
import bpy, math, sys, pathlib
from mathutils import Vector, Matrix
src, out = map(pathlib.Path, sys.argv[sys.argv.index('--')+1:])
out.mkdir(parents=True, exist_ok=True)

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def group(name, objects):
    if not objects: raise ValueError(name)
    bpy.ops.object.select_all(action='DESELECT')
    for obj in objects:
        matrix = obj.matrix_world.copy(); obj.parent = None; obj.matrix_world = matrix; obj.select_set(True)
    bpy.context.view_layer.objects.active = objects[0]
    if len(objects)>1: bpy.ops.object.join()
    obj=objects[0]; obj.name=name; obj.data.name=name+'_mesh'
    return obj

def export(stem):
    bpy.ops.object.select_all(action='DESELECT')
    meshes=[obj for obj in bpy.context.scene.objects if obj.type=='MESH']
    originals={obj:obj.matrix_world.copy() for obj in meshes}
    rotation=Matrix.Rotation(math.pi/2,4,'X')
    for obj in meshes:
        obj.select_set(True); obj.matrix_world=rotation @ originals[obj]
    bpy.context.view_layer.update()
    bpy.ops.wm.usd_export(filepath=str(out/(stem+'.usdz')), selected_objects_only=True, export_lights=False, export_cameras=False, convert_orientation=True, export_global_up_selection='Y', export_global_forward_selection='NEGATIVE_Z', merge_parent_xform=False)
    bpy.ops.export_scene.gltf(filepath=str(out/(stem+'.glb')), export_format='GLB', use_selection=True)
    for obj in meshes: obj.matrix_world=originals[obj]
    bpy.context.view_layer.update()

def mat(name, rgb, metallic=0, rough=.55):
    m=bpy.data.materials.new(name); m.diffuse_color=(*rgb,1); m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF'); p.inputs['Base Color'].default_value=(*rgb,1); p.inputs['Metallic'].default_value=metallic; p.inputs['Roughness'].default_value=rough; return m

def box(name, center, size, material, bevel=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=tuple(v/1000 for v in center)); o=bpy.context.object; o.name=name; o.dimensions=tuple(v/1000 for v in size); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(material)
    if bevel:
        mod=o.modifiers.new('Edge radius','BEVEL'); mod.width=bevel/1000; mod.segments=3; bpy.ops.object.modifier_apply(modifier=mod.name)
    return o

def cyl(name, center, radius, depth, material):
    bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=radius/1000,depth=depth/1000,location=tuple(v/1000 for v in center)); o=bpy.context.object; o.name=name; o.data.materials.append(material); return o

def render(stem, rear=False):
    # A three-quarter engineering presentation showing the enclosure, rendered after export.
    scene=bpy.context.scene; scene.render.engine='BLENDER_EEVEE'; scene.render.resolution_x=900; scene.render.resolution_y=1000; scene.render.resolution_percentage=100
    scene.world=bpy.data.worlds.new("Studio"); scene.world.color=(.06,.06,.06)
    bpy.ops.object.camera_add(location=(.43,-.20,1.32) if not rear else (.46,-.20,-1.3)); camera=bpy.context.object; direction=(camera.location-Vector((0,0,-.025))).normalized(); right=Vector((0,1,0)).cross(direction).normalized(); up=direction.cross(right); camera.rotation_euler=Matrix((right,up,direction)).transposed().to_euler(); camera.data.type='ORTHO'; camera.data.ortho_scale=1.05; scene.camera=camera
    for loc,power,size in [((-.8,.7,1.3),65,1.5),((.7,.1,1),35,1),((-.4,-.3,-1),65,1.2)]:
        bpy.ops.object.light_add(type='AREA',location=loc); lamp=bpy.context.object; lamp.rotation_euler=(-lamp.location).to_track_quat('-Z','Y').to_euler(); lamp.data.energy=power; lamp.data.shape='DISK'; lamp.data.size=size
    scene.render.image_settings.file_format='PNG'; scene.render.filepath=str(out/(stem+'.png')); bpy.ops.render.render(write_still=True)

reset(); bpy.ops.import_scene.gltf(filepath=str(src))
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']
parts={
 'frame':lambda s:s.startswith('ram/'), 'mirror_glass':lambda s:s.endswith('/staklo'),
 'glass_clips':lambda s:s.startswith('staklo_i_drzaci/') and not s.endswith('/staklo'),
 'display_s3':lambda s:s.startswith('ekran_sklop/ekran/'), 'display_mount':lambda s:s.startswith('ekran_sklop/') and not s.startswith('ekran_sklop/ekran/'),
 'radar':lambda s:'radar' in s or 'hmmd' in s,'humidity':lambda s:'dht11' in s,'cable_clips':lambda s:'kopca_kabla' in s,
 'back_panel':lambda s:s.endswith('/poledjina'),'service_hatch':lambda s:s.startswith('poledjina_sklop/') and not s.endswith('/poledjina'), 'wall_mount':lambda s:s.startswith('kacenje/')}
grouped={key:[o for o in meshes if check(o.name)] for key,check in parts.items()}
for key, objects in grouped.items(): group(key,objects)
for o in list(bpy.context.scene.objects):
    if o.type=='EMPTY': bpy.data.objects.remove(o,do_unlink=True)
export('SurfaceOriginal')
# V2: 500 x 700 glass, 548 x 748 outer envelope, 65 mm body + 18 mm hanging gap.
reset(); wood=mat('Satin walnut',(.255,.11,.047),rough=.42); black=mat('Matte black PETG',(.018,.022,.027)); dark=mat('Powder coated graphite',(.035,.044,.05),rough=.38); silver=mat('Mirror coated glass',(.43,.51,.56),.72,.16); pcb=mat('Solder mask',(.025,.20,.11)); metal=mat('Brushed aluminium',(.45,.48,.50),.7,.32); lcd=mat('Inactive LCD',(.012,.025,.035),.2,.26); lens=mat('Lens',(.012,.045,.07),.5,.2); gasket=mat('EPDM',(.025,.025,.025))
# Narrow mitred front bezel, back structural depth and clear glass pocket.
frame=[]
leds=[]
diffuser=mat('Opal LED diffuser',(.84,.79,.68),rough=.42)
light=diffuser.node_tree.nodes.get('Principled BSDF'); light.inputs['Emission Color'].default_value=(1,.82,.60,1); light.inputs['Emission Strength'].default_value=.75
for x in (-262.5,262.5):
    side=box('side',(x,0,-32.5),(23,748,65),wood,2)
    recess=box('LED recess',(x,0,-2),(13,660,10),black)
    bpy.context.view_layer.objects.active=side
    cut=side.modifiers.new('LED channel recess','BOOLEAN'); cut.operation='DIFFERENCE'; cut.object=recess; bpy.ops.object.modifier_apply(modifier=cut.name); bpy.data.objects.remove(recess,do_unlink=True)
    frame.append(side); frame.append(box('lip',(x*244/262,0,-3),(12,700,6),wood,1))
    leds.append(box('aluminium LED profile',(x,0,-4.5),(12,650,5),metal,.5))
    leds.append(box('continuous opal diffuser',(x,0,-.8),(10,646,1.6),diffuser,.5))
group('led_strips',leds)
for y in (-362.5,362.5):
    frame.append(box('rail',(0,y,-32.5),(502,23,65),wood,2)); frame.append(box('lip',(0,y*344/362,-3),(500,12,6),wood,1))
group('frame',frame)
box('mirror_glass',(0,0,-10),(500,700,6),silver,.7)
clips=[]
for x in (-165,165):
    for y in (-343,343): clips.append(box('glass clip',(x,y,-19),(25,15,12),gasket,1))
for x in (-245,245):
    for y in (-200,200): clips.append(box('glass clip',(x,y,-19),(15,25,12),gasket,1))
group('glass_clips',clips)
# Removable 15.6-inch enclosure, estimated 360 x 225 x 15; active 345 x 194 mm.
monitor=[box('monitor shell',(0,160,-23),(360,225,15),dark,2),box('LCD panel',(0,160,-15.3),(345,194,.6),lcd,.3),box('HDMI socket',(172,67,-30),(13,9,4),metal,.5),box('USB C socket',(155,67,-30),(9,7,3),metal,.5)]
group('display_pi',monitor)
# Gasketed black light mask around display and optional camera aperture.
mask=[]
for y,h in [(-143,412),(281,48),(332,34)]: mask.append(box('light mask',(0,y,-13.5),(488,h,1),black))
for x in (-125,125): mask.append(box('camera aperture edge',(x,310,-13.5),(238,10,1),black))
for x in (-208.25,208.25): mask.append(box('light mask',(x,160,-13.5),(71.5,194,1),black))
# The 12 mm cutout leaves space for the optional camera and its light hood.
group('light_mask',mask)
mount=[]
for x in (-190,190):
    mount.append(box('slide rail',(x,160,-32),(13,240,8),dark,1))
    for y in (46,274): mount.append(box('flanged mounting tab',(x,y,-37),(34,18,3),black,1))
for y in (40,280): mount.append(box('pressure pad rail',(0,y,-34),(370,9,6),gasket,1))
group('display_mount',mount)
# Modular compute tray below the monitor, with connectors visible in rear view.
tray=[box('carrier',(110,-105,-30),(146,125,3),dark,2)]
for x in (47,173):
    for y in (-157,-53): tray.append(cyl('tray screw boss',(x,y,-34),4.5,8,metal))
group('compute_tray',tray)
pi=[box('Pi 3B PCB',(110,-106,-39),(85,56,1.6),pcb,.7),box('processor',(103,-105,-41.2),(15,15,3),metal,.5),box('Ethernet',(145,-87,-47),(17,16,14),metal,1)]
for y in (-112,-130): pi.append(box('USB stack',(145,y,-47),(17,14,14),metal,1))
pi.extend([box('GPIO',(97,-82,-43),(51,5,7),black,.5),box('HDMI',(109,-132,-43),(15,7,6),metal,.5),box('power',(88,-132,-42),(8,6,4),metal,.5)])
group('raspberry_pi',pi)
led_driver=[box('LED control board',(-117,-116,-40),(58,42,2),pcb,.5),box('MOSFET and protection',(-117,-116,-44.5),(18,14,7),dark,.7)]
for x in (-140,-94): led_driver.append(box('LED power terminal',(x,-116,-45),(8,12,8),metal,.5))
group('led_driver',led_driver)
# Optional removable camera compartment above display; no glass/coating transparency assumed.
cam=[box('camera light hood',(0,310,-23),(38,20,18),black,1),box('camera board',(0,310,-17),(25,16,2),pcb,.5),cyl('camera lens',(0,310,-13),4.5,5,lens)]
group('camera',cam)
rad=[box('radar board',(-205,350,-20),(20,20,1.6),pcb,.5),box('radar enclosure',(-205,350,-26),(27,24,10),black,1)]
group('radar',rad)
hum=[box('sensor PCB',(-195,-337,-27),(30,18,1.6),pcb,.5),box('humidity sensor',(-195,-337,-24),(15,12,6),dark,1)]
group('humidity',hum)
# Two removable panels, ventilation at top and bottom separated by black baffles.
back=[]
for y,h in [(161,320),(-152,292)]: back.append(box('removable back cover',(0,y,-63),(491,h,4),dark,2))
for y in (333,-333):
    for k in range(12): back.append(box('vent grille rib',(-220+k*40,y,-63),(31,14,4),dark,1))
group('back_panel',back)
for y in (333,-333): box('vent light baffle '+str(y),(0,y,-53),(460,18,3),black,1)
group('vent_baffles',[o for o in bpy.context.scene.objects if o.name.startswith('vent light baffle')])
wall=[box('French cleat',(0,290,-75),(420,45,18),wood,1),box('wall spacer',(-215,-319,-75),(35,25,18),dark,1),box('wall spacer',(215,-319,-75),(35,25,18),dark,1)]
group('wall_mount',wall)
# Separate channels for low-voltage wiring and service slack.
channel=[box('left channel',(-210,-25,-45),(14,380,12),black,1),box('bottom channel',(0,-300,-45),(395,12,12),black,1),box('strain relief',(180,-320,-57),(25,18,10),dark,1)]
group('cable_channel',channel)
export('SurfaceImproved')
# Preview: remove the front glass to show exact screen and electronics arrangement.
bpy.data.objects['mirror_glass'].hide_render=True
ink=mat('Soft white interface',(.82,.86,.88),rough=.8)
shader=ink.node_tree.nodes.get('Principled BSDF'); shader.inputs['Emission Color'].default_value=(.78,.88,1,1); shader.inputs['Emission Strength'].default_value=.65

def label(value,x,y,size):
    bpy.ops.object.text_add(location=(x/1000,y/1000,-.0149)); text=bpy.context.object; text.data.body=value; text.data.size=size/1000; text.data.materials.append(ink); return text
ui=[label('07:42',-135,211,39),label('PETAK  ·  19 DEC',-132,187,9),label('8°',87,218,24),label('BEOGRAD',82,198,8),label('DANAS',-132,143,10),label('09:30  Fakultet',-132,123,13),label('12 min  do polaska',-132,102,10)]
render('SurfaceImprovedPreview')
for obj in ui: bpy.data.objects.remove(obj,do_unlink=True)
for name in ('back_panel','vent_baffles','wall_mount'): bpy.data.objects[name].hide_render=True
render('SurfaceImprovedRear',rear=True)
