# The next-step contract

The person using this plugin must never finish a step and wonder what to do next. Every message that completes a step, ends a skill, hands off to another skill, stops on a problem, or waits on someone else ends with this block. A message without it is unfinished.

## The block

```
**Done:** <what just happened, one line, in plain words>
**Next:** <one action> · **Where:** <this chat | a new session | the Google Doc "<name>" | the employer's site> · **Time:** <about N minutes>
**Type:** `<exact words or command to start it>` (only when typing something starts it)
```

Then, only when it applies, one of these lines:

- **Done for today:** `**That's it for today.** <count> of <goal> applications done. If you want to apply to one more today, type ` + "`/ai-driven-job-hunt:job-hunt`" + ` and pick "Apply to another job".`
- **Waiting on someone:** `**Waiting on:** <who> to <what>. Meanwhile you can <one useful thing, with its command>.`
- **Blocked:** `**To unblock:** <the exact fix, e.g. "open the Claude desktop app on the computer with the folder">, then type <command>.`

## Log the step first

Before writing the block for a finished step, append one row to the process log as `process-log.md` says (the 1–5 question at most once per session; never in scheduled tasks). Skip it for messages that only hand off to another skill mid-step.

## Rules

1. **One next action.** Not a menu. If there are real alternatives, give the recommended one as **Next** and at most one alternative on its own line.
2. **Say where.** If the next step needs a new chat (a long session, a different skill that works best fresh, a scheduled task's result), say "a new session" in the words that fit their setup, and why in a few words ("so it starts with a clean slate"): in the desktop app, "a new task with your job hunt folder connected"; when running for someone else, "a new chat in the \"<Project>\" Project". Never assume the person knows sessions are separate.
3. **Give the exact words.** Write the command in full: `/ai-driven-job-hunt:<skill>`. Add that saying it in words works too ("or just say: what's next in my job hunt?").
4. **Name files and links.** If the next step is in a document, name the document and give its link.
5. **Plain language.** No file paths, column letters or internal names in the block unless the person is technical and asked for them.
6. **When unsure, point to the main skill.** `/ai-driven-job-hunt:job-hunt` always works out the next step from the tracker and the candidate's stage. Mention it whenever the next step depends on something that hasn't happened yet.
7. **Scheduled tasks** end their phone notification with a short version: `Next: <action>. Open Claude and type /ai-driven-job-hunt:job-hunt.`

## Examples

After a resume review is approved:
```
**Done:** Your resume for Northwind Analytics is approved and saved as "Jordan-Example_Resume.pdf".
**Next:** Apply on Northwind's site and upload that file · **Where:** the employer's site · **Time:** about 15 minutes
Come back to this chat when you've submitted it, and I'll mark it as applied.
```

After the last application of the day:
```
**Done:** Marked Northwind Analytics as applied. That's 2 of 2 today.
**That's it for today.** If you want to apply to one more today, type `/ai-driven-job-hunt:job-hunt` and pick "Apply to another job".
**Next:** Tomorrow morning, check the job list your morning summary sends you · **Where:** your phone notification, then a new task in the Claude desktop app · **Time:** about 5 minutes
```

After intake questions are sent:
```
**Done:** Your first round of questions is ready in the Google Doc "Jordan – Experience Questions, round 1".
**Next:** Answer the questions in the doc. Estimates are fine, just mark them "estimate" · **Where:** the Google Doc (link above) · **Time:** about 45 minutes, can be split over several sittings
**Waiting on:** you. When you've finished, type `/ai-driven-job-hunt:job-hunt` in a new task with your job hunt folder connected and I'll read your answers.
```
