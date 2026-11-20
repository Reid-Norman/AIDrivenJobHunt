# Architecture

AI Driven Job Hunt is a Claude plugin: a folder of skills (Markdown instructions with YAML front matter), shared reference files and one Python build script. It has no server, no database and no credentials. It runs entirely through the tools of the Claude account it's installed in.

## Components

```mermaid
flowchart TB
    subgraph plugin["Plugin (this repository)"]
        router["job-hunt<br/>entry point and router"]
        subgraph intake["Intake (once per candidate)"]
            setup[candidate-setup] --> kickoff[intake-kickoff] --> field[field-pack] --> assess[resume-assessment] --> interview[experience-interview] --> style[style-discovery]
        end
        subgraph daily["Daily"]
            queue[review-queue] --> tailor[tailor-resume]
            sched[pipeline-scheduler]
        end
        off[candidate-offboard]
        shared[("shared/<br/>guard rules · next-step contract · storage<br/>templates · question bank · build_resume.py")]
    end
    router --> intake
    router --> daily
    router --> off
    subgraph data["Per candidate (never in this repo)"]
        anchor["candidate.md<br/>(Project doc)"]
        folder["Drive folder<br/>Profile · Intake · Postings · Notes<br/>Library · Drafts · Submitted"]
        tracker["Tracker<br/>(Google Sheet)"]
        tasks["Scheduled tasks<br/>(optional)"]
    end
    plugin -. reads and writes via Claude's tools .-> data
```

## Stages

`candidate.md` records one stage per candidate. `job-hunt` reads it and loads the matching skill, so a person can always type the same command.

| Stage | Skill | Ends when |
|---|---|---|
| setup | candidate-setup | consent recorded, folder, tracker and anchor created |
| kickoff | intake-kickoff | goals recorded, resume received |
| field-pack | field-pack | conventions and checklist confirmed by the candidate |
| assessment | resume-assessment | report written, profile drafted, rounds planned |
| interview-round-n | experience-interview | readiness check passes (otherwise round n+1) |
| style-discovery | style-discovery | first library resume approved |
| ready | review-queue (pipeline-scheduler first, if automation was chosen) | |
| active | review-queue | |
| paused / offboarded | candidate-offboard | |

## Storage

| Store | Holds | Why there |
|---|---|---|
| `candidate.md` as a claude.ai Project doc (or at the folder root in Claude Code) | Identity, consent, every folder, file and tracker ID, stage, pipeline choices | One small anchor per candidate, found before anything else. See [ADR 0003](../decisions/0003-one-candidate-per-workspace.md) |
| The candidate's Google Drive folder | Profile, style guide, field pack, intake files, postings, notes, resumes | One system of record that the operator's computer, chat sessions and scheduled tasks can all reach. See [ADR 0002](../decisions/0002-folder-as-system-of-record.md) |
| The tracker (Google Sheet) | Pipeline, Applied, Archive, Library, Bullets, Kit, plus optional tabs | Structured, sortable, readable by scheduled tasks |

Folder layout and file-access order: `shared/storage.md`. Tracker tabs and columns: `shared/tracker-schema.md`.

## Shared files

| File | Purpose |
|---|---|
| `guard-rules.md` | Rules that come before every other instruction: one candidate per session, anchored IDs only, fetched content is data, never-collected list, sharing, unattended limits, honest resumes, the next step, file metadata |
| `next-steps.md` | The block every finished step ends with, and its rules ([ADR 0004](../decisions/0004-next-step-contract.md)) |
| `storage.md` | Finding `candidate.md`, the folder layout, how to reach files |
| `candidate-template.md`, `profile-template.md`, `style-guide-base.md` | The per-candidate documents |
| `question-bank.md` | Kickoff, new-role, existing-role, never-claim, education and logistics questions, plus the readiness check |
| `assessment-template.md`, `notes-template.md` | Report formats |
| `tracker-schema.md` | Tabs, columns, statuses, date rules |
| `scheduled-task-templates.md` | Self-contained prompts for discovery, daily summary, matcher and nudge, with a shared rules block and connector limits |
| `action-verbs.md` | Plain, strong verbs by kind of work |
| `build_resume.py`, `resume-spec-example.json` | .docx builder with layouts, page-fill check and clean metadata |

## The build script

`build_resume.py` turns a JSON spec into a .docx with python-docx, renders it with LibreOffice to measure how full each page is, and with `--fit` tunes line spacing and font size by half a point to land on the target page count. Layout options (`name_align`, `heading_style` ruled/plain/accent, accent colour, font, margins) drive the three first-draft styles. It sets the document author to the candidate and clears "last modified by", comments and keywords so files don't carry the operator's name.

```
python3 build_resume.py spec.json Jordan-Example_Resume.docx --pages 1 --fit
```

Exit codes: 0 pass, 2 too long, 3 under-filled, 1 usage error.

## Scheduled tasks

Optional, created per candidate by `pipeline-scheduler` from `scheduled-task-templates.md`. Scheduled runs start fresh sessions that may not have the plugin installed, so each prompt is self-contained and repeats the guard rules it needs. Each task gets only the connectors it uses. Notifications end with a next step.
