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
