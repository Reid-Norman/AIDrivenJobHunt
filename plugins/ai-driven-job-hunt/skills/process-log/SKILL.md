---
name: process-log
description: Shows, checks and exports a candidate's process log - the structured, personal-detail-free record of how long each step took, where they got stuck and how they rated it - so they can send it to whoever maintains their copy of the plugin. Use when someone says "export my log", "show my process log", "send feedback on the setup", or "what does the log hold".
---

# Process log

The log exists to improve the plugin for the next person. The candidate owns it: they see every row before anything leaves their folder, and they send it themselves.

## Before anything
Read `shared/guard-rules.md`, `shared/next-steps.md`, `shared/storage.md` and `shared/process-log.md` (two levels up from this skill's base directory). Resolve the candidate. Copy `shared/log_tool.py` into a temporary working directory.

## 1. Show
Read `Logs/process-log.csv`. If it doesn't exist or has no rows, say so, and that rows are added as they finish each step.

Show it as a short table: date, step, minutes, rating and note. Below it, three lines of totals: total minutes by step, average rating, and the most common stuck point. Say plainly what the log never holds: names, employers, schools, places, numbers about their work, resume text or postings.

## 2. Check
Run:
```
python3 log_tool.py check <folder>/Logs/process-log.csv --profile <folder>/Profile/Experience-Profile.md
```
If any row fails, show which and why. Offer to clear the failing notes (the row stays, the note becomes empty). Change nothing without their yes.

## 3. Export (only when they ask to send it)
1. Ask with AskUserQuestion: "Export all of it" / "Let me remove some rows first" / "Not now".
2. Remove any rows they pick, in a copy only. The original log is never edited.
3. Run:
```
python3 log_tool.py export <copy> <folder>/Logs/process-log-export-<YYYY-MM-DD>.csv --profile <folder>/Profile/Experience-Profile.md
```
4. Tell them where the file is. They send it themselves, by whatever channel they like. Never email, upload or share it for them (guard rule 5 and 6).

Log the step (step `export`) only after a successful export.

## 4. Finish
Next-step block:
- **Done:** your process log is exported to "process-log-export-<date>.csv" in your Logs folder.
- **Next:** send that file to the person who set up the plugin for you · **Where:** your email or messages · **Time:** about 2 minutes.
- **Then:** type `/ai-driven-job-hunt:job-hunt` to carry on with your job hunt.
