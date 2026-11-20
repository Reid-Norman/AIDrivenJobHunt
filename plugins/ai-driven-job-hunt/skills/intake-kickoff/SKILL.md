---
name: intake-kickoff
description: Asks a candidate's job-search goals and constraints (target roles, field, country, location, salary floor, work authorization, start date, pace, which automation they want, how they'll answer questions) and collects their resume and other sources. Called by the job-hunt skill at the kickoff stage; also use when someone says "update my job targets" or "change my salary floor".
---

# Intake kickoff

Targets come before the resume assessment because they decide which gaps matter. This round is short and live.

## Before anything
Read `shared/guard-rules.md`, `shared/next-steps.md`, `shared/storage.md` and the Kickoff section of `shared/question-bank.md` (two levels up from this skill's base directory). Resolve the candidate from `candidate.md`.

## 1. Ask
Ask the Kickoff questions in two or three short batches with AskUserQuestion where the answer is a choice (country, work model, answering style, automation) and in plain text where it isn't. Say in one line why the salary floor and work-authorization questions are asked. Never ask anything on the "never collected" list.

For **automation scope** (question 10), explain the options plainly and record the choice:
- **Bring your own postings** (no scheduled tasks, no extra cost): they paste or link postings; resumes are built on request.
- **Daily summary only**: one morning message with what to do today.
- **Automatic job suggestions**: a morning search that fills an Inbox for them to pick from. This is the heaviest scheduled task; offer three days a week as the cheaper option.
- **Full pipeline**: suggestions, automatic grading against their approved resumes, and reminders.
Say that each scheduled run uses the account's plan allowance like a chat does, and that the job suggestions run is most of the cost.

## 2. Collect sources
Ask for the latest resume (required) and anything else on the question 12 list. Save the resume unchanged to `Intake/Resume-Original.<ext>`, and other files to `Intake/`. If they paste a profile or job descriptions as text, save them as `.md` files there. If the resume isn't available yet, stop with the "Waiting on" line.

## 3. Record
- Profile section 1 (identity and logistics) and section 2 (search settings), each fact as stated.
- `candidate.md`: answering style, applications goal, the automation choice.
- Tracker Criteria tab: salary floor, bonus rule, locations, lanes, exclusions, and one "Search: <term>" row per target title.
- Tracker Targets tab: dream employers, Status "Active" (only if they chose automatic suggestions).
- Stage → `field-pack`.

## 4. Finish
Summarize their targets in three lines and ask them to correct anything wrong. Then the next-step block:
- **Done:** goals recorded and resume received.
- **Next:** I'll research how resumes work in <field> in <country> and draft a checklist of skills for <target role>. You'll confirm it · **Where:** this chat · **Time:** about 10 minutes, mostly my research.
- **Type:** `/ai-driven-job-hunt:job-hunt` or say "continue".
