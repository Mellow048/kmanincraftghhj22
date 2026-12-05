import json, random
from pathlib import Path
HERE = Path(__file__).resolve().parent
def base_ops():
    pal = {"a":"air","g":"grass_block","d":"dirt","p":"dirt_path","c":"cobblestone","cs":"cracked_stone_bricks","w":"oak_planks","l":"oak_log","s":"spruce_planks","dl":"dark_oak_log","gl":"glass","tg":"tinted_glass","lv":"oak_leaves","sg":"short_grass","po":"poppy","da":"dandelion","la":"lantern","sb":"oak_slab","ba":"barrel","wh":"wheat[age=7]","hay":"hay_block","bk":"bookshelf","ca":"cauldron","cb":"cobblestone","fe":"oak_planks","gt":"gold_block","st":"stone_bricks"}
    ops=[]
    fill=lambda a,b,k: ops.append({"op":"fill","from":list(a),"to":list(b),"block":k})
    blk=lambda a,k: ops.append({"op":"block","at":list(a),"block":k})
    walls=lambda a,b,k: ops.append({"op":"walls","from":list(a),"to":list(b),"block":k})
    fill((-30,-2,-28),(30,-2,30),"d"); fill((-30,-1,-28),(30,-1,30),"g")
    fill((-2,-1,-16),(2,-1,20),"p"); fill((-3,-1,2),(3,-1,8),"c")
    fill((-12,-1,0),(-6,-1,7),"w"); walls((-12,0,0),(-6,0,7),"c"); walls((-12,1,0),(-6,3,7),"w")
    fill((-13,4,-1),(-5,4,8),"s"); fill((-6,0,3),(-6,1,3),"a"); blk((-6,1,5),"gl"); blk((-6,2,5),"gl"); blk((-7,2,1),"la")
    fill((6,-1,0),(12,-1,7),"w"); walls((6,0,0),(12,0,7),"c"); walls((6,1,0),(12,3,7),"w")
    fill((5,4,-1),(13,4,8),"s"); fill((9,0,0),(9,1,0),"a"); blk((6,1,4),"gl"); blk((6,2,4),"gl"); blk((8,2,1),"la")
    fill((5,-1,-8),(11,-1,-3),"d"); fill((6,0,-7),(10,0,-4),"wh"); blk((5,0,-3),"hay"); blk((11,0,-3),"hay"); blk((5,1,-3),"ba")
    fill((-11,-1,-8),(-6,-1,-3),"st"); walls((-11,0,-8),(-6,2,-3),"bk"); fill((-11,0,-8),(-6,0,-8),"a"); blk((-8,0,-5),"ca"); blk((-9,2,-7),"la")
    fill((-1,-1,4),(1,-1,6),"st")
    for x in (-3,3): blk((x,0,6),"cb"); blk((x,1,6),"la")
    fill((-5,0,9),(-3,0,9),"fe"); fill((3,0,9),(5,0,9),"fe")
    for tx,tz in [(-15,8),(15,9),(-13,18),(13,18),(-16,-12),(16,-11),(-9,22),(9,22)]:
        fill((tx-2,3,tz-2),(tx+2,4,tz+2),"lv"); fill((tx-1,5,tz-1),(tx+1,6,tz+1),"lv"); fill((tx,0,tz),(tx,4,tz),"l")
    fill((-8,0,22),(8,1,26),"g"); fill((-6,2,24),(6,2,26),"d")
    rng=random.Random(7); keep=lambda x,z: (-13<=x<=13 and -9<=z<=9) or (-3<=x<=3 and -16<=z<=27)
    for _ in range(240):
        x,z=rng.randint(-24,24),rng.randint(-20,24)
        if not keep(x,z): blk((x,0,z),rng.choice(["sg","sg","sg","po","da"]))
    return pal,ops
def day():
    pal,ops=base_ops()
    return {"schemaVersion":"1.0.0","kind":"VoxelSet","id":"village-day","theme":"village","mcVersion":"1.21.10","palette":pal,"ops":ops,"sky":{"preset":"day","fogNear":30,"fogFar":80},"mobs":[{"id":"farmer","mob":"villager","overlays":["type/plains","profession/farmer"],"at":[5.5,0,-5.5],"facing":180,"action":"idle"},{"id":"cleric","mob":"villager","overlays":["type/plains","profession/cleric"],"at":[-8.5,0,-5.0],"facing":150,"action":"idle"}],"props":[{"id":"plaza-poppy","item":"poppy","at":[0.5,1.05,5.5],"heldBy":None,"facing":0,"scale":1.2}],"characters":[],"cameras":[{"id":"hook-wide","position":[1.5,1.8,-9.0],"lookAt":[-0.5,1.3,4.0],"fov":50},{"id":"street","position":[3.5,1.7,-3.0],"lookAt":[-1.0,1.2,5.0],"fov":48}]}
def night():
    pal,ops=base_ops()
    ops.append({"op":"replace","from":[-3,-1,2],"to":[3,-1,8],"block":"c","with":"cs"})
    ops.append({"op":"fill","from":[7,1,0],"to":[8,2,0],"block":"a"})
    ops.append({"op":"fill","from":[-9,1,7],"to":[-8,2,7],"block":"a"})
    return {"schemaVersion":"1.0.0","kind":"VoxelSet","id":"village-night","theme":"village","mcVersion":"1.21.10","palette":pal,"ops":ops,"sky":{"preset":"night","fogNear":24,"fogFar":66},"mobs":[],"props":[],"characters":[],"cameras":[{"id":"raid-wide","position":[2.0,2.0,-7.0],"lookAt":[0.0,1.3,8.0],"fov":52},{"id":"payoff","position":[-1.5,1.6,1.0],"lookAt":[0.3,1.1,5.0],"fov":46}]}
def main():
    for name,fn in [("village-day",day),("village-night",night)]:
        (HERE/(name+".voxel.json")).write_text(json.dumps(fn(),indent=1)+"\n")
    anchors={"defaultSet":"village-day","defaultCamera":"hook-wide","spots":{"kid-street":[-0.8,0,3.0],"golem-plaza":[1.2,0,5.0],"kid-window":[-5.0,0,5.0],"mum-door":[-6.5,0,3.5],"cleric":[-8.0,0,-4.0],"farmer":[5.5,0,-5.5],"golem-watch":[-4.5,0,5.5],"kid-rain":[0.0,0,7.0],"raid-hill":[0.0,0,23.0]},"cameras":{"hook-wide":{"pos":[1.5,1.8,-9.0],"look":[-0.5,1.3,4.0],"fov":50},"street":{"pos":[3.5,1.7,-3.0],"look":[-1.0,1.2,5.0],"fov":48},"golem-cu":{"pos":[2.8,1.6,2.0],"look":[1.0,1.5,5.0],"fov":40},"kid-cu":{"pos":[-1.5,1.4,1.0],"look":[-0.8,1.0,3.5],"fov":38},"window":{"pos":[-2.0,1.6,3.0],"look":[-5.5,1.3,5.0],"fov":44},"plaza":{"pos":[0.0,2.2,-2.0],"look":[0.0,1.0,6.0],"fov":50},"tour":{"pos":[5.0,2.0,-6.0],"look":[-2.0,1.2,2.0],"fov":52},"raid-wide":{"pos":[2.0,2.0,-7.0],"look":[0.0,1.3,8.0],"fov":52},"reveal":{"pos":[-1.0,1.5,2.5],"look":[0.2,1.0,5.0],"fov":42},"payoff":{"pos":[-1.5,1.6,1.0],"look":[0.3,1.1,5.0],"fov":46}}}
    (HERE/"anchors.json").write_text(json.dumps(anchors,indent=2)+"\n")
if __name__=="__main__": main()
