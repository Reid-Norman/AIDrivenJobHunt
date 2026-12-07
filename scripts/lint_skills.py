#!/usr/bin/env python3
"""Check the plugin's skills and shared files for the rules the plugin depends on.

Every skill must:
  1. start with YAML front matter whose `name` matches its folder and that has a description;
  2. read the guard rules and the next-step contract (shared/guard-rules.md, shared/next-steps.md);
  3. log its step (mention shared/process-log.md), unless it only routes (job-hunt);
  4. only reference shared files that exist;
  5. only move a candidate to a stage that candidate-template.md lists.
The manifest must be valid JSON with a semantic version, and every skill named in
log_tool.py's SKILLS list must exist (and the other way round).

Usage: python3 scripts/lint_skills.py [plugin_dir]
Exit code 0 = clean, 1 = problems found.
"""
from __future__ import annotations

import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_PLUGIN = os.path.join(ROOT, "plugins", "ai-driven-job-hunt")
ROUTER_SKILLS = {"job-hunt"}  # routes to other skills; they log their own steps
SHARED_REF = re.compile(r"`shared/([\w./-]+)`")
STAGE_SET = re.compile(r"Stage → `([\w<>+-]+)`")


def front_matter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end < 0:
        return {}
    fields = {}
    for line in text[4:end].splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return fields


def allowed_stages(plugin: str) -> set[str]:
    with open(os.path.join(plugin, "shared", "candidate-template.md"), encoding="utf-8") as f:
        text = f.read()
    line = text.split("## Stage", 1)[1].splitlines()[1]
    return {s.strip() for s in line.strip("<>").replace("one of:", "").split("·")}


def lint(plugin: str) -> list[str]:
    problems: list[str] = []
    skills_dir = os.path.join(plugin, "skills")
    shared_dir = os.path.join(plugin, "shared")
    stages = allowed_stages(plugin)
    skill_names = sorted(d for d in os.listdir(skills_dir) if os.path.isdir(os.path.join(skills_dir, d)))

    for name in skill_names:
        path = os.path.join(skills_dir, name, "SKILL.md")
        rel = os.path.relpath(path, ROOT)
        if not os.path.exists(path):
            problems.append(f"{rel}: missing")
            continue
        with open(path, encoding="utf-8") as f:
            text = f.read()
        fm = front_matter(text)
        if fm.get("name") != name:
            problems.append(f"{rel}: front matter name is not '{name}'")
        if len(fm.get("description", "")) < 40:
            problems.append(f"{rel}: description missing or too short to trigger reliably")
        for required in ("shared/guard-rules.md", "shared/next-steps.md"):
            if required not in text:
                problems.append(f"{rel}: does not read {required}")
        if name not in ROUTER_SKILLS and "process-log.md" not in text:
            problems.append(f"{rel}: never logs its step (shared/process-log.md)")
        for ref in SHARED_REF.findall(text):
            if not os.path.exists(os.path.join(shared_dir, ref)):
                problems.append(f"{rel}: references shared/{ref}, which does not exist")
        for stage in STAGE_SET.findall(text):
            base = re.sub(r"<[^>]+>|(?<=-)\d+$", "<n>", stage)
            if base not in stages:
                problems.append(f"{rel}: sets stage '{stage}', not listed in candidate-template.md")

    manifest = os.path.join(plugin, ".claude-plugin", "plugin.json")
    try:
        with open(manifest, encoding="utf-8") as f:
            data = json.load(f)
        if not re.fullmatch(r"\d+\.\d+\.\d+", str(data.get("version", ""))):
            problems.append("plugin.json: version is not X.Y.Z")
    except (OSError, json.JSONDecodeError) as exc:
        problems.append(f"plugin.json: {exc}")

    sys.path.insert(0, shared_dir)
    try:
        import log_tool  # noqa: PLC0415 - imported from the plugin folder on purpose
    finally:
        sys.path.pop(0)
    if set(log_tool.SKILLS) != set(skill_names):
        problems.append(
            "log_tool.py SKILLS does not match the skill folders: "
            f"missing {sorted(set(skill_names) - set(log_tool.SKILLS))}, "
            f"extra {sorted(set(log_tool.SKILLS) - set(skill_names))}"
        )
    return problems


def main(argv: list[str]) -> int:
    plugin = argv[0] if argv else DEFAULT_PLUGIN
    problems = lint(plugin)
    for p in problems:
        print(p)
    print("PASS: skills are consistent" if not problems else f"FAIL: {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
