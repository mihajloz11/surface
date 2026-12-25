import bpy,sys,math
from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=A[0])
sc=bpy.context.scene
def mat(n,c,r=.6,m=0,e=None,s=1):
    x=bpy.data.materials.new(n);x.use_nodes=True;b=x.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    if e: b.inputs['Emission Color'].default_value=(*e,1);b.inputs['Emission Strength'].default_value=s
    return x
WOOD=mat('w',(.42,.2,.085),.55);PINE=mat('p',(.62,.42,.2),.6);BLK=mat('b',(.012,.012,.014),.5);FOIL=mat('f',(.018,.018,.022),.75)
MIR=mat('m',(.55,.6,.64),.04,1);GLS=mat('g',(.35,.5,.58),.15);PCB=mat('pcb',(.02,.22,.07),.5);MET=mat('met',(.6,.6,.62),.3,1)
MON=mat('mon',(.05,.05,.06),.4);CAB=mat('cab',(.03,.03,.035),.5);RED=mat('red',(.55,.04,.03),.5);HDF=mat('h',(.11,.075,.05),.8);PRN=mat('pr',(.03,.03,.035),.5)
WHT=mat('wh',(1,1,1),.5,0,(1,1,1),2.2);SCR=mat('sc',(.004,.004,.005),.3)
new=[]
def box(n,x,y,z,w,h,d,m,bev=.0008):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.name=n;o.scale=(w,h,d);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev: k=o.modifiers.new('b','BEVEL');k.width=bev;k.segments=2
    o.data.materials.append(m);new.append(o);return o
def cable(n,pts,r=.002,m=CAB):
    c=bpy.data.curves.new(n,'CURVE');c.dimensions='3D';c.bevel_depth=r;s=c.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
    for p,q in zip(s.bezier_points,pts): p.co=q;p.handle_left_type=p.handle_right_type='AUTO'
    o=bpy.data.objects.new(n,c);bpy.context.collection.objects.link(o);c.materials.append(m);new.append(o);return o
CY=.16;ZB=-.025
W,H=.345,.194
# folija: cijelo staklo osim prozora za sliku
top=.35;bot=-.35
fz=ZB-.0004
box('folija_g',0,(top+CY+H/2)/2,fz,.5,top-CY-H/2,.0006,FOIL,0);box('folija_d',0,(bot+CY-H/2)/2,fz,.5,CY-H/2-bot,.0006,FOIL,0)
for s in(-1,1): box('folija_b%d'%s,s*(.25+W/2)/2,CY,fz,.25-W/2,H,.0006,FOIL,0)
box('monitor',0,CY,ZB-.002-.0075,.36,.225,.015,MON,.003)
box('monitor_logo',0,CY-.095,ZB-.0172,.05,.006,.0004,MET,0)
for i,y in enumerate((.232,.098)): box('letvica_%d'%i,0,y,ZB-.018-.0075,.502,.028,.015,PINE)
for i,y in enumerate((.232,.098)):
    for s in(-1,1): box('ugaonik_%d%d'%(i,s),s*.243,y-.0215,ZB-.018-.0075,.014,.015,.015,PRN)
for s in(-1,1): box('peta_%d'%s,s*.1,CY-.1125-.006,ZB-.012,.03,.01,.022,PRN)
PX,PY=-.0,-.05
box('pi_ploca',PX,PY,ZB-.002,.105,.076,.003,PRN)
box('pi_pcb',PX,PY,ZB-.009,.085,.056,.0016,PCB,.002)
for a,b in((-.039,-.0245),(.019,-.0245),(-.039,.0245),(.019,.0245)): box('pi_st',PX+a,PY+b,ZB-.0055,.006,.006,.006,MET)
box('pi_soc',PX-.012,PY+.002,ZB-.0112,.014,.014,.003,BLK)
box('pi_gpio',PX-.0095,PY+.0235,ZB-.0135,.051,.005,.008,BLK)
for y in(-.0,.018): box('pi_usb',PX+.036,PY+y,ZB-.0175,.017,.014,.015,MET)
box('pi_lan',PX+.034,PY-.019,ZB-.0165,.021,.015,.013,MET)
box('pi_hdmi',PX-.0105,PY-.0225,ZB-.0127,.015,.0115,.0055,MET)
z=ZB-.014
cable('k_hdmi',[(PX-.0105,PY-.03,z),(PX-.03,PY-.055,z),(PX-.1,PY-.03,z),(PX-.195,PY+.06,z),(-.2,CY-.05,z),(-.18,CY-.05,z)],.0028)
cable('k_radar',[(PX-.02,PY+.028,ZB-.018),(PX-.06,PY+.06,z),(-.215,.09,z),(-.218,.25,z),(-.15,.318,z),(-.01,.345,z-.008),(0,.365,z-.012)],.0014,RED)
cable('k_dht',[(PX-.03,PY+.028,ZB-.018),(PX-.085,PY+.01,z),(-.09,-.16,z),(-.09,-.27,z),(-.1,-.335,z)],.0014,RED)
# prikaz na ekranu sprijeda
def text(t,x,y,s,al='LEFT'):
    c=bpy.data.curves.new('t','FONT');c.body=t;c.size=s;c.align_x=al
    try:c.font=bpy.data.fonts.load('/System/Library/Fonts/Helvetica.ttc')
    except Exception as e:print(e)
    o=bpy.data.objects.new('tekst_'+t[:6],c);o.location=(x,y,-.0205);bpy.context.collection.objects.link(o);c.materials.append(WHT);new.append(o)
text('07:42',-.155,CY+.035,.062);text('8°',.155,CY+.045,.045,'RIGHT');text('Sreda, 23. decembar',-.153,CY+.012,.0145);text('Beograd, oblačno',.155,CY+.012,.0145,'RIGHT')
text('09:30  Fakultet',-.153,CY-.045,.0165);text('12:00  Sastanak',-.153,CY-.07,.0165)
old=[o for o in bpy.data.objects if o.type=='MESH' and o not in new]
for o in old:
    n=o.name;m=WOOD if 'lice_' in n or 'kutija_' in n else PINE if 'letvica' in n else HDF if n.endswith('poledjina') else PCB if 'pcb' in n else GLS if n.endswith('/staklo') else PRN
    o.data.materials.clear();o.data.materials.append(m)
root=bpy.data.objects.new('root',None);bpy.context.collection.objects.link(root)
for o in list(bpy.data.objects):
    if o.parent is None and o is not root:o.parent=root
world=bpy.data.worlds.new('w');sc.world=world;world.use_nodes=True;world.node_tree.nodes['Background'].inputs[0].default_value=(.93,.94,.96,1);world.node_tree.nodes['Background'].inputs[1].default_value=.75
def area(l,s,e,t=(0,0,0)):
    d=bpy.data.lights.new('l','AREA');d.size=s;d.energy=e;o=bpy.data.objects.new('l',d);o.location=l;o.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler();bpy.context.collection.objects.link(o)
area((1.2,1.4,2.4),1.2,38);area((-1.8,-.6,1.8),1.5,16)
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.09));floor=bpy.context.object;fm=mat('fl',(.86,.87,.89),.9);floor.data.materials.append(fm)
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));bpy.context.collection.objects.link(cam);sc.camera=cam
sc.render.engine='CYCLES';sc.cycles.samples=72;sc.cycles.use_denoising=True;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
try:
    p=bpy.context.preferences.addons['cycles'].preferences;p.compute_device_type='METAL';p.get_devices();[setattr(d,'use',True) for d in p.devices];sc.cycles.device='GPU'
except Exception as e:print(e)
sc.view_settings.exposure=.4
sc.render.resolution_x,sc.render.resolution_y=1200,900
RAM=['lice_','kutija_','ugaonik_kutije']
ST=['/staklo','podmetac','folija','pi_ploca']
DR=['drzac_stakla']
MO=['monitor','letvica_0','letvica_1','ugaonik_0','ugaonik_1','peta_']
PI=['pi_','k_hdmi'];SE=['nosac_radara','radar_','k_radar','nosac_dht11','dht11','k_dht']
steps={'p1_lice':['lice_'],'p2_kutija':['kutija_','ugaonik_kutije'],'p3_ram':RAM,'p4_staklo':ST,'p5_u_ramu':RAM+ST+DR,'p6_monitor':RAM+ST+DR+MO,'p7_pi':RAM+ST+DR+MO+PI+SE,
'p8_poledjina':RAM+['/poledjina','uvodnica','letvica_ogledalo','odstojnik','poklopac_otvora','okvir_otvora']}
def vis(pre):
    for o in bpy.data.objects:
        if o.type in('MESH','CURVE','FONT') and o is not floor:
            n=o.name.split('/',1)[-1] if '/' in o.name else o.name
            full='/'+n
            o.hide_render=not any((full.endswith(p) if p[0]=='/' else n.startswith(p) ) for p in pre)
def look(l,t,lens):
    cam.location=l;cam.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler();cam.data.lens=lens
want=A[2].split(',') if len(A)>2 else list(steps)+['naslov']
root.rotation_euler=(0,math.pi,0)
for n in want:
    if n=='naslov':continue
    vis(steps[n]);look((-.55,-1.25,1.45),(0,-.02,0),62)
    sc.render.filepath=A[1]+'/'+n+'.png';bpy.ops.render.render(write_still=True)
if 'naslov' in want:
    root.rotation_euler=(math.pi/2,0,0);floor.hide_render=False;floor.rotation_euler=(math.pi/2,0,0);floor.location=(0,.09,0)
    vis(RAM+['/staklo','tekst_']);
    [o for o in old if o.name.endswith('/staklo')][0].data.materials[0]=mat('ogl',(.16,.18,.2),.09,.85)
    look((.75,-2.15,.12),(0,0,0),70);sc.render.filepath=A[1]+'/naslov.png';bpy.ops.render.render(write_still=True)
