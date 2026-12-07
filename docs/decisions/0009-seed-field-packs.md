# 0009. Seed field packs, completed by research

**Status:** accepted · **Date:** 2026-12-07

## Context

`field-pack` researches each candidate's field and country from scratch: title equivalents, conventions, a never-claim checklist. Much of that is the same for everyone in a field, and the first users cluster in a few fields. Research from scratch costs time and gives uneven checklists; a fixed pack per field would go stale and hide country differences.

## Decision

- `shared/field-packs/` holds country-neutral seeds, starting with security risk and GRC. A seed holds title families, common frameworks and tools, quantifiable work to ask about, a never-claim checklist, resume conventions, and a list of "research per candidate" questions.
- `field-pack` starts from a matching seed, completes its research questions with sources for the candidate's country and sector, and has the candidate confirm the result. The seed's questions feed the experience interview.
- Anything that depends on a country or regulator stays a research question in the seed, never a fact.

## Consequences

- Faster, more consistent field packs and sharper first interview rounds for seeded fields.
- Seeds need upkeep. Each one lists what it covers in `shared/field-packs/README.md`, and changes go in the changelog.
