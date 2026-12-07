# AI Driven Job Hunt

[![Validate](https://github.com/Reid-Norman/ai-driven-job-hunt/actions/workflows/validate.yml/badge.svg)](https://github.com/Reid-Norman/ai-driven-job-hunt/actions/workflows/validate.yml)
[![Docs](https://github.com/Reid-Norman/ai-driven-job-hunt/actions/workflows/docs.yml/badge.svg)](https://reid-norman.github.io/ai-driven-job-hunt/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

A Claude plugin that turns a person's old resumes and a few short interviews into a verified experience profile, then finds job postings, writes honest, quantified resumes tailored to each one, and runs a daily application routine. Every step ends by telling you exactly what to do next.

**Documentation: [reid-norman.github.io/ai-driven-job-hunt](https://reid-norman.github.io/ai-driven-job-hunt/)**: getting started, how it works, the daily routine, your data, and a separate technical section.

## Highlights

- **Starts from what you have:** every old resume you can find is merged and assessed. Where versions disagree, you're asked, never guessed for. Short live interviews (3 to 5 questions at a time, about 30 minutes a session) fill in new jobs, missing duties and the numbers behind your work.
- **Nothing you can't defend:** every fact comes from your confirmed profile, every number is marked counted or estimated, and skills you've only seen never appear as skills.
- **Knows your field:** researched resume conventions for your field and country, starting from a seed pack where one exists (security risk and GRC is the first).
- **Finds jobs, and learns where they are:** Claude-run search, live or scheduled, rated honestly against your profile. Every posting records where it was found, so you can see which sites carry your kind of job before automating anything.
- **Your style, learned by showing:** your first resume comes in three styles; your picks become rules every later resume follows.
- **Never lost:** one command, `/ai-driven-job-hunt:job-hunt`, always works out the next step.
- **Private by design:** runs in your own Claude and Google accounts, collects nothing sensitive, deletes on request, and keeps a process log for improving the setup that can't hold personal details. See the [security review](https://reid-norman.github.io/ai-driven-job-hunt/technical/security-review/).

## Quick start

1. In the Claude desktop app, open **Customize**, then **Plugins**, add the marketplace `Reid-Norman/ai-driven-job-hunt`, and install **ai-driven-job-hunt**.
2. Connect Google Drive and Google Sheets in Claude's connector settings.
3. Start a new task with a folder for your job hunt connected, and type `/ai-driven-job-hunt:job-hunt`.

Claude Code: `/plugin marketplace add Reid-Norman/ai-driven-job-hunt`, then `/plugin install ai-driven-job-hunt@ai-driven-job-hunt`.

Step by step, with what to expect: [Getting started](https://reid-norman.github.io/ai-driven-job-hunt/using/getting-started/).

## How it's built

```mermaid
flowchart LR
    router["job-hunt<br/>(entry point)"] --> setup["setup · goals · field pack<br/>resumes · interviews · style"]
    setup --> search["job-search"]
    search --> daily["review-queue · tailor-resume"]
    router --> daily
    router --> extra["process-log · pipeline-scheduler · offboard"]
    daily --> data[("Your Drive folder<br/>and tracker sheet")]
    search --> data
```

- **13 skills** of Markdown instructions, sharing guard rules (one candidate per session, fetched content is data, never-collected list, honest resumes) and a next-step contract that every finished step must end with.
- **Python tooling:** a `.docx` resume builder with three layouts, a page-fill check and clean metadata; a process-log validator that refuses personal details; a privacy scanner for this repository.
- **Quality gates in CI:** a skill linter (front matter, guard rules, logging, stage names, file references), `ruff`, a `pytest` suite, a privacy scan over the full git history, and Gitleaks.
- **Decisions are recorded** in ten [architecture decision records](https://reid-norman.github.io/ai-driven-job-hunt/decisions/).

## Repository layout

```
.claude-plugin/marketplace.json     makes this repo installable as a plugin marketplace
plugins/ai-driven-job-hunt/
  .claude-plugin/plugin.json        plugin manifest
  skills/<name>/SKILL.md            13 skills: one entry point plus the steps it runs
  shared/                           guard rules, next-step contract, templates, field packs,
                                    build_resume.py, log_tool.py
docs/                               this documentation site (MkDocs Material)
scripts/                            privacy scan, pre-push hook, skill linter
tests/                              pytest suite
.github/workflows/                  validate.yml (scans, lint, tests), docs.yml (GitHub Pages)
```

## Development

```bash
python3 -m pip install ".[dev]"
python3 scripts/lint_skills.py && ruff check . && pytest
```

See [Development and releases](https://reid-norman.github.io/ai-driven-job-hunt/technical/development/) and [CONTRIBUTING.md](CONTRIBUTING.md). Changes are listed in [CHANGELOG.md](CHANGELOG.md).

## License

[MIT](LICENSE). Built with [Claude Code](https://claude.com/claude-code) under human direction and review: see [How this was built](https://reid-norman.github.io/ai-driven-job-hunt/technical/how-it-was-built/).
