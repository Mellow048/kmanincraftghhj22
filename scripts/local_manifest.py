"""Synthesize a minimal mc-assets/manifest.json + dummy textures so mc-stage can run offline.

Shapes matter to the gate: a full cube is SOLID (blocks bodies / rays), so getting `shape` right
for each id is what makes the local result comparable to CI. Only ids the films use are listed.
"""
import json, os
from pathlib import Path
ROOT = Path('/home/user/kmanincraftghhj22')

CUBE = """bricks cobblestone dark_oak_planks deepslate_bricks dirt gilded_blackstone grass_block
hay_block obsidian sand spruce_planks oak_planks oak_log stone stone_bricks white_concrete
netherrack bedrock gravel andesite diorite granite coal_ore iron_ore gold_block emerald_block
diamond_block quartz_block smooth_stone mossy_cobblestone polished_andesite blackstone
nether_bricks soul_sand soul_soil crimson_nylium warped_nylium basalt magma_block""".split()
CROSS = "poppy dandelion short_grass tall_grass fern dead_bush wheat torch".split()
MODEL = "barrel lantern oak_stairs_n dirt_path oak_leaves glass light_blue_glass chest".split()

def shape(bid):
    if bid in CROSS: return 'cross'
    if bid in MODEL: return 'model'
    return 'cube'

ids = set(CUBE) | set(CROSS) | set(MODEL)
for f in list((ROOT/'projects').glob('*/sets/*.voxel.json')) + list((ROOT/'projects').glob('*/anim/autokey.json')):
    v = json.loads(f.read_text())
    for o in v.get('ops') or []:
        if o.get('block'): ids.add(o['block'])
    for p in v.get('props') or []:
        if p.get('block'): ids.add(str(p['block']).split('[')[0].replace('minecraft:', ''))
    for _sid, _sh in (v.get('shots') or {}).items() if isinstance(v.get('shots'), dict) else []:
        for p in (_sh or {}).get('props') or []:
            if isinstance(p, dict) and p.get('block'):
                ids.add(str(p['block']).split('[')[0].replace('minecraft:', ''))

FACES = {d: {'tex': 'block/stone', 'uv': [0, 0, 16, 16]} for d in
         ('down', 'up', 'north', 'south', 'west', 'east')}
def geo(shape, bid):
    if shape == 'cube':
        return [{'from': [0, 0, 0], 'to': [16, 16, 16],
                 'faces': {d: dict(f) for d, f in FACES.items()}}]
    if shape == 'cross':
        return []
    return [{'from': [0, 0, 0], 'to': [16, 16, 16],
             'faces': {d: dict(f) for d, f in FACES.items()}}]

blocks, models = {}, {}
for b in sorted(ids):
    sh = shape(b)
    models[f'minecraft:block/{b}'] = {'shape': sh, 'elements': geo(sh, b)}
    states, dflt = None, None
    if b == 'barrel':
        states = {k: {'model': 'minecraft:block/barrel'} for k in
                  ('facing=up,open=false', 'facing=north,open=false', 'facing=south,open=false',
                   'facing=east,open=false', 'facing=west,open=false',
                   'facing=up,open=true', 'facing=north,open=true')}
        dflt = 'facing=up,open=false'
    elif b.startswith('oak_stairs'):
        states = {k: {'model': 'minecraft:block/oak_stairs'} for k in
                  ('facing=north,half=bottom', 'facing=south,half=bottom',
                   'facing=east,half=bottom', 'facing=west,half=bottom')}
        dflt = 'facing=north,half=bottom'
    elif b == 'lantern':
        states = {k: {'model': 'minecraft:block/lantern'} for k in ('hanging=false', 'hanging=true')}
        dflt = 'hanging=false'
    elif b == 'chest':
        states = {k: {'model': 'minecraft:block/chest'} for k in ('facing=north', 'facing=south')}
        dflt = 'facing=north'
    blocks[b] = {
        'layer': 'translucent' if 'glass' in b else 'opaque',
        'defaultState': dflt if states else 'default',
        'states': states if states else {'default': {'model': f'minecraft:block/{b}'}},
        'multipart': None,
        'shape': sh,
    }

ITEMS = 'water_bucket cod stick golden_apple bread bucket paper iron_sword'.split()
HELD = 'golden_sword netherite_pickaxe iron_pickaxe diamond_sword bow arrow apple cookie'.split()

man = {'kind': 'MinecraftManifest', 'mcVersion': '1.21.10',
       'jar': {'path': '', 'sha256': ''}, 'blocks': blocks, 'models': models,
       'items': {k: {'name': k, 'kind': 'item', 'blockModel': None,
                      'layers': [f'item/{k}']} for k in
                 (ITEMS + HELD)},
       'textures': {**{f'block/{b}': {'file': 'vanilla/block/stone.png', 'src': 'vanilla',
                                     'w': 16, 'h': 16, 'layer': 'opaque'} for b in sorted(ids)},
                     **{(f'entity/{m}' if m == 'witch' else f'entity/{m}/{m}'): {'file': 'vanilla/block/stone.png', 'src': 'vanilla',
                                            'w': 64, 'h': 64, 'layer': 'cutout'} for m in
                        ('player cow pig sheep chicken creeper zombie skeleton villager cat piglin'
                         ' zombified_piglin horse witch vex pillager').split()},
                     **{f'item/{i}': {'file': 'vanilla/block/stone.png', 'src': 'vanilla',
                                     'w': 16, 'h': 16, 'layer': 'cutout'} for i in ITEMS + HELD},
                     **{k: {'file': 'vanilla/block/stone.png', 'src': 'vanilla',
                            'w': 64, 'h': 64, 'layer': 'cutout'} for k in
                        ('entity/villager/type/plains', 'entity/villager/profession/farmer',
                         'entity/villager/profession/librarian', 'entity/villager/profession/none',
                         'entity/villager/type/desert', 'entity/villager/profession/armorer')}},
       'mobs': {m: {'name': m, 'textures': [(f'entity/{m}' if m == 'witch' else f'entity/{m}/{m}')] + (
                   ['entity/villager/type/plains', 'entity/villager/profession/farmer',
                    'entity/villager/profession/librarian', 'entity/villager/profession/none',
                    'entity/villager/type/desert', 'entity/villager/profession/armorer']
                   if m == 'villager' else [])} for m in
                ('player cow pig sheep chicken creeper zombie skeleton villager cat piglin'
                 ' zombified_piglin horse witch vex pillager').split()}}
out = ROOT/'mc-assets'
out.mkdir(exist_ok=True)
(out/'manifest.json').write_text(json.dumps(man, indent=1))
# dummy textures so nothing 404s mid-stage
for sub in ('block', 'item', 'entity'):
    (out/'vanilla'/sub).mkdir(parents=True, exist_ok=True)
print('wrote manifest with', len(blocks), 'blocks')
