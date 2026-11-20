---
name: candidate-offboard
description: Pauses or ends a candidate's job hunt - stops their scheduled tasks, exports what they want to keep, deletes their folder, tracker and Project content with their confirmation, and lists anything that has to be deleted by hand. Use when someone says "I got the job", "stop my job hunt", "delete my data", "pause the search", or when the job-hunt skill finds the retention date has passed.
---

# Offboard a candidate

## Before anything
Read `shared/guard-rules.md`, `shared/next-steps.md` and `shared/storage.md` (two levels up). Resolve the candidate.

## 1. Pause or end?
Ask: "Pause the search" (keeps everything, stops scheduled tasks) / "End it and delete my data" / "End it but keep my documents for now".
- **Pause:** pause (don't delete) the candidate's scheduled tasks, Stage → `paused`, next-step block saying how to resume (`/ai-driven-job-hunt:job-hunt`, pick "Resume").

## 2. Export
Offer a copy before anything is deleted: the latest library resumes (PDF and .docx), the experience profile and style guide (useful for their next search), and the tracker as a spreadsheet file. Send them to the candidate, or tell the operator to send them, and wait until the candidate confirms they have what they want.

## 3. Delete (only after a second, explicit confirmation)
Ask once more, naming exactly what will be deleted. Then:
1. Delete the candidate's scheduled tasks.
2. Delete the candidate's folder (all subfolders) and the tracker. If this session can't delete them (deletion needs permission or the connector can't), move them to the operator's trash or a `_to_delete` folder and say so.
3. Delete the Project docs for this candidate, including `candidate.md`.
4. Check the folder, tracker and tasks are gone by their IDs.

## 4. What has to be done by hand
Give the operator this checklist, filled in with names:
- Delete the claude.ai Project "<Project>" (this removes its chats and Project memory).
- Empty the Google Drive trash, or wait for it to empty itself.
- If the folder synced to a computer, check it's gone there too.
- Delete any copies sent by email or downloaded.
- Applications already sent to employers stay with those employers; the candidate contacts them directly if they want them removed.

## 5. Finish
Stage → `offboarded` in `candidate.md` if it still exists. Next-step block:
- **Done:** <First>'s job hunt is closed and their data is deleted, except the items on the checklist above.
- **Next:** work through the checklist · **Where:** claude.ai and Google Drive · **Time:** about 5 minutes.
- If they want to start again later: a new Project and `/ai-driven-job-hunt:job-hunt`.
