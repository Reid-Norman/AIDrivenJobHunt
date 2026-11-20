# Getting started

About 20 minutes the first time. You need:

- A Claude account with access to the Claude desktop app, Projects and plugins. Some features, like scheduled tasks, depend on your plan; Claude's help centre has the current details.
- A Google account (for the folder and the tracker).
- The latest resume of the person whose job hunt this is.

!!! note "Running it for someone else?"
    That works. Do every step below in **your** account, and make one Project per person. Get their agreement first: the first step asks you to confirm it.

## 1. Install the plugin

**In the Claude desktop app**

1. Open the Plugins page.
2. Select **Add marketplace** and enter `Reid-Norman/ai-driven-job-hunt`.
3. Find **ai-driven-job-hunt** in the list and install it.

**Or from a file:** download the `.plugin` file from the latest [release](https://github.com/Reid-Norman/ai-driven-job-hunt/releases), then use the upload option on the Plugins page.

**In Claude Code**

```
/plugin marketplace add Reid-Norman/ai-driven-job-hunt
/plugin install ai-driven-job-hunt@ai-driven-job-hunt
```

## 2. Connect Google Drive and Google Sheets

In Claude's connector settings, connect **Google Drive** and **Google Sheets** with the Google account that should hold the job-hunt files. The plugin creates one folder and one spreadsheet per person and touches nothing else.

## 3. Create a Project for the person

1. Go to Projects on claude.ai and create a new Project, for example "Job Hunt – Jordan".
2. On the Project's page on the web, open its memory setting and choose the option that keeps the Project's memory **separate** from your other chats, in both directions. This stops details from other chats leaking in, and the person's details leaking out.
3. One Project per person. Never use one person's Project for someone else.

## 4. Start

1. Open the Claude desktop app and start a new chat in that Project.
2. Type `/ai-driven-job-hunt:job-hunt`.
3. Follow along. Claude asks for consent, sets up the folder and tracker, then asks about goals.

From here on, every message ends with the next step. If you ever lose your place, start a new chat in the Project and type `/ai-driven-job-hunt:job-hunt`. It works out where you are.

## What to expect in the first week

| When | What | Your time |
|---|---|---|
| Day 1 | Setup, goals, field research, resume assessment | about 45 minutes |
| Days 1–3 | One or two rounds of questions | 30–60 minutes per round |
| Day 3–4 | Three first drafts; pick your style; approve your first resume | about 30 minutes |
| From then on | Paste or pick postings; review; apply | 20–40 minutes per application, less as your library grows |

## Updating

Plugins installed from a marketplace update from this repository. To stay on a version you've checked, install from a release file instead and update when you choose. Each release lists what changed.
