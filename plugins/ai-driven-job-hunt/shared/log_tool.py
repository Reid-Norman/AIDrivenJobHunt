#!/usr/bin/env python3
"""Append to, check and export the AI-Driven Job Hunt process log.

The process log (see process-log.md) is a CSV with fixed columns. Every value
except the friction note comes from a fixed list or is a whole number, so the
log has nowhere to hold personal details. This tool enforces that.

Usage:
    python3 log_tool.py init   <log.csv>
    python3 log_tool.py append <log.csv> --skill S --step S --minutes N
                               [--asked N] [--skipped N] --outcome O
                               [--stuck S] [--rating N] [--note TEXT]
                               --version X.Y.Z [--profile profile.md]
    python3 log_tool.py check  <log.csv> [--profile profile.md]
    python3 log_tool.py export <log.csv> <out.csv> [--profile profile.md]

Exit codes: 0 ok, 1 invalid data (nothing written), 2 usage or file error.
Standard library only, so it runs anywhere Python 3.9+ does.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import os
import re
import sys

COLUMNS = [
    "date", "plugin_version", "skill", "step", "minutes", "questions_asked",
    "questions_skipped", "outcome", "stuck_point", "rating", "friction_note",
]

SKILLS = {
    "job-hunt", "candidate-setup", "intake-kickoff", "field-pack", "resume-assessment",
    "experience-interview", "style-discovery", "job-search", "tailor-resume",
    "review-queue", "pipeline-scheduler", "process-log", "candidate-offboard",
}
STEPS = {
    "setup", "kickoff", "field-pack", "assessment", "interview-round", "style-discovery",
    "first-search", "search", "schedule", "tailor", "review", "apply", "offboard", "export",
}
OUTCOMES = {"completed", "stopped", "blocked", "error"}
STUCK_POINTS = {
    "none", "install", "connector", "folder", "unclear-question", "too-long",
    "tool-error", "wrong-output", "other",
}
NOTE_MAX = 140
MINUTES_MAX = 600

VERSION_RX = re.compile(r"^\d+\.\d+\.\d+$")
DATE_RX = re.compile(r"^\d{4}-\d{2}-\d{2}$")
# A note may hold plain words and light punctuation only. Digits are refused
# outright: they are how numbers, dates, phone numbers and IDs get in.
NOTE_ALLOWED_RX = re.compile(r"^[A-Za-z ,.'()?!/-]*$")
NOTE_BLOCKED = [
    (re.compile(r"\d"), "contains a digit (numbers, dates and IDs stay out of the log)"),
    (re.compile(r"@|https?://|www\.", re.I), "contains an email address or link"),
]
FORMULA_START = ("=", "+", "-", "@")

# Heading words that say nothing about the person. Every other capitalized
# word in the profile's headings (names, employers, schools, places) is a
# term a note must not contain.
GENERIC_HEADING_WORDS = {
    "experience", "profile", "education", "certifications", "certification", "skills",
    "summary", "open", "questions", "identity", "logistics", "search", "settings",
    "never", "claim", "positioning", "notes", "role", "roles", "earlier", "other",
    "training", "projects", "project", "volunteer", "languages", "and", "the", "for",
    "with", "full", "time", "part", "contract", "present", "current", "items",
    "section", "unverified", "gap", "master", "level", "levels", "tools", "awards",
}


class LogError(ValueError):
    """A value that may not go in the log."""


def profile_terms(profile_path: str | None) -> set[str]:
    """Return lowercase words from the profile's title and headings to keep out of notes."""
    if not profile_path:
        return set()
    terms: set[str] = set()
    with open(profile_path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                continue
            for word in re.findall(r"[A-Za-z][A-Za-z'&-]{2,}", line):
                if word[0].isupper() and word.lower() not in GENERIC_HEADING_WORDS:
                    terms.add(word.lower())
    return terms


def check_note(note: str, terms: set[str]) -> None:
    if not note:
        return
    if len(note) > NOTE_MAX:
        raise LogError(f"friction_note is longer than {NOTE_MAX} characters")
    if note.startswith(FORMULA_START):
        raise LogError("friction_note may not start with = + - or @")
    for rx, why in NOTE_BLOCKED:
        if rx.search(note):
            raise LogError(f"friction_note {why}")
    if not NOTE_ALLOWED_RX.match(note):
        raise LogError("friction_note may hold only letters, spaces and basic punctuation")
    words = {w.lower() for w in re.findall(r"[A-Za-z][A-Za-z'&-]*", note)}
    hits = sorted(words & terms)
    if hits:
        raise LogError("friction_note contains a word from the candidate's profile")


def whole_number(name: str, value: str, upper: int | None = None) -> str:
    if not re.fullmatch(r"\d+", value or ""):
        raise LogError(f"{name} must be a whole number")
    if upper is not None and int(value) > upper:
        raise LogError(f"{name} must be {upper} or less")
    return str(int(value))


def validate_row(row: dict[str, str], terms: set[str]) -> dict[str, str]:
    """Return a clean copy of row, or raise LogError naming the first bad value."""
    if set(row) != set(COLUMNS):
        raise LogError(f"columns must be exactly: {', '.join(COLUMNS)}")
    clean = dict(row)
    if not DATE_RX.match(row["date"]):
        raise LogError("date must be YYYY-MM-DD")
    try:
        dt.date.fromisoformat(row["date"])
    except ValueError as exc:
        raise LogError("date is not a real date") from exc
    if not VERSION_RX.match(row["plugin_version"]):
        raise LogError("plugin_version must look like 1.2.3")
    if row["skill"] not in SKILLS:
        raise LogError(f"skill must be one of: {', '.join(sorted(SKILLS))}")
    if row["step"] not in STEPS:
        raise LogError(f"step must be one of: {', '.join(sorted(STEPS))}")
    clean["minutes"] = whole_number("minutes", row["minutes"], MINUTES_MAX)
    clean["questions_asked"] = whole_number("questions_asked", row["questions_asked"])
    clean["questions_skipped"] = whole_number("questions_skipped", row["questions_skipped"])
    if int(clean["questions_skipped"]) > int(clean["questions_asked"]):
        raise LogError("questions_skipped can't be more than questions_asked")
    if row["outcome"] not in OUTCOMES:
        raise LogError(f"outcome must be one of: {', '.join(sorted(OUTCOMES))}")
    if row["stuck_point"] not in STUCK_POINTS:
        raise LogError(f"stuck_point must be one of: {', '.join(sorted(STUCK_POINTS))}")
    if row["rating"] not in ("", "1", "2", "3", "4", "5"):
        raise LogError("rating must be 1 to 5, or empty")
    clean["friction_note"] = " ".join(row["friction_note"].split())
    check_note(clean["friction_note"], terms)
    return clean


def read_rows(path: str) -> list[dict[str, str]]:
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != COLUMNS:
            raise LogError("header row does not match the process log columns")
        return list(reader)


def write_rows(path: str, rows: list[dict[str, str]]) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)


def cmd_init(args: argparse.Namespace) -> int:
    if os.path.exists(args.log):
        print(f"exists, left unchanged: {args.log}")
        return 0
    os.makedirs(os.path.dirname(os.path.abspath(args.log)), exist_ok=True)
    write_rows(args.log, [])
    print(f"created: {args.log}")
    return 0


def cmd_append(args: argparse.Namespace) -> int:
    row = {
        "date": args.date or dt.date.today().isoformat(),
        "plugin_version": args.version,
        "skill": args.skill,
        "step": args.step,
        "minutes": str(args.minutes),
        "questions_asked": str(args.asked),
        "questions_skipped": str(args.skipped),
        "outcome": args.outcome,
        "stuck_point": args.stuck,
        "rating": "" if args.rating is None else str(args.rating),
        "friction_note": args.note or "",
    }
    clean = validate_row(row, profile_terms(args.profile))
    if not os.path.exists(args.log):
        cmd_init(args)
    read_rows(args.log)  # refuse to append to a file with the wrong header
    with open(args.log, "a", newline="", encoding="utf-8") as f:
        csv.DictWriter(f, fieldnames=COLUMNS).writerow(clean)
    print("appended 1 row")
    return 0


def check_file(path: str, profile: str | None) -> list[str]:
    terms = profile_terms(profile)
    problems = []
    for n, row in enumerate(read_rows(path), start=2):
        try:
            validate_row(row, terms)
        except LogError as exc:
            problems.append(f"row {n}: {exc}")
    return problems


def cmd_check(args: argparse.Namespace) -> int:
    problems = check_file(args.log, args.profile)
    for p in problems:
        print(p)
    print("PASS" if not problems else f"FAIL: {len(problems)} row(s) need fixing")
    return 0 if not problems else 1


def cmd_export(args: argparse.Namespace) -> int:
    problems = check_file(args.log, args.profile)
    if problems:
        for p in problems:
            print(p)
        print("FAIL: nothing exported")
        return 1
    rows = read_rows(args.log)
    write_rows(args.out, rows)
    print(f"exported {len(rows)} row(s) to {args.out}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="command", required=True)

    p = sub.add_parser("init", help="create an empty log with its header row")
    p.add_argument("log")
    p.set_defaults(func=cmd_init)

    p = sub.add_parser("append", help="validate and append one row")
    p.add_argument("log")
    p.add_argument("--skill", required=True)
    p.add_argument("--step", required=True)
    p.add_argument("--minutes", type=int, required=True)
    p.add_argument("--asked", type=int, default=0)
    p.add_argument("--skipped", type=int, default=0)
    p.add_argument("--outcome", required=True)
    p.add_argument("--stuck", default="none")
    p.add_argument("--rating", type=int)
    p.add_argument("--note", default="")
    p.add_argument("--version", required=True)
    p.add_argument("--date", help="YYYY-MM-DD; defaults to today")
    p.add_argument("--profile", help="the candidate's profile, to keep its names out of notes")
    p.set_defaults(func=cmd_append)

    p = sub.add_parser("check", help="validate every row")
    p.add_argument("log")
    p.add_argument("--profile")
    p.set_defaults(func=cmd_check)

    p = sub.add_parser("export", help="validate, then copy to a file the candidate can send")
    p.add_argument("log")
    p.add_argument("out")
    p.add_argument("--profile")
    p.set_defaults(func=cmd_export)
    return ap


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except LogError as exc:
        print(f"refused: {exc}")
        return 1
    except OSError as exc:
        print(f"file error: {exc}")
        return 2


if __name__ == "__main__":
    sys.exit(main())
