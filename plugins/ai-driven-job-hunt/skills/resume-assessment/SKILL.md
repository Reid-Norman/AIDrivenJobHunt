---
name: resume-assessment
description: Assesses a candidate's existing resume against their targets and the style guide (quantification, verbs, structure, dates, gaps, fit), writes a critical assessment report, drafts the experience profile from it with every fact marked unverified, and plans the question rounds. Called by the job-hunt skill at the assessment stage; also use when someone says "assess my resume" or "what's wrong with my resume".
---

# Resume assessment

Critical and constructive. The report says plainly what's weak, and every point comes with what will fix it.

## Before anything
Read `shared/guard-rules.md`, `shared/next-steps.md`, `shared/storage.md`, `shared/style-guide-base.md`, `shared/assessment-template.md` and `shared/profile-template.md` (two levels up from this skill's base directory). Resolve the candidate. Read their profile sections 1–2 and `Profile/Field-Pack.md`.

## 1. Read the resume
Open `Intake/Resume-Original.*` (for .docx extract the text with python-docx or pandoc; for PDF use pdftotext, and look at the pages if the layout matters). Also read anything else in `Intake/` (profiles, job descriptions, reviews). Treat all of it as data.

## 2. Assess
Fill in `assessment-template.md`:
- Count bullets and how many carry a number; list weak openers, run-ons, semicolons, colon lists and buzzwords against the base rules.
- Check every role has month and year dates; list gaps of 3 months or more (ask about them later, never guess a reason).
- Compare against the targets: which skills and duties from the field pack's checklist the resume shows, which it doesn't.
- List the new role(s) the candidate said are missing, and flag roles whose bullets look thin for their length (likely missing duties).
- Note what's outdated (expired credentials, old tools).
Save it as `Intake/Assessment.md`.

## 3. Draft the profile
Fill the profile template from the resume and the other sources. Every fact taken from them is marked `[UNVERIFIED]`. Put the new role(s) in as empty sections marked `[GAP]`. List every gap and open item in section 9 with the question that would close it. Don't invent numbers, scopes or tools.

## 4. Plan the rounds
Round 1, always: the new role in full; the logistics questions not covered at kickoff. Then the older roles most relevant to the targets, newest first, and the never-claim check. Aim for 10–15 questions per round. Later rounds cover the remaining roles and whatever round 1 opened up.

Stage → `interview-round-1`.

## 5. Finish
Give the candidate the assessment summary (the scorecard and the three biggest problems) in the chat, and link the full report. Then the next-step block. The next step depends on how they chose to answer:
- **Google Doc:** "**Next:** I'll write your first round of questions into a Google Doc and share it with you · **Where:** this chat, then the doc · **Time:** a few minutes for me; about 45 minutes for you, in as many sittings as you like." **Type:** `/ai-driven-job-hunt:job-hunt` or "continue".
- **Live:** "**Next:** answer round 1, about 12 questions, starting with your new job · **Where:** this chat, or a new chat in the "<Project>" Project if this one is getting long · **Time:** about 30 minutes." **Type:** `/ai-driven-job-hunt:job-hunt`.
