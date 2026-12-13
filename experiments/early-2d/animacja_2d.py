import bpy
import math
from mathutils import Quaternion

# Samodzielna scena 2D. Uruchom w nowym pliku Blender.
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = 8
scene.render.resolution_x = 1280
scene.render.resolution_y = 720
scene.render.resolution_percentage = 100
scene.render.fps = 24
scene.frame_start = 1
scene.frame_end = 144
scene.world.color = (0,0,0)
scene.view_settings.view_transform = 'Standard'

def material(name, color):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    n = m.node_tree.nodes
    n.clear()
    e = n.new('ShaderNodeEmission')
    e.inputs[0].default_value = (*color, 1)
    o = n.new('ShaderNodeOutputMaterial')
    m.node_tree.links.new(e.outputs[0], o.inputs[0])
    return m

def shape(name, verts, mat, z):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([(x,y,0) for x,y in verts], [], [list(range(len(verts)))])
    mesh.update()
    ob = bpy.data.objects.new(name, mesh)
    scene.collection.objects.link(ob)
    ob.location.z = z
    ob.data.materials.append(mat)
    return ob

def rect(name,x1,y1,x2,y2,mat,z):
    return shape(name,[(x1,y1),(x2,y1),(x2,y2),(x1,y2)],mat,z)

def disk(name,rx,ry,mat,z):
    return shape(name,[(rx*math.cos(i*math.tau/64),ry*math.sin(i*math.tau/64)) for i in range(64)],mat,z)

sky=material('Niebo',(0.56,0.79,0.91))
ground=material('Podłoże',(0.18,0.42,0.29))
red=material('Piłka',(0.92,0.16,0.07))
shine=material('Refleks',(1,0.62,0.37))
shadowmat=material('Cień',(0.09,0.25,0.17))
rect('Tło',-10,-6,10,6,sky,0)
rect('Trawa',-10,-6,10,-2,ground,0.1)
shadow=disk('Cień piłki',0.65,0.13,shadowmat,0.2)
ball=disk('Piłka',0.65,0.65,red,0.4)
spot=disk('Refleks piłki',0.19,0.10,shine,0)
spot.parent=ball
spot.location=(-0.22,0.26,0.01)
# Trzy odbicia po 48 klatek; animacja zapisana w klatkach kluczowych.
for frame in range(1,145):
    t=(frame-1)/143
    phase=((frame-1)%48)/47
    height=4*phase*(1-phase)*2.65
    contact=max(0,1-min(phase,1-phase)*20)
    sx=1+0.22*contact
    sy=1-0.18*contact
    x=-5.4+10.8*t
    ball.location=(x,-2+0.65*sy+height,0.4)
    ball.scale=(sx,sy,1)
    shadow.location=(x,-2.12,0.2)
    shadow.scale=(1-0.37*height/2.65,1-0.35*height/2.65,1)
    for ob in (ball,shadow):
        ob.keyframe_insert(data_path='location',frame=frame)
        ob.keyframe_insert(data_path='scale',frame=frame)

bpy.ops.object.camera_add(location=(0,0,15))
cam=bpy.context.object
cam.name='Kamera 2D'
cam.rotation_euler=(0,0,0)
cam.data.type='ORTHO'
cam.data.ortho_scale=14.5
scene.camera=cam
scene.frame_set(1)
scene.render.image_settings.file_format='PNG'
scene.render.filepath='//klatki/animacja_'
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            area.spaces.active.region_3d.view_perspective='CAMERA'
            area.spaces.active.shading.type='MATERIAL'
# Zapisz scenę obok skryptu, jeśli uruchamiany z pliku.
import os
path=bpy.context.space_data.text.filepath if bpy.context.space_data and bpy.context.space_data.type=='TEXT_EDITOR' and bpy.context.space_data.text else ''
if path:
    out=os.path.join(os.path.dirname(bpy.path.abspath(path)),'animacja_2d.blend')
    bpy.ops.wm.save_as_mainfile(filepath=out)