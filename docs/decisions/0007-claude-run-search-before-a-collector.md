# 0007. Claude-run search first; a scripted collector only when the sources justify it

**Status:** accepted · **Date:** 2026-12-07

## Context

Job suggestions can come from two places. A scripted collector (for example a scheduled cloud job that calls applicant-tracking-system board APIs and a job-search API) is cheap per run and predictable, but it only covers the sources it was written for. Claude-run search (web search plus the employer's own careers pages, run live or as a scheduled task) covers any source, costs plan allowance on every run, and is less predictable.

Which one is right depends on where a candidate's postings are actually published, and that differs by field. Postings for software and cloud roles at technology companies are often on boards with public APIs. Postings for risk, compliance and audit roles at banks, insurers, consulting firms and governments are mostly on enterprise applicant-tracking systems and government job boards, which are hard to script against. Building a collector before knowing which applies risks automating the wrong sources.

## Decision

- Every candidate starts with Claude-run search (`job-search`), live for the first run so they can calibrate it, then on request or on a schedule.
- Every posting records its **Source** (employer site, job board, government board, recruiter site, with the domain), and every run adds a row to the tracker's Search log tab.
- After about four weeks, the Search log shows which sources carry the postings the candidate keeps. A scripted collector is worth building only if most of them come from a few sources a script can reach. That decision is made per field, not per person.

## Consequences

- No infrastructure to set up, host or pay for before the first job search.
- Each search uses plan allowance. The run is capped (8 postings kept or 25 searches and fetches), and the Search log records its size so heavy use shows early.
- The decision to build a collector is made from data, and the data is collected from day one.
