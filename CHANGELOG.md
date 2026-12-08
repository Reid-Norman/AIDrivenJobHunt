# Changelog

All notable changes to this plugin. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- Dependabot keeps the workflows' GitHub Actions and the Python dev tools up to date, with monthly grouped pull requests.

### Fixed
- Privacy scan allows GitHub's own service addresses (noreply and support at github.com), which Dependabot commits carry.
- Privacy scan no longer reports git commit hashes that start with "1" as Google Drive IDs.

## [0.2.1] - 2026-12-08

### Changed
- Plugin shows as "AI-Driven Job Hunt" in the app (`displayName`); its id and commands stay `ai-driven-job-hunt`.

## [0.2.0] - 2026-12-07

Prepared for the first pilot user: someone running it for themselves in the Claude desktop app, in a field other than the author's.

### Added
- **`job-search` skill:** Claude-run job search into the tracker Inbox, live for the first run so the candidate can tune it, then on request or on a schedule. Every posting records its source, and every run adds a row to a new **Search log** tab ([ADR 0007](https://github.com/Reid-Norman/AIDrivenJobHunt/blob/main/docs/decisions/0007-claude-run-search-before-a-collector.md)).
- **Process log:** a structured CSV in the candidate's folder recording time, questions, stuck points and a rating per step, with no personal details. `log_tool.py` validates every row; the new **`process-log` skill** shows, checks and exports it for the candidate to send ([ADR 0008](https://github.com/Reid-Norman/AIDrivenJobHunt/blob/main/docs/decisions/0008-structured-process-log.md)).
- **Seed field packs:** `shared/field-packs/`, starting with security risk and GRC, used by `field-pack` as a starting point for research ([ADR 0009](https://github.com/Reid-Norman/AIDrivenJobHunt/blob/main/docs/decisions/0009-seed-field-packs.md)).
- **Documents choice** at kickoff: resumes only (recommended to start), or also cover letters or screening answers.
- `first-search` stage between style discovery and the daily routine.
- Tests (`pytest`) for the log tool, privacy scan, skill linter and resume builder; `ruff` lint; `scripts/lint_skills.py` replaces the inline CI shell checks and also checks logging, stage names and shared-file references.
- MIT license, this changelog, contributing guide.

### Changed
- **Runs in the candidate's own account by default**, with `candidate.md` at the root of their folder; running it for someone else stays supported ([ADR 0010](https://github.com/Reid-Norman/AIDrivenJobHunt/blob/main/docs/decisions/0010-candidate-runs-it-in-their-own-account.md)).
- **Reads every old resume**, not just the latest. Facts are merged across versions, and conflicts between versions become questions, never guesses.
- **Shorter interview sessions:** live by default in the desktop app, 3 to 5 questions at a time, about 30 minutes a session, "skip for now" on every question. Numbers that can only be defended as a minimum are recorded as "40+".
- Scheduled discovery is capped per run and writes the Search log; templates note that scheduled runs happen in the cloud.
- CI split into a privacy job and a plugin job. Gitleaks runs as the pinned, checksum-verified CLI over the full history. The docs site publishes only once the repository is public.

## [0.1.0] - 2026-11-19

First version: 11 skills (entry router, setup, kickoff, field pack, resume assessment, experience interview, style discovery, tailoring, review queue, scheduler, offboarding), shared guard rules and next-step contract, resume build script with three layouts, MkDocs documentation with a security review and six decision records, and a two-layer privacy scan.

[0.2.1]: https://github.com/Reid-Norman/AIDrivenJobHunt/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/Reid-Norman/AIDrivenJobHunt/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/Reid-Norman/AIDrivenJobHunt/releases/tag/v0.1.0
