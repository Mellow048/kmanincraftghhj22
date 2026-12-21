// Categorized Template Library for the Voxel Studio Mini Editor:
//   - Props: 1-block interactables (crafting table, furnace, chest, barrel, anvil, enchanting table, etc.) + story items
//   - Misc / Structures: multi-block voxel prefabs (Oak/Birch/Stone houses, Pillager Outpost Tower, Mini Village, Cave Mouth, Tree, Well, etc.)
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
  { id: "chest", label: "Chest (Animated Lid)", kind: "chest", hint: "Real 64×64 Minecraft chest" },
  { id: "crafting_table", label: "Crafting Table", kind: "block", block: "crafting_table", hint: "1×1 oak crafting block" },
  { id: "furnace", label: "Furnace", kind: "block", block: "furnace", hint: "1×1 stone furnace" },
  { id: "smoker", label: "Smoker", kind: "block", block: "smoker", hint: "1×1 wood-fired smoker" },
  { id: "barrel", label: "Barrel", kind: "block", block: "barrel", hint: "1×1 spruce barrel" },
  { id: "anvil", label: "Anvil", kind: "block", block: "anvil", hint: "1×1 iron anvil" },
  { id: "enchanting_table", label: "Enchanting Table", kind: "block", block: "enchanting_table", hint: "1×1 obsidian table" },
  { id: "lectern", label: "Lectern", kind: "block", block: "lectern", hint: "1×1 wooden lectern" },
  { id: "bookshelf", label: "Bookshelf", kind: "block", block: "bookshelf", hint: "1×1 library shelf" },
  { id: "jukebox", label: "Jukebox", kind: "block", block: "jukebox", hint: "1×1 music box" },
  { id: "brewing_stand", label: "Brewing Stand", kind: "block", block: "brewing_stand", hint: "1×1 potion stand" },
  { id: "bell", label: "Village Bell", kind: "block", block: "bell", hint: "1×1 hanging brass bell" },
  { id: "cake", label: "Cake", kind: "block", block: "cake", hint: "Half-height frosted cake" },
  { id: "lantern", label: "Lantern (Glowing)", kind: "block", block: "lantern", hint: "Warm iron lantern" },
  { id: "campfire", label: "Campfire (Lit)", kind: "block", block: "campfire", hint: "Cozy glowing campfire" },
  { id: "torch", label: "Torch", kind: "block", block: "torch", hint: "Classic wooden torch" },
  { id: "hay_block", label: "Hay Bale", kind: "block", block: "hay_block", hint: "Farm hay block" },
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
): VoxelOp[] {
  let ops: VoxelOp[] = [];
  const x0 = ox - Math.floor(w / 2),
    x1 = x0 + w - 1,
    z0 = oz - Math.floor(d / 2),
    z1 = z0 + d - 1;
  box(ops, x0, 0, z0, x1, 0, z1, floor);
  box(ops, x0, 1, z0, x1, h, z1, wall);
  ops = clear(ops, x0 + 1, 1, z0 + 1, x1 - 1, h, z1 - 1);
  // Corner logs
  for (const cx of [x0, x1])
    for (const cz of [z0, z1])
      for (let y = 1; y <= h; y++) setBlock(ops, cx, y, cz, trim);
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
  // Doorway + glass windows + lantern
  const mx = Math.floor((x0 + x1) / 2);
  ops = clear(ops, mx, 1, z1, mx, 2, z1);
  setBlock(ops, mx, 1, z1, "oak_door[half=lower,facing=north]");
  setBlock(ops, mx, 2, z1, "oak_door[half=upper,facing=north]");
  if (w >= 5) {
    setBlock(ops, x0 + 1, 2, z1, "glass");
    setBlock(ops, x1 - 1, 2, z1, "glass");
    setBlock(ops, mx, 2, z0, "glass");
  }
  setBlock(ops, mx + 1, 2, z1 + 1, "lantern");
  if (interior === "blacksmith") {
    setBlock(ops, x0 + 1, 1, z0 + 1, "furnace");
    setBlock(ops, x0 + 2, 1, z0 + 1, "anvil");
    for (let y = 1; y <= h + 4; y++) setBlock(ops, x0 + 1, y, z0, "cobblestone");
  } else if (interior === "bakery") {
    setBlock(ops, x1 - 1, 1, z0 + 1, "smoker");
    setBlock(ops, x1 - 2, 1, z0 + 1, "crafting_table");
    setBlock(ops, x0 + 1, 1, z0 + 1, "barrel");
  } else {
    setBlock(ops, x0 + 1, 1, z0 + 1, "crafting_table");
    setBlock(ops, x1 - 1, 1, z0 + 1, "bookshelf");
  }
  return ops;
}

function makeTree(ox: number, oz: number, h = 5): VoxelOp[] {
  const ops: VoxelOp[] = [];
  for (let y = 0; y < h; y++) ops.push({ x: ox, y, z: oz, block: "oak_log" });
  for (let x = ox - 2; x <= ox + 2; x++)
    for (let z = oz - 2; z <= oz + 2; z++)
      for (let y = h - 2; y <= h; y++) {
        const edge = Math.abs(x - ox) === 2 && Math.abs(z - oz) === 2;
        if (edge && y === h) continue;
        if (x === ox && z === oz && y < h) continue;
        ops.push({ x, y, z, block: "oak_leaves" });
      }
  for (let x = ox - 1; x <= ox + 1; x++)
    for (let z = oz - 1; z <= oz + 1; z++)
      if (!(Math.abs(x - ox) === 1 && Math.abs(z - oz) === 1))
        ops.push({ x, y: h + 1, z, block: "oak_leaves" });
  return ops;
}

function makeWell(ox: number, oz: number): VoxelOp[] {
  let ops: VoxelOp[] = [];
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
  // Stone base 7x7
  box(ops, -3, 0, -3, 3, 2, 3, "cobblestone");
  ops = clear(ops, -2, 1, -2, 2, 2, 2);
  // Dark oak corners & plank shaft up to y=11
  box(ops, -2, 3, -2, 2, 10, 2, "birch_planks");
  ops = clear(ops, -1, 3, -1, 1, 10, 1);
  for (const cx of [-2, 2])
    for (const cz of [-2, 2])
      for (let y = 0; y <= 11; y++) setBlock(ops, cx, y, cz, "dark_oak_log");
  // Watch deck overhang
  box(ops, -4, 11, -4, 4, 11, 4, "dark_oak_planks");
  for (let x = -4; x <= 4; x++) {
    setBlock(ops, x, 12, -4, "dark_oak_log");
    setBlock(ops, x, 12, 4, "dark_oak_log");
  }
  for (let z = -4; z <= 4; z++) {
    setBlock(ops, -4, 12, z, "dark_oak_log");
    setBlock(ops, 4, 12, z, "dark_oak_log");
  }
  // Roof posts + pyramid cap
  for (const cx of [-3, 3])
    for (const cz of [-3, 3])
      for (let y = 12; y <= 15; y++) setBlock(ops, cx, y, cz, "dark_oak_log");
  box(ops, -4, 16, -4, 4, 16, 4, "cobblestone");
  box(ops, -3, 17, -3, 3, 17, 3, "dark_oak_planks");
  box(ops, -2, 18, -2, 2, 18, 2, "dark_oak_planks");
  // Front door, iron bar windows, corner torches
  ops = clear(ops, 0, 1, 3, 0, 2, 3);
  setBlock(ops, 0, 6, 2, "iron_bars");
  setBlock(ops, 0, 6, -2, "iron_bars");
  setBlock(ops, 2, 6, 0, "iron_bars");
  setBlock(ops, -2, 6, 0, "iron_bars");
  for (const [tx, tz] of [[-4, -4], [4, -4], [-4, 4], [4, 4]]) setBlock(ops, tx, 13, tz, "torch");
  return ops;
}

export const STRUCTURE_TEMPLATES: StructureTemplate[] = [
  { id: "house_oak", label: "Oak Village House", hint: "Cozy 7×6 cottage w/ door & table", build: () => makeHouse(0, 0, 7, 6, 3, "oak_planks", "oak_log", "spruce_planks", "cobblestone", "cottage") },
  { id: "house_birch", label: "Birch Bakery House", hint: "Tall 6×6 bakery w/ smoker & barrel", build: () => makeHouse(0, 0, 6, 6, 4, "birch_planks", "birch_log", "bricks", "stone_bricks", "bakery") },
  { id: "house_stone", label: "Stone Blacksmith", hint: "6×5 forge house w/ chimney & anvil", build: () => makeHouse(0, 0, 6, 5, 3, "stone_bricks", "deepslate", "cobbled_deepslate", "cobblestone", "blacksmith") },
  { id: "pillager_tower", label: "Pillager Outpost Tower", hint: "Tall 9×9 watchtower w/ lookout deck", build: makePillagerTower },
  {
    id: "mini_village",
    label: "Whole Mini Village",
    hint: "3 houses + central well + dirt path + trees",
    build: () => {
      const ops: VoxelOp[] = [];
      for (let x = -14; x <= 14; x++)
        for (let z = -2; z <= 2; z++) ops.push({ x, y: -1, z, block: "dirt_path" });
      for (let z = -10; z <= 10; z++)
        for (let x = -2; x <= 2; x++) ops.push({ x, y: -1, z, block: "dirt_path" });
      ops.push(...makeWell(0, 0));
      ops.push(...makeHouse(-9, -7, 7, 6, 3, "oak_planks", "oak_log", "spruce_planks", "cobblestone", "cottage"));
      ops.push(...makeHouse(9, -7, 6, 6, 4, "birch_planks", "birch_log", "bricks", "stone_bricks", "bakery"));
      ops.push(...makeHouse(0, 9, 6, 5, 3, "stone_bricks", "deepslate", "cobbled_deepslate", "cobblestone", "blacksmith"));
      ops.push(...makeTree(-12, 7, 5));
      ops.push(...makeTree(12, 7, 5));
      for (const lx of [-5, 5]) {
        ops.push({ x: lx, y: 0, z: 3, block: "oak_log" });
        ops.push({ x: lx, y: 1, z: 3, block: "oak_log" });
        ops.push({ x: lx, y: 2, z: 3, block: "lantern" });
      }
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
  { id: "oak_tree", label: "Oak Tree", hint: "Full Minecraft oak tree canopy", build: () => makeTree(0, 0, 5) },
  { id: "well", label: "Village Well", hint: "Cobble well w/ water & lantern", build: () => makeWell(0, 0) },
  {
    id: "market_stall",
    label: "Market Stall",
    hint: "Striped awning booth w/ barrels & lantern",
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
    hint: "Colorful wool floor + bunting + cake",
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
