# Development and releases

## Repository layout

```
.claude-plugin/marketplace.json            the marketplace catalogue (one plugin)
plugins/ai-driven-job-hunt/
  .claude-plugin/plugin.json               manifest and icon
  skills/<name>/SKILL.md                   one folder per skill (style-discovery also has references/)
  shared/                                  files every skill reads
docs/                                      MkDocs Material site, published to GitHub Pages
scripts/privacy_scan.py                    personal-data scan (generic patterns + private denylist)
scripts/privacy-allowlist.txt              the few exact strings allowed past the denylist
scripts/install-hooks.sh                   installs the pre-push privacy scan
scripts/lint_skills.py                     skill consistency checks (front matter, rules, logging, stages, references)
tests/                                     pytest suite: log tool, privacy scan, skill linter, resume builder
pyproject.toml                             dev dependencies, pytest and ruff settings
.github/workflows/validate.yml             privacy scan, gitleaks, JSON, skill lint, ruff and pytest
.github/workflows/docs.yml                 builds and publishes the docs
```

## Try changes locally

**Claude Code**

```bash
claude plugin validate ./plugins/ai-driven-job-hunt
claude plugin validate .
claude plugin marketplace add ./          # register this checkout as a marketplace
claude plugin install ai-driven-job-hunt@ai-driven-job-hunt
```

Edits to a locally added marketplace take effect at the next session, or after `/reload-plugins`.

**Build script**

```bash
pip install python-docx           # plus LibreOffice and poppler-utils for --pages
python3 plugins/ai-driven-job-hunt/shared/build_resume.py \
  plugins/ai-driven-job-hunt/shared/resume-spec-example.json /tmp/example.docx --pages 1 --fit
```

## Checks and tests

```bash
python3 -m pip install ".[dev]"
python3 scripts/lint_skills.py    # every skill: front matter, guard rules, next steps, logging, stages, shared refs
ruff check .
pytest                            # log tool refusals, privacy patterns, skill lint, resume metadata
```

CI runs the same commands, plus the privacy scan over the full history and Gitleaks.

## Privacy scan

Two layers ([ADR 0005](../decisions/0005-private-denylist-scan.md)):

1. **Generic patterns** (CI and local): email addresses outside example domains, phone numbers that aren't 555 numbers, profile URLs, Google file IDs, user paths, ID numbers, scheduled task IDs, Project links. Checks file contents, file names and, with `--history`, every commit's content and metadata.
2. **Private denylist** (local only): one identifier per line (your name, contact details, employers, schools, account and file IDs, local paths), in a file **outside** the repository. The script refuses a denylist stored inside it.

```bash
PRIVACY_DENYLIST=~/private/denylist.txt scripts/install-hooks.sh   # once per clone
python3 scripts/privacy_scan.py --history --denylist ~/private/denylist.txt
```

## Release

1. Bump `version` in `plugins/ai-driven-job-hunt/.claude-plugin/plugin.json` and `pyproject.toml`, and move the "Unreleased" notes in `CHANGELOG.md` under the new version.
2. Run the validators and the privacy scan with `--history`.
3. Merge to `main` by pull request.
4. Tag `vX.Y.Z` and create a GitHub release with notes and a `.plugin` file built from the plugin folder: `cd plugins/ai-driven-job-hunt && zip -r ../../AIDrivenJobHunt-X.Y.Z.plugin . -x "*.DS_Store"`.

## Repository settings (maintainer)

- Two-factor authentication on the maintainer's GitHub account, with a passkey or security key.
- Branch protection on `main`: pull requests required, status checks required, no force pushes, no deletion.
- GitHub Pages source: GitHub Actions.
- Secret scanning and push protection on.
- Any GitHub App with write access limited to the repositories it needs.
