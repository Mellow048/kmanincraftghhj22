#!/usr/bin/env python3
"""
cleanup_repo.py — Safe, dry-run-by-default repo declutter report & optional cleaner.

Reports what is crowding `kmanincraftghhj22` WITHOUT touching anything unless you pass
explicit `--apply` plus one or more targeted flags:
  --clean-out         Remove regenerable `out/smoke` and `out/patch_work` caches
  --prune-worktrees   Run `git worktree prune` (removes stale metadata only)
  --delete-pelican    Delete remote `origin/arena/*` branches whose tip commit is pelican-SVG spam
                      (requires `--apply --yes-remote` to push deletions to GitHub!)

Never deletes `projects/`, `topics/*/reference/`, `unfinished/`, or real film branches!
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _du_mb(path: Path) -> float:
    if not path.exists():
        return 0.0
    total = 0
    for p in path.rglob("*"):
        if p.is_file() and not p.is_symlink():
            try:
                total += p.stat().st_size
            except OSError:
                pass
    return total / (1024 * 1024)


def _git(*args: str) -> str:
    res = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    return res.stdout.strip()


def find_pelican_branches() -> list[str]:
    refs = _git("for-each-ref", "--format=%(refname:short)", "refs/remotes/origin/arena/").splitlines()
    spam: list[str] = []
    for ref in refs:
        if not ref:
            continue
        subj = _git("log", "-1", "--format=%s", ref)
        if "pelican" in subj.lower():
            spam.append(ref)
    return spam


def main() -> int:
    ap = argparse.ArgumentParser(description="Inspect and safely declutter kmanincraftghhj22")
    ap.add_argument("--apply", action="store_true", help="Actually perform selected cleanups")
    ap.add_argument("--clean-out", action="store_true", help="Delete regenerable out/smoke and out/patch_work")
    ap.add_argument("--prune-worktrees", action="store_true", help="Prune stale git worktree entries")
    ap.add_argument("--delete-pelican", action="store_true", help="Delete pelican-SVG spam origin/arena/* branches")
    ap.add_argument("--yes-remote", action="store_true", help="Confirm deleting remote GitHub branches")
    args = ap.parse_args()

    print("=== Kmanincraft Repo Clutter Audit (dry-run unless --apply) ===")
    for rel in ("out", "out/smoke", "out/patch_work", "unfinished", "projects", "topics"):
        p = ROOT / rel
        if p.exists():
            print(f"  {rel:<18} {_du_mb(p):7.1f} MB")
    print(f"  .git               {_du_mb(ROOT / '.git'):7.1f} MB")

    doc_lines = 0
    for p in ROOT.rglob("*.md"):
        s = str(p)
        if any(x in s for x in ("/node_modules/", "/.git/", "/projects/")):
            continue
        try:
            doc_lines += sum(1 for _ in p.open("r", encoding="utf-8", errors="ignore"))
        except OSError:
            pass
    print(f"  docs (*.md, non-projects): {doc_lines:,} lines")

    wt = _git("worktree", "list")
    prunable = [ln for ln in wt.splitlines() if "prunable" in ln]
    print(f"  git worktrees: {len(wt.splitlines())} total, {len(prunable)} prunable")
    for ln in prunable:
        print(f"    - {ln}")

    all_arena = [r for r in _git("for-each-ref", "--format=%(refname:short)", "refs/remotes/origin/arena/").splitlines() if r]
    pelican = find_pelican_branches()
    print(f"  remote arena/* branches: {len(all_arena)} total, {len(pelican)} pelican-SVG benchmark spam, {len(all_arena) - len(pelican)} real/other")
    if pelican:
        print(f"    sample spam: {', '.join(pelican[:5])} ...")

    workflows = sorted(p.name for p in (ROOT / ".github" / "workflows").glob("*.yml"))
    print(f"  GitHub workflows ({len(workflows)}): {', '.join(workflows)}")

    if not args.apply:
        print("\nDry run complete — nothing was deleted.")
        print("Suggested safe cleanups:")
        print("  python3 scripts/cleanup_repo.py --apply --clean-out --prune-worktrees")
        if pelican:
            print("  python3 scripts/cleanup_repo.py --apply --delete-pelican --yes-remote   # removes only pelican-SVG spam branches")
        return 0

    if args.clean_out:
        for rel in ("out/smoke", "out/patch_work"):
            target = ROOT / rel
            if target.exists():
                shutil.rmtree(target)
                print(f"removed {target}")
    if args.prune_worktrees:
        out = _git("worktree", "prune", "-v")
        print(out or "git worktree prune: clean")
    if args.delete_pelican:
        if not args.yes_remote:
            print("Refusing remote branch deletion without --yes-remote.")
            return 1
        for ref in pelican:
            branch = ref.removeprefix("origin/")
            res = subprocess.run(["git", "push", "origin", "--delete", branch], cwd=ROOT)
            if res.returncode != 0:
                print(f"failed to delete {branch}")
                return res.returncode
        print(f"deleted {len(pelican)} pelican spam remote branches.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
