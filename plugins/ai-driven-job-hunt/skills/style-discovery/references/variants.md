# First-draft variants

Three drafts of the same resume, with the same facts, that differ only in these choices. Each choice the candidate makes becomes a personal style rule.

| Choice | A · Classic | B · Modern | C · Compact |
|---|---|---|---|
| Name and contact | Centred | Left-aligned | Centred |
| Section headings | Ruled, black (`heading_style: ruled`) | Coloured with a coloured rule (`accent`, accent colour from the candidate or `1F4E79`) | Plain bold, no rule (`plain`) |
| Opening | None | 2-sentence summary under the contact line | None |
| Skills section | None | Yes, 2–4 labelled lines, profile tools only | One "Tools" line at the end |
| Education | After experience | After experience | Before experience |
| Bullets per recent role | 4–5 | 3–4 | 5–6, shorter |
| Older roles | Included if they support the targets | Only the last 10 years | Included, 1–2 bullets each |
| Font | Calibri 10 | Calibri 10.5 | Calibri 9.5–10 |

## Questions to ask after they've looked at all three
Use AskUserQuestion, one question per row, each with the three options plus a free-text answer:
1. Which overall look do you like best?
2. Summary at the top: yes or no?
3. Skills section: none, a full section, or one line?
4. Education first or after experience?
5. Fewer, longer bullets or more, shorter ones?
6. Older and less related jobs: keep, shorten or drop?
7. Anything you'd change in the wording of any bullet? (each change becomes a rule if it applies beyond that bullet)

## Recording the picks
Add one personal rule per answer to the style guide, numbered P1, P2…, with the date and a short before/after from the drafts. Set the chosen layout values as the defaults in `Library/L01_<Lane>/spec.json`.
