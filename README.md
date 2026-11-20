# AI Driven Job Hunt

A Claude plugin that turns an old resume into a verified experience profile, then writes honest, quantified resumes tailored to each job posting and runs a daily application routine. Every step ends by telling you exactly what to do next.

**📖 Documentation: [reid-norman.github.io/ai-driven-job-hunt](https://reid-norman.github.io/ai-driven-job-hunt/)**: getting started, how it works, the daily routine, your data, and a separate technical section.

## Highlights

- **Starts from what you have:** your current resume is assessed, then a few rounds of plain-language questions (in a Google Doc or in chat) fill in new jobs, missing duties and the numbers behind your work.
- **Nothing you can't defend:** every fact comes from your confirmed profile, every number is marked counted or estimated, and skills you've only seen never appear as skills.
- **Your style, learned by showing:** your first resume comes in three styles; your picks become rules every later resume follows.
- **Tailored per posting:** a fit check, a few targeted questions, and a resume in the format that employer expects.
- **Never lost:** one command, `/ai-driven-job-hunt:job-hunt`, always works out the next step. Every message ends with what to do next, and when you're done for the day.
- **Private by design:** one person per workspace, nothing sensitive collected, a deletion skill, and a public repository that contains no one's personal data. See the [security review](https://reid-norman.github.io/ai-driven-job-hunt/technical/security-review/).

## Quick start

1. In the Claude desktop app, open the Plugins page, select **Add marketplace** and enter `Reid-Norman/ai-driven-job-hunt`. Install **ai-driven-job-hunt**.
2. Connect Google Drive and Google Sheets in Claude's connector settings.
3. Create a Project for the person whose job hunt this is, with its memory kept separate.
4. In a chat in that Project, type `/ai-driven-job-hunt:job-hunt`.

Claude Code: `/plugin marketplace add Reid-Norman/ai-driven-job-hunt`, then `/plugin install ai-driven-job-hunt@ai-driven-job-hunt`.

Step by step, with what to expect in the first week: [Getting started](https://reid-norman.github.io/ai-driven-job-hunt/using/getting-started/).

## Repository layout

```
.claude-plugin/marketplace.json     makes this repo installable as a plugin marketplace
plugins/ai-driven-job-hunt/
  .claude-plugin/plugin.json        plugin manifest
  skills/<name>/SKILL.md            11 skills: one entry point plus the steps it runs
  shared/                           guard rules, next-step contract, templates, build script
docs/                               this documentation site (MkDocs Material)
scripts/                            privacy scan and pre-push hook
.github/workflows/                  validate.yml (privacy scan, gitleaks, plugin checks), docs.yml
```

Built with [Claude Code](https://claude.com/claude-code) under human review: see [How this was built](https://reid-norman.github.io/ai-driven-job-hunt/technical/how-it-was-built/).
