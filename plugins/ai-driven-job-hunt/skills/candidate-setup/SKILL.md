---
name: candidate-setup
description: Sets up a new candidate for AI Driven Job Hunt - records consent, creates their folder, tracker and candidate.md, and starts their empty profile and style guide. Called by the job-hunt skill when no candidate.md exists; also use when someone says "set up a new candidate", "add a person to the job hunt", or "start fresh for <name>".
---

# Candidate setup

Creates one candidate's workspace. Nothing about the person is stored until their consent is recorded.

## Before anything
Read `shared/guard-rules.md`, `shared/next-steps.md` and `shared/storage.md` (two levels up from this skill's base directory). Templates used here: `shared/candidate-template.md`, `shared/profile-template.md`, `shared/style-guide-base.md`, `shared/tracker-schema.md`.

Set up a task list for the steps below; the operator may step away.

## 1. Check the session is the right place
- The candidate should have their own claude.ai Project, with its memory kept separate from other chats. If this session isn't in a Project, or it's in a Project that already belongs to someone else, stop and give the steps in "Project setup" below as the next step.
- Check what this session can reach: the Projects tool, a connected folder (or shell), Google Drive and Google Sheets connectors. If Drive or Sheets is missing, say which connector to connect and stop with the "To unblock" line.

## 2. Consent first
Ask with AskUserQuestion (or in plain text if the tool isn't available):
1. The candidate's full name, preferred first name, and the email address to share documents with.
2. "Who is running this?": the candidate themself, or someone helping them (first name).
3. Read this summary to the operator and ask them to confirm the candidate agreed to it: what is stored (a profile of their experience, resumes, a tracker of applications), where (this Project, a Google Drive folder and a Google Sheet in the operator's account), who can see it (the operator, and Anthropic and Google as service providers), what is never collected (see guard rule 4), and that they can ask for a copy or deletion at any time.
4. When everything should be deleted: a date, or "when the search ends".
If consent isn't confirmed, stop. Store nothing.

## 3. Create the workspace
1. **Folder:** create the candidate's folder in Google Drive ("Job Hunt – <First Last>") with the subfolders in `storage.md`. If the operator prefers a folder on their computer, use the connected folder instead and note that scheduled tasks will then need Drive access to it.
2. **Profile, style guide, field pack:** write `Profile/Experience-Profile.md` from `profile-template.md` (name line and sections only), `Profile/Style-Guide.md` from `style-guide-base.md` (with the person's name), and an empty `Profile/Field-Pack.md` with a title line.
3. **Tracker:** create a Google Sheet named "Job Search Tracker – <First>" in the folder, with the core tabs from `tracker-schema.md` (more tabs are added later if their pipeline choices need them). Write the header rows, freeze row 1, and set column G's formula on Pipeline rows 2–200.
4. **Anchor:** write `candidate.md` from `candidate-template.md` with every ID, the consent block, and Stage `kickoff`. Save it as a Project doc named `candidate.md` (or at the folder root when there's no Projects tool).
5. **Check:** read `candidate.md` back, open the tracker and folder by their IDs, and confirm the name matches the profile's first line. Confirm nothing in the folder is shared beyond the operator.

## 4. Finish
Tell the operator in a few lines what was created, with links to the folder and tracker. Then the next-step block:
- **Done:** the workspace for <First> is set up.
- **Next:** answer about 12 short questions about <First>'s goals (target jobs, location, salary floor) · **Where:** this chat · **Time:** about 10 minutes.
- **Type:** `/ai-driven-job-hunt:job-hunt`, or just say "continue".

## Project setup (give these steps when the session isn't in the candidate's own Project)
1. Open claude.ai, go to Projects, and create a new Project named "Job Hunt – <First>".
2. On that Project's page on the web, open its memory setting and choose the option that keeps the Project's memory separate from your other chats, both ways.
3. Open the Claude desktop app, start a chat in the new Project, and add the candidate's folder with "Add folder" in the + menu (skip this if the folder doesn't exist yet: setup creates it).
4. In that chat, type `/ai-driven-job-hunt:job-hunt`.
