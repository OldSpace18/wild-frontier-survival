import bpy, math, random
from mathutils import Vector
from math import sin, cos, pi
random.seed(21)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
for c in list(bpy.data.collections):
    if c.name != 'Collection': bpy.data.collections.remove(c)
def mat(name, color, rough=0.82, metallic=0.0):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF'); p.inputs['Base Color'].default_value=(*color,1); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metallic
    return m
bark=mat('Bark | rough cedar',(0.16,.085,.045)); barklight=mat('Bark | exposed grain',(.29,.16,.08))
pine1=mat('Pine | deep shadow',(.035,.12,.075)); pine2=mat('Pine | forest green',(.055,.23,.12)); pine3=mat('Pine | sunlit tips',(.13,.34,.18))
stone=mat('Stone | granite',(.24,.29,.28)); stone2=mat('Stone | light facets',(.39,.42,.38)); moss=mat('Moss',(.13,.22,.11))
leafm=[mat('Leaf | '+str(i),c) for i,c in enumerate([(.07,.22,.11),(.11,.31,.15),(.18,.38,.19)])]
berry=mat('Wild berry',(.48,.045,.035),.38)
skin=mat('Survivor | skin',(.48,.25,.14)); cloth=mat('Survivor | weathered green wool',(.075,.16,.105)); cloth2=mat('Survivor | seams',(.19,.28,.16)); leather=mat('Survivor | oiled leather',(.18,.085,.035)); iron=mat('Survivor | aged brass',(.38,.29,.13),.35,.55); pants=mat('Survivor | trousers',(.065,.075,.067)); boot=mat('Survivor | boots',(.09,.045,.025))
def empty(name):
    o=bpy.data.objects.new(name,None); bpy.context.collection.objects.link(o); o.empty_display_type='PLAIN_AXES'; return o
def primitive(kind,name,loc,scale,material, parent=None, rot=None):
    if kind=='ico': bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1,location=loc)
    elif kind=='uv': bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=1,location=loc)
    elif kind=='cyl': bpy.ops.mesh.primitive_cone_add(vertices=12,radius1=scale[0],radius2=scale[1],depth=scale[2],location=loc)
    elif kind=='cube': bpy.ops.mesh.primitive_cube_add(size=1,location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale
    if rot:o.rotation_euler=rot
    o.data.materials.append(material)
    if parent:o.parent=parent
    return o
# Dense, layered conifer with visible trunk, branch tiers and varied foliage
root=empty('PineTree')
primitive('cyl','Pine trunk',(0,0,1.65),(.27,.16,3.3),bark,root)
for tier in range(5):
    z=1.15+tier*.57; rad=1.7-tier*.23
    for j in range(7):
        a=j*2*pi/7+tier*.37
        primitive('cyl','Branch',(cos(a)*rad*.28,sin(a)*rad*.28,z-.15),(rad*.15,.035,rad*.85),barklight,root,(0.0,0.0,a))
    primitive('cyl','Foliage tier',(0,0,z+.45),(rad,.0,1.65-tier*.17),[pine1,pine2,pine3,pine2,pine3][tier],root)
# rough rock with faceted silhouette and smaller shards
root=empty('Boulder')
o=primitive('ico','Main granite',(0,0,.7),(1.2,.95,.78),stone,root); o.data.materials.append(stone2)
for i in range(8):
    a=i*2*pi/8; primitive('ico','Granite facet',(cos(a)*.75,sin(a)*.65,.42+random.random()*.25),(.32,.3,.28),stone2 if i%3==0 else stone,root)
# berry shrub, leaf clusters and berries
root=empty('BerryBush')
for i in range(11):
    a=i*2.4; rr=random.uniform(.12,.48)
    primitive('uv','Leaf cluster',(cos(a)*rr,sin(a)*rr,.45+random.random()*.35),(.34,.28,.26),random.choice(leafm),root)
for i in range(12):
    a=i*2.399; rr=random.uniform(.2,.52)
    primitive('uv','Berry',(cos(a)*rr,sin(a)*rr,.58+random.random()*.35),(.075,.075,.075),berry,root)
# Detailed stylized survivor with backpack, layered clothing, limbs, boots and belt
root=empty('Survivor')
primitive('cube','Torso',(0,0,1.22),(.72,.42,.88),cloth,root)
primitive('cube','Shoulder mantle',(0,0,1.62),(.88,.47,.22),cloth2,root)
primitive('uv','Neck',(0,0,1.79),(.16,.16,.2),skin,root)
primitive('uv','Head',(0,0,2.08),(.26,.25,.31),skin,root)
primitive('uv','Hair',(0,-.015,2.28),(.27,.26,.15),bark,root)
primitive('cube','Backpack',(0,-.34,1.25),(.52,.25,.68),leather,root)
primitive('cube','Pack flap',(0,-.49,1.52),(.42,.05,.18),barklight,root)
for x in [-.2,.2]:
    primitive('cube','Pack strap',(x,-.22,1.25),(.07,.06,.65),iron,root)
    primitive('cyl','Leg',(x,0,.48),(.14,.11,.72),pants,root)
    primitive('cube','Boot',(x,.11,.12),(.25,.42,.2),boot,root)
for x in [-.48,.48]:
    primitive('cyl','Arm',(x*.82,0,1.25),(.14,.11,.76),cloth,root,(0,0,x*.25))
    primitive('uv','Hand',(x*.9,.01,.84),(.12,.12,.13),skin,root)
primitive('cube','Belt',(0,0,.86),(.64,.44,.1),leather,root)
primitive('cube','Buckle',(0,.235,.86),(.12,.035,.1),iron,root)
# Apply transforms and smooth selected forms, keep facets on stone/tree
for o in bpy.context.scene.objects:
    if o.type=='MESH':
        bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.select_set(False)
# Export all mesh objects and parent empties as one GLB asset pack
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath='public/assets/wild_frontier_assets.glb',export_format='GLB',use_selection=True,export_apply=True)
