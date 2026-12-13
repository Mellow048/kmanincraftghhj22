# Minecraft Vanilla Lore & World Truths (Sub-30 Model Guardrail)

Before outlining any Minecraft story, verify every mob rule and physical space against vanilla behavior so viewers never comment *"that's not how Minecraft works!"*

## 1. Hard Vanilla Mechanics (Never Break)

| Mob / Mechanic | Real Vanilla Rule | What to Do Instead of Hallucinating |
|---|---|---|
| **Piglins & Sunlight** | **Piglins do NOT burn in sunlight.** Piglins zombify into Zombified Piglins in the Overworld after 15 seconds **even in total shade, indoors, or at night**. | For a **"fears / burns in the sun"** story, use **Vampire Villagers** (`mob="villager", vampire=True` uneven pale sun-shy skin), **Zombies**, or **Skeletons**. |
| **Creepers & Cats** | Creepers are **terrified of Cats and Ocelots** and flee on sight. | If a creeper hides a cat, keep that vanilla tension intact (hiding the secret!). |
| **Endermen & Water** | Endermen **take damage from water and rain** and teleport away instantly. | Keep Endermen dry or give clear roof/umbrella/doorway beats when it rains. |
| **Iron Golems** | Tall, heavy protectors; **never crouch**; offer **poppies** to friendly villagers. | Use normal stance + `reach(target=...)` + `headDrop` + `present`. |
| **Village Layout** | Villages are sprawling multi-zone neighborhoods (cottages, farms, market stalls, wells, paths, interiors), NEVER one flat single-row wall of doors. | Use distinct zones or isolated `.voxel.json` sets (`house-int`, `cave`, `plaza`, `alley`, `mouth`). |

## 2. Setting Truthfulness (Zero Outdoor "Kitchen" Re-Use)

- If a beat happens **inside a house** (`bedroom`, `kitchen`, `at the table`, `plates`, `under the bed`), stage a real interior set via **`Stage.add_house_interior(...)`** — never reuse an outdoor street corner!
- If a beat happens inside an **underground mountain cave** (`cavern`, `waterfall`, `lava`, `creeper town`), stage a real multi-tier stepped cavern via **`Stage.add_cavern(...)`** — never a 3-block-tall flat brick tunnel!
- Always place **physical props on surfaces** (`plate_iron` dinner plates on the `oak_slab_top` table with `cod` item props on top) instead of narrating objects that aren't in the frame.
