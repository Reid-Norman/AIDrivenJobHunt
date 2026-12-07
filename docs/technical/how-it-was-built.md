# How this was built

This plugin was built with [Claude Code](https://claude.com/claude-code), an AI coding agent, working under human direction and review. The git history shows it: commits carry a `Co-Authored-By: Claude` trailer.

## Division of work

**The owner** set the goals and constraints and made the decisions. Examples:

- A resume workflow anyone can run, for themselves or for someone they're helping, with each person's data fully separate.
- "Modular, with smaller skills rolled up within larger skills."
- First drafts in two or three styles to learn the person's taste, rather than asking about it.
- Every step must end by telling the person what to do next, including when they're done for the day.
- A public repository with absolutely no personal data in it.
- Which writing rules apply to everyone and which belong in each person's own style guide.

**The agent** proposed the design and its trade-offs, asked about everything it couldn't verify, wrote the skills, templates, scripts and docs, and ran the checks.

## Workflow

1. **Design from failure modes.** The design started from the ways resume workflows commonly go wrong: numbers corrected only after a resume has been sent, skills claimed that can't be defended in an interview, and gaps discovered one posting at a time instead of up front.
2. **Design in the open.** The architecture, separation model, storage and costs were written up and approved before any file was written. Every open point became a question, not an assumption.
3. **Privacy first.** The private denylist and the scanner were written before the first repository file, and every file was written fresh rather than copied.
4. **Validate.** `claude plugin validate` on the plugin and the marketplace, a build of the example resume in all three layouts, and the privacy scan with history before the first push.

## Guardrails

- **No personal data passes into git.** Two-layer privacy scan, a no-reply commit identity, and the owner's review of the file list before the first push.
- **Honesty is a rule, not a hope.** The skills enforce what the original process learned the hard way: numbers marked checked or estimated, skill levels instead of yes or no, nothing unconfirmed on a resume.

## Version 0.2.0: preparing for a first pilot

Before the first real user, the owner reviewed the design in a written plan and decided:

- **The pilot runs it in their own account**, in the desktop app, so the owner never holds their data ([ADR 0010](../decisions/0010-candidate-runs-it-in-their-own-account.md)).
- **Setup learns from every old resume**, and from short live interviews, instead of one resume and long question documents.
- **Nothing about the user is pre-filled.** Field, location and targets come from the setup interviews.
- **Job search starts as Claude-run search** that records where postings come from, because some fields (security risk and compliance among them) post mostly where scripts can't reach. A scripted collector waits for the data ([ADR 0007](../decisions/0007-claude-run-search-before-a-collector.md)).
- **A process log** to improve the setup for the next person, designed so it can't hold personal details, rather than trusting a model to leave them out ([ADR 0008](../decisions/0008-structured-process-log.md)).

The agent turned those into the changes in the [changelog](../changelog.md), and added what makes them checkable: a validator and tests for the log, a skill linter that runs in CI, and a test suite for the existing scripts. The linter found two real inconsistencies on its first run (a skill that never logged its step and a stage name it didn't recognise), which were fixed before the release.
