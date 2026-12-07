# 0010. Candidates run it in their own accounts by default

**Status:** accepted; amends [0003](0003-one-candidate-per-workspace.md) · **Date:** 2026-12-07

## Context

[ADR 0003](0003-one-candidate-per-workspace.md) assumed one operator running several people's job hunts from one Claude account and one Google account, separated by Projects and an anchor file. That separation is enforced only by the skills' rules: the Google connector can reach every folder in the account. The first real users each have their own Claude plan and Google account and use the Claude desktop app.

## Decision

- The default is the candidate running the plugin in their own Claude account, with their own Google Drive and Sheets. "Someone I'm helping" stays supported, with 0003's Project-per-person rules.
- `candidate.md` lives at the root of the candidate's folder, which the desktop app connects to. It is also saved as a Project doc only when the plugin runs for someone else in a Project.
- The folder stays in Google Drive ([ADR 0002](0002-folder-as-system-of-record.md)), because scheduled tasks run in the cloud and reach it only through the Drive connector.

## Consequences

- Separation is enforced by account boundaries, not only by rules. The person who shares the plugin never holds the candidate's data.
- Support is harder: the maintainer can't see what went wrong. The process log ([ADR 0008](0008-structured-process-log.md)) and the FAQ carry that load.
- Every candidate needs a paid Claude plan for plugins and scheduled tasks.
