---
name: pipeline-scheduler
description: Creates, changes or removes a candidate's scheduled tasks (job suggestions, daily summary, grading, reminders) from the plugin's templates, with only the connectors each needs and the candidate's own tracker and files. Called by the job-hunt skill when a ready candidate chose scheduled job search; also use when someone says "set up my daily job search", "stop the reminders", or "change my schedule".
---

# Pipeline scheduler

## Before anything
Read `shared/guard-rules.md`, `shared/next-steps.md`, `shared/storage.md` and `shared/scheduled-task-templates.md` (two levels up). Resolve the candidate. Read the job suggestions choice, documents and goal in `candidate.md`. Scheduled discovery follows the same rules as the `job-search` skill; its prompt carries them, since scheduled runs start fresh in the cloud. Find the scheduling tools available in this session (search for them with ToolSearch if they're deferred). If there are none, say this session can't create scheduled tasks and stop with the "To unblock" line.

## 1. Confirm the plan
List the existing scheduled tasks and check for any already made for this candidate (their name is in the task name). Show the plan in plain words: each task, what it does, when it runs, and that each run uses the plan allowance like a chat (job suggestions most of all). Offer the cheaper schedule for each. Ask with AskUserQuestion to confirm or change it.

Always use the candidate's time zone. Never put two people in one task.

## 2. Create
For each confirmed task:
- Name: "Job hunt – <First> – <task>".
- Prompt: the template with the shared rules block at the top and every placeholder filled from `candidate.md`. Read the filled prompt once to check it names only this candidate's tracker and files.
- Connectors: only those the template lists for that task.
- Notifications: push on, email off, unless the candidate asks otherwise.
Record each task's name, schedule and ID in `candidate.md` under "Pipeline choices". Add any tracker tabs the tasks need (Inbox, Seen, Targets, Grades) from `shared/tracker-schema.md`, and seed the Criteria rubric rows if grading is on.

Report each task's approval setting as the tool returns it. If runs will stop to ask for approval, say that the owner can turn on automatic approval in the task's settings.

## 3. Change or remove
Change a schedule or prompt with the update tool, or remove a task with the delete tool, only when the operator asks. Update `candidate.md` to match.

## 4. Finish
Log the step (`shared/process-log.md`, step `schedule`).
Stage → `active` (if it was `ready`). Next-step block:
- **Done:** <n> scheduled tasks are set up: <one line each with when they run>.
- **Next:** <the first thing that will happen, e.g. "Tomorrow at 7:40 you'll get a phone notification with new jobs in your Inbox. Mark 1–2 as Add to Pipeline in your tracker (link)."> · **Where:** your phone, then the tracker.
- **Meanwhile:** if you already have a posting in mind, type `/ai-driven-job-hunt:job-hunt` in a new session and paste it.
