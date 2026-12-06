"""Check the Motion Web skill copy containing this script, regardless of cwd."""
import argparse
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
CASES = (
    ("string-clock", "--strings"),
    ("ink-crowd", "--layer", "webgl", "--follow"),
    ("press-stack", "--stack"),
    ("wheel-rail", "--rail"),
    ("toy-flipbook", "--min-shapes", "1", "--flipbook"),
    ("char-curtain", "--curtain"),
    ("lyre-crows", "--lyre"),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--static-only", action="store_true",
                        help="check JSON and Python syntax without launching Chromium")
    args = parser.parse_args()
    print(f"Motion Web skill: {ROOT}", flush=True)
    try:
        with (ROOT / "data" / "visual-bank.json").open(encoding="utf-8") as f:
            json.load(f)
        scripts = sorted((ROOT / "scripts").glob("*.py"))
        if not (ROOT / "scripts" / "verify_case.py").is_file():
            raise FileNotFoundError("scripts/verify_case.py")
        for script in scripts:
            compile(script.read_bytes(), str(script), "exec")
    except (OSError, ValueError, SyntaxError) as exc:
        print(f"Static check failed: {exc}", file=sys.stderr)
        return 1
    print(f"JSON and Python syntax OK ({len(scripts)} scripts)", flush=True)
    if args.static_only:
        return 0
    try:
        import playwright.sync_api  # noqa: F401
    except ImportError:
        print("Browser checks need Python Playwright and its Chromium browser in "
              "the selected Python environment. Use --static-only for JSON/syntax.",
              file=sys.stderr)
        return 1

    failures = []
    for name, *flags in CASES:
        case = ROOT / "cases" / name / "index.html"
        print(f"\nChecking {name}", flush=True)
        if not case.is_file():
            failures.append(f"{name} (missing {case})")
            continue
        result = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", str(ROOT / "scripts" / "verify_case.py"),
             str(case), *flags], cwd=ROOT, capture_output=True, text=True,
            encoding="utf-8", errors="replace"
        )
        print(result.stdout, end="", flush=True)
        if result.stderr:
            print(result.stderr, end="", file=sys.stderr, flush=True)
        if result.returncode or "VERDICT: PASS" not in result.stdout.splitlines():
            failures.append(name)
    if failures:
        print("Browser checks failed: " + ", ".join(failures), file=sys.stderr)
        return 1
    print(f"Browser checks passed: {len(CASES)}/{len(CASES)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
