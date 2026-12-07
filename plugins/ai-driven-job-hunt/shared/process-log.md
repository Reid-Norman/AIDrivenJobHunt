# Process log

A small, structured record of how each step went, so the plugin can be improved for the next person. It is a CSV file in the candidate's own folder. It never leaves that folder unless the candidate exports it and sends it themselves.

The log is built so that personal details have nowhere to go: every column except one takes a number or a value from a fixed list, and the one free-text column is written or approved word for word by the candidate.

## File

`Logs/process-log.csv` in the candidate's folder (see `storage.md`). `candidate-setup` creates it with the header row. Append only: never edit or reorder earlier rows.

## Columns

| Column | Allowed values | Example |
|---|---|---|
| `date` | `YYYY-MM-DD`, no time | `2026-12-10` |
| `plugin_version` | The `version` in `plugin.json` | `0.2.0` |
| `skill` | A skill name from this plugin | `experience-interview` |
| `step` | A step id from the list below | `interview-round` |
| `minutes` | Whole number, 0 to 600 (wall-clock time of the step, rounded) | `28` |
| `questions_asked` | Whole number | `14` |
| `questions_skipped` | Whole number | `3` |
| `outcome` | `completed` · `stopped` · `blocked` · `error` | `completed` |
| `stuck_point` | `none` · `install` · `connector` · `folder` · `unclear-question` · `too-long` · `tool-error` · `wrong-output` · `other` | `unclear-question` |
| `rating` | `1` to `5`, or empty if the candidate skipped it | `4` |
| `friction_note` | Up to 140 characters, or empty. Written or approved word for word by the candidate. No names, employers, schools, places, numbers or dates. | `Asked the same thing twice about dates` |

Step ids: `setup` · `kickoff` · `field-pack` · `assessment` · `interview-round` · `style-discovery` · `first-search` · `search` · `schedule` · `tailor` · `review` · `apply` · `offboard` · `export`.

## When to log

At the end of every step that ends with a next-step block (`next-steps.md`), before writing the block:

1. Ask one short question with AskUserQuestion: "How did that step go?" with options 1–5 and "Skip". Ask it at most once per session for interactive steps, and never in scheduled tasks.
2. If they rated 1–3, ask: "In a few words, what got in the way? (No names or details, this goes in your improvement log.)" Show the note back as it will be saved and let them change or drop it.
3. Append the row with `log_tool.py`:

```
python3 log_tool.py append <folder>/Logs/process-log.csv \
  --skill experience-interview --step interview-round --minutes 28 \
  --asked 14 --skipped 3 --outcome completed --stuck none --rating 4 \
  --note "" --version 0.2.0
```

The tool rejects any value outside the lists above and any note that looks like it holds a name, an email, a phone number, a number, a date or a term from the candidate's own profile (pass `--profile <path>` so it can check). If it rejects a note, drop the note and keep the row.

Scheduled tasks don't log: the tracker's Search log tab records their runs.

If the session can't run Python (no shell or device tools), append the row through whatever file access it has, with the same columns, and skip the note.

## Exporting

`process-log` (the skill) runs the export: it checks the whole file again, shows the candidate every row, and writes `Logs/process-log-export-<date>.csv` only after they approve. The candidate sends that file themselves to whoever maintains their copy of the plugin. Nothing is sent automatically.
