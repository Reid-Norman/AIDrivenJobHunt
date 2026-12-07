# Storage: where each candidate's data lives

## The anchor: `candidate.md`
Every candidate has exactly one `candidate.md` (template: `candidate-template.md`). It names the candidate and lists the only IDs and paths any skill may use for them. Find it in this order and stop at the first hit:

1. A claude.ai Project doc named `candidate.md` (use the Projects tool, `project_read`). This is the normal case: one Project per candidate.
2. `candidate.md` at the root of the single folder connected to this session (desktop app folder, or the working directory in Claude Code).

If none is found, the candidate hasn't been set up: run `candidate-setup`. If more than one is found, stop (guard rule 1).

## The candidate's folder (system of record)
Everything except the anchor and the tracker lives in one folder. Put it in Google Drive: scheduled tasks run in the cloud, so they can only read the profile through the Google Drive connector. With Google Drive for desktop the same folder also appears on the candidate's computer, where the desktop app can work on it directly.

```
<Candidate folder>/
  Profile/
    Experience-Profile.md     facts: the only source for any resume
    Style-Guide.md            the base rules plus this person's own
    Field-Pack.md             their field's terms, conventions and never-claim checklist
  Intake/
    Old-Resumes/              every past resume they have, unchanged (any versions, any years)
    Resume-Original.<ext>     the most recent of them, copied here by intake-kickoff
    Assessment.md             the resume assessment report
    Questions-Round-<n>       one Google Doc per question round
  Postings/                   one .md per posting, with its Source line
  Notes/                      one .md per tailoring run
  Library/L<nn>_<Lane>/       approved resumes: <First>-<Last>_Resume.docx, .pdf, spec.json
  Drafts/<Company>_<Role>/    work in progress
  Submitted/                  exact copies of what was sent, dated
  Logs/
    process-log.csv           how each step went; no personal details (process-log.md)
```

## How to reach files, in order of preference
1. **A shell on the computer that holds the folder** (device bash, or Claude Code's own shell): read and write the files directly.
2. **The desktop app's device file tools**: list, stage and commit files.
3. **The Google Drive connector**: read and write by the file and folder IDs in `candidate.md`. Markdown files are stored as plain text files.

If none of these can reach the folder, stop and use the "Blocked" line of the next-step block: tell the operator to open the Claude desktop app on the computer with the folder, or to connect Google Drive.

## The tracker
One Google Sheet per candidate, created by `candidate-setup` from `tracker-schema.md`. Its ID is in `candidate.md`. Scheduled tasks read the profile from the folder, so the tracker has no copy of the profile.

## Working files
Build, render and check in a temporary working directory, never in the candidate's folder. Only finished files go to the folder: no temporary PDFs, images or lock files.
