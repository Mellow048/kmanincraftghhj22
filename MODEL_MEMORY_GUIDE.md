# Model Memory Guide

For any AI coding agent (any vendor, any context size) arriving with no history of this project.
Continuity lives in files, not in any model's memory; chat history is disposable.
This guide is generic and rarely changes. Project-specific facts go in PROJECT_STATE.md.

## Quick rules (if you read nothing else)
1. Read PROJECT_STATE.md and start from its "Immediate Next Action" (unless the user asks for something else).
2. Check the records before redoing anything: verified facts, passing tests, failed approaches, finished setup.
3. Read in slices and cap tool output; your usable context is smaller than advertised.
4. Write findings to PROJECT_STATE.md as they happen; sessions can end without warning.
5. After any reset or compaction, re-read these two files. Never start over.

## 1. Start of every session (~3k tokens)
1. Read this file (just "Quick rules" if your context is tiny), then PROJECT_STATE.md in full. Read anything else only when needed. Also read the project's instruction file (AGENTS.md, CLAUDE.md, GEMINI.md, ...) if your tool did not load it.
2. Compare the record with reality (skip git steps if this is not a git repo): `git status --short`, `git log --oneline -5`. If HEAD differs from "Based on commit", or there are uncommitted changes the file does not mention, run `git diff --stat <recorded-sha>..HEAD` and re-verify only what those changes touch. If the recorded commit no longer exists, treat every [verified] item as [claimed].
3. Tell the user in 4 lines or fewer: objective, what is verified, what is in progress, next action. Then do the user's request; if they gave none, continue from "Immediate Next Action". If the request changes the objective, update PROJECT_STATE.md first. Do not restart or re-plan from scratch.
4. If PROJECT_STATE.md is missing, build it first from a bounded audit (root listing, README, manifests/CI config, `git log --oneline -10`).

Precedence when sources conflict: the user's current instructions > project instruction files > this guide > PROJECT_STATE.md > DECISIONS.md > WORK_LOG.md > claims from earlier chats or models. Code and fresh command output outrank every document; if a document is wrong, fix it.

## 2. Context hygiene
Assume your usable context is about half the advertised size and that tool output is what fills it. Spend at most ~20% of context on orientation.
- Locate, then read: `rg`/`grep -n`, then line ranges. Never read whole lockfiles or generated, minified, or vendored files.
- Cap output: `| head -50`, `| tail -50` (or your shell's equivalent); `git diff --stat` before `git diff <file>`; `rg -l` before `rg -n`. Send long logs to a file and read only the failing part.
- No repository-wide scans; start from "Important Files".
- Write each important finding into PROJECT_STATE.md as soon as you have it (1–3 lines). Quote only the 1–3 decisive lines of any log.
- Keep memory files small. When PROJECT_STATE.md passes ~100 lines, move finished items to WORK_LOG.md as one-liners (create it if missing).
- Tool-specific memory features may supplement these files, never replace them.

## 3. Anti-repetition
Before investigating, installing, building, or testing, check PROJECT_STATE.md.
- Verified facts: do not recheck unless files they depend on changed since the recorded commit/date.
- Passing verification: rerun only if the files it covers changed (`git diff --stat <sha> -- <paths>`) or the recorded result was FAIL or partial.
- Failed approaches: do not retry without the new evidence named in the entry.
- Setup: if "Environment" says it is done, run its quick check; do not reinstall or rebuild.
- Do not ask the user for anything already recorded.
- Investigation limit: after 3 failed attempts, or ~10 tool calls with no new evidence, stop. Record what is known, what is missing, and what you ruled out; then change method or switch to another task.

## 4. Checkpoints
Update PROJECT_STATE.md when any of these happens, not later: feature finished; bug diagnosed; fix verified; test failed and cause found; technical decision made; approach abandoned; environment quirk found; before a long-running or risky command; before ending a session. Skip trivial commands; a checkpoint is a few lines, not a narrative. Sessions can end without warning, so never leave important state only in the conversation.
On every update, refresh the header (Last updated, Based on commit). The file must always allow a cold start: objective, done, in progress (including uncommitted or half-done files), remaining, key files, decisions, known bugs, failed approaches, last verification (what, how, result, limits), exact next action.

## 5. After compaction, truncation, reset, or handoff
Signs: a summary replaced earlier history; you cannot recall the objective or what is done; tool results vanished; this is a new session or a new model.
1. Stop. Do not redo finished work.
2. Re-read this file and PROJECT_STATE.md; repeat section 1, step 2.
3. If recent work is missing from the file, reconstruct it from `git diff` / `git log`, record it as [claimed], and verify only what you need.
4. Continue with the user's latest request, or "Immediate Next Action".

## 6. Evidence and writing rules
- Tag facts others will rely on (commands, status, bugs): [verified YYYY-MM-DD] = you observed it (give command and result); [claimed] = from a document, comment, earlier agent, or inference; [unknown] = not checked. Promote a claim only by observing it yourself. Never write a guess as fact, and never trust a note just because it is written down.
- Write for a reader with no history, who cannot ask the previous agent and does not know which model wrote the note: absolute dates (YYYY-MM-DD), repo-relative paths, exact commands; no "earlier", "recently", "as discussed". Edit in place; do not append transcripts.
- Never write secrets. Name environment variables, not their values.

## 7. Parallel agents and git
If PROJECT_STATE.md has changes you did not make, or git shows concurrent work, merge; do not overwrite. Follow the project's git rules; do not commit or push unless the user or project instructions say so.
----- END APPENDIX A -----
