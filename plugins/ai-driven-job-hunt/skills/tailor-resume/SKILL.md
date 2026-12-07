---
name: tailor-resume
description: Builds a candidate's resume tailored to one job posting, using their experience profile as the only source of facts and their style guide for wording - posting check, fit verdict, gap questions, .docx build with page-fill check, screening answers, and records. Called by review-queue for quick and full tailoring; also use when a candidate pastes or links a posting and asks for a resume, a "version for" a company, or whether they fit a role.
---

# Tailor a resume to a posting

The only skill that writes or rebuilds a resume after the first one. `review-queue` loads it for every quick tailor, full tailoring and rebuild.

## Before anything
Read `shared/guard-rules.md`, `shared/next-steps.md`, `shared/storage.md` (two levels up). Resolve the candidate. Read in full, every run: the experience profile, the style guide, the field pack, and `shared/action-verbs.md`. Copy `shared/build_resume.py` into a temporary working directory. Set up a task list.

## 0. Posting gate (nothing is built before this passes)
Hold the posting's full text from the employer's or job board's page fetched in this session, or text the candidate pasted, or a saved file in `Postings/` whose Source line names one of those. Tracker notes, search snippets and summaries never count. Check: company and title match, duties and requirements are both present, the page doesn't say it's closed.
If any check fails, create nothing, say what's missing, and ask: "I'll paste the posting" / "It's closed" / "Skip it". If closed, set the Pipeline row's Status to "Closed - not applied".
Save the posting to `Postings/<Company>_<JobID>_<Role>.md` with numbered duties and requirements, screening questions, pay, location, closing date, URL and a Source line. Add a Pipeline row if there isn't one (Status "Tailoring").

## 1. Format and mode
- **Format** from the field pack's rules for this employer type. Say so if the posting is borderline and ask.
- **Quick** (default; grade B or a close library match): start from the library resume's `spec.json`, reorder, swap up to 4 bullets (approved Bullets-tab wording first), one round of questions at most.
- **Full** (grade C, a new lane or format, a dream employer, a referral): full fit table, as many question rounds as the gaps need, full page-fill pass. If the posting closes within 3 days, do Quick first and say so.

## 2. Fit
Map every duty and requirement to the profile: **Met / Partial / Not met**, with the exact evidence (role, number). Use the field pack's equivalents (a renamed tool is a match). Never-claim items are hard gaps. Check logistics: pay vs the salary floor, location, language, licences, closing date, lane, seniority.
Send the fit summary first (format, strong matches, gaps, flags). If a hard rule fails (pay, location, excluded lane, an essential qualification), say plainly whether you'd skip it and let the candidate decide before building.

## 3. Questions
Ask only about gaps that would change a bullet: "Have you done <X>? Led / Hands-on / Exposure / Never", then what exactly, how many, in which role, checked or estimate. In Quick mode, draft without unconfirmed items and slot them in if the answers allow.

## 4. Write
Change the starting `spec.json`; never write from scratch. Order bullets by what the posting cares about most. Follow every base and personal style rule. Every bullet is a profile fact, in its own role, worded as narrowly as the profile has it.
Screening questions or criteria letters (only when `candidate.md` Documents includes screening answers, or the posting can't be applied to without them and the candidate says yes): reuse approved Answers-tab entries; otherwise write each with Situation, Task, Action, Result, in the first person, using the question's exact keywords, covering every part of an "and" question.

## 5. Build and check
```
python3 build_resume.py spec.json <First>-<Last>_Resume.docx --pages <N> --fit
```
Render to PNG and look at every page. Then re-check every bullet against the profile and style guide: numbers in the right role, no never-claim or unconfirmed items, no semicolons, verb limits, a period on every line. List unexpanded abbreviations for the candidate.

## 6. Deliver
Save `Drafts/<Company>_<Role>/<First>-<Last>_Resume.docx` with its `spec.json` and any screening answers; send them. No PDF while drafting. Set the Pipeline row: Status "Review", Resume used = the draft path, Next action "<First>: review the draft".

## 7. Record
- Notes file `Notes/<Company>_<Role>.md` from `shared/notes-template.md`.
- Merge every new fact the candidate confirmed into the profile (and the never-claim list for things they haven't done), with a section 0 line if it corrects anything already delivered. Bump the round and date.
- Wording corrections that apply beyond this posting become personal style rules with before/after.

## 8. Finish
Log the step (`shared/process-log.md`, step `tailor`).
If `review-queue` loaded this skill, hand back to its Review step now. Otherwise the next-step block:
- **Done:** a draft for <Company>, <Role> is ready (link). Fit: <verdict>. Closes <date>.
- **Next:** review the draft and tell me what to change, or approve it · **Where:** this chat · **Time:** about 10 minutes · **Type:** `/ai-driven-job-hunt:job-hunt` and pick the review.
