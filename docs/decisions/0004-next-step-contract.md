# 0004. Every finished step ends with a next-step block

**Status:** accepted · **Date:** 2026-11-19

## Context

The workflow spans days and many chats: questions answered in a document, drafts reviewed later, scheduled tasks that run in the morning. People who aren't technical don't know that chats are separate or which skill comes next, and a person who stalls at a hand-off often doesn't come back.

## Decision

- Every message that finishes a step, hands off, stops on a problem or waits on someone ends with a fixed block: **Done**, **Next** (one action, where, how long) and, when typing starts it, **Type** with the exact words.
- Variants for the end of the day (with how to apply to one more), waiting on someone, and being blocked.
- One entry point, `/ai-driven-job-hunt:job-hunt`, works out the next step from the candidate's stage and tracker, so "type this when unsure" is always a valid answer.
- Scheduled-task notifications end with a short next step too.

## Consequences

- Messages are a few lines longer.
- Every new skill and every early exit has to be reviewed for its next step.
