# Plan — I Dug A Water Moat Around My House And Everyone Thought I Was Crazy

## 1. Premise, Hook & Loop
- **Premise:** Leo digs a 2-block-wide water moat around his house while villagers laugh and assume he's just crazy fast at rebuilding — until a pack of creepers sneaks past the blind sleeping Iron Golem and blows up the whole street!
- **MC-Logic Running Gag:** Vanilla Iron Golems ignore Creepers (literally sleeping `ZZZ` while creepers walk past!) + water cancels Creeper explosion block damage.
- **Seamless Loop:** Shot `30` returns visually to `hero-house-day` Shot `01` exact framing, positions, and held `iron_shovel` (`"and that's why..."` → `"Why did I flood my own front yard..."`).

## 2. Reference Study Ledger
- `topics/in-this-town/reference/the-player-who-sold-everything-for-a-zombie/` (`MAKING_A_VIDEO_THAT_IS_NOT_BORING.md`): Applied 7-step verb choreography, upright props, `server-shaders`, vanilla NameTags, and 3/4 diagonal staging.
- `topics/in-this-town/reference/creeper-parents/`: Applied real vanilla Minecraft mob rules (Iron Golems ignore Creepers; water absorbs explosion damage; creepers have NO arms) to drive comedy & climax.
- `topics/in-this-town/reference/monster-village-part-1/` (`README.md`, `175s` runtime): Applied bright daylight Frame-0 paradox, new situation every ~8s, clue callbacks like the outward door bar, and early-plant → dawn role-reversal payoff.

## 3. 6-Point Baseline Scorecard
- Frame-0 Mute Test (digging moat + water + skeptical villagers): `1/1`
- Real MC-Logic Running Gag (blind sleeping golem): `1/1`
- Escalation Ladder (1 house blast → suspicion → pack raid → houses 1 by 1 → fake-out → double-tap): `1/1`
- Physical Continuity (no same-set teleports, real wading `y=-0.55`, persistent ruins sets): `1/1`
- Literal Show-It FX (`iron_shovel` dig, `water_bucket` pour, `shield`, `make_boom`, `eyelids` blink): `1/1`
- Earned Payoff & Seamless Visual Loop (`30 -> 01`): `1/1`
- **Total: `6/6`**

## 4. 7-Step Key-Verb Action Plan
- `dig` (`01`, `02`, `29`): hold `iron_shovel` -> wind up -> reach down -> contact dirt -> dirt burst -> wipe brow.
- `pour` (`03`): hold `water_bucket` -> lean over moat lip -> tip/pour -> tossed blue arc -> splash burst -> settle dry.
- `house blast` (`08`, `14`, `15`): creeper approaches wall -> fuse swell/white -> `make_boom` w/ `cells` flying debris -> smoke clears -> persistent `town-ruins-*` crater set -> villagers flee.
- `shield fake-out` (`21`, `24`, `25`, `26`): door opens -> step out w/ 3D `shield` -> face creeper in moat -> `HISS` swell/white -> `BOOM!` + feathered `eyelids` squint shut -> blink open alive & unscratched.

## 5. Burst Allowlist
- Shot `01`: dirt chunks kicked up as Leo digs the moat (`cause: "moat_dig_dirt"`).
- Shot `02`: dirt chunks from shovel digging along the front trench (`cause: "moat_dig_dirt"`).
- Shot `03`: water splash as Leo pours fresh water bucket into the moat (`cause: "moat_water_pour"`).
- Shot `20`: blue water splashes as both creepers step down into the flooded moat (`cause: "creeper_moat_splash"`).
- Shot `29`: dirt chunks as villagers frantically dig moats around their ruined houses (`cause: "villager_moat_dig"`).
- Shots `08`, `14`, `15`, `24`, `25`, `27`: real `raw.booms` (`make_boom(...)` — creeper swell, white flash, explosion smoke/water puffs, and flying house debris!).
