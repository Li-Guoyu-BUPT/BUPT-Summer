import os,sys
sys.path.append(os.path.abspath('work/lib'))
import bpy as b
from mathutils import Vector
b.ops.wm.open_mainfile(filepath=os.path.abspath('outputs/v4/BUPT.blend'))
s=b.context.scene
cam=s.camera;cam.data.type='PERSP'
s.render.resolution_y=2160;s.render.resolution_percentage=int(os.getenv('SCALE',100))
sun=next(o for o in s.objects if o.type=='LIGHT')
sun.rotation_euler=Vector((.8,.35,-.55)).to_track_quat('-Z','Y').to_euler()
sun.data.color=(1,.715,.42);sun.data.energy=4.6
world=s.world.node_tree
bg=world.nodes.get('Background')
sky=world.nodes.new('ShaderNodeTexSky');sky.sky_type='HOSEK_WILKIE';sky.sun_direction=(-.8,-.35,.55);sky.turbidity=3
world.links.new(sky.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=2.3
cam.data.type='ORTHO';cam.data.ortho_scale=860
s.render.resolution_x=2160;s.render.resolution_y=2880
cam.location=(10,-140,1200);cam.rotation_euler=(0,0,0)
s.render.filepath=os.path.abspath('outputs/v4/North.png');b.ops.render.render(write_still=True)
sun.rotation_euler=Vector((.45,-.85,-.68)).to_track_quat('-Z','Y').to_euler()
s.view_settings.exposure=.53
cam.data.type='PERSP';s.render.resolution_x=3840;s.render.resolution_y=2160
for name,pos,target,lens in [('RedBlock',(70,151,75),(4,83,2),28),('Steps',(75,-120,4),(90,-148,5),28)]:
 cam.location=pos;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.lens=lens
 s.render.filepath=os.path.abspath('outputs/v4/'+name+'.png');b.ops.render.render(write_still=True)


