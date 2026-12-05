import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
def mine():
    pal={"a":"air","st":"stone","ds":"deepslate","em":"emerald_ore","di":"diamond_ore","d":"dirt","la":"lantern","gr":"gravel"}
    ops=[]
    fill=lambda a,b,k: ops.append({"op":"fill","from":list(a),"to":list(b),"block":k})
    blk=lambda a,k: ops.append({"op":"block","at":list(a),"block":k})
    walls=lambda a,b,k: ops.append({"op":"walls","from":list(a),"to":list(b),"block":k})
    fill((-10,-2,-10),(10,-2,10),"st"); fill((-10,-1,-10),(10,-1,10),"ds")
    walls((-10,0,-10),(10,5,10),"st"); fill((-10,6,-10),(10,6,10),"st")
    fill((-3,1,8),(3,3,8),"st"); blk((0,2,8),"em"); blk((-1,2,8),"em"); blk((0,1,8),"em")
    blk((3,2,8),"di"); blk((3,1,8),"di"); blk((-4,2,8),"di")
    for x in (-6,6): blk((x,3,7),"la")
    blk((-2,0,6),"gr"); blk((2,0,5),"gr")
    return {"schemaVersion":"1.0.0","kind":"VoxelSet","id":"mine","theme":"cave","mcVersion":"1.21.10","palette":pal,"ops":ops,"sky":{"preset":"cave","fogNear":14,"fogFar":40},"mobs":[],"props":[{"id":"ore-sample","item":"emerald","at":[0.5,1.2,6.5],"heldBy":None,"facing":0,"scale":1.4}],"characters":[],"cameras":[{"id":"ore-cu","position":[0.5,1.8,3.0],"lookAt":[0.0,2.0,8.0],"fov":40},{"id":"mine-wide","position":[3.0,1.7,0.0],"lookAt":[-0.5,1.6,7.0],"fov":48}]}
def hall():
    pal={"a":"air","q":"quartz_block","g":"gold_block","w":"oak_planks","gl":"glass","la":"lantern","em":"emerald_block","bk":"bookshelf","ba":"barrel","ch":"barrel","rl":"redstone_lamp","lv":"lever","rp":"repeater","st":"stone_bricks","sl":"smooth_stone_slab","wa":"water","sr":"stone"}
    ops=[]
    fill=lambda a,b,k: ops.append({"op":"fill","from":list(a),"to":list(b),"block":k})
    blk=lambda a,k: ops.append({"op":"block","at":list(a),"block":k})
    walls=lambda a,b,k: ops.append({"op":"walls","from":list(a),"to":list(b),"block":k})
    fill((-14,-2,-12),(14,-2,14),"st"); fill((-14,-1,-12),(14,-1,14),"q")
    walls((-14,0,-12),(14,5,14),"q"); fill((-14,6,-12),(14,6,14),"w")
    fill((-3,0,8),(3,0,11),"g"); fill((-2,1,9),(2,1,10),"sl")
    for x in (-3,3): blk((x,1,8),"la"); blk((x,2,8),"la")
    fill((6,0,4),(11,0,9),"g"); fill((7,1,5),(10,3,8),"em"); blk((6,1,4),"ch"); blk((11,1,4),"ch"); blk((8,4,6),"la")
    for z in (2,5,8): fill((-11,0,z),(-6,0,z),"w"); blk((-8,1,z),"ba"); blk((-11,2,z),"gl")
    blk((-3,0,3),"rl"); blk((-3,1,3),"lv"); blk((-2,0,3),"rp"); blk((-1,0,3),"rl")
    fill((-4,0,-6),(4,0,-6),"w"); blk((-2,1,-6),"ba"); blk((0,1,-6),"ba"); blk((2,1,-6),"ba")
    for x in (-10,10): blk((x,3,0),"la"); blk((x,3,8),"la")
    fill((-8,-1,-4),(-5,-1,-2),"wa")
    for x in range(-9,-4): blk((x,0,-5),"sr"); blk((x,0,-1),"sr")
    for z in range(-4,-1): blk((-9,0,z),"sr"); blk((-4,0,z),"sr")
    return {"schemaVersion":"1.0.0","kind":"VoxelSet","id":"hall","theme":"castle","mcVersion":"1.21.10","palette":pal,"ops":ops,"sky":{"preset":"day","fogNear":30,"fogFar":80},"mobs":[{"id":"trader1","mob":"villager","overlays":["type/plains","profession/farmer"],"at":[-8.5,0,3.5],"facing":90,"action":"idle"},{"id":"trader2","mob":"villager","overlays":["type/plains","profession/librarian"],"at":[-8.5,0,6.5],"facing":90,"action":"idle"}],"props":[{"id":"bread","item":"bread","at":[0.5,2.15,-5.5],"heldBy":None,"facing":0,"scale":1.3},{"id":"emerald-pay","item":"emerald","at":[9.5,4.2,6.5],"heldBy":None,"facing":0,"scale":1.5}],"characters":[],"cameras":[{"id":"climax","position":[2.0,2.0,-2.0],"lookAt":[6.0,2.0,6.0],"fov":46},{"id":"hall-wide","position":[0.0,2.2,-8.0],"lookAt":[0.0,1.4,6.0],"fov":50}]}
def main():
    for name,fn in [("mine",mine),("hall",hall)]:
        (HERE/(name+".voxel.json")).write_text(json.dumps(fn(),indent=1)+"\n")
    anchors={"defaultSet":"hall","defaultCamera":"climax","spots":{"felint-mine":[0.0,0,4.0],"ore":[0.0,2.0,8.0],"felint-hall":[-1.0,0,0.0],"sterling":[0.0,1.0,9.5],"printer":[-2.0,0,3.0],"vault":[8.5,0,6.5],"bread":[0.0,0,-5.0],"trader":[-8.0,0,5.0],"water":[-6.5,0,-3.0]},"cameras":{"climax":{"pos":[2.0,2.0,-2.0],"look":[6.0,2.0,6.0],"fov":46},"hall-wide":{"pos":[0.0,2.2,-8.0],"look":[0.0,1.4,6.0],"fov":50},"ore-cu":{"pos":[0.5,1.8,3.0],"look":[0.0,2.0,8.0],"fov":40},"sterling-cu":{"pos":[0.0,1.8,5.0],"look":[0.0,1.5,9.5],"fov":42},"printer-cu":{"pos":[-2.0,1.5,0.5],"look":[-2.0,0.8,3.0],"fov":40},"vault-cu":{"pos":[5.0,2.0,3.0],"look":[8.5,2.0,6.5],"fov":44},"bread-cu":{"pos":[0.0,1.5,-3.0],"look":[0.0,1.0,-5.5],"fov":40},"water-cu":{"pos":[-4.0,1.6,-1.0],"look":[-6.5,0.2,-3.0],"fov":42},"two":{"pos":[-3.0,1.8,-3.0],"look":[0.0,1.4,3.0],"fov":48}}}
    (HERE/"anchors.json").write_text(json.dumps(anchors,indent=2)+"\n")
if __name__=="__main__": main()
