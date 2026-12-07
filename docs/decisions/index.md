# Architecture decision records

Short records of the decisions that aren't obvious from the files: the context, what was decided, and what it costs. They're numbered in the order they were made and never rewritten; a changed decision gets a new record that supersedes the old one.

| ADR | Decision | Date |
|-----|----------|------|
| [0001](0001-plugin-with-marketplace.md) | Ship as one plugin in a repository that is also its marketplace | 2026-11-19 |
| [0002](0002-folder-as-system-of-record.md) | The candidate's Drive folder is the system of record | 2026-11-19 |
| [0003](0003-one-candidate-per-workspace.md) | One candidate per Project, anchored by `candidate.md` | 2026-11-19 |
| [0004](0004-next-step-contract.md) | Every finished step ends with a next-step block | 2026-11-19 |
| [0005](0005-private-denylist-scan.md) | Two-layer privacy scan with a denylist kept outside the repo | 2026-11-19 |
| [0006](0006-style-learned-from-drafts.md) | Learn style preferences from three first drafts | 2026-11-19 |
| [0007](0007-claude-run-search-before-a-collector.md) | Claude-run search first; a scripted collector only when the sources justify it | 2026-12-07 |
| [0008](0008-structured-process-log.md) | A structured process log, owned and sent by the candidate | 2026-12-07 |
| [0009](0009-seed-field-packs.md) | Seed field packs, completed by research | 2026-12-07 |
| [0010](0010-candidate-runs-it-in-their-own-account.md) | Candidates run it in their own accounts by default (amends 0003) | 2026-12-07 |
