# 0002. The candidate's Drive folder is the system of record

**Status:** accepted · **Date:** 2026-11-19

## Context

Three kinds of session need the candidate's documents: interactive chats (which can use Project docs, the desktop app's folder access and connectors), scheduled tasks (which run unattended and can reach connectors but not Project docs), and the operator editing files by hand. Keeping the profile as a Project doc and a condensed copy in the tracker for scheduled tasks means two copies that drift apart.

## Decision

- Every candidate document (profile, style guide, field pack, intake files, postings, notes, resumes) lives in one Google Drive folder per candidate, which can sync to the operator's computer.
- Skills reach it, in order of preference, through a shell on the computer that holds it, the desktop app's file tools, or the Google Drive connector.
- The tracker holds only structured job data. There is no copy of the profile in it; scheduled tasks read the profile file directly.

## Consequences

- One copy of every fact. Scheduled tasks always see the current profile.
- A Google account is required.
- The Drive connector can reach every candidate's folder in that account, so separation relies on [ADR 0003](0003-one-candidate-per-workspace.md).
