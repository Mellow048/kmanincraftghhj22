#!/usr/bin/env python3
"""nim_ratelimit.py — shared, secret-free NIM rate limiter for Qwen + mini workers.

NVIDIA NIM enforces per-key RPM limits (about 30 RPM on this account). This module
keeps one rolling-window ledger per key slot under the gitignored `out/nim-limits/`
directory and coordinates every process on the machine with `flock`.

Budget policy (safe defaults, deliberately below 30 RPM):
  * hard per-key ceiling: 28 calls / rolling 60s (all roles combined)
  * Qwen critic:          25 calls / rolling 60s (global), 2.4s minimum spacing
  * mini worker:           8 calls / rolling 60s per key, 16 total, 0.8s spacing

With 2 OpenCode sessions, pin session A to key slot 1 and session B to slot 2. Each
session gets at most one worker stream (8 RPM) and still leaves the key headroom for
Qwen's 25 RPM cap. `penalize()` records a shared cooldown after a 429/WAITLISTED so
all processes on that key back off instead of tight-retrying.
"""
from __future__ import annotations

import fcntl
import json
import math
import os
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE_DIR = ROOT / "out" / "nim-limits"
KEY_ENV_NAMES = ("NVIDIA_API_KEY", "NVIDIA_API_KEY_2", "NVIDIA_API_KEY_3")

WINDOW_S = 60.0
KEY_RPM_HARD = 28
DEFAULT_MAX_WAIT_S = 120.0
ROLE_LIMITS = {
    "qwen": {"rpm": 25, "per_key_rpm": None, "min_spacing_s": 60.0 / 25.0},
    "worker": {"rpm": 24, "per_key_rpm": 8, "min_spacing_s": 0.8},
}


class RateLimitTimeoutError(TimeoutError):
    """Raised when waiting for a shared NIM rate-limit slot exceeds max_wait_s."""
    pass


def load_dotenv() -> None:
    """Load gitignored repo-local .env without overriding real environment variables."""
    p = ROOT / ".env"
    if not p.is_file():
        return
    try:
        for raw in p.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            k = k.strip()
            v = v.strip().strip('"').strip("'")
            if k and k not in os.environ:
                os.environ[k] = v
    except Exception:
        # Never surface .env contents or parse errors that could echo a key.
        pass


def api_keys() -> list[str]:
    """Return configured NIM keys in slot order (slot 1 = NVIDIA_API_KEY, slot 2 = key 2)."""
    load_dotenv()
    keys: list[str] = []
    for name in KEY_ENV_NAMES:
        val = (os.environ.get(name) or "").strip()
        if val and val not in keys:
            keys.append(val)
    return keys


def _state_dir(state_dir: Path | None = None) -> Path:
    if state_dir is not None:
        return Path(state_dir)
    env = (os.environ.get("NIM_LIMIT_STATE_DIR") or "").strip()
    return Path(env) if env else STATE_DIR


def _read_state(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            data.setdefault("keys", {})
            data.setdefault("cooldowns", {})
            return data
    except Exception:
        pass
    return {"version": 1, "keys": {}, "cooldowns": {}}


def _write_state(path: Path, data: dict) -> None:
    tmp = path.with_name(path.name + f".{os.getpid()}.tmp")
    tmp.write_text(json.dumps(data, sort_keys=True, separators=(",", ":")), encoding="utf-8")
    os.replace(tmp, path)


def _slot_entries(data: dict, slot: int) -> dict:
    entries = data["keys"].setdefault(str(int(slot)), {})
    if not isinstance(entries, dict):
        entries = {}
        data["keys"][str(int(slot))] = entries
    return entries


def acquire(
    role: str,
    slot: int,
    *,
    state_dir: Path | None = None,
    max_wait_s: float | None = DEFAULT_MAX_WAIT_S,
) -> float:
    """Block until one API call fits the shared budget, record it, and return waited seconds.

    `slot` is 1-based (1 -> NVIDIA_API_KEY, 2 -> NVIDIA_API_KEY_2, 3 -> NVIDIA_API_KEY_3). No key material is
    written to the state file. Raises `RateLimitTimeoutError` instead of looping forever
    when waiting would exceed `max_wait_s` (pass `None` only to disable the cap).
    """
    if role not in ROLE_LIMITS:
        raise ValueError(f"unknown NIM role: {role}")
    if isinstance(slot, bool) or int(slot) < 1:
        raise ValueError("NIM key slot must be >= 1")
    if max_wait_s is not None:
        if isinstance(max_wait_s, bool) or not math.isfinite(float(max_wait_s)) or float(max_wait_s) < 0.0:
            raise ValueError("max_wait_s must be a finite number >= 0")
    limits = ROLE_LIMITS[role]
    dirp = _state_dir(state_dir)
    dirp.mkdir(parents=True, exist_ok=True)
    state_path = dirp / "state.json"
    lock_path = dirp / "limits.lock"
    deadline = None if max_wait_s is None else (time.monotonic() + float(max_wait_s))
    waited_total = 0.0
    while True:
        with open(lock_path, "a+") as lock_fd:
            fcntl.flock(lock_fd.fileno(), fcntl.LOCK_EX)
            try:
                now = time.time()
                data = _read_state(state_path)
                keys = data["keys"]
                cooldowns = data["cooldowns"]
                # Prune every slot so old entries do not leak into future budgets.
                for slot_key in list(keys):
                    entries = keys.get(slot_key)
                    if not isinstance(entries, dict):
                        keys.pop(slot_key, None)
                        continue
                    for r in list(entries):
                        if isinstance(entries.get(r), list):
                            entries[r] = [
                                float(t) for t in entries[r]
                                if isinstance(t, (int, float)) and now - float(t) < WINDOW_S
                            ]
                        else:
                            entries.pop(r, None)

                slot_entries = _slot_entries(data, slot)
                key_stamps = sorted(
                    float(t) for stamps in slot_entries.values()
                    if isinstance(stamps, list)
                    for t in stamps
                    if isinstance(t, (int, float)) and now - float(t) < WINDOW_S
                )
                role_key = slot_entries.setdefault(role, [])
                role_key = [float(t) for t in role_key if isinstance(t, (int, float)) and now - float(t) < WINDOW_S]
                slot_entries[role] = role_key
                role_all = sorted(
                    float(t)
                    for entries in keys.values()
                    if isinstance(entries, dict)
                    for r_name, stamps in entries.items()
                    if r_name == role and isinstance(stamps, list)
                    for t in stamps
                    if isinstance(t, (int, float)) and now - float(t) < WINDOW_S
                )

                wait = 0.0
                try:
                    cooldown = float(cooldowns.get(str(int(slot))) or 0.0)
                except Exception:
                    cooldown = 0.0
                wait = max(wait, cooldown - now)

                def window_wait(stamps: list[float], cap: int) -> float:
                    if cap <= 0 or len(stamps) < cap:
                        return 0.0
                    # Wait until the oldest call that puts us over the cap ages out.
                    idx = len(stamps) - cap
                    return WINDOW_S - (now - stamps[idx]) + 0.15

                wait = max(wait, window_wait(key_stamps, KEY_RPM_HARD))
                wait = max(wait, window_wait(role_all, int(limits["rpm"])))
                per_key = limits.get("per_key_rpm")
                if per_key:
                    wait = max(wait, window_wait(role_key, int(per_key)))
                spacing = float(limits.get("min_spacing_s") or 0.0)
                if spacing > 0 and role_all:
                    wait = max(wait, spacing - (now - max(role_all)))

                if wait <= 0.01:
                    role_key.append(now)
                    role_key.sort()
                    _write_state(state_path, data)
                    return waited_total
                if deadline is not None:
                    remaining = deadline - time.monotonic()
                    if remaining <= 0.0 or wait > remaining:
                        raise RateLimitTimeoutError(
                            f"NIM rate-limit wait exceeded {float(max_wait_s):.1f}s for "
                            f"role={role} slot={int(slot)} (need ~{wait:.1f}s)"
                        )
                    sleep_for = min(wait, 5.0, remaining)
                else:
                    sleep_for = min(wait, 5.0)
                waited_total += sleep_for
            finally:
                fcntl.flock(lock_fd.fileno(), fcntl.LOCK_UN)
        time.sleep(sleep_for)


def penalize(slot: int, seconds: float, *, state_dir: Path | None = None) -> None:
    """Record a shared cooldown for a key slot after a 429/WAITLISTED response."""
    if seconds <= 0:
        return
    dirp = _state_dir(state_dir)
    dirp.mkdir(parents=True, exist_ok=True)
    state_path = dirp / "state.json"
    lock_path = dirp / "limits.lock"
    with open(lock_path, "a+") as lock_fd:
        fcntl.flock(lock_fd.fileno(), fcntl.LOCK_EX)
        try:
            data = _read_state(state_path)
            until = time.time() + float(seconds)
            try:
                old = float(data["cooldowns"].get(str(int(slot))) or 0.0)
            except Exception:
                old = 0.0
            data["cooldowns"][str(int(slot))] = max(old, until)
            _write_state(state_path, data)
        finally:
            fcntl.flock(lock_fd.fileno(), fcntl.LOCK_UN)


def recent_counts(*, state_dir: Path | None = None) -> dict[int, int]:
    """Best-effort recent call counts per key slot (used for auto slot selection)."""
    dirp = _state_dir(state_dir)
    state_path = dirp / "state.json"
    if not state_path.is_file():
        return {}
    now = time.time()
    try:
        with open(dirp / "limits.lock", "a+") as lock_fd:
            fcntl.flock(lock_fd.fileno(), fcntl.LOCK_SH)
            try:
                data = _read_state(state_path)
            finally:
                fcntl.flock(lock_fd.fileno(), fcntl.LOCK_UN)
    except Exception:
        return {}
    out: dict[int, int] = {}
    for slot_key, entries in data.get("keys", {}).items():
        try:
            slot = int(slot_key)
        except Exception:
            continue
        count = 0
        if isinstance(entries, dict):
            for stamps in entries.values():
                if isinstance(stamps, list):
                    count += sum(1 for t in stamps if isinstance(t, (int, float)) and now - float(t) < WINDOW_S)
        out[slot] = count
    return out


def _budget_snapshot(*, state_dir: Path | None = None) -> dict:
    """Read recent per-slot / per-role call counts and remaining cooldowns (no key material)."""
    dirp = _state_dir(state_dir)
    state_path = dirp / "state.json"
    if not state_path.is_file():
        return {"slot_counts": {}, "role_counts": {}, "slot_role_counts": {}, "cooldowns": {}}
    now = time.time()
    try:
        with open(dirp / "limits.lock", "a+") as lock_fd:
            fcntl.flock(lock_fd.fileno(), fcntl.LOCK_SH)
            try:
                data = _read_state(state_path)
            finally:
                fcntl.flock(lock_fd.fileno(), fcntl.LOCK_UN)
    except Exception:
        return {"slot_counts": {}, "role_counts": {}, "slot_role_counts": {}, "cooldowns": {}}
    slot_counts: dict[int, int] = {}
    role_counts: dict[str, int] = {}
    slot_role_counts: dict[int, dict[str, int]] = {}
    for slot_key, entries in data.get("keys", {}).items():
        try:
            slot = int(slot_key)
        except Exception:
            continue
        total = 0
        per_role: dict[str, int] = {}
        if isinstance(entries, dict):
            for r, stamps in entries.items():
                if not isinstance(stamps, list):
                    continue
                n = sum(1 for t in stamps if isinstance(t, (int, float)) and now - float(t) < WINDOW_S)
                total += n
                rname = str(r)
                role_counts[rname] = role_counts.get(rname, 0) + n
                per_role[rname] = n
        slot_counts[slot] = total
        slot_role_counts[slot] = per_role
    cooldowns: dict[int, float] = {}
    for slot_key, until in (data.get("cooldowns") or {}).items():
        try:
            slot = int(slot_key)
            remaining = float(until) - now
        except Exception:
            continue
        if remaining > 0:
            cooldowns[slot] = round(remaining, 1)
    return {
        "slot_counts": slot_counts,
        "role_counts": role_counts,
        "slot_role_counts": slot_role_counts,
        "cooldowns": cooldowns,
    }


def status(*, state_dir: Path | None = None, keys_configured: int | None = None) -> dict:
    """Secret-free RPM budget status snapshot for quick pre-delegation checks."""
    snap = _budget_snapshot(state_dir=state_dir)
    slot_counts = snap["slot_counts"]
    role_counts = snap["role_counts"]
    slot_role_counts = snap["slot_role_counts"]
    cooldowns = snap["cooldowns"]
    worker_lim = ROLE_LIMITS["worker"]
    qwen_lim = ROLE_LIMITS["qwen"]
    per_key_w = int(worker_lim["per_key_rpm"] or worker_lim["rpm"])
    n_slots = int(keys_configured) if keys_configured is not None else max(set(slot_counts) | {1, 2})
    tracked_slots = sorted(set(slot_counts) | set(cooldowns) | set(range(1, max(0, n_slots) + 1)))
    slot_hard_remaining: dict[int, int] = {}
    slot_worker_remaining: dict[int, int] = {}
    for s in tracked_slots:
        hard_rem = max(0, KEY_RPM_HARD - int(slot_counts.get(s, 0)))
        w_used = int(slot_role_counts.get(s, {}).get("worker", 0))
        w_rem = min(hard_rem, max(0, per_key_w - w_used))
        slot_hard_remaining[s] = hard_rem
        slot_worker_remaining[s] = w_rem
    worker_total_rem = max(0, int(worker_lim["rpm"]) - int(role_counts.get("worker", 0)))
    qwen_total_rem = max(0, int(qwen_lim["rpm"]) - int(role_counts.get("qwen", 0)))
    if keys_configured is not None:
        usable_sum = sum(
            slot_worker_remaining.get(s, per_key_w)
            for s in range(1, max(0, int(keys_configured)) + 1)
            if s not in cooldowns
        )
        effective_worker_rem = min(worker_total_rem, usable_sum)
    else:
        effective_worker_rem = worker_total_rem
    return {
        "hard_rpm_per_key": KEY_RPM_HARD,
        "window_s": WINDOW_S,
        "slot_counts": slot_counts,
        "role_counts": role_counts,
        "slot_role_counts": slot_role_counts,
        "slot_hard_remaining": slot_hard_remaining,
        "slot_worker_remaining": slot_worker_remaining,
        "cooldowns": cooldowns,
        "limits": {
            "worker_per_key_rpm": worker_lim["per_key_rpm"],
            "worker_total_rpm": worker_lim["rpm"],
            "qwen_total_rpm": qwen_lim["rpm"],
        },
        "worker_total_remaining": worker_total_rem,
        "effective_worker_remaining": effective_worker_rem,
        "qwen_total_remaining": qwen_total_rem,
    }


def budget_line(role: str, slot: int | None = None, *, state_dir: Path | None = None) -> str:
    """Compact, secret-free RPM budget + think-first reminder injected into NIM prompts."""
    if role not in ROLE_LIMITS:
        raise ValueError(f"unknown NIM role: {role}")
    snap = _budget_snapshot(state_dir=state_dir)
    slot_counts = snap["slot_counts"]
    role_counts = snap["role_counts"]
    cooldowns = snap["cooldowns"]
    slots = sorted(set(slot_counts) | {1, 2})
    counts_txt = ", ".join(f"slot {s}={slot_counts.get(s, 0)}" for s in slots)
    worker_limits = ROLE_LIMITS["worker"]
    limits_txt = (
        f"SHARED NIM RPM BUDGET (secret-free): hard {KEY_RPM_HARD} RPM/key across Qwen + workers; "
        f"Qwen cap {ROLE_LIMITS['qwen']['rpm']} RPM; worker cap {worker_limits['per_key_rpm']} RPM/key "
        f"({worker_limits['rpm']} RPM total)."
    )
    recent_txt = (
        f"Last 60s calls (all roles): {counts_txt}; {role} role count={role_counts.get(role, 0)}."
    )
    if slot:
        recent_txt += f" This call uses key slot {int(slot)}."
    if cooldowns:
        cd_txt = ", ".join(f"slot {s} ~{secs}s" for s, secs in sorted(cooldowns.items()))
        recent_txt += f" Active shared cooldown: {cd_txt}."
    discipline_txt = (
        "Every API call spends scarce shared RPM: THINK FIRST and verify the task/evidence before answering; "
        "do not guess, speculate, or pad output. Make this call count and never waste RPM."
    )
    return f"{limits_txt} {recent_txt} {discipline_txt}"


if __name__ == "__main__":
    keys = api_keys()
    st = status(keys_configured=len(keys))
    print(
        f"keys_configured={len(keys)} hard_rpm_per_key={st['hard_rpm_per_key']} "
        f"slot_counts={st['slot_counts']} role_counts={st['role_counts']} "
        f"worker_remaining={st['effective_worker_remaining']} "
        f"slot_worker_remaining={st['slot_worker_remaining']} "
        f"qwen_remaining={st['qwen_total_remaining']} "
        f"cooldowns={st['cooldowns']}"
    )
