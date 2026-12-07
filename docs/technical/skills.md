# Skills reference

All skills are invoked as `/ai-driven-job-hunt:<name>`, or by describing the task in plain words. Users only ever need `job-hunt`; it loads the others. Every skill reads `shared/guard-rules.md`, `shared/next-steps.md` and `shared/storage.md` first, and every skill except the router logs its finished step to the process log.

| Skill | Purpose | Reads | Writes | Ends with |
|---|---|---|---|---|
| `job-hunt` | Entry point. Finds the candidate, routes by stage and by request ("find me jobs", "export my log"), checks the retention date | `candidate.md` | Stage line | The loaded skill's next step |
| `candidate-setup` | Consent, then folder, tracker, process log, profile, style guide and anchor | templates | folder, tracker, `Logs/process-log.csv`, `candidate.md` | "Add your old resumes, then answer about 13 questions about your goals" |
| `intake-kickoff` | Goals, constraints, documents and job-search choice, old resumes and sources | question bank | profile §1–2, Criteria, Targets, `Intake/` | "I'll research your field" |
| `field-pack` | Starts from a seed field pack if one fits; researched formats, title and term equivalents, abbreviations, never-claim checklist; confirmed by the candidate | profile §2 | `Field-Pack.md`, Criteria, style guide B1 | "I'll assess your resume" |
| `resume-assessment` | Merges every old resume, lists conflicts between versions, critical scorecard, draft profile with `[UNVERIFIED]` facts, round plan | old resumes, field pack | `Assessment.md`, profile | Round 1, as a doc or live |
| `experience-interview` | Builds a round (live in short sessions, or a Google Doc), merges answers, readiness check | profile, question bank | question doc, profile | Next round, or first drafts |
| `style-discovery` | Three drafts (classic, modern, compact), preference questions, first library resume | profile, style guide, `references/variants.md` | drafts, personal rules, `Library/L01_*`, Library and Bullets tabs | First job search, or paste a first posting |
| `tailor-resume` | Posting gate, format, fit table, gap questions, build, verify, record | posting, profile, style guide, field pack | `Postings/`, `Drafts/`, `Notes/`, profile, Pipeline | Review the draft |
| `review-queue` | Daily queue: submit, review, approve, library; "done for today" | tracker | Pipeline, Applied, Library, Bullets, Kit, `Submitted/` | Next item, or done for today with "one more" |
| `pipeline-scheduler` | Creates, changes or removes the candidate's scheduled tasks | task templates | scheduled tasks, `candidate.md`, optional tabs | What happens first, and when |
| `job-search` | Web and careers-page search, screening, honest fit rating, source recorded; first run calibrated with the candidate | Criteria, Targets, profile, field pack | Inbox, Seen, Search log, Criteria | Pick jobs in the Inbox, or set the schedule |
| `process-log` | Shows, checks and exports the process log for the candidate to send | `Logs/process-log.csv` | an export file | Send the file yourself |
| `candidate-offboard` | Pause, or export then delete, with a manual checklist | everything | deletions | The manual checklist |

## Conventions for contributors

- **Front matter:** `name` matches the folder; `description` is third person, says when the skill is called and lists the phrases that should trigger it.
- **Shared paths:** skills refer to shared files as `shared/<file>`, two levels up from the skill's base directory, which Claude is given when the skill loads.
- **Every exit has a next step**, including errors and "waiting on someone". Review a new skill's every `stop` for one.
- **Checked in CI:** `scripts/lint_skills.py` enforces front matter, the guard rules and next-step reads, logging, stage names and shared-file references.
- **No candidate data in examples.** Use the invented candidate in `resume-spec-example.json` (Jordan Example, example.com, 555 numbers). The privacy scan enforces it.
