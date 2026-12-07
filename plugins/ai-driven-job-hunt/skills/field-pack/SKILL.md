---
name: field-pack
description: Researches and writes a candidate's field pack - resume conventions for their country and sector, equivalent job titles and tool names, standard abbreviations, and a never-claim checklist of skills common in their target roles - then has the candidate confirm it. Called by the job-hunt skill at the field-pack stage; also use when a candidate changes field or country.
---

# Field pack

The plugin isn't tied to one industry or country. This skill builds the field-specific knowledge the other skills need, once per candidate, from research the candidate confirms.

## Before anything
Read `shared/guard-rules.md`, `shared/next-steps.md` and `shared/storage.md` (two levels up from this skill's base directory). Resolve the candidate. Read profile section 2 (targets, country, field).

## 1. Start from a seed, if one fits
Read `shared/field-packs/README.md`. If a seed covers the candidate's target lanes, copy its sections into the field pack as the starting point, and complete its "Research per candidate" items in step 2. A seed is never proof of anything about this candidate: its checklist and questions are for asking, not for filling in. If no seed fits, start from the six items below.

## 2. Research
Use web search. Prefer government career services, university career centres, professional associations and large employers' own hiring pages over blogs. For each item below, keep the source link.
1. **Formats by employer type** in their country and field: usual resume length for private employers, public institutions and government; whether governments there screen against stated qualifications (and if so, what that format needs: dates and duration per qualification, screening questions); whether photos, dates of birth or personal details are expected (this plugin never adds them; note it and tell the candidate).
2. **Job title equivalents** for each target lane (titles that mean the same work), and the usual seniority ladder.
3. **Tool and term equivalents**: renamed products, common synonyms, so a renamed term in a posting counts as a match.
4. **Standard abbreviations** in the field that don't need spelling out.
5. **Never-claim checklist**: 20–40 skills, tools, methods and duties that postings for the target roles commonly ask for. These become the "Never-claim check" questions.
6. **Screening norms**: whether cover letters, screening questions or portfolios are usual.

## 3. Write and confirm
Write `Profile/Field-Pack.md` with sections for the six items (and the seed's question list, if a seed was used, under "Questions for the experience interview"), each with its sources. Show the candidate a short summary: the formats, the title equivalents and the checklist. Ask with AskUserQuestion whether the formats and titles are right, and ask them to add anything missing from the checklist. Record their corrections.

Copy the format rules into the tracker's Criteria tab ("Format: <employer type> → <format>") and into the style guide's B1 note.

Stage → `assessment`.

## 4. Finish
Log the step (`shared/process-log.md`, step `field-pack`).
Next-step block:
- **Done:** the field pack for <field> in <country> is saved and confirmed.
- **Next:** I'll read all your old resumes, assess them against your targets, and draft your experience profile from it · **Where:** this chat · **Time:** about 10 minutes.
- **Type:** `/ai-driven-job-hunt:job-hunt` or say "continue".
