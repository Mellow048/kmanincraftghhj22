"""mcshort.build: the one build command for a Minecraft-mode short.

  python scripts/mcshort/build.py <slug> [sections] [--base B] [--no-gate] [--no-auto]
      sections   "3" or "2,3" (default: all). Each section n runs projects/<slug>/anim/sec_<a>_<b>.py build(S);
                 a missing module leaves its shots to the auto-keyer / placeholders.
      --base     public/mc-preview/<slug>/<B> (default "short"; a keyer of section n uses key-<n>).
  Order: section modules (hand keys) -> anim/autokey.json for shots no module keyed -> placeholders -> write ->
  framing check -> mcq gate on every keyed shot. A section module that keys a shot outside its section, or re-keys
  one an earlier section keyed, stops the build (one owner per shot).
"""
import importlib
import importlib.util
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mcshort import autokey, core  # noqa: E402


def placeholder_report(missing, want, fps=30):
    """The FAIL line for shots nobody staged, or None when every shot is keyed.

    A placeholder is an anchor camera over an empty set with no cast: it passes the gate and renders as nothing.
    in-this-town-nobody-ever-sees-me-leave 2026-12-05 shipped with 14 of 30 shots like this (41 s of empty gate,
    including the whole twist and payoff) and the build still printed PASS.
    """
    if not missing:
        return None
    frames = sum(core.N(s) + 1 for s in missing)
    return (f"{len(missing)} of {len(want)} shots have no staging = {frames / fps:.1f}s of dead picture: "
            + " ".join(missing)
            + "\n  each one renders as an empty set with no cast. Stage them, or pass --allow-placeholders for a work print.")


def run_sections(S, nums):
    sys.path.insert(0, str(core.P / "anim"))
    done = []
    for n in nums:
        name = core.SECTION_MODULE[n]
        if importlib.util.find_spec(name) is None:
            continue
        before = {k: id(v) for k, v in S.D.items()}
        importlib.import_module(name).build(S)
        clash = [k for k, i in before.items() if id(S.D.get(k)) != i]
        assert not clash, f"{name} re-keyed shots of an earlier section: {sorted(clash)}"
        foreign = [k for k in S.D if k not in before and k not in core.SECTIONS[n]]
        assert not foreign, f"{name} keyed shots outside section {n}: {sorted(foreign)}"
        done.append(name)
    return done


if __name__ == "__main__":
    av = sys.argv[1:]
    slug = av[0]
    base = av[av.index("--base") + 1] if "--base" in av else "short"
    os.environ["MC_BASE"] = base
    core.init(slug, base)
    pos = [a for a in av[1:] if not a.startswith("--") and a != base]
    nums = [int(x) for a in pos for x in a.split(",")] or sorted(core.SECTIONS)
    want = [s for n in nums for s in core.SECTIONS[n]]
    S = core.Short()
    done = run_sections(S, nums)
    hand = set(S.D)
    notes = {}
    if "--no-auto" not in av and (core.P / "anim/autokey.json").exists():
        autokey.load()
        notes = autokey.apply(S, [s for s in want if s not in hand and s in autokey.SPEC["shots"]])
    filled = S.fill()
    S.write()
    keyed = [s for s in want if s in hand or s in notes]
    print(f"{slug}/{base}: sections {' '.join(done) or 'none'} | hand {len(hand)} auto {len(notes)} placeholders {len(filled)}"
          f" | {core.TOTAL} f")
    for sid, nt in notes.items():
        print(f"  auto {sid}: {nt}")
    missing = [s for s in want if s in filled]
    if missing:
        report = placeholder_report(missing, want)
        if "--allow-placeholders" in av:
            print("  WARNING: " + report)
        else:
            sys.exit("  FAIL: " + report)
    # The framing check is a diagnostic: it prints box samples, it does not gate the render. A crash inside it (a
    # 2026-12-05 rebuild lost a dispatch to `ValueError: too many values to unpack` raised here) must not read as
    # "the film is broken" - print the traceback and carry on to the gate, which is the real check.
    try:
        core.check(S, [s for s in keyed if S.figs.get(s)])
    except Exception:
        import traceback
        print("framing check crashed (advisory, build continues):")
        traceback.print_exc()
    sc = subprocess.run([sys.executable, str(core.ROOT / "scripts/mccheck/sets.py"), slug, "--brief"], cwd=core.ROOT,
                        capture_output=True, text=True)
    if sc.returncode:   # set staging is Wave A's: report it as NEW, never key around a stale set
        print(sc.stdout.rstrip() + "\n  ^ not the keyer's to fix: report as NEW (mc-builder world re-stages)")
    if "--no-gate" not in av and keyed:
        # the gate report is the only useful thing a failing build produces, and the CI annotation limit hides most
        # of it: keep the whole thing where the workflow can publish it in readable chunks
        r = subprocess.run([sys.executable, str(core.ROOT / "scripts/mccheck/mcq.py"), "gate", f"{slug}/{base}", ",".join(keyed)],
                           cwd=core.ROOT, capture_output=True, text=True)
        report = (r.stdout or "") + (r.stderr or "")
        print(report, end="")
        Path("/tmp/gate.log").write_text(report, encoding="utf-8")
        raise SystemExit(r.returncode)
