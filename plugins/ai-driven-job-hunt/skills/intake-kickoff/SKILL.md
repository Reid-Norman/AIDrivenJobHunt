---
name: intake-kickoff
description: Asks a candidate's job-search goals and constraints (target roles, field, country, location, salary floor, work authorization, start date, pace, which documents and job suggestions they want, how they'll answer questions) and collects their old resumes and other sources. Called by the job-hunt skill at the kickoff stage; also use when someone says "update my job targets" or "change my salary floor".
---

# Intake kickoff

Targets come before the resume assessment because they decide which gaps matter. This round is short and live. Nothing about the candidate's field, location or targets is assumed: everything here comes from their answers.

## Before anything
Read `shared/guard-rules.md`, `shared/next-steps.md`, `shared/storage.md` and the Kickoff section of `shared/question-bank.md` (two levels up from this skill's base directory). Resolve the candidate from `candidate.md`.

## 1. Ask
Ask the Kickoff questions in two or three short batches with AskUserQuestion where the answer is a choice (country, work model, answering style, documents, job suggestions) and in plain text where it isn't. Say in one line why the salary floor and work-authorization questions are asked. Never ask anything on the "never collected" list.

For **job suggestions** (question 10), explain the options plainly and record the choice:
- **None, I bring postings** (no extra usage): they paste or link postings; resumes are built on request.
- **Claude-run search, on request** (recommended to start): they type "find me jobs" when they want new postings.
- **Claude-run search, scheduled**: a morning search fills an Inbox for them to pick from, set up after their first live search. This is the heaviest scheduled task; offer three days a week as the cheaper option. A daily summary, automatic grading and reminders can be added later.
Say that each search uses the account's plan allowance like a chat does, and that a scheduled search is most of the cost.

For **documents** (question 11), ask whether they want resumes only, or also cover letters or screening-question answers. Recommend resumes only to start; the others can be switched on later by saying so.

## 2. Collect sources
Ask them to put every past resume they have in `Intake/Old-Resumes/` (any year and version: older ones often hold duties and numbers the newest one dropped), and anything else on the question 13 list in `Intake/`. Copy the most recent resume to `Intake/Resume-Original.<ext>`. Never edit the originals. If they paste a profile or job descriptions as text, save them as `.md` files in `Intake/`. If no resume is available yet, stop with the "Waiting on" line.

## 3. Record
- Profile section 1 (identity and logistics) and section 2 (search settings), each fact as stated.
- `candidate.md`: answering style, applications goal, documents, job suggestions.
- Tracker Criteria tab: salary floor, bonus rule, locations, lanes, exclusions, and one "Search: <term>" row per target title.
- Tracker Targets tab: dream employers, Status "Active" (only if they chose Claude-run search).
- Stage → `field-pack`.

## 4. Finish
Log the step (`shared/process-log.md`, step `kickoff`).
Summarize their targets in three lines and ask them to correct anything wrong. Then the next-step block:
- **Done:** goals recorded and resume received.
- **Next:** I'll research how resumes work in <field> in <country> and draft a checklist of skills for <target role>. You'll confirm it · **Where:** this chat · **Time:** about 10 minutes, mostly my research.
- **Type:** `/ai-driven-job-hunt:job-hunt` or say "continue".
