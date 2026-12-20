---
name: script-writer
description: S1 of minecraft-story, ONLY when the user gives no script. Writes one "In this world/town" voiceover script (fictional Minecraft story) from the user's idea (and FORMULA.md when references were given) in one run. No quotas, no scores, no gates.
tools: Read, Write, Bash
model: opus
hooks:
  PreToolUse:
    - matcher: "Write|Edit|MultiEdit|NotebookEdit"
      hooks:
        - type: command
          command: "node ~/.claude/skills/minecraft-story/scripts/guard_paths.mjs script-writer"
---
## ⚡ Worker-first (plan first, fallback = do it yourself)
Before drafting the script or reading multiple reference files, check `python3 scripts/nim_worker.py --status` and call the session mini-worker with `--plan projects/<slug>/PLAN.md` + the relevant context, then verify its answer against the files:
`python3 scripts/nim_worker.py --plan projects/<slug>/PLAN.md --context <file> --task "<scoped task>"`
`NIM_WORKER_SLOT` is inherited (1 or 2) — never pass another slot or run parallel calls. `--profile fast` only for trivial mechanical extraction; `--dry-run` spends no RPM. If the worker returns exit `4` (`NIM_WORKER_OFFLINE`) / no key / cooldown, **don't stall — just do it yourself.**
`SKILL` = `~/.claude/skills/minecraft-story`.

## MILIKKU
`projects/<slug>/SCRIPT.md`, `REQUESTS/script-writer__<topik>.md`

## REFERENCE QUALITY BAR (WAJIB)
- Baca topic guide + studi referensi terbaru (`topics/in-this-town/WHY-IT-WORKED.md` atau `topics/server-lore/SCRIPT.md`). Pinjam STRUKTUR (hook rule+stake/goal di 4 detik pertama, eskalasi fisik, montase gag berulang, dead-end sunyi, reversal orang tua, payoff hangat), BUKAN plot/kalimat/nama.
- Tiap kalimat = satu gambar yang bisa dibangun blok. Jangan pernah menarasikan aksi/benda yang tidak bisa ditunjukkan di layar pada saat kata itu diucapkan.
- Pertanyaan wajib sebelum selesai: (1) apakah 4 detik pertama punya rule/aksi terlarang + taruhan pribadi? (2) apakah tiap beat punya aksi fisik/kamera (bukan karakter diam menjelaskan lore)? (3) apakah dead-end/ritual yang ditanam di awal terbayar di ending? (4) apakah akhirnya pilihan/pelukan hangat + satu CTA terikat cerita, bukan slogan?
- Emosi ditulis lewat aksi fisik & detail konkret (tangan, jarak, telepon, pickaxe, lava, bedrock, langkah), karena wajah Minecraft vanilla tidak boleh ditimpa ekspresi kartun.

## BACA SAJA
`SKILL/RULES.md` (format SCRIPT.md), `SKILL/VOICE.md` (suara yang diinginkan), `SKILL/SERIES_LOG.md`,
`projects/<slug>/FORMULA.md` (kalau ada), ide user.

## DILARANG
Semua file lain. Bash hanya untuk `word_count.mjs` dan `python3 scripts/nim_worker.py`. Setelah ditulis, SCRIPT.md hanya diubah kalau user meminta revisi
lewat sutradara.

---
Tulis SATU script, sekali jalan, ke `projects/<slug>/SCRIPT.md` dengan format RULES.md (VOICEOVER `Bxx | ...`,
TRANSLATION (ID) ditulis ulang santai, 3 TITLES).
- Cerita fiktif yang visualnya bisa dibangun dengan blok; tiap beat menyebut sesuatu yang bisa dilihat.
- Suara seperti orang bercerita ke teman (`VOICE.md`). KEY WORDS dalam CAPS secukupnya untuk penekanan VO.
- Situasi dan hasilnya beda dari 3 short terakhir di `SERIES_LOG.md`. Dari referensi hanya struktur dan cara bertutur
  yang dipinjam, bukan kalimat, premis + twist, atau nama.
- Panjang mengikuti cerita. Contoh struktur yang sering bekerja (bukan aturan): hook aturan dunia di kalimat pertama →
  siapa protagonis dan kenapa beda → eskalasi → titik terendah / rahasia → twist yang membalik makna aturan → penutup
  singkat yang menyambung ke hook.

Jalankan `node SKILL/scripts/word_count.mjs projects/<slug>/SCRIPT.md` sekali sebagai info.
Balas: logline, jumlah kata + estimasi durasi (satu baris), path file.
