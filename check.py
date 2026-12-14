#!/usr/bin/env python3
"""
The checker — tells you whether your exercise answers are right.

    python3 check.py            overview of all lessons + details for your current one
    python3 check.py 7          check lesson 07
    python3 check.py all        details for every lesson
    python3 check.py --solutions [n]   run the checks against the solutions/ folder

In VSCode you don't need to type this: open a lesson and press  Cmd+Shift+B.
"""
import contextlib
import importlib.util
import io
import pathlib
import re
import sys
import traceback

ROOT = pathlib.Path(__file__).resolve().parent
CHECKS_DIR = ROOT / "checks"
sys.path.insert(0, str(CHECKS_DIR))

import _helpers as H  # noqa: E402

GREEN, RED, YELLOW, DIM, BOLD, RESET = "\033[32m", "\033[31m", "\033[33m", "\033[2m", "\033[1m", "\033[0m"
if not sys.stdout.isatty() and "TERM_PROGRAM" not in __import__("os").environ:
    GREEN = RED = YELLOW = DIM = BOLD = RESET = ""


def lesson_files(folder):
    return sorted(p for p in folder.glob("[0-9][0-9]_*.py"))


def load_module(path):
    """Import a lesson file without letting its print() calls flood the output."""
    spec = importlib.util.spec_from_file_location(f"lesson_{path.stem}", path)
    mod = importlib.util.module_from_spec(spec)
    old_stdin = sys.stdin
    sys.stdin = io.StringIO("")  # input() at top level would otherwise hang the checker
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            spec.loader.exec_module(mod)
    finally:
        sys.stdin = old_stdin
    return mod


def short_traceback(exc, filename):
    """Show only the traceback lines that point into the learner's own file."""
    frames = [f for f in traceback.extract_tb(exc.__traceback__) if f.filename == str(filename)]
    lines = []
    for f in frames[-3:]:
        lines.append(f"      line {f.lineno}, in {f.name}:   {(f.line or '').strip()}")
    lines.append(f"      {type(exc).__name__}: {exc}")
    return "\n".join(lines)


def run_lesson(path, check_path):
    """Returns list of (exercise_name, status, message). status: pass / fail / todo / crash."""
    try:
        mod = load_module(path)
    except SyntaxError as e:
        return [("(whole file)", "crash",
                 f"Python can't read your file — syntax error on line {e.lineno}:\n"
                 f"      {(e.text or '').rstrip()}\n      {e.msg}")]
    except BaseException as e:  # noqa: BLE001 — we want to report anything
        if isinstance(e, KeyboardInterrupt):
            raise
        return [("(whole file)", "crash",
                 "Your file crashed while loading (before any exercise was checked):\n"
                 + short_traceback(e, path))]

    spec = importlib.util.spec_from_file_location(f"check_{path.stem}", check_path)
    checks = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(checks)

    results = []
    for name, fn in vars(checks).items():
        if not name.startswith("check_") or not callable(fn):
            continue
        label = name[len("check_"):]
        H.CURRENT_CALL = None
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                fn(mod)
            results.append((label, "pass", ""))
        except H.NotStarted:
            results.append((label, "todo", ""))
        except H.Fail as e:
            results.append((label, "fail", str(e)))
        except H.TooSlow as e:
            results.append((label, "fail", str(e)))
        except RecursionError:
            results.append((label, "fail",
                            f"While running {H.CURRENT_CALL}: infinite recursion (your function kept calling "
                            "itself and never hit a base case)."))
        except Exception as e:  # noqa: BLE001
            where = f"While running  {H.CURRENT_CALL}\n" if H.CURRENT_CALL else ""
            results.append((label, "crash", where + "    your code raised an error:\n" + short_traceback(e, path)))
    return results


ICON = {"pass": f"{GREEN}✔{RESET}", "fail": f"{RED}✘{RESET}", "crash": f"{RED}✘{RESET}", "todo": f"{DIM}○{RESET}"}


def summarize(results):
    done = sum(1 for _, s, _ in results if s == "pass")
    return done, len(results)


def print_details(path, results):
    done, total = summarize(results)
    print(f"\n{BOLD}{path.stem}{RESET}   {done}/{total} exercises passing\n")
    for label, status, msg in results:
        print(f"  {ICON[status]} {label}")
        if status in ("fail", "crash"):
            for line in msg.splitlines():
                print(f"      {YELLOW}{line}{RESET}")
    if done == total:
        print(f"\n  {GREEN}{BOLD}🎉 Lesson complete!{RESET} Move on to the next file.")
    else:
        nxt = next(l for l, s, _ in results if s != "pass")
        print(f"\n  {DIM}Next up: {nxt}{RESET}")


def bar(done, total, width=20):
    filled = round(width * done / total) if total else 0
    return "█" * filled + "░" * (width - filled)


def main(argv):
    use_solutions = "--solutions" in argv
    argv = [a for a in argv if a != "--solutions"]
    folder = ROOT / ("solutions" if use_solutions else "lessons")
    files = lesson_files(folder)
    if not files:
        print(f"No lesson files found in {folder}")
        return 1

    target = argv[0] if argv else None
    m = re.search(r"(\d{1,2})", pathlib.Path(target).name) if target and target != "all" else None
    if target and target != "all" and not m:
        target = None   # e.g. Cmd+Shift+B pressed while README.md is open → show the overview
    if m:
        num = int(m.group(1))
        match = [f for f in files if int(f.name[:2]) == num]
        if not match:
            print(f"There is no lesson {num:02d}.")
            return 1
        path = match[0]
        results = run_lesson(path, CHECKS_DIR / f"check_{path.name[:2]}.py")
        print_details(path, results)
        return 0 if all(s == "pass" for _, s, _ in results) else 1

    # overview
    print(f"\n{BOLD}Your progress{RESET}" + ("  (checking solutions/)" if use_solutions else "") + "\n")
    first_unfinished = None
    all_results = {}
    grand_done = grand_total = 0
    for path in files:
        results = run_lesson(path, CHECKS_DIR / f"check_{path.name[:2]}.py")
        all_results[path] = results
        done, total = summarize(results)
        grand_done += done
        grand_total += total
        mark = f"{GREEN}✔{RESET}" if done == total else (f"{YELLOW}…{RESET}" if done else f"{DIM}○{RESET}")
        print(f"  {mark} {path.stem:<32} {bar(done, total, 12)} {done:>2}/{total}")
        if first_unfinished is None and done < total:
            first_unfinished = path
    print(f"\n  Overall: {bar(grand_done, grand_total)} {grand_done}/{grand_total} exercises\n")

    if target == "all":
        for path, results in all_results.items():
            print_details(path, results)
    elif first_unfinished:
        print(f"{DIM}─── your current lesson ───{RESET}")
        print_details(first_unfinished, all_results[first_unfinished])
    else:
        print(f"{GREEN}{BOLD}Everything passes. You finished the course! 🏆{RESET}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
