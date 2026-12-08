#!/usr/bin/env python3
"""Fail if the repository contains personal data.

Two layers:
1. Generic patterns, run everywhere including CI: real-looking email addresses,
   phone numbers, profile URLs, Google file IDs and similar. Fictional values
   (example.com addresses, 555 phone numbers) are allowed.
2. A private denylist of the maintainer's own identifiers, run locally before
   every push. The denylist file lives OUTSIDE the repository, because the list
   itself is personal data. Pass it with --denylist or the PRIVACY_DENYLIST
   environment variable. CI cannot run this layer; that is why pushes are
   scanned locally first (scripts/install-hooks.sh).

Usage:
    python3 scripts/privacy_scan.py                      # working tree, generic only
    python3 scripts/privacy_scan.py --denylist ~/private/denylist.txt
    python3 scripts/privacy_scan.py --history            # also every commit's content and metadata

Exit code 0 = clean, 1 = findings, 2 = usage error.
"""
import argparse
import os
import re
import subprocess
import sys

ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip() or "."
ALLOWLIST = os.path.join(ROOT, "scripts", "privacy-allowlist.txt")
SKIP_SUFFIXES = (".png", ".jpg", ".jpeg", ".gif", ".ico", ".pdf", ".docx", ".zip", ".plugin")

EMAIL = re.compile(r"(?<![\w.%+-])[A-Za-z0-9][A-Za-z0-9._%+-]*@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
ALLOWED_EMAIL_DOMAINS = ("example.com", "example.org", "example.net", "users.noreply.github.com", "anthropic.com")
# GitHub's own service addresses, used by Dependabot and web merges in commit metadata.
ALLOWED_EMAILS = {"noreply@github.com", "support@github.com"}
PATTERNS = {
    "phone number": re.compile(r"(?<![\w.])(?:\+?1[ .-]?)?\(?(\d{3})\)?[ .-]\d{3}[ .-]\d{4}(?!\d)"),
    "LinkedIn profile": re.compile(r"linkedin\.com/in/(?!example|your-name|jordan-example)[\w-]+", re.I),
    "Google file or folder ID": re.compile(r"(?<![\w-])1[A-Za-z0-9_-]{32,43}(?![\w-])"),
    "street address": re.compile(r"\b\d{1,5} [A-Z][a-z]+ (Street|St|Avenue|Ave|Road|Rd|Drive|Dr|Crescent|Cres)\b"),
    "government ID number": re.compile(r"\b\d{3}[- ]\d{3}[- ]\d{3}\b|\b\d{3}-\d{2}-\d{4}\b"),
    "Windows user path": re.compile(r"[A-Z]:\\Users\\(?!example|you|<)[\w.-]+", re.I),
    "macOS user path": re.compile(r"/Users/(?!example|you|<|\$)[\w.-]+"),
    "scheduled task ID": re.compile(r"\btrig_[A-Za-z0-9]{10,}"),
    "claude.ai project or chat link": re.compile(r"claude\.ai/(project|chat)/[0-9a-f-]{8,}", re.I),
}


def load_lines(path):
    with open(os.path.expanduser(path), encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip() and not line.lstrip().startswith("#")]


def tracked_files():
    out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"],
                         cwd=ROOT, capture_output=True, text=True).stdout
    return [p for p in out.splitlines() if p and not p.lower().endswith(SKIP_SUFFIXES)]


def scan_text(label, text, denylist, allow):
    findings = []
    cleaned = text
    for a in allow:
        cleaned = cleaned.replace(a, " ")
    low = cleaned.lower()
    for term in denylist:
        if term.lower() in low:
            findings.append((label, "private denylist term", "[hidden: matches a denylist entry]"))
    for m in EMAIL.finditer(cleaned):
        addr = m.group(0).lower()
        if addr not in ALLOWED_EMAILS and not addr.endswith(ALLOWED_EMAIL_DOMAINS):
            findings.append((label, "email address", m.group(0)))
    for name, rx in PATTERNS.items():
        for m in rx.finditer(cleaned):
            if name == "Google file or folder ID" and re.fullmatch(r"[0-9a-f]{40}", m.group(0)):
                continue  # a git commit hash, not a Drive ID (Drive IDs mix upper and lower case)
            if name == "phone number":
                digits = re.sub(r"\D", "", m.group(0))[-10:]
                if "555" in (digits[:3], digits[3:6]):  # fictional numbers
                    continue
            findings.append((label, name, m.group(0)))
    return findings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--denylist", default=os.environ.get("PRIVACY_DENYLIST", ""))
    ap.add_argument("--history", action="store_true", help="also scan every commit's content and metadata")
    args = ap.parse_args()

    allow = load_lines(ALLOWLIST) if os.path.exists(ALLOWLIST) else []
    denylist = []
    if args.denylist:
        if not os.path.exists(os.path.expanduser(args.denylist)):
            print(f"denylist not found: {args.denylist}")
            return 2
        denylist = load_lines(args.denylist)
        inside = os.path.realpath(os.path.expanduser(args.denylist)).startswith(os.path.realpath(ROOT) + os.sep)
        if inside:
            print("refusing: the denylist must live outside the repository")
            return 2

    findings = []
    for path in tracked_files():
        if path == "scripts/privacy-allowlist.txt":
            continue
        try:
            with open(os.path.join(ROOT, path), encoding="utf-8") as f:
                text = f.read()
        except (UnicodeDecodeError, FileNotFoundError):
            continue
        findings += scan_text(path, text, denylist, allow)
        findings += scan_text(f"{path} (file name)", path, denylist, allow)

    if args.history:
        fmt = "--format=COMMIT %H%nAuthor: %an <%ae>%nCommitter: %cn <%ce>%n%B"
        log = subprocess.run(["git", "log", "--all", "-p", fmt], cwd=ROOT, capture_output=True, text=True).stdout
        findings += scan_text("git history", log, denylist, allow)

    if not denylist:
        print("note: no private denylist given; only generic patterns were checked")
    if findings:
        print(f"FAIL: {len(findings)} possible personal-data finding(s)")
        for label, kind, value in findings:
            print(f"  {label}: {kind}: {value}")
        return 1
    print("PASS: no personal data found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
