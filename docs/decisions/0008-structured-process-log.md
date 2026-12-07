# 0008. A structured process log, owned and sent by the candidate

**Status:** accepted · **Date:** 2026-12-07

## Context

The plugin is improved by learning how real people get through it: which steps take too long, which questions confuse, where tools fail. The obvious source is the candidate's own sessions, but those are full of personal details. Asking Claude to "write a log without personal information" isn't a control: free text written by a model drifts, and a single name or employer in a log defeats the point.

## Decision

- A CSV log in the candidate's own folder, `Logs/process-log.csv`, with fixed columns ([`process-log.md`](https://github.com/Reid-Norman/ai-driven-job-hunt/blob/main/plugins/ai-driven-job-hunt/shared/process-log.md)).
- Every column except one takes a whole number or a value from a fixed list. The one free-text column, a friction note of up to 140 characters, is written or approved word for word by the candidate.
- `log_tool.py` validates every row before it is written: values outside the lists, digits, email addresses, links, spreadsheet formulas and words from the candidate's own profile headings are refused. A refused note is dropped; the row is kept.
- Nothing is sent automatically. The `process-log` skill shows every row, checks the file again, and writes an export only after the candidate approves; they send it themselves.

## Consequences

- The log can answer the questions that matter (time per step, where people get stuck, ratings) without holding anything about the person.
- Some useful detail is lost on purpose: notes can't mention a specific tool's error text or a number.
- The profile-term check catches names that appear in profile headings (the candidate's name, employers, schools, places). It can't catch a name it has never seen; the candidate's approval of each note is the second control.
