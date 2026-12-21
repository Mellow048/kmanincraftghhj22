# Character Registry

Keep mob roles, skins, and traits distinct across episodes (`build_cast` skins must never collide inside one short):
- `skeleton` (`hero` in `skeleton-and-chained-dog`): Lonely cave-dwelling skeleton; scared of dogs at first, gentle once he notices the chain.
- `stray_dog` (`wolf` in `skeleton-and-chained-dog`): Chained hungry stray dog; ears fixed in `models.ts` (`at: [0,0,0]`).
- `iron_golem` (village guard): Suspicious night patrol golem; inspects behind oak tree via POV before shrugging off.
- Cast presets in `scripts/prefabs.py`: `villager_farmer`, `villager_librarian`, `kid_blue`, `itt_girl`, etc.
- `the-player-who-sold-everything-for-a-zombie` (Film #4): Sam (hero, `wide/server_hero`), Kai (`wide/server_griefer`), Nora (`wide/server_friend_a`), Mr. Wren (`zombie_villager` + librarian overlays → `villager` librarian), iron golem; sets `market-day/dusk/night/dawn/cured`.
