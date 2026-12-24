# Plan — The Player Who Sold Everything For A Zombie

- Topic: server-lore, 29 shots, 5 set variants (market-day, market-dusk, market-night, market-dawn, market-cured).
- Hero: Sam (wide/server_hero). Mr. Wren: zombie_villager -> villager (librarian overlays). Antagonists/witnesses: King Villager (villager), iron golem, witch (cleric villager with potion).
- Premise: Sam sold every diamond for a golden apple and a cage for a zombie librarian. The King gives him three days to cure Mr. Wren or the golem will smash him. The library has no answer; a witch gives him a weakness potion; he is afraid to use it. On day three, with the golem's arm raised, he throws it and feeds the last apple.
- Beat map: hook/cage 01-04; King's deadline 05-08; library search 09-12; witch 13-16; days one-two 17-18; day three/golem 19-21; last-resort cure 22-24; reaction/CTA 25-26.
- Pipeline: build sets (cage + tree ring + fog) -> build autokey -> stage -> gate/preflight -> standalone Tester HTML for owner review -> CI draft audit when requested.

- Round 3 (owner critique): 29 shots / 260 words / 61.5s. Fixed: shot 26 extended celebration (sub_shots), global burst allowlist, shot 08 apple held, shot 15 grey-liquid overlay + chest handoff + wider camera, shot 23 full rework (locked camera, golem pointing, Sam look/nod/lookup), golem kept in shot 24 with visible purple splash, shot 29 bursts trimmed.
- Status: gate PASS (0 FAIL / 44 WARN), preflight 0 FAIL / 1 WARN, typecheck + test_direction pass; standalone Tester HTML rebuilt and copied to Desktop subq-film-4; dispatched chunked render on branch film/sl-zombie-apple.
- Next: after Film #4 render ships, remaster Film #9 (the-player-who-kept-waiting-at-the-nether-portal), then #10, #11, #13, #14. Shipped: #5-#8, #12.
- **SHIPPED 2026-12-24:** GitHub Actions run 51479489043 green (all 11 chunk jobs + join/publish). MP4: https://github.com/Mellow048/kmanincraftghhj22/releases/download/render-141/ThePlayerWhoSoldEverythingForAZombie.mp4 (39.3 MB). Qwen step skipped after CRITIC_OFFLINE HTTP 503; Offline Critic Self-Audit recorded in review.md.
