# 0005. Two-layer privacy scan with a denylist kept outside the repo

**Status:** accepted · **Date:** 2026-11-19

## Context

The repository is public, and a plugin like this gets developed and tested alongside real resumes. Generic scanners catch secrets and obvious patterns like email addresses, but not a person's name, employers, school or file IDs. A list of those identifiers would catch them, but that list is personal data and can't be committed.

## Decision

- `scripts/privacy_scan.py` checks file contents, file names and (with `--history`) every commit's content and metadata for generic patterns: email addresses outside example domains, non-555 phone numbers, profile URLs, Google file IDs, user paths, ID numbers, scheduled task IDs, Project links. It runs in CI.
- The same script takes a private denylist from a path **outside** the repository, and refuses one inside it. A pre-push hook (`scripts/install-hooks.sh`) runs it with `--history` before every push.
- A short allowlist names the only exact strings allowed past the denylist: the maintainer's public GitHub handle in the author field, install commands and links.
- Every file is written for the repository; nothing is copied from working material. Examples use an invented candidate. Commits use a no-reply email address. Gitleaks also runs in CI.

## Consequences

- CI can't run the denylist layer, so the local hook is the real gate. A contributor without the maintainer's denylist only gets the generic layer; pull requests are reviewed by the maintainer, who runs the full scan before merging.
- False positives from the denylist are fixed by rewording, not by widening the allowlist.
