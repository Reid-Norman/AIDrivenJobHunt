---
name: style-discovery
description: Builds a candidate's first resume as 2-3 drafts in different styles (classic, modern, compact) from the same facts, asks which choices they prefer, records each choice as a personal style rule, and saves the approved result as the first library resume. Called by the job-hunt skill at the style-discovery stage; also use when a candidate says "show me different resume styles" or "I want to change how my resume looks".
---

# Style discovery

The candidate's taste is learned by showing, not asking. Same facts, three looks, then a few quick choices.

## Before anything
Read `shared/guard-rules.md`, `shared/next-steps.md`, `shared/storage.md` and `shared/style-guide-base.md` (two levels up), and `references/variants.md` (in this skill's folder). Resolve the candidate. Read the profile, the style guide and the field pack. Copy `shared/build_resume.py` and `shared/resume-spec-example.json` into a temporary working directory.

## 1. Pick the content
The first resume targets the candidate's first lane (profile section 2), in the format the field pack gives for their most likely employer type. Choose bullets only from confirmed profile facts (no `[UNVERIFIED]`, `[OPEN]` or never-claim items), following every base rule: a number in every bullet, numbers in their own role, strong plain verbs, no verb more than twice, no semicolons, a period at the end of every line.

## 2. Build three drafts
Write three specs, A, B and C, from `variants.md`. Build each with:
```
python3 build_resume.py spec_A.json <First>-<Last>_Resume_A.docx --pages <N> --fit
```
(N from the format; add `--min-fill 0.5` for two pages). Render each to PNG (`soffice --headless --convert-to pdf`, then `pdftoppm -r 80 -png`) and look at every page: no orphan words, nothing cut off, sections balanced. Fix and rebuild until all three pass.

Save the three .docx files to `Drafts/First-Drafts/` and send them (and the page images) to the candidate.

## 3. Ask
Ask the questions in `variants.md`. If the candidate isn't available to answer now, stop with the "Waiting on" line, naming the folder where the drafts are.

## 4. Record and build the first library resume
1. Add a personal rule to the style guide for each answer (P1, P2…), with the date and before/after.
2. Build the final version with their picks. List every abbreviation that isn't spelled out, for them to check.
3. Ask: "Approve as is" / "Change something". One change round, then ask again.
4. On approval: save `Library/L01_<Lane>/<First>-<Last>_Resume.docx`, its PDF (`soffice --headless --convert-to pdf`) and `spec.json`. Add a Library row (Status Active, Format, the full resume text) and one Bullets row per bullet (Status Approved).
5. Stage → `first-search`.

## 5. Finish
Log the step (`shared/process-log.md`, step `style-discovery`).
Next-step block:
- **Done:** your first resume is approved and saved as "<First>-<Last>_Resume.pdf" (link). Your style choices are saved, so every future resume follows them.
- If they chose job suggestions: **Next:** run your first job search together, so you can tune what it finds · **Where:** this chat · **Time:** about 20 minutes · **Type:** `/ai-driven-job-hunt:job-hunt`.
- If not: **Next:** find a posting you want to apply to and paste its link or text · **Where:** a new session · **Time:** about 30 minutes for the first one · **Type:** `/ai-driven-job-hunt:job-hunt`, then paste the posting.
