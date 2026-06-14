#!/usr/bin/env python3
"""
check.py — your friendly local grader for Code From Zero.

Usage:
    python3 check.py          # grade every lesson, show overall progress
    python3 check.py 03       # grade only lesson 03

How it works: each lesson folder contains a `test.py`. This runner finds them,
runs each one, and reports a clean ✅ / ❌ summary with a hint when something
fails. No extra libraries needed — just Python.
"""
import os
import sys
import subprocess

LESSONS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lessons")

# ANSI colors (fall back to plain text if the terminal doesn't support them)
def _supports_color():
    return sys.stdout.isatty() and os.environ.get("NO_COLOR") is None

if _supports_color():
    GREEN, RED, YELLOW, BOLD, DIM, RESET = (
        "\033[92m", "\033[91m", "\033[93m", "\033[1m", "\033[2m", "\033[0m")
else:
    GREEN = RED = YELLOW = BOLD = DIM = RESET = ""


def find_lessons():
    """Return a sorted list of (number, path) for every lesson with a test.py."""
    lessons = []
    if not os.path.isdir(LESSONS_DIR):
        return lessons
    for name in sorted(os.listdir(LESSONS_DIR)):
        path = os.path.join(LESSONS_DIR, name)
        if os.path.isdir(path) and os.path.exists(os.path.join(path, "test.py")):
            number = name.split("-")[0]  # "03-conditionals" -> "03"
            lessons.append((number, name, path))
    return lessons


def run_one(path):
    """Run a lesson's test.py. Return (passed: bool, output: str)."""
    result = subprocess.run(
        [sys.executable, os.path.join(path, "test.py")],
        capture_output=True, text=True,
    )
    output = (result.stdout + result.stderr).strip()
    return result.returncode == 0, output


def main():
    wanted = sys.argv[1] if len(sys.argv) > 1 else None
    lessons = find_lessons()

    if not lessons:
        print("No lessons found. Are you in the project's top folder?")
        sys.exit(1)

    if wanted:
        # Allow "3" or "03"
        wanted = wanted.zfill(2)
        lessons = [l for l in lessons if l[0] == wanted]
        if not lessons:
            print(f"No lesson numbered {wanted}. Try: python3 check.py")
            sys.exit(1)

    print(f"\n{BOLD}Code From Zero — checking your work{RESET}\n")

    passed_count = 0
    for number, name, path in lessons:
        ok, output = run_one(path)
        if ok:
            passed_count += 1
            print(f"  {GREEN}✅ Lesson {number}{RESET}  {DIM}{name}{RESET}")
        else:
            print(f"  {RED}❌ Lesson {number}{RESET}  {DIM}{name}{RESET}")
            # Show the hint the test printed (its last non-empty line)
            lines = [l for l in output.splitlines() if l.strip()]
            if lines:
                hint = lines[-1]
                print(f"       {YELLOW}↳ {hint}{RESET}")

    total = len(lessons)
    print()
    bar_done = "█" * passed_count
    bar_todo = "░" * (total - passed_count)
    print(f"  Progress: {GREEN}{bar_done}{RESET}{bar_todo}  {passed_count}/{total} complete")

    if passed_count == total:
        print(f"\n  {GREEN}{BOLD}🎉 All green! Amazing work.{RESET}")
        print(f"  {DIM}Don't forget to: git add . && git commit -m \"progress\" && git push{RESET}\n")
    else:
        nxt = next((n for n, _, p in lessons if not run_one(p)[0]), None)
        if nxt:
            print(f"\n  {DIM}Next up: open lessons/ and work on lesson {nxt}.{RESET}\n")

    # Exit non-zero if anything failed, so GitHub Actions can flag it.
    sys.exit(0 if passed_count == total else 1)


if __name__ == "__main__":
    main()
