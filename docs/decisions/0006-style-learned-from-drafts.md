# 0006. Learn style preferences from three first drafts

**Status:** accepted · **Date:** 2026-11-19

## Context

People rarely know their resume preferences in the abstract ("do you want a summary?"), but react quickly to a page in front of them. Rules learned from corrections one posting at a time cost a review round each.

## Decision

- The first resume is built three ways from the same facts: classic, modern and compact. They differ in alignment, headings, summary, skills section, education placement, bullet density and older roles.
- The candidate answers one question per difference, and each answer becomes a numbered personal rule in their style guide, with a before and after.
- Base rules that apply to everyone (quantified bullets, numbers in their own role, plain strong verbs, no run-ons, no semicolons, a period on every line, spelled-out abbreviations, length by employer type) live in the plugin's base style guide and are not up for choice.

## Consequences

- About 20 extra minutes once, and fewer review rounds later.
- The build script needed layout options (alignment, heading style, accent colour) and a paragraph section type for summaries.
