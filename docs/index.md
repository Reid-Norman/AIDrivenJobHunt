# AI Driven Job Hunt

A Claude plugin for job seekers, and for anyone helping one. It turns an old resume into a verified profile of the person's experience, then writes honest, quantified resumes tailored to each job posting, and runs a daily routine for applying. Every step ends by telling you exactly what to do next.

These docs have two parts. **Using it** is for job seekers and helpers, with no technical background needed. **Technical** explains how it's built, how it keeps data safe, and how to change it.

## What it does

**1. Gets to know your experience**

- Reads your current resume and gives you an honest assessment: what works, what's missing, what's weak.
- Asks about your goals first (target jobs, location, salary floor), so it only chases the gaps that matter for the jobs you want.
- Asks a few rounds of plain-language questions, in a Google Doc you fill in on your own time or live in a chat. It covers your new job, duties your old resume left out, and the numbers behind your work.

**2. Writes resumes you can stand behind**

- Every fact comes from your confirmed profile. Numbers are marked as counted or estimated, so you can defend them in an interview.
- Skills you've only watched someone else use never appear as skills.
- Your first resume comes in three styles. Your picks become rules every later resume follows.
- For each posting: a fit check, a few targeted questions, and a resume in the format that employer expects.

**3. Keeps you moving**

- One command, `/ai-driven-job-hunt:job-hunt`, always works out where you are and what's next.
- Every message ends with the next step: what to do, where, how long it takes, and what to type. When you've hit your goal for the day, it says so, and tells you how to do one more if you want to.
- Optional: morning job suggestions, automatic grading of postings against your approved resumes, and reminders.

## At a glance

```mermaid
flowchart LR
    setup[Set up<br/>and consent] --> goals[Your goals]
    goals --> field[How resumes work<br/>in your field]
    field --> assess[Resume<br/>assessment]
    assess --> questions[Question rounds<br/>Google Doc or chat]
    questions -->|gaps left| questions
    questions -->|ready| drafts[First resume<br/>in 3 styles]
    drafts --> daily[Daily routine:<br/>tailor, review, apply]
    daily --> done[Hired: export<br/>and delete]
```

## Where to go next

- [Getting started](using/getting-started.md): install it and run the first step.
- [How it works](using/how-it-works.md): the journey in plain words.
- [Your data and privacy](using/your-data.md): what's stored, where, and how to delete it.
- [Architecture](technical/architecture.md): for technical readers.
