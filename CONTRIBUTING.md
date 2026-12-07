# Contributing

Thanks for helping improve AI Driven Job Hunt. Issues and pull requests are welcome.

## Ground rules

- **No personal data, ever.** Examples use the invented candidate Jordan Example (example.com addresses, 555 phone numbers). CI runs a privacy scan over every file and the full history; maintainers also run it with a private denylist before every push ([ADR 0005](https://github.com/Reid-Norman/ai-driven-job-hunt/blob/main/docs/decisions/0005-private-denylist-scan.md)).
- **Honest resumes are the product.** Changes that make it easier to claim something the candidate hasn't confirmed won't be merged.
- **Every finished step ends with a next step** ([ADR 0004](https://github.com/Reid-Norman/ai-driven-job-hunt/blob/main/docs/decisions/0004-next-step-contract.md)) and logs one row to the process log ([ADR 0008](https://github.com/Reid-Norman/ai-driven-job-hunt/blob/main/docs/decisions/0008-structured-process-log.md)).

## Setup

```bash
python3 -m pip install ".[dev]"     # pytest, python-docx, ruff
python3 scripts/lint_skills.py      # skill consistency
ruff check .
pytest
```

Building and checking page fill also needs LibreOffice and poppler-utils. Docs: `pip install -r docs/requirements.txt && mkdocs serve`.

Try the plugin locally in Claude Code with `claude plugin marketplace add ./` and `claude plugin install ai-driven-job-hunt@ai-driven-job-hunt`.

## Pull requests

- One change per pull request, with a line in `CHANGELOG.md` under "Unreleased".
- A new skill needs front matter (`name` matching its folder, a description that says when it's used), must read `shared/guard-rules.md` and `shared/next-steps.md`, must log its step, and must be added to `log_tool.py`'s skill list. `scripts/lint_skills.py` checks all of this.
- A decision that isn't obvious from the files gets a new record in `docs/decisions/`.
- Security issues: see [SECURITY.md](SECURITY.md), not a public issue.
