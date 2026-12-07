---
name: experience-interview
description: Runs a candidate's experience question rounds - builds each round from the profile's gaps (new roles, missing duties in older roles, numbers with their source, skill levels, never-claim check), delivers it as a shared Google Doc or live in chat, merges the answers into the experience profile, and runs the readiness check. Called by the job-hunt skill at an interview-round stage; also use when a candidate says "I finished the questions", "I answered the doc", or "ask me about my new job".
---

# Experience interview

Fills the profile with facts the candidate can defend in an interview. The two failure modes to prevent: numbers that turn out wrong after a resume has gone out, and skills claimed that the candidate can't talk about.

## Before anything
Read `shared/guard-rules.md`, `shared/next-steps.md`, `shared/storage.md` and `shared/question-bank.md` (two levels up from this skill's base directory). Resolve the candidate. Read the profile, `Intake/Assessment.md` and the field pack.

Work out which part of the round this is:
- **No questions sent for the current round yet** → part A.
- **Questions sent, answers came back** (the doc has answers, or the candidate is answering live) → part B.
- **Questions sent, no answers yet** → remind them where the doc is and stop with the "Waiting on" line.

## A. Build and send the round
1. Pick 10–15 questions from the question bank and the field pack's "Questions for the experience interview" (if any), using the round plan in section 9 of the profile. Fill in the role names and the resume's current wording so each question is concrete. Explain the four skill levels and the "checked / estimate" marking once at the top.
2. **Google Doc:** create "<First> – Experience Questions, round <n>" in `Intake/`. Lay it out as numbered questions, each followed by an "Answer:" line, grouped by role with a heading per role. Add a short intro: what this is for, that estimates are fine if marked, that blank means "skip", and roughly how long it takes. Share it with the candidate's email only, as an editor, with restricted access, and confirm the permissions (guard rule 5).
   **Live (the default in the desktop app):** ask in batches of 3–5, using AskUserQuestion for skill levels and yes/no, plain text for the rest. Offer "skip for now" every time. At about 30 minutes, save everything so far, say how many questions are left, and end the session with the next-step block (a new chat picks up where this left off).
3. Next-step block (Google Doc):
   - **Done:** round <n> questions are ready in "<doc name>" (link).
   - **Next:** answer the questions in the doc · **Where:** the Google Doc · **Time:** about <n> minutes, in as many sittings as you like.
   - **Waiting on:** <First>. When the answers are in, type `/ai-driven-job-hunt:job-hunt` in a new session.

## B. Merge the answers
1. Read every answer. For each:
   - Put the fact in the right role and section, worded as narrowly as the candidate wrote it.
   - Mark numbers `(checked)` or `(est.)`. An estimate with no way to defend it ("not sure, maybe 50?") becomes an `[OPEN]` follow-up, not a fact. If they can defend a minimum but not an exact figure, record the minimum with a plus sign ("40+") and say that's how it will appear.
   - Record skill levels. "Exposure" items stay out of resume material. "Never" items go on the never-claim list.
   - Confirmed facts lose their `[UNVERIFIED]` marker. Facts the candidate says are wrong are corrected, with a line in section 0 if a delivered resume used them.
   - Anything on the guard rules' "never collected" list is left out, and you say so in one line.
2. Ask live follow-ups for anything contradictory or unclear, at most 5. Put the rest in the next round.
3. Update section 8 (positioning) and section 9 (open items), and bump "Round" and "Last updated" on the profile's second line.
4. Run the **readiness check** from the question bank.
   - **Not ready:** plan the next round in section 9. Stage → `interview-round-<n+1>`.
   - **Ready:** Stage → `style-discovery`.

## Finish
Log the step (`shared/process-log.md`, step `interview-round`).
Summarize in a few lines: what's now in the profile, what's still open. Then the next-step block:
- Not ready: **Next:** round <n+1>, about <k> questions on <topics> · **Where:** this chat · **Type:** `/ai-driven-job-hunt:job-hunt`.
- Ready: **Done:** your profile is ready for a first resume. **Next:** I'll build 2–3 first drafts in different styles so you can pick what you like · **Where:** a new session, so it starts fresh · **Time:** about 20 minutes. **Type:** `/ai-driven-job-hunt:job-hunt`.
