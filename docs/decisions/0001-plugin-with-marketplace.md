# 0001. Ship as one plugin in a repository that is also its marketplace

**Status:** accepted · **Date:** 2026-11-19

## Context

The workflow is several skills plus templates, a question bank and a Python build script. Individually saved skills hold one `SKILL.md` each, with no place for shared files, and each person would have to recreate them by hand. The goal is for anyone to install it into their own Claude account in one step and get updates.

## Decision

- Package everything as one plugin, `ai-driven-job-hunt`, with the skills under `skills/` and the files they share under `shared/`.
- Put `.claude-plugin/marketplace.json` at the repository root, so the repository itself can be added as a marketplace (`owner/repo`) in the Claude desktop app or Claude Code.
- Attach a `.plugin` file to each GitHub release for people who prefer to install a fixed version.
- Plugin skills are namespaced (`/ai-driven-job-hunt:<skill>`), so they never collide with skills a person already has.

## Consequences

- Install is one step, and updates arrive from the repository. That is also a supply-chain risk: a compromised repository would reach every installer. See the [security review](../technical/security-review.md#5-plugin-supply-chain).
- Shared files are reached by a relative path from each skill's base directory, which every skill states.
