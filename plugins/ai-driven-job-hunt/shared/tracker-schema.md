# Tracker schema

One Google Sheet per candidate, named "Job Search Tracker – <First>". `candidate-setup` creates it with these tabs and header rows, freezes row 1, and records its ID in `candidate.md`. Create only the tabs the candidate's pipeline choices need (marked **core** or by the option that needs them).

| Tab | Needed for | Columns (row 1) |
|---|---|---|
| **Pipeline** (core) | Postings being worked on | A Company · B Role · C Lane · D Location / work model · E Salary · F Closing date · G Days to close · H Priority · I Fit · J Status · K Date added · L Date applied · M Follow-up date · N Resume used · O Posting link · P Referral / contact · Q Notes · R Resume grade · S Best library match · T Grade notes · U Next action |
| **Applied** (core) | Submitted applications | A Company · B Role · C Status · D Date applied · E Follow-up date · F Next step · G Fit · H Lane · I Location / work model · J Salary · K Resume used · L Posting link · M Referral / contact · N Notes · O Date added |
| **Archive** (core) | Closed, rejected, withdrawn | Pipeline A–Q, then R Archived on |
| **Library** (core) | Approved resumes | A Library ID · B Lane · C Status · D Approved on · E Files · F Built from · G Best for · H Strong material not on it · I Times used · J Interviews from it · K Notes · L Resume text · M Format |
| **Bullets** (core) | Approved bullet wording | A Bullet ID · B Role · C Text · D Topics · E Best for lanes · F Numbers · G Use rule · H Status · I Approved on · J Source · K Times used · L Notes |
| **Kit** (core) | Reusable application-form answers | A Question · B Answer · C Status (Approved / NEEDS CANDIDATE) · D Updated on · E Notes |
| **Answers** | Screening questions or criteria-based letters | A Answer ID · B Qualification or question · C Answer · D Evidence used · E Used for · F Status · G Approved on · H Times used · I Notes |
| **Contacts** | People who can refer or advise | A Name · B Organization · C Role · D How they know each other · E Last contact · F Next step · G Next step date · H Notes |
| **Criteria** | Search terms, salary floor, grading rubric | A Setting · B Value · C Notes |
| **Inbox** | Daily job suggestions | A Date found · B Company · C Role · D Your decision · E Lane · F Location / work model · G Salary · H Posted on · I Closing date · J Fit · K Hard gaps · L Why it fits · M Company notes · N Posting link · O Source · P Job key |
| **Seen** | Suggestions already screened | A Job key · B Date screened · C Result · D Reason |
| **Search log** | One row per search run | A Date · B Run type (live / scheduled) · C Searches made · D Pages fetched · E Postings found · F Postings kept · G Terms not reached · H Top sources |
| **Targets** | Dream employers to watch | A Company · B Status · C Why · D Careers page · E Extra search terms · F Notes |
| **Grades** | Matcher grades, for calibration | A Date graded · B Company · C Role · D Best library resume · E Grade · F Score · G Missing from that resume · H Candidate's own grade · I Outcome · J Notes |

Needed by option: Inbox, Seen, Search log and Targets for job suggestions (live or scheduled); Grades and Criteria (rubric rows) for automatic grading; Answers when the field pack says screening questions are common; Contacts always recommended.

**Formulas:** Pipeline G = `=IF(F2="","",F2-TODAY())` on every data row. Never type a value into G.
**Dates:** write dates in date columns as plain `YYYY-MM-DD`; in Inbox, Seen, Search log, Grades, Kit and Answers write them with a leading apostrophe (`'2026-01-15`).
**Pipeline statuses (J):** Considering → Ready to submit / Quick tailor / Tailoring → Review → Approved → Ready to submit → Applied. Also: Interviewing, Offer, Rejected, Withdrawn, Closed - not applied, Needs posting.
**Next action (U)** always starts with who acts ("<First>:" or "Claude:") and says what to do in plain words.
**Inbox Source (O):** `employer site`, `job board (<domain>)`, `government board (<domain>)`, `recruiter site (<domain>)` or `other (<domain>)`. The Search log's top sources are counted from it.
**Criteria rows to seed:** Salary floor · Bonus counts (yes/no) · Locations · Lanes · Excluded · Search terms (one row each, "Search: <term>") · Grade A threshold 85 · Grade B threshold 70 · Format rules (from the field pack).
