# kmanincraftghhj22

Minecraft-native vertical Shorts studio combining:
- Real Java-textured voxel worlds, mobs, N8AO + bloom + atmospheric post-processing (`src/minecraft/`, `src/director/`)
- Gaussian-smoothed / eased camera choreography (`direction.ts` + `scripts/mcshort/autokey.py`)
- Signature custom 64x64 main-character skins (`assets/skins/wide/`) with authentic Java villager/player/mob side characters
- Automated Edge-TTS (`scripts/tts.py`), PocketSphinx forced word alignment (`scripts/narration.py`), procedural SFX/BGM mixing (`scripts/sound.py`), and crisp 2D pixel `<Captions>`
- Chunked GitHub Actions rendering with on-demand vanilla Mojang jar extraction (`scripts/setup_assets.py`)

See [AGENTS.md](AGENTS.md) and [ENGINE.md](ENGINE.md) for commands and full engine documentation.
