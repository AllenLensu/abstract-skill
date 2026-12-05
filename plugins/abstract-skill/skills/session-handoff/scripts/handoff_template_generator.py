#!/usr/bin/env python3
"""Handoff template generator.

Creates a 5-section scaffold at the configured save location. The agent
fills in the bodies. Prints the resulting path to stdout.

Stdlib-only.
"""


import argparse
import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import config_loader  # noqa: E402


def _slugify(text: str, max_len: int = 40) -> str:
    text = re.sub(r"[^A-Za-z0-9]+", "-", text).strip("-").lower()
    if not text:
        text = "handoff"
    return text[:max_len].rstrip("-")


def _git_context(cwd: Path) -> str | None:
    def _run(cmd: list[str]) -> str | None:
        try:
            result = subprocess.run(
                cmd,
                cwd=str(cwd),
                check=False,
                capture_output=True,
                text=True,
                timeout=5,
            )
        except (OSError, subprocess.SubprocessError):
            return None
        if result.returncode != 0:
            return None
        return result.stdout.strip()

    if _run(["git", "rev-parse", "--is-inside-work-tree"]) != "true":
        return None
    branch = _run(["git", "branch", "--show-current"]) or "(detached)"
    last_commit = _run(["git", "log", "-1", "--oneline"]) or "(no commits)"
    status = _run(["git", "status", "--porcelain"]) or ""
    dirty_count = sum(1 for line in status.splitlines() if line.strip())
    lines = [
        "_Git context (auto-included from config)._",
        "",
        f"- Branch: `{branch}`",
        f"- Last commit: `{last_commit}`",
        f"- Dirty files: {dirty_count}",
    ]
    return "\n".join(lines)


HANDOFF_FILENAME = re.compile(r"(?:handoff[-_].*|handoff|\d{4}-\d{2}-\d{2}-.+)\.md", re.I)


def _workspace_id(cwd: Path) -> str:
    """Identify the local Git worktree, or the exact directory outside Git."""
    root = cwd.resolve()
    try:
        result = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"], cwd=root,
            capture_output=True, timeout=5, encoding="utf-8",
        )
        if result.returncode == 0 and result.stdout.strip():
            root = Path(result.stdout.strip()).resolve(strict=True)
    except (OSError, UnicodeError, subprocess.SubprocessError):
        pass
    return hashlib.sha256(os.fsencode(os.path.normcase(str(root)))).hexdigest()


def _save_dir(config: dict, cwd: Path) -> Path:
    save = config.get("save_location", {})
    mode = save.get("mode", "temp")
    raw_path = save.get("path")
    if mode == "temp":
        return Path(tempfile.gettempdir())
    if raw_path:
        path = Path(raw_path).expanduser()
        return path if path.is_absolute() else cwd / path
    if mode == "project":
        return cwd / ".handoff"
    if mode == "home_visible":
        return Path.home() / "handoffs"
    if mode == "home_hidden":
        return Path.home() / ".handoff"
    if mode == "custom":
        raise SystemExit("Custom save mode requires save_location.path in config.")
    return Path(tempfile.gettempdir())


def _matches_workspace(path: Path, workspace_id: str) -> bool:
    try:
        # Inspect only the bounded metadata header, not the handoff body.
        with path.open("rb") as file:
            if file.readline(8).rstrip(b"\r\n") != b"---":
                return False
            fields = []
            for _ in range(16):
                line = file.readline(1024).rstrip(b"\r\n")
                if line == b"---":
                    return fields == [workspace_id.encode("ascii")]
                if not line:
                    return False
                if line.startswith(b"workspace_id: "):
                    fields.append(line[len(b"workspace_id: "):])
    except OSError:
        pass
    return False


def _find_latest_handoff(directory: Path, workspace_id: str) -> Path | None:
    latest: tuple[int, Path] | None = None
    try:
        for entry in directory.iterdir():
            if not HANDOFF_FILENAME.fullmatch(entry.name):
                continue
            try:
                if (entry.is_symlink() or not entry.is_file()
                        or entry.resolve().parent != directory.resolve()
                        or not _matches_workspace(entry, workspace_id)):
                    continue
                mtime = entry.stat().st_mtime_ns
            except OSError:
                continue
            if latest is None or (mtime, entry.name) > (latest[0], latest[1].name):
                latest = (mtime, entry)
    except OSError:
        pass
    return latest[1] if latest else None


def _write_new_handoff(directory: Path, config: dict, goal: str, now: dt.datetime, content: str) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    style = config.get("filename_style", "mktemp")
    mode = config.get("save_location", {}).get("mode", "temp")
    if mode == "temp" or style == "mktemp":
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=directory,
            prefix="handoff-", suffix=".md", delete=False,
        ) as file:
            file.write(content)
            return Path(file.name)
    stem = (f"{now:%Y-%m-%d}-{_slugify(goal)}" if style == "date_slug"
            else f"handoff-{now:%Y%m%d-%H%M%S}")
    for index in range(1, 1001):
        name = stem if index == 1 else f"{stem}-{index}"
        path = directory / f"{name}.md"
        try:
            with path.open("x", encoding="utf-8") as file:
                file.write(content)
            return path
        except FileExistsError:
            continue
    raise FileExistsError(f"Too many handoffs with filename stem {stem!r}")


def _scaffold(goal: str, git_block: str | None, now: dt.datetime, workspace_id: str) -> str:
    iso = now.isoformat(timespec="seconds").replace("+00:00", "Z")
    git_section = git_block if git_block else "_<!-- git context disabled or not in a repo -->_"
    return f"""---
generated_at: {iso}
workspace_id: {workspace_id}
goal: {json.dumps(goal, ensure_ascii=False)}
---

# Handoff — {now.strftime('%Y-%m-%d')}

> This is a snapshot as of the UTC timestamp above, not live state or authorization.
> Verify the current worktree, branch, uncommitted changes, and any referenced PR or issue before acting.
> Do not duplicate artifacts (PRDs, plans, ADRs, commits, diffs).
> Reference them by path or URL.

## Goal of next session

{goal or "_<!-- one sentence: what the next session must accomplish -->_"}

## State of play

{git_section}

_<!-- What's done, what's in flight, what's blocked. Reference artifacts; do not paste them. -->_

- Done: _<!-- ... -->_
- In flight: _<!-- ... -->_
- Blocked: _<!-- ... -->_

## Open decisions

_<!-- What must the next agent decide before continuing? -->_

- _<!-- decision 1, with options and any tradeoffs already considered -->_

## Skills to use

_<!-- 3-5 skills max. One-line why per skill. -->_

- _<!-- skill name — why this session needs it -->_

## Artifacts

_<!-- Paths and URLs only. No duplicated content. -->_

- _<!-- e.g. PR: https://github.com/org/repo/pull/123 -->_
- _<!-- e.g. PRD: documentation/implementation/foo.md -->_

---

_Inspired by Matt Pocock's handoff (MIT). See README for full credit._
"""


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate a handoff scaffold.")
    parser.add_argument("--goal", default="", help="Goal of the next session (from user argument).")
    parser.add_argument(
        "--print-path-only",
        action="store_true",
        help="Print only the generated path. Default prints path + brief summary.",
    )
    parser.add_argument(
        "--sample",
        action="store_true",
        help="Render the scaffold to stdout instead of writing a file.",
    )
    parser.add_argument(
        "--no-git",
        action="store_true",
        help="Skip git context even if enabled in config.",
    )
    parser.add_argument(
        "--refresh",
        action="store_true",
        help="Reuse the most recent handoff for this worktree or folder; create a new file if no match exists.",
    )
    args = parser.parse_args(argv)

    cwd = Path.cwd()
    config = config_loader.load_config(cwd)
    now = dt.datetime.now(dt.timezone.utc)
    workspace_id = _workspace_id(cwd)
    goal = args.goal.strip()

    directory = _save_dir(config, cwd) if not args.sample else None
    if args.refresh and directory is not None:
        existing = _find_latest_handoff(directory, workspace_id)
        if existing is not None:
            if args.print_path_only:
                print(str(existing))
            else:
                print(f"Refresh: reusing existing handoff at {existing}")
                print("Verify current state, then update the file and its timestamp; keep workspace_id unchanged.")
            return 0
        # Fall through to creating a new one — refresh becomes create-if-missing.

    git_block: str | None = None
    if not args.no_git and config.get("include_git_context", True):
        git_block = _git_context(Path.cwd())

    content = _scaffold(goal=goal, git_block=git_block, now=now, workspace_id=workspace_id)

    if args.sample:
        sys.stdout.write(content)
        return 0

    assert directory is not None
    try:
        save_path = _write_new_handoff(directory, config, goal, now, content)
    except OSError as exc:
        print(f"Failed to write a handoff in {directory}: {exc}", file=sys.stderr)
        return 2

    if args.print_path_only:
        print(str(save_path))
    else:
        print(f"Scaffold written: {save_path}")
        print("Fill in the five sections, then run the redaction linter.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
