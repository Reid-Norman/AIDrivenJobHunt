---
name: job-hunt
description: The main entry point of AI Driven Job Hunt. Works out where a candidate is (setup, intake questions, first drafts, or daily applications) and runs the next step, always ending with what to do next. Use when someone types /ai-driven-job-hunt:job-hunt, says "what's next", "continue my job hunt", "start my job search setup", "set up a job hunt for <name>", or brings back answers, a posting or a finished application and isn't sure which step comes next.
---

# Job hunt: the main entry point

This is the one command a person needs to remember. It reads where the candidate is and runs the right step, then ends with the next one. It never leaves anyone wondering what to do.

## Before anything
This skill's base directory is shown when it loads. The plugin's shared files are two levels up, in `shared/`. Read these first, every run:
- `shared/guard-rules.md`: the rules that come before everything else.
- `shared/next-steps.md`: the block every finished step ends with.
- `shared/storage.md`: how to find `candidate.md` and the candidate's files.

Every other skill in this plugin is loaded with the Skill tool as `ai-driven-job-hunt:<name>`.

## 1. Find the candidate
Follow `storage.md` to find `candidate.md`.
- **None found:** this is a new candidate. Ask with AskUserQuestion: "Who is this job hunt for?" with "Me" (recommended: you run it in your own account) / "Someone I'm helping". Then load `candidate-setup`.
- **More than one:** stop (guard rule 1). Ask which person this session is for, and tell the operator to use that person's own Project.
- **One found:** greet the candidate by their preferred first name and go to step 2.

If `candidate.md` has a "Delete everything after" date that has passed, say so first and offer `candidate-offboard` before anything else.

## 2. Route by stage
Read the Stage line in `candidate.md` and load the matching skill. If the person's message clearly asks for something else (they pasted a posting, they say they applied, they want to stop), do that instead, as long as the stage allows it.

| Stage | Load | Unless |
|---|---|---|
| setup | `candidate-setup` | |
| kickoff | `intake-kickoff` | |
| field-pack | `field-pack` | |
| assessment | `resume-assessment` | the resume hasn't been uploaded yet: ask for it (next-step block) |
| interview-round-<n> | `experience-interview` | |
| style-discovery | `style-discovery` | |
| first-search | `job-search` | they chose "none, I bring postings": skip to `ready` |
| ready | `review-queue` | first time at this stage: if they chose scheduled search and none exists yet, load `pipeline-scheduler` first |
| active | `review-queue` | |
| paused | Ask: resume the search, or offboard | |
| offboarded | Say the search is closed and nothing is stored; offer to start fresh with `candidate-setup` | |

Requests any stage can take: "find me jobs" → `job-search` (from `ready` on); "export my log", "show my log" → `process-log`; "stop", "pause", "delete my data" → `candidate-offboard`; "help" or "something's wrong" → read the FAQ link in the Rules below, then say what to try.

A pasted posting before the stage is `ready` or `active`: save it to `Postings/`, say that resumes can only be built once the profile is ready, and give the next step for the current stage.

## 3. Hand back
When a loaded skill finishes, it ends with the next-step block. If it doesn't, write one yourself before ending the turn. When a skill finishes a stage, update the Stage line and "Last updated" in `candidate.md`.

## Rules
- Never write a resume, ask intake questions or change the tracker in this skill directly: the skills it loads do that.
- Plain language. The person may not be technical.
- Troubleshooting for the person is at https://reid-norman.github.io/ai-driven-job-hunt/using/faq/. Point to it, don't paste it.
- If the session can't reach the candidate's folder or tracker, use the next-step block's "To unblock" line and say exactly what to open or connect.
