# model od letvi sa raspberry pi za orrery: isti sklop kao na slikama za sklapanje
import sys,math,pathlib
from mathutils import Matrix
A=sys.argv[sys.argv.index('--')+1:]   # sklop.glb out_dir render.py
src=pathlib.Path(A[2]).read_text().split("root=bpy.data.objects.new('root'")[0]
exec(compile(src,'render.py','exec'))
out=pathlib.Path(A[1])
# slika na ekranu stoji na monitoru, iza stakla
for o in new:
    if o.name.startswith('tekst_'): o.location.z=ZB-.0011
box('monitor_slika',0,CY,ZB-.0017,W,H,.0006,SCR,0)
g=GLS.node_tree.nodes['Principled BSDF'];g.inputs['Base Color'].default_value=(.2,.24,.27,1);g.inputs['Metallic'].default_value=.6;g.inputs['Roughness'].default_value=.12;g.inputs['Alpha'].default_value=.45
bpy.ops.object.select_all(action='DESELECT')
for o in [o for o in bpy.data.objects if o.type in('MESH','CURVE','FONT')]:
    o.select_set(True);bpy.context.view_layer.objects.active=o
bpy.ops.object.convert(target='MESH')
def short(o): return o.name.split('/')[-1]
P={'face_frame':['lice_'],'box_frame':['kutija_'],'corner_brackets':['ugaonik_kutije'],'mirror_glass':['staklo'],'black_foil':['folija'],
'glass_clips':['drzac_stakla','podmetac'],'monitor':['monitor','tekst_'],'monitor_mount':['letvica_0','letvica_1','ugaonik_0','ugaonik_1','peta_'],
'pi_plate':['pi_ploca','pi_st'],'raspberry_pi':['pi_pcb','pi_soc','pi_gpio','pi_usb','pi_lan','pi_hdmi'],'cables':['k_hdmi','k_radar','k_dht'],
'radar':['nosac_radara','radar_','hmmd_'],'humidity':['nosac_dht11','dht11'],'back_panel':['poledjina'],'service_hatch':['poklopac_otvora','okvir_otvora','uvodnica'],
'wall_mount':['letvica_ogledalo','letvica_zid','odstojnik']}
used=set();res=[]
allm=[o for o in bpy.data.objects if o.type=='MESH']
grp={}
for k,ps in P.items():
    grp[k]=[o for o in allm if any(short(o).startswith(p) for p in ps)]
    assert grp[k],k
    for o in grp[k]: assert o not in used,(k,o.name);used.add(o)
print('IZOSTAVLJENO',sorted(o.name for o in allm if o not in used))
for o in allm:
    if o not in used: bpy.data.objects.remove(o,do_unlink=True)
for k,os_ in grp.items():
    bpy.ops.object.select_all(action='DESELECT')
    for o in os_: m=o.matrix_world.copy();o.parent=None;o.matrix_world=m;o.select_set(True)
    bpy.context.view_layer.objects.active=os_[0]
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True) if len({o.data for o in os_})==len(os_) else (bpy.ops.object.make_single_user(object=True,obdata=True),bpy.ops.object.transform_apply(location=True,rotation=True,scale=True))
    if len(os_)>1: bpy.ops.object.join()
    o=bpy.context.object;o.name=k;o.data.name=k+'_mesh';res.append(o)
for o in list(bpy.data.objects):
    if o.type=='EMPTY': bpy.data.objects.remove(o,do_unlink=True)
from mathutils import Vector as V
for o in res:
    c=[o.matrix_world@V(b) for b in o.bound_box];print('DIO',o.name,len(o.data.polygons),[round((max(p[i] for p in c)-min(p[i] for p in c))*1000) for i in range(3)])
R=Matrix.Rotation(math.pi/2,4,'X');sv={o:o.matrix_world.copy() for o in res}
bpy.ops.object.select_all(action='DESELECT')
for o in res: o.select_set(True);o.matrix_world=R@sv[o]
bpy.context.view_layer.update()
bpy.ops.wm.usd_export(filepath=str(out/'SurfaceBatten.usdz'),selected_objects_only=True,export_lights=False,export_cameras=False,convert_orientation=True,export_global_up_selection='Y',export_global_forward_selection='NEGATIVE_Z',merge_parent_xform=False)
bpy.ops.export_scene.gltf(filepath=str(out/'SurfaceBatten.glb'),export_format='GLB',use_selection=True)
for o in res:o.matrix_world=sv[o]
# slika za karticu
world=bpy.data.worlds.new('w');sc.world=world;world.use_nodes=True;world.node_tree.nodes['Background'].inputs[0].default_value=(.93,.94,.96,1);world.node_tree.nodes['Background'].inputs[1].default_value=.75
d=bpy.data.lights.new('l','AREA');d.size=1.2;d.energy=38;l=bpy.data.objects.new('l',d);l.location=(1.2,1.4,2.4);l.rotation_euler=(-l.location).to_track_quat('-Z','Y').to_euler();bpy.context.collection.objects.link(l)
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));bpy.context.collection.objects.link(cam);sc.camera=cam
sc.render.engine='CYCLES';sc.cycles.samples=64;sc.cycles.use_denoising=True;sc.render.film_transparent=False
sc.render.resolution_x,sc.render.resolution_y=900,1000
def shot(n,loc,up):
    cam.location=loc;D=(V(loc)-V((0,0,-.03))).normalized();r=V(up).cross(D).normalized();u=D.cross(r)
    cam.rotation_euler=Matrix((r,u,D)).transposed().to_euler();cam.data.lens=62
    sc.render.filepath=str(out/n);bpy.ops.render.render(write_still=True)
shot('SurfaceBattenPreview.png',(.75,.15,1.75),(0,1,0))
bpy.data.objects['back_panel'].hide_render=bpy.data.objects['service_hatch'].hide_render=bpy.data.objects['wall_mount'].hide_render=True
shot('straga.png',(-.75,.15,-1.8),(0,1,0))
