# Getting started

About 20 minutes the first time, then the plugin guides you. You need:

- A paid Claude plan (plugins and scheduled tasks need one) and the Claude desktop app.
- A Google account, for your job hunt folder and tracker spreadsheet.
- Every old resume you can find: any year, any version, Word or PDF.

!!! note "Running it for someone else?"
    That works, but the recommended way is for each person to run it in their own Claude and Google accounts, so nobody else holds their information. If you do run it for someone, make one claude.ai Project per person, with its memory kept separate, and get their agreement first: setup asks you to confirm it.

## 1. Install the plugin

**In the Claude desktop app**

1. Open **Customize** in the sidebar, then **Plugins**.
2. Choose to add a marketplace and enter `Reid-Norman/ai-driven-job-hunt`.
3. Find **ai-driven-job-hunt** in the list and install it.

The plugin updates from this repository; use **Update** on the marketplace to get the latest version. Claude's own guide to plugins: [Use plugins in Cowork](https://claude.com/docs/cowork/guide/plugins).

**Or from a file:** download the `.plugin` file from the latest [release](https://github.com/Reid-Norman/ai-driven-job-hunt/releases), then use the upload option on the Plugins page.

**In Claude Code**

```
/plugin marketplace add Reid-Norman/ai-driven-job-hunt
/plugin install ai-driven-job-hunt@ai-driven-job-hunt
```

## 2. Connect Google Drive and Google Sheets

In Claude's connector settings, connect **Google Drive** and **Google Sheets** with your Google account. The plugin creates one folder and one spreadsheet and touches nothing else.

If you use Google Drive for desktop, your job hunt folder will also appear on your computer, which makes adding resumes easy.

## 3. Start

1. In the Claude desktop app, start a new task and connect a folder for your job hunt (your Google Drive folder if you use Drive for desktop).
2. Type `/ai-driven-job-hunt:job-hunt`.
3. Follow along. Claude confirms what it stores, sets up your folder and tracker, and asks you to drop your old resumes into the "Old-Resumes" folder.

From here on, every message ends with the next step. If you lose your place, start a new task and type `/ai-driven-job-hunt:job-hunt`. It works out where you are.

## What to expect

| Step | What happens | Your time |
|---|---|---|
| Setup | Consent, folder, tracker, process log | about 15 minutes |
| Your goals | About 13 short questions, plus your old resumes | about 15 minutes |
| Your field | Claude researches resume conventions for your field; you confirm | about 10 minutes |
| Your resumes | Claude merges and assesses every old resume | about 10 minutes |
| Interview | 2 to 4 sessions of about 30 minutes, 3 to 5 questions at a time | 1 to 2 hours in total |
| Your style | Three first drafts; pick what you like; approve your first resume | about 20 minutes |
| First job search | Claude searches with you; you say add or pass, and why | about 20 minutes |
| From then on | Pick or paste postings; review; apply | 20 to 40 minutes per application, less as your library grows |

Setup can be split over several days. Everything is saved after each step.

## Staying on a version you've checked

Install from a release file instead of the marketplace, and update when you choose. Each release lists what changed in the [changelog](../changelog.md).
