---
name: review-queue
description: A candidate's daily work queue - shows what in their tracker needs them (drafts to review, resumes ready to submit, quick or full tailoring, postings to paste), runs the item they pick, records submissions, saves approved resumes to the library, and always says what to do next, including when they're done for the day. Called by the job-hunt skill once the candidate is ready; also use when a candidate asks "what should I apply to", "what's in my queue", "I applied", or "I'm done for today".
---

# Review queue

Where the candidate does their part each day. One item at a time, short messages, choices as buttons. This skill never writes a resume: `tailor-resume` makes every one.

## Before anything
Read `shared/guard-rules.md`, `shared/next-steps.md`, `shared/storage.md` (two levels up). Resolve the candidate. Read the tracker: Pipeline, Library, Kit, and Grades if it exists. Read the applications goal from `candidate.md`.

## 1. Show the queue
Count today's applications (Applied tab and Pipeline rows with Status Applied dated today). List what needs the candidate, in Pipeline order:
- **Review**: a draft is waiting.
- **Ready to submit**: an approved resume fits; they only apply.
- **Quick tailor** / **Tailoring**: a resume needs work.
- **Needs posting** or **Considering** with no grade: get the posting (step 2 of `tailor-resume`), grade it against the Library with the Criteria-tab thresholds, and route it.
Send one short message: "<n> of <goal> applied today" and one line per item (company, role, status, closing date if within 7 days). Ask which to do, offering the top three in order plus "A posting that isn't on the list", with the one closest to submission marked (Recommended).

If nothing needs them: say so, and offer what fits their setup: review the Inbox (if they have suggestions), paste a posting, or answer any Kit questions marked NEEDS CANDIDATE. End with the next-step block.

## 2. Run the item
### Ready to submit
1. Show the posting link, the file to upload (`<First>-<Last>_Resume.pdf` from its Library folder or draft folder), the closing date, and any contact at the company who could refer them.
2. Show the Kit answers the form will need; ask for any marked NEEDS CANDIDATE and save the answer to the Kit tab so it's never asked twice.
3. Screening questions or a cover letter, only if `candidate.md` Documents includes them: write them with `tailor-resume` step 4 and review them like a draft. If not, say the form asks for one and offer to switch it on (update Documents) or skip it.
4. Ask: "I've submitted it" / "Not now" / "Skip this job".
   - Submitted: Pipeline Status "Applied", Date applied today, Resume used = the library ID or draft. Copy the PDF to `Submitted/<YYYY-MM-DD>_<Company>_<Role>.pdf`. Add 1 to the Library row's Times used.
   - Skip: Status "Withdrawn", their reason in Notes.

### Quick tailor, Tailoring, or a new posting
Load `ai-driven-job-hunt:tailor-resume` with the mode (Quick for B, its own choice for C), the starting library resume, and the grade notes. When it delivers the draft, continue with Review. Quick tailors get one review round, full tailoring two; say so.

### Review
1. If the candidate edited the draft themselves, compare it line by line with the last build and ask about every changed number before anything else. Changed numbers are corrected in the profile.
2. Ask: "Approve" / "Change something" / "Start over with full tailoring" (quick tailors only).
3. Changes go through `tailor-resume` (steps 4–6). At the review cap, say so and recommend approving unless something is wrong rather than imperfect. They decide.
4. Each correction that applies beyond this posting becomes a personal style rule.

## 3. When they approve
1. Make the PDF (`soffice --headless --convert-to pdf`) and check its page count.
2. Ask: "Add to my library" (reusable for this kind of job) / "Use for this job only".
   - Library: next free ID, `Library/L<nn>_<Lane>/` with the .docx, .pdf and spec.json, and a Library row.
   - Either way: new bullets to the Bullets tab (Status Approved).
3. Pipeline: Status "Ready to submit", Next action "<First>: apply with <file>". Then go straight to **Ready to submit** for this job.

## 4. Keep going, and end clearly
After each item, log it (`shared/process-log.md`: step `review` for an approved draft, `apply` for a submission; the rating question at most once per session), say in one line what changed, then show the rest of the queue and ask what's next.
- **Goal not met:** next-step block with the next item.
- **Goal met:** the "Done for today" block from `next-steps.md`: "**That's it for today.** <n> of <goal> done. If you want to apply to one more today, type `/ai-driven-job-hunt:job-hunt` and pick 'Apply to another job'." Then the next-step line for tomorrow: what will be waiting (the morning summary, the Inbox, or "paste a posting") and where.
- **They stop early:** the same, with how many are left today and the one item to start with next time.
- **Long chat:** after 3 items, or when the chat is long, suggest continuing in a new session, and say exactly what to type there.

## Calibration (only if a matcher grades postings)
Until 10 grades have the candidate's own grade: when they work a graded item, ask what grade they'd give the library resume (A as is / B small changes / C real tailoring) and record it on the Grades tab. If 3 or more of the first 10 disagree with the matcher, say so and propose a change to the Criteria thresholds.
