import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
def spawn():
    pal={"a":"air","q":"quartz_block","g":"gold_block","st":"stone_bricks","w":"oak_planks","gl":"glass","la":"lantern","be":"beacon","em":"emerald_block","po":"poppy","da":"dandelion","sg":"short_grass","cb":"cobblestone","sl":"smooth_stone_slab","gb":"glowstone"}
    ops=[]
    fill=lambda a,b,k: ops.append({"op":"fill","from":list(a),"to":list(b),"block":k})
    blk=lambda a,k: ops.append({"op":"block","at":list(a),"block":k})
    fill((-26,-2,-26),(26,-2,26),"st"); fill((-26,-1,-26),(26,-1,26),"q")
    fill((-4,-1,-4),(4,-1,4),"g"); fill((-3,0,-3),(3,0,3),"sl")
    fill((-1,0,-1),(1,2,1),"q"); blk((0,3,0),"be")
    for x in (-3,3):
        for z in (-3,3): blk((x,1,z),"g"); blk((x,2,z),"la")
    for x in range(-5,6): blk((x,0,5),"g"); blk((x,0,-5),"g")
    for z in range(-5,6): blk((5,0,z),"g"); blk((-5,0,z),"g")
    for x,z in [(-6,2),(6,2),(-6,-2),(6,-2),(2,6),(-2,6)]: blk((x,0,z),"po")
    for x in (-10,10):
        for z in (-8,8): fill((x,0,z),(x,4,z),"q"); blk((x,5,z),"gb")
    blk((0,0,2),"st")
    return {"schemaVersion":"1.0.0","kind":"VoxelSet","id":"spawn","theme":"castle","mcVersion":"1.21.10","palette":pal,"ops":ops,"sky":{"preset":"day","fogNear":32,"fogFar":86},"mobs":[],"props":[{"id":"flower-pay","item":"poppy","at":[2.5,1.05,5.5],"heldBy":None,"facing":0,"scale":1.2}],"characters":[],"cameras":[{"id":"spawn-wide","position":[3.0,2.2,-12.0],"lookAt":[0.0,1.5,0.0],"fov":50},{"id":"fountain","position":[2.0,1.7,-5.0],"lookAt":[0.0,1.5,0.0],"fov":46}]}
def oldspawn():
    pal={"a":"air","c":"cobblestone","cs":"cracked_stone_bricks","n":"netherrack","d":"dirt","st":"stone_bricks","la":"lantern","gr":"gravel","ob":"obsidian"}
    ops=[]
    fill=lambda a,b,k: ops.append({"op":"fill","from":list(a),"to":list(b),"block":k})
    blk=lambda a,k: ops.append({"op":"block","at":list(a),"block":k})
    walls=lambda a,b,k: ops.append({"op":"walls","from":list(a),"to":list(b),"block":k})
    fill((-20,-2,-20),(20,-2,20),"d"); fill((-20,-1,-20),(20,-1,20),"cs")
    walls((-6,0,-6),(6,3,6),"c"); fill((-6,0,-6),(6,0,6),"a")
    for x in (-6,6): fill((x,0,-6),(x,3,6),"cs")
    fill((-2,0,-2),(2,0,2),"n"); blk((0,1,0),"ob"); blk((-3,0,4),"gr"); blk((4,0,-3),"gr")
    return {"schemaVersion":"1.0.0","kind":"VoxelSet","id":"old-spawn","theme":"village","mcVersion":"1.21.10","palette":pal,"ops":ops,"sky":{"preset":"sunset","fogNear":20,"fogFar":60},"mobs":[],"props":[],"characters":[],"cameras":[{"id":"ruin-wide","position":[3.0,2.0,-10.0],"lookAt":[0.0,1.2,0.0],"fov":50}]}
def irl():
    pal={"a":"air","w":"oak_planks","dl":"dark_oak_log","st":"stone_bricks","gl":"glass","la":"lantern","bk":"bookshelf","ba":"barrel","cb":"cobblestone","sl":"smooth_stone_slab","bc":"black_concrete","gw":"glowstone","ca":"gray_carpet"}
    ops=[]
    fill=lambda a,b,k: ops.append({"op":"fill","from":list(a),"to":list(b),"block":k})
    blk=lambda a,k: ops.append({"op":"block","at":list(a),"block":k})
    walls=lambda a,b,k: ops.append({"op":"walls","from":list(a),"to":list(b),"block":k})
    fill((-7,-2,-7),(7,-2,7),"st"); fill((-7,-1,-7),(7,-1,7),"w")
    walls((-7,0,-7),(7,5,7),"dl"); fill((-7,6,-7),(7,6,7),"w")
    fill((-1,0,3),(3,0,3),"sl"); blk((2,1,3),"bc"); blk((2,2,3),"bc"); blk((2,1,2),"gw")
    blk((-1,1,3),"ba"); blk((3,1,3),"bk"); blk((-5,2,5),"la"); blk((5,2,-5),"la")
    fill((-2,-1,0),(2,-1,2),"ca")
    return {"schemaVersion":"1.0.0","kind":"VoxelSet","id":"irl-room","theme":"cave","mcVersion":"1.21.10","palette":pal,"ops":ops,"sky":{"preset":"night","fogNear":12,"fogFar":34},"mobs":[],"props":[],"characters":[],"cameras":[{"id":"desk","position":[2.5,1.7,5.5],"lookAt":[0.5,1.3,2.0],"fov":46},{"id":"desk-cu","position":[1.5,1.6,4.5],"lookAt":[0.5,1.4,2.0],"fov":40}]}
def main():
    for name,fn in [("spawn",spawn),("old-spawn",oldspawn),("irl-room",irl)]:
        (HERE/(name+".voxel.json")).write_text(json.dumps(fn(),indent=1)+"\n")
    anchors={"defaultSet":"spawn","defaultCamera":"spawn-wide","spots":{"newbie":[2.0,0,-3.0],"fountain":[0.0,0,0.0],"owner":[0.0,0,-2.0],"kai":[0.0,0,1.0],"friend1":[-3.0,0,2.0],"friend2":[3.0,0,2.0],"hero":[-2.0,0,-4.0],"sign":[0.0,0,2.0],"owner-desk":[0.5,0,2.0]},"cameras":{"spawn-wide":{"pos":[3.0,2.2,-12.0],"look":[0.0,1.5,0.0],"fov":50},"fountain":{"pos":[2.0,1.7,-5.0],"look":[0.0,1.5,0.0],"fov":46},"sign-cu":{"pos":[0.5,1.3,-1.0],"look":[0.0,0.6,2.0],"fov":38},"owner-cu":{"pos":[-1.0,1.6,-4.0],"look":[0.0,1.5,-2.0],"fov":42},"ruin-wide":{"pos":[3.0,2.0,-10.0],"look":[0.0,1.2,0.0],"fov":50},"desk":{"pos":[2.5,1.7,5.5],"look":[0.5,1.3,2.0],"fov":46},"desk-cu":{"pos":[1.5,1.6,4.5],"look":[0.5,1.4,2.0],"fov":40},"rally":{"pos":[0.0,2.0,-7.0],"look":[0.0,1.4,0.0],"fov":48}}}
    (HERE/"anchors.json").write_text(json.dumps(anchors,indent=2)+"\n")
if __name__=="__main__": main()
