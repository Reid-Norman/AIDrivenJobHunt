# 0003. One candidate per Project, anchored by `candidate.md`

**Status:** accepted · **Date:** 2026-11-19

## Context

One operator may run several people's job hunts in one Claude account and one Google account. A skill that finds files by searching, or a session that has seen two people's profiles, can mix their facts into a resume. Claude's account-level memory can also carry details between chats.

## Decision

- Each candidate gets their own claude.ai Project, with its memory kept separate from other chats in both directions.
- A small anchor file, `candidate.md`, in that Project lists the only folder, file and tracker IDs any skill may use. Skills never search for candidate files by name.
- Before any write, a skill checks the name in `candidate.md` against the first line of the profile and stops on a mismatch. A session that sees two anchors stops.
- Scheduled tasks are created per candidate, never shared.

## Consequences

- Clear separation inside one account, enforced by the skills' rules.
- Not enforced by Google permissions: the connector can technically reach every folder in the account. The strongest separation is each person installing the plugin in their own accounts.
- The Project and its memory setting are created by hand; the setup skill gives the steps.
