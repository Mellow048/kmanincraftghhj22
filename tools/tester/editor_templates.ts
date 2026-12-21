// Categorized Template Library for the Voxel Studio Mini Editor:
//   - Props: Minecraft interactables, workstations, lighting, treasure blocks, story items, and 2D/3D overlays
//   - Misc / Structures: multi-block voxel prefabs (all village house styles, Pillager Outpost Tower,
//     Mini Village, Farm, Nether Portal, Castle Gatehouse, End Shrine, Enchanting Room, Trees, Camps, etc.)
// Pure data builders — zero Mojang assets, zero React/Remotion.

export interface VoxelOp {
  x: number;
  y: number;
  z: number;
  block: string;
}

export interface PropTemplate {
  id: string;
  label: string;
  kind: "chest" | "block" | "item" | "text2d" | "image2d" | "text3d";
  block?: string;
  item?: string;
  hint: string;
}

export interface StructureTemplate {
  id: string;
  label: string;
  hint: string;
  build: () => VoxelOp[];
}

export const PROP_TEMPLATES: PropTemplate[] = [
  // Workstations & Interactables
  { id: "chest", label: "Chest (Animated Lid)", kind: "chest", hint: "Real 64×64 Minecraft chest" },
  { id: "crafting_table", label: "Crafting Table", kind: "block", block: "crafting_table", hint: "1×1 oak crafting block" },
  { id: "furnace", label: "Furnace", kind: "block", block: "furnace", hint: "1×1 stone furnace" },
  { id: "furnace_on", label: "Furnace (Lit)", kind: "block", block: "furnace_on", hint: "Glowing lit stone furnace" },
  { id: "smoker", label: "Smoker", kind: "block", block: "smoker", hint: "1×1 wood-fired smoker" },
  { id: "blast_furnace", label: "Blast Furnace", kind: "block", block: "blast_furnace", hint: "1×1 ore furnace" },
  { id: "barrel", label: "Barrel", kind: "block", block: "barrel", hint: "1×1 spruce barrel" },
  { id: "anvil", label: "Anvil", kind: "block", block: "anvil", hint: "1×1 iron anvil" },
  { id: "enchanting_table", label: "Enchanting Table", kind: "block", block: "enchanting_table", hint: "Obsidian magic table" },
  { id: "lectern", label: "Lectern", kind: "block", block: "lectern", hint: "1×1 wooden lectern" },
  { id: "bookshelf", label: "Bookshelf", kind: "block", block: "bookshelf", hint: "1×1 library shelf" },
  { id: "jukebox", label: "Jukebox", kind: "block", block: "jukebox", hint: "1×1 music box" },
  { id: "note_block", label: "Note Block", kind: "block", block: "note_block", hint: "1×1 melody block" },
  { id: "brewing_stand", label: "Brewing Stand", kind: "block", block: "brewing_stand", hint: "Potion brewing stand" },
  { id: "smithing_table", label: "Smithing Table", kind: "block", block: "smithing_table", hint: "Gear upgrade table" },
  { id: "cartography_table", label: "Cartography Table", kind: "block", block: "cartography_table", hint: "Mapmaker table" },
  { id: "fletching_table", label: "Fletching Table", kind: "block", block: "fletching_table", hint: "Archery table" },
  { id: "loom", label: "Loom", kind: "block", block: "loom", hint: "Banner crafting loom" },
  { id: "grindstone", label: "Grindstone", kind: "block", block: "grindstone", hint: "Tool repair stone" },
  { id: "composter", label: "Composter", kind: "block", block: "composter", hint: "Farm compost bin" },
  { id: "stonecutter", label: "Stonecutter", kind: "block", block: "stonecutter", hint: "Stone saw table" },
  { id: "cauldron", label: "Cauldron", kind: "block", block: "cauldron", hint: "Iron witch cauldron" },
  { id: "hopper", label: "Hopper", kind: "block", block: "hopper", hint: "Iron item funnel" },
  { id: "bell", label: "Village Bell", kind: "block", block: "bell", hint: "Hanging brass bell" },
  { id: "respawn_anchor", label: "Respawn Anchor", kind: "block", block: "respawn_anchor", hint: "Nether spawn block" },
  { id: "dispenser", label: "Dispenser", kind: "block", block: "dispenser", hint: "Redstone dispenser" },
  { id: "observer", label: "Observer", kind: "block", block: "observer", hint: "Redstone observer" },
  { id: "piston", label: "Piston", kind: "block", block: "piston", hint: "Redstone piston" },
  { id: "tnt", label: "TNT Block", kind: "block", block: "tnt", hint: "Explosive red TNT" },
  { id: "target", label: "Target Block", kind: "block", block: "target", hint: "Bullseye target hay" },
  // Lighting & Magic
  { id: "lantern", label: "Lantern (Glowing)", kind: "block", block: "lantern", hint: "Warm iron lantern" },
  { id: "soul_lantern", label: "Soul Lantern", kind: "block", block: "soul_lantern", hint: "Spooky blue lantern" },
  { id: "campfire", label: "Campfire (Lit)", kind: "block", block: "campfire", hint: "Cozy glowing campfire" },
  { id: "torch", label: "Torch", kind: "block", block: "torch", hint: "Classic wooden torch" },
  { id: "soul_torch", label: "Soul Torch", kind: "block", block: "soul_torch", hint: "Blue flame torch" },
  { id: "glowstone", label: "Glowstone", kind: "block", block: "glowstone", hint: "Nether light cube" },
  { id: "sea_lantern", label: "Sea Lantern", kind: "block", block: "sea_lantern", hint: "Ocean temple light" },
  { id: "redstone_lamp_on", label: "Redstone Lamp (Lit)", kind: "block", block: "redstone_lamp_on", hint: "Glowing warm lamp" },
  { id: "beacon", label: "Beacon", kind: "block", block: "beacon", hint: "Glowing crystal beacon" },
  { id: "jack_o_lantern", label: "Jack o'Lantern", kind: "block", block: "jack_o_lantern", hint: "Carved lit pumpkin" },
  // Treasure, Nature & Decor
  { id: "cake", label: "Cake", kind: "block", block: "cake", hint: "Half-height frosted cake" },
  { id: "hay_block", label: "Hay Bale", kind: "block", block: "hay_block", hint: "Farm hay block" },
  { id: "gold_block", label: "Gold Block", kind: "block", block: "gold_block", hint: "Shiny gold cube" },
  { id: "diamond_block", label: "Diamond Block", kind: "block", block: "diamond_block", hint: "Bright diamond cube" },
  { id: "emerald_block", label: "Emerald Block", kind: "block", block: "emerald_block", hint: "Villager emerald cube" },
  { id: "iron_block", label: "Iron Block", kind: "block", block: "iron_block", hint: "Solid iron cube" },
  { id: "redstone_block", label: "Redstone Block", kind: "block", block: "redstone_block", hint: "Powered redstone cube" },
  { id: "obsidian", label: "Obsidian", kind: "block", block: "obsidian", hint: "Dark portal stone" },
  { id: "crying_obsidian", label: "Crying Obsidian", kind: "block", block: "crying_obsidian", hint: "Purple glowing obsidian" },
  { id: "amethyst_block", label: "Amethyst Block", kind: "block", block: "amethyst_block", hint: "Purple crystal block" },
  { id: "pumpkin", label: "Carved Pumpkin", kind: "block", block: "pumpkin", hint: "Golem/Halloween head" },
  { id: "melon", label: "Melon", kind: "block", block: "melon", hint: "Green striped melon" },
  { id: "scaffolding", label: "Scaffolding", kind: "block", block: "scaffolding", hint: "Bamboo work frame" },
  { id: "flower_pot", label: "Flower Pot", kind: "block", block: "flower_pot", hint: "Terracotta plant pot" },
  // Story Items & 2D/3D Overlays
  { id: "bone", label: "Bone", kind: "item", item: "bone", hint: "Dropped bone prop" },
  { id: "bow", label: "Bow", kind: "item", item: "bow", hint: "Wooden bow prop" },
  { id: "bowl", label: "Wooden Bowl", kind: "item", item: "bowl", hint: "Pet / soup bowl" },
  { id: "chain", label: "Chain / Lead", kind: "item", item: "chain", hint: "Vertical iron chain" },
  { id: "text2d", label: "2D Text Overlay", kind: "text2d", hint: "On-screen caption/callout" },
  { id: "image2d", label: "2D Picture Overlay", kind: "image2d", hint: "PNG/JPG overlay on 9:16" },
  { id: "text3d", label: "3D World Text", kind: "text3d", hint: "Movable floating 3D label" },
];

const box = (ops: VoxelOp[], x0: number, y0: number, z0: number, x1: number, y1: number, z1: number, block: string) => {
  for (let x = x0; x <= x1; x++)
    for (let y = y0; y <= y1; y++)
      for (let z = z0; z <= z1; z++) ops.push({ x, y, z, block });
};

const clear = (ops: VoxelOp[], x0: number, y0: number, z0: number, x1: number, y1: number, z1: number) => {
  const drop = new Set<string>();
  for (let x = x0; x <= x1; x++)
    for (let y = y0; y <= y1; y++)
      for (let z = z0; z <= z1; z++) drop.add(`${x},${y},${z}`);
  return ops.filter((o) => !drop.has(`${o.x},${o.y},${o.z}`));
};

const setBlock = (ops: VoxelOp[], x: number, y: number, z: number, block: string) => {
  const i = ops.findIndex((o) => o.x === x && o.y === y && o.z === z);
  if (i >= 0) ops[i].block = block;
  else ops.push({ x, y, z, block });
};

function makeHouse(
  ox: number,
  oz: number,
  w: number,
  d: number,
  h: number,
  wall: string,
  trim: string,
  roof: string,
  floor = "cobblestone",
  interior?: string,
  doorBlock = "oak_door",
  flatRoof = false,
): VoxelOp[] {
  let ops: VoxelOp[] = [];
  const x0 = ox - Math.floor(w / 2),
    x1 = x0 + w - 1,
    z0 = oz - Math.floor(d / 2),
    z1 = z0 + d - 1;
  box(ops, x0, 0, z0, x1, 0, z1, floor);
  box(ops, x0, 1, z0, x1, h, z1, wall);
  ops = clear(ops, x0 + 1, 1, z0 + 1, x1 - 1, h, z1 - 1);
  // Corner pillars
  for (const cx of [x0, x1])
    for (const cz of [z0, z1])
      for (let y = 1; y <= h; y++) setBlock(ops, cx, y, cz, trim);
  if (flatRoof) {
    box(ops, x0, h + 1, z0, x1, h + 1, z1, roof);
    for (let x = x0; x <= x1; x++) {
      if ((x - x0) % 2 === 0) {
        setBlock(ops, x, h + 2, z0, roof);
        setBlock(ops, x, h + 2, z1, roof);
      }
    }
    for (let z = z0; z <= z1; z++) {
      if ((z - z0) % 2 === 0) {
        setBlock(ops, x0, h + 2, z, roof);
        setBlock(ops, x1, h + 2, z, roof);
      }
    }
  } else {
    // Pitched roof
    for (let step = 0; step <= Math.ceil(d / 2); step++) {
      const ry = h + 1 + step;
      if (z0 + step > z1 - step) break;
      for (let x = x0 - 1; x <= x1 + 1; x++) {
        setBlock(ops, x, ry, z0 + step, roof);
        setBlock(ops, x, ry, z1 - step, roof);
      }
      if (step > 0) {
        for (let z = z0 + step; z <= z1 - step; z++) {
          setBlock(ops, x0, ry, z, wall);
          setBlock(ops, x1, ry, z, wall);
        }
      }
    }
  }
  const mx = Math.floor((x0 + x1) / 2);
  ops = clear(ops, mx, 1, z1, mx, 2, z1);
  setBlock(ops, mx, 1, z1, `${doorBlock}[half=lower,facing=north]`);
  setBlock(ops, mx, 2, z1, `${doorBlock}[half=upper,facing=north]`);
  if (w >= 5) {
    setBlock(ops, x0 + 1, 2, z1, "glass");
    setBlock(ops, x1 - 1, 2, z1, "glass");
    setBlock(ops, mx, 2, z0, "glass");
  }
  setBlock(ops, mx + 1, 2, z1 + 1, "lantern");
  if (interior === "blacksmith") {
    setBlock(ops, x0 + 1, 1, z0 + 1, "furnace_on");
    setBlock(ops, x0 + 2, 1, z0 + 1, "anvil");
    setBlock(ops, x1 - 1, 1, z0 + 1, "smithing_table");
    for (let y = 1; y <= h + 4; y++) setBlock(ops, x0 + 1, y, z0, "cobblestone");
  } else if (interior === "bakery") {
    setBlock(ops, x1 - 1, 1, z0 + 1, "smoker");
    setBlock(ops, x1 - 2, 1, z0 + 1, "crafting_table");
    setBlock(ops, x0 + 1, 1, z0 + 1, "barrel");
  } else if (interior === "library") {
    for (let x = x0 + 1; x <= x1 - 1; x++) {
      setBlock(ops, x, 1, z0 + 1, "bookshelf");
      setBlock(ops, x, 2, z0 + 1, "bookshelf");
    }
    setBlock(ops, mx, 1, z0 + 2, "lectern");
    setBlock(ops, x0 + 1, 1, z1 - 1, "cartography_table");
  } else {
    setBlock(ops, x0 + 1, 1, z0 + 1, "crafting_table");
    setBlock(ops, x1 - 1, 1, z0 + 1, "bookshelf");
  }
  return ops;
}

function makeTree(ox: number, oz: number, h = 5, log = "oak_log", leaves = "oak_leaves", pine = false): VoxelOp[] {
  const ops: VoxelOp[] = [];
  for (let y = 0; y < h; y++) ops.push({ x: ox, y, z: oz, block: log });
  if (pine) {
    for (let layer = 0; layer < 4; layer++) {
      const y = h - 2 + layer * 1;
      const r = Math.max(0, 2 - Math.floor(layer / 2));
      for (let x = ox - r; x <= ox + r; x++)
        for (let z = oz - r; z <= oz + r; z++) {
          if (Math.abs(x - ox) === r && Math.abs(z - oz) === r && r > 1) continue;
          if (x === ox && z === oz && y < h) continue;
          ops.push({ x, y, z, block: leaves });
        }
    }
    ops.push({ x: ox, y: h + 2, z: oz, block: leaves });
    return ops;
  }
  for (let x = ox - 2; x <= ox + 2; x++)
    for (let z = oz - 2; z <= oz + 2; z++)
      for (let y = h - 2; y <= h; y++) {
        const edge = Math.abs(x - ox) === 2 && Math.abs(z - oz) === 2;
        if (edge && y === h) continue;
        if (x === ox && z === oz && y < h) continue;
        ops.push({ x, y, z, block: leaves });
      }
  for (let x = ox - 1; x <= ox + 1; x++)
    for (let z = oz - 1; z <= oz + 1; z++)
      if (!(Math.abs(x - ox) === 1 && Math.abs(z - oz) === 1))
        ops.push({ x, y: h + 1, z, block: leaves });
  return ops;
}

function makeWell(ox: number, oz: number): VoxelOp[] {
  const ops: VoxelOp[] = [];
  box(ops, ox - 1, 0, oz - 1, ox + 1, 0, oz + 1, "cobblestone");
  setBlock(ops, ox, 0, oz, "water");
  for (const [cx, cz] of [[ox - 1, oz - 1], [ox + 1, oz - 1], [ox - 1, oz + 1], [ox + 1, oz + 1]]) {
    for (let y = 1; y <= 3; y++) setBlock(ops, cx, y, cz, "oak_log");
  }
  box(ops, ox - 1, 4, oz - 1, ox + 1, 4, oz + 1, "spruce_planks");
  setBlock(ops, ox, 3, oz, "lantern[hanging=true]");
  return ops;
}

function makePillagerTower(): VoxelOp[] {
  let ops: VoxelOp[] = [];
  box(ops, -3, 0, -3, 3, 2, 3, "cobblestone");
  ops = clear(ops, -2, 1, -2, 2, 2, 2);
  box(ops, -2, 3, -2, 2, 10, 2, "birch_planks");
  ops = clear(ops, -1, 3, -1, 1, 10, 1);
  for (const cx of [-2, 2])
    for (const cz of [-2, 2])
      for (let y = 0; y <= 11; y++) setBlock(ops, cx, y, cz, "dark_oak_log");
  box(ops, -4, 11, -4, 4, 11, 4, "dark_oak_planks");
  for (let x = -4; x <= 4; x++) {
    setBlock(ops, x, 12, -4, "dark_oak_log");
    setBlock(ops, x, 12, 4, "dark_oak_log");
  }
  for (let z = -4; z <= 4; z++) {
    setBlock(ops, -4, 12, z, "dark_oak_log");
    setBlock(ops, 4, 12, z, "dark_oak_log");
  }
  for (const cx of [-3, 3])
    for (const cz of [-3, 3])
      for (let y = 12; y <= 15; y++) setBlock(ops, cx, y, cz, "dark_oak_log");
  box(ops, -4, 16, -4, 4, 16, 4, "cobblestone");
  box(ops, -3, 17, -3, 3, 17, 3, "dark_oak_planks");
  box(ops, -2, 18, -2, 2, 18, 2, "dark_oak_planks");
  ops = clear(ops, 0, 1, 3, 0, 2, 3);
  setBlock(ops, 0, 6, 2, "iron_bars");
  setBlock(ops, 0, 6, -2, "iron_bars");
  setBlock(ops, 2, 6, 0, "iron_bars");
  setBlock(ops, -2, 6, 0, "iron_bars");
  for (const [tx, tz] of [[-4, -4], [4, -4], [-4, 4], [4, 4]]) setBlock(ops, tx, 13, tz, "torch");
  setBlock(ops, 0, 12, 0, "bell");
  return ops;
}

function makeFarm(): VoxelOp[] {
  const ops: VoxelOp[] = [];
  for (let x = -4; x <= 4; x++) {
    ops.push({ x, y: 0, z: -3, block: "oak_log" });
    ops.push({ x, y: 0, z: 3, block: "oak_log" });
  }
  for (let z = -3; z <= 3; z++) {
    ops.push({ x: -4, y: 0, z, block: "oak_log" });
    ops.push({ x: 4, y: 0, z, block: "oak_log" });
  }
  for (let x = -3; x <= 3; x++)
    for (let z = -2; z <= 2; z++) {
      if (x === 0) ops.push({ x, y: 0, z, block: "water" });
      else {
        ops.push({ x, y: 0, z, block: "farmland" });
        ops.push({ x, y: 1, z, block: "wheat_stage7" });
      }
    }
  setBlock(ops, -4, 1, -3, "composter");
  setBlock(ops, 4, 1, -3, "hay_block");
  setBlock(ops, 4, 2, -3, "pumpkin");
  setBlock(ops, -4, 1, 3, "lantern");
  return ops;
}

export const STRUCTURE_TEMPLATES: StructureTemplate[] = [
  { id: "house_oak", label: "Oak Village House", hint: "Cozy 7×6 cottage w/ door & table", build: () => makeHouse(0, 0, 7, 6, 3, "oak_planks", "oak_log", "spruce_planks", "cobblestone", "cottage") },
  { id: "house_birch", label: "Birch Bakery House", hint: "Tall 6×6 bakery w/ smoker & barrel", build: () => makeHouse(0, 0, 6, 6, 4, "birch_planks", "birch_log", "bricks", "stone_bricks", "bakery", "birch_door") },
  { id: "house_stone", label: "Stone Blacksmith", hint: "6×5 forge house w/ chimney & anvil", build: () => makeHouse(0, 0, 6, 5, 3, "stone_bricks", "deepslate", "cobbled_deepslate", "cobblestone", "blacksmith") },
  { id: "house_spruce", label: "Spruce Taiga Cabin", hint: "Warm taiga house w/ spruce door", build: () => makeHouse(0, 0, 7, 6, 3, "spruce_planks", "spruce_log", "dark_oak_planks", "cobblestone", "cottage", "spruce_door") },
  { id: "house_desert", label: "Desert Sandstone House", hint: "Flat-roof sandstone desert house", build: () => makeHouse(0, 0, 6, 6, 3, "sandstone", "cut_sandstone", "sandstone", "cut_sandstone", "cottage", "oak_door", true) },
  { id: "house_savanna", label: "Savanna Acacia House", hint: "Warm terracotta & acacia cottage", build: () => makeHouse(0, 0, 6, 6, 3, "acacia_planks", "acacia_log", "terracotta", "cobblestone", "bakery") },
  { id: "house_cherry", label: "Cherry Blossom Cottage", hint: "Pink cherry planks & log home", build: () => makeHouse(0, 0, 7, 6, 3, "cherry_planks", "cherry_log", "cherry_leaves", "stone_bricks", "library") },
  { id: "village_library", label: "Village Library", hint: "Shelves, lectern & cartography table", build: () => makeHouse(0, 0, 7, 6, 4, "oak_planks", "oak_log", "bricks", "stone_bricks", "library") },
  { id: "pillager_tower", label: "Pillager Outpost Tower", hint: "Tall 9×9 watchtower w/ bell & deck", build: makePillagerTower },
  {
    id: "mini_village",
    label: "Whole Mini Village",
    hint: "3 houses + farm + well + paths + trees",
    build: () => {
      const ops: VoxelOp[] = [];
      for (let x = -14; x <= 14; x++)
        for (let z = -2; z <= 2; z++) ops.push({ x, y: -1, z, block: "dirt_path" });
      for (let z = -10; z <= 10; z++)
        for (let x = -2; x <= 2; x++) ops.push({ x, y: -1, z, block: "dirt_path" });
      ops.push(...makeWell(0, 0));
      ops.push(...makeHouse(-9, -7, 7, 6, 3, "oak_planks", "oak_log", "spruce_planks", "cobblestone", "cottage"));
      ops.push(...makeHouse(9, -7, 6, 6, 4, "birch_planks", "birch_log", "bricks", "stone_bricks", "bakery", "birch_door"));
      ops.push(...makeHouse(0, 9, 6, 5, 3, "stone_bricks", "deepslate", "cobbled_deepslate", "cobblestone", "blacksmith"));
      ops.push(...makeFarm().map((o) => ({ ...o, x: o.x - 10, z: o.z + 8 })));
      ops.push(...makeTree(12, 7, 5));
      for (const lx of [-5, 5]) {
        ops.push({ x: lx, y: 0, z: 3, block: "oak_log" });
        ops.push({ x: lx, y: 1, z: 3, block: "oak_log" });
        ops.push({ x: lx, y: 2, z: 3, block: "lantern" });
      }
      return ops;
    },
  },
  { id: "farm_plot", label: "Village Farm Plot", hint: "Irrigated wheat plot + composter + hay", build: makeFarm },
  {
    id: "nether_portal",
    label: "Nether Portal Shrine",
    hint: "Lit obsidian portal + crying obsidian + fire",
    build: () => {
      const ops: VoxelOp[] = [];
      for (let x = -3; x <= 3; x++)
        for (let z = -2; z <= 2; z++) ops.push({ x, y: 0, z, block: (x + z) % 2 === 0 ? "netherrack" : "obsidian" });
      for (let x = -2; x <= 2; x++) {
        setBlock(ops, x, 1, 0, x === -2 || x === 2 ? "crying_obsidian" : "obsidian");
        setBlock(ops, x, 5, 0, x === -2 || x === 2 ? "crying_obsidian" : "obsidian");
      }
      for (let y = 2; y <= 4; y++) {
        setBlock(ops, -2, y, 0, "obsidian");
        setBlock(ops, 2, y, 0, "obsidian");
        for (let x = -1; x <= 1; x++) ops.push({ x, y, z: 0, block: "nether_portal" });
      }
      setBlock(ops, -2, 1, 1, "soul_lantern");
      setBlock(ops, 2, 1, 1, "soul_lantern");
      return ops;
    },
  },
  {
    id: "castle_gate",
    label: "Castle Gatehouse",
    hint: "Stone brick battlements + twin turrets",
    build: () => {
      let ops: VoxelOp[] = [];
      box(ops, -6, 0, -2, 6, 5, 2, "stone_bricks");
      ops = clear(ops, -2, 0, -2, 2, 3, 2);
      // Battlements
      for (let x = -6; x <= 6; x += 2) {
        setBlock(ops, x, 6, -2, "cracked_stone_bricks");
        setBlock(ops, x, 6, 2, "mossy_stone_bricks");
      }
      // Twin side towers
      for (const tx of [-5, 5]) {
        box(ops, tx - 1, 6, -2, tx + 1, 8, 2, "stone_bricks");
        setBlock(ops, tx, 9, 2, "lantern");
      }
      for (let x = -2; x <= 2; x++) setBlock(ops, x, 3, 0, "iron_bars");
      setBlock(ops, -3, 2, 2, "torch");
      setBlock(ops, 3, 2, 2, "torch");
      return ops;
    },
  },
  {
    id: "end_shrine",
    label: "End Shrine & Beacon",
    hint: "End stone + purpur pillars + glowing beacon",
    build: () => {
      const ops: VoxelOp[] = [];
      for (let x = -3; x <= 3; x++)
        for (let z = -3; z <= 3; z++) ops.push({ x, y: 0, z, block: Math.abs(x) === 3 || Math.abs(z) === 3 ? "end_stone_bricks" : "end_stone" });
      for (const [px, pz] of [[-3, -3], [3, -3], [-3, 3], [3, 3]]) {
        for (let y = 1; y <= 4; y++) ops.push({ x: px, y, z: pz, block: "purpur_pillar" });
        ops.push({ x: px, y: 5, z: pz, block: "sea_lantern" });
      }
      box(ops, -1, 1, -1, 1, 1, 1, "iron_block");
      setBlock(ops, 0, 2, 0, "beacon");
      return ops;
    },
  },
  {
    id: "enchant_room",
    label: "Enchanting Sanctuary",
    hint: "Bookshelf ring + enchanting table + soul light",
    build: () => {
      const ops: VoxelOp[] = [];
      box(ops, -3, 0, -3, 3, 0, 3, "deepslate_bricks");
      for (let x = -2; x <= 2; x++) {
        ops.push({ x, y: 1, z: -2, block: "bookshelf" });
        ops.push({ x, y: 2, z: -2, block: "bookshelf" });
      }
      for (let z = -1; z <= 1; z++) {
        ops.push({ x: -2, y: 1, z, block: "bookshelf" });
        ops.push({ x: 2, y: 1, z, block: "bookshelf" });
      }
      setBlock(ops, 0, 1, 0, "enchanting_table");
      setBlock(ops, -2, 2, 1, "soul_lantern");
      setBlock(ops, 2, 2, 1, "soul_lantern");
      return ops;
    },
  },
  {
    id: "beacon_pyramid",
    label: "Beacon Pyramid",
    hint: "Diamond/gold/emerald tier pyramid + beacon",
    build: () => {
      const ops: VoxelOp[] = [];
      box(ops, -3, 0, -3, 3, 0, 3, "emerald_block");
      box(ops, -2, 1, -2, 2, 1, 2, "gold_block");
      box(ops, -1, 2, -1, 1, 2, 1, "diamond_block");
      setBlock(ops, 0, 3, 0, "beacon");
      return ops;
    },
  },
  {
    id: "cave_mouth",
    label: "Cave Mouth Arch",
    hint: "Rocky mossy arch entrance w/ torches",
    build: () => {
      let ops: VoxelOp[] = [];
      box(ops, -4, 0, -2, 4, 5, 2, "stone");
      ops = clear(ops, -2, 0, -2, 2, 3, 2);
      setBlock(ops, -3, 0, 2, "mossy_cobblestone");
      setBlock(ops, 3, 0, 2, "mossy_cobblestone");
      setBlock(ops, -2, 2, 2, "torch");
      setBlock(ops, 2, 2, 2, "torch");
      setBlock(ops, 0, 4, 1, "lantern[hanging=true]");
      return ops;
    },
  },
  {
    id: "rest_camp",
    label: "Campfire Rest Camp",
    hint: "Lit campfire + log benches + barrel + hay",
    build: () => {
      const ops: VoxelOp[] = [];
      ops.push({ x: 0, y: 0, z: 0, block: "campfire" });
      for (const x of [-1, 0, 1]) ops.push({ x, y: 0, z: -2, block: "spruce_log" });
      for (const z of [-1, 0, 1]) ops.push({ x: 2, y: 0, z, block: "spruce_log" });
      ops.push({ x: -2, y: 0, z: 0, block: "barrel" });
      ops.push({ x: -2, y: 0, z: 1, block: "crafting_table" });
      ops.push({ x: 0, y: 0, z: 2, block: "hay_block" });
      ops.push({ x: -2, y: 1, z: 0, block: "lantern" });
      return ops;
    },
  },
  {
    id: "tnt_trap",
    label: "TNT Trap Stack",
    hint: "Dramatic TNT pyramid w/ redstone & target",
    build: () => {
      const ops: VoxelOp[] = [];
      box(ops, -1, 0, -1, 1, 0, 1, "tnt");
      setBlock(ops, 0, 1, 0, "tnt");
      setBlock(ops, -1, 1, 0, "redstone_block");
      setBlock(ops, 1, 1, 0, "target");
      setBlock(ops, 0, 2, 0, "torch");
      return ops;
    },
  },
  { id: "oak_tree", label: "Oak Tree", hint: "Full Minecraft oak tree canopy", build: () => makeTree(0, 0, 5) },
  { id: "spruce_tree", label: "Spruce Pine Tree", hint: "Tall layered taiga pine tree", build: () => makeTree(0, 0, 6, "spruce_log", "spruce_leaves", true) },
  { id: "cherry_tree", label: "Cherry Blossom Tree", hint: "Pink blooming cherry tree", build: () => makeTree(0, 0, 5, "cherry_log", "cherry_leaves") },
  { id: "cactus_patch", label: "Desert Cactus Patch", hint: "Sand base + 3 desert cacti", build: () => {
    const ops: VoxelOp[] = [];
    box(ops, -2, 0, -2, 2, 0, 2, "sand");
    for (let y = 1; y <= 3; y++) ops.push({ x: 0, y, z: 0, block: "cactus" });
    for (let y = 1; y <= 2; y++) ops.push({ x: -2, y, z: 1, block: "cactus" });
    ops.push({ x: 2, y: 1, z: -1, block: "cactus" });
    return ops;
  } },
  { id: "well", label: "Village Well", hint: "Cobble well w/ water & lantern", build: () => makeWell(0, 0) },
  {
    id: "market_stall",
    label: "Market Stall",
    hint: "Striped awning booth w/ barrels & cake",
    build: () => {
      const ops: VoxelOp[] = [];
      for (const cx of [-2, 2])
        for (let y = 0; y <= 2; y++) ops.push({ x: cx, y, z: 0, block: "oak_log" });
      for (let x = -2; x <= 2; x++) {
        ops.push({ x, y: 3, z: -1, block: x % 2 === 0 ? "red_wool" : "yellow_wool" });
        ops.push({ x, y: 3, z: 0, block: x % 2 === 0 ? "red_wool" : "yellow_wool" });
        ops.push({ x, y: 3, z: 1, block: x % 2 === 0 ? "red_wool" : "yellow_wool" });
      }
      ops.push({ x: -1, y: 0, z: 0, block: "barrel" });
      ops.push({ x: 0, y: 0, z: 0, block: "crafting_table" });
      ops.push({ x: 1, y: 0, z: 0, block: "hay_block" });
      ops.push({ x: 0, y: 1, z: 0, block: "cake" });
      ops.push({ x: 2, y: 2, z: 1, block: "lantern" });
      return ops;
    },
  },
  {
    id: "dance_plaza",
    label: "Rainbow Dance Plaza",
    hint: "Colorful wool floor + bunting + campfire",
    build: () => {
      const cols = ["red_wool", "yellow_wool", "light_blue_wool", "magenta_wool", "lime_wool"];
      const ops: VoxelOp[] = [];
      for (let x = -3; x <= 3; x++)
        for (let z = -2; z <= 2; z++) ops.push({ x, y: 0, z, block: cols[Math.abs(x + z) % cols.length] });
      for (let y = 1; y <= 4; y++) {
        ops.push({ x: -3, y, z: -2, block: "oak_log" });
        ops.push({ x: 3, y, z: -2, block: "oak_log" });
      }
      for (let x = -2; x <= 2; x++) ops.push({ x, y: 4, z: -2, block: cols[Math.abs(x) % cols.length] });
      ops.push({ x: 0, y: 1, z: 0, block: "campfire" });
      return ops;
    },
  },
  {
    id: "hedge_wall",
    label: "Privacy Hedge Wall",
    hint: "7-wide cobble + oak leaf wall w/ lantern",
    build: () => {
      const ops: VoxelOp[] = [];
      for (let x = -3; x <= 3; x++) {
        ops.push({ x, y: 0, z: 0, block: "cobblestone" });
        ops.push({ x, y: 1, z: 0, block: "oak_leaves" });
        ops.push({ x, y: 2, z: 0, block: "oak_leaves" });
      }
      for (let y = 0; y <= 2; y++) {
        ops.push({ x: -3, y, z: 0, block: "oak_log" });
        ops.push({ x: 3, y, z: 0, block: "oak_log" });
      }
      ops.push({ x: -3, y: 3, z: 0, block: "lantern" });
      ops.push({ x: 3, y: 3, z: 0, block: "lantern" });
      return ops;
    },
  },
];

(window as unknown as Record<string, unknown>).__MC_TEMPLATES__ = {
  PROP_TEMPLATES,
  STRUCTURE_TEMPLATES,
};
