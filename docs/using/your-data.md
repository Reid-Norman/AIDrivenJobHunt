# Your data and privacy

A plain-language summary. The full threat model is in the [security and privacy review](../technical/security-review.md).

## What is stored

- **Your experience profile:** your jobs, dates, what you did, the numbers behind it, your skills and their levels, your target jobs and your salary floor.
- **Your resumes and notes:** drafts, approved resumes, the postings you applied to, and notes on each.
- **Your tracker:** a spreadsheet of jobs you're considering, applied to, and closed, plus answers you've given for application forms, and a log of each job search (how many jobs found, and from which sites).
- **Your process log:** one line per finished step: the date, which step, how many minutes, how many questions, whether you got stuck and where (from a fixed list), your 1 to 5 rating, and an optional short note that you write or approve word for word. It never holds names, employers, schools, places, numbers about your work, or anything from your resumes. A checker refuses any line that breaks those rules.

## What is never collected

Government ID numbers, date of birth or age, photos, marital or family status, health, disability, religion, ethnicity, immigration details, criminal records, references' contact details, passwords and bank details. For work authorization, only "yes or no" is kept. For gaps in your career, only the sentence you'd put on an application is kept, never the private reason.

## Where it lives and who can see it

| Where | What | Who |
|---|---|---|
| A Google Drive folder and spreadsheet | Profile, resumes, tracker | The Google account that set it up, and anyone it's shared with |
| A Claude Project | A small file with your name and the folder's location, plus your chats | The Claude account that set it up |
| The computer the folder syncs to | A copy of the folder | Whoever uses that computer |
| Anthropic and Google | All of the above, as service providers | Under their privacy policies |

If someone runs this for you, it's in **their** accounts, and their phone gets the notifications. Ask them how they protect their accounts (two-factor sign-in, a locked computer).

**Nothing about you ever goes into this plugin's public code.** The plugin is instructions and blank templates only.

## Sharing

Your process log stays in your folder. Say "export my log" to see every line and make a copy; you decide whether to send it, and you send it yourself.

Question documents are shared only with your own email address, never with "anyone with the link". Nothing is published publicly.

## Deleting

Say "I got the job" or "delete my data". Claude stops any scheduled tasks and offers you a copy of your resumes and profile. After you confirm a second time, it deletes the folder, the tracker and the Project's files, and gives you a short checklist of what has to be done by hand (like deleting the Project itself and emptying the Drive trash). You also pick a deletion date at setup, and Claude reminds whoever runs it when that date passes.

Applications you've already sent stay with those employers.
