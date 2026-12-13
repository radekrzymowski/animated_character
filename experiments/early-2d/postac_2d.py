import bpy, math
from mathutils import Vector
# Blender 4.x / 5.x. Flat cut-out character, viewed orthographically.
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
s=bpy.context.scene; s.render.engine='BLENDER_EEVEE'; s.render.resolution_x=1280; s.render.resolution_y=720; s.render.resolution_percentage=100; s.render.fps=24; s.frame_start=1; s.frame_end=144
s.view_settings.view_transform='Standard'
def mat(name,c):
 m=bpy.data.materials.new(name); m.diffuse_color=(*c,1); m.use_nodes=True; n=m.node_tree.nodes; n.clear(); e=n.new('ShaderNodeEmission'); e.inputs[0].default_value=(*c,1); o=n.new('ShaderNodeOutputMaterial'); m.node_tree.links.new(e.outputs[0],o.inputs[0]); return m
skin=mat('Skóra',(0.89,.57,.37)); hair=mat('Włosy',(.12,.065,.045)); shirt=mat('Kurtka',(.08,.38,.48)); dark=mat('Spodnie',(.055,.105,.17)); shoe=mat('Buty',(.045,.045,.055)); sky=mat('Niebo',(.55,.78,.88)); ground=mat('Chodnik',(.35,.38,.4)); grass=mat('Trawa',(.28,.52,.30)); white=mat('Biel',(.95,.95,.9)); shadow=mat('Cień',(.23,.27,.29)); cloud=mat('Chmury',(.84,.9,.93)); back=mat('Budynki',(.38,.57,.64))
def empty(name,x,y,z,parent=None):
 o=bpy.data.objects.new(name,None); s.collection.objects.link(o); o.parent=parent; o.location=(x,y,z); return o
def poly(name,pts,z,m,parent=None,x=0,y=0):
 mesh=bpy.data.meshes.new(name); mesh.from_pydata([(a,b,0) for a,b in pts],[],[list(range(len(pts)))]); mesh.update(); o=bpy.data.objects.new(name,mesh); s.collection.objects.link(o); o.parent=parent; o.location=(x,y,z); o.data.materials.append(m); return o
def ellipse(name,x,y,z,rx,ry,m,p=None):
 return poly(name,[(rx*math.cos(i*math.tau/48),ry*math.sin(i*math.tau/48)) for i in range(48)],z,m,p,x,y)
def rect(name,x,y,z,w,h,m,p=None):
 return poly(name,[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],z,m,p,x,y)
def limb(name,p,length,width,m,z=0):
 # capsule down from joint
 pts=[(width/2*math.cos(i*math.pi/16),width/2*math.sin(i*math.pi/16)) for i in range(17)] + [(width/2*math.cos(math.pi+i*math.pi/16),-length+width/2*math.sin(math.pi+i*math.pi/16)) for i in range(17)]
 return poly(name,pts,z,m,p)
rect('Niebo',0,0,-5,30,18,sky); rect('Trawnik',0,-2.1,-3,30,2,grass); rect('Chodnik',0,-3.15,-2,30,1.3,ground)
for i in range(12):
 x=-12+i*2.1; h=1.5+(i%4)*.5; rect('Budynek',x,-1+h/2,-4,1.6,h,back)
for x,y in [(-5,3),(1,3.8),(6,2.9)]:
 for dx,dy,r in [(-.6,0,.65),(0,.2,.85),(.65,0,.6)]: ellipse('Chmura',x+dx,y+dy,-4.5,r,.38,cloud)
root=empty('POSTAĆ – ruch',-5,-.05,0); body=empty('Tułów – kołysanie',0,0,0,root)
ellipse('Cień',0,-2.58,-.8,.72,.13,shadow,root)
# far limbs then torso then near limbs
legs=[]; arms=[]
for i,z in [(0,.05),(1,.42)]:
 hip=empty('Biodro '+str(i),-.04,-.55,z,body); limb('Udo',hip,.86,.33,dark); knee=empty('Kolano '+str(i),0,-.86,0,hip); limb('Łydka',knee,.84,.27,dark); foot=empty('Stopa '+str(i),0,-.84,0,knee); ellipse('But',.13,-.04,.01,.31,.16,shoe,foot); legs.append((hip,knee,foot))
 shoulder=empty('Bark '+str(i),-.02,.53,z,body); limb('Ramię',shoulder,.64,.29,shirt); elbow=empty('Łokieć '+str(i),0,-.64,0,shoulder); limb('Przedramię',elbow,.53,.23,shirt); ellipse('Dłoń',0,-.57,.01,.13,.17,skin,elbow); arms.append((shoulder,elbow))
poly('Kurtka',[(-.37,.68),(.34,.68),(.40,-.33),(.27,-.65),(-.32,-.65),(-.42,-.25)],.25,shirt,body); rect('Zamek',.12,0,.26,.035,1.14,white,body); rect('Szyja',.04,.77,.27,.28,.38,skin,body)
head=empty('Głowa',.06,1.15,.3,body); ellipse('Głowa',0,0,0,.43,.52,skin,head); ellipse('Włosy',-.10,.20,.02,.43,.39,hair,head); ellipse('Twarz',.15,-.045,.03,.29,.39,skin,head); poly('Nos',[(.35,.04),(.49,-.10),(.32,-.13)],.04,skin,head); ellipse('Oko',.28,.055,.05,.035,.048,shoe,head); ellipse('Ucho',-.13,-.04,.05,.10,.14,skin,head)
def key(o,frame,angle):
 o.rotation_euler.z=math.radians(angle); o.keyframe_insert(data_path='rotation_euler',frame=frame)
for f in range(1,145):
 t=(f-1)/24; phase=t*math.tau/0.85
 root.location.x=-5.7+11.4*(f-1)/143; root.keyframe_insert(data_path='location',frame=f)
 body.location.y=.08*(1-math.cos(2*phase)); body.keyframe_insert(data_path='location',frame=f); key(head,f,2*math.sin(phase))
 for i,(hip,knee,foot) in enumerate(legs):
  p=phase+i*math.pi; a=30*math.sin(p); b=-8-48*max(0,-math.cos(p)); key(hip,f,a); key(knee,f,b); key(foot,f,-a-b)
 for i,(shoulder,elbow) in enumerate(arms):
  p=phase+i*math.pi; key(shoulder,f,-27*math.sin(p)); key(elbow,f, -10-15*max(0,math.cos(p)))
bpy.ops.object.camera_add(location=(0,0,20)); cam=bpy.context.object; cam.rotation_euler=(0,0,0); cam.data.type='ORTHO'; cam.data.ortho_scale=16; s.camera=cam
s.frame_set(1)
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D': area.spaces.active.region_3d.view_perspective='CAMERA'; area.spaces.active.shading.type='MATERIAL'
# Save manually with Ctrl+Shift+S; render via Ctrl+F12 if desired.