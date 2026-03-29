# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Repo Is

A collection of reusable AI skills — each skill is a self-contained module that integrates with Claude Code and other AI CLI platforms (GitHub Copilot CLI, Cursor, etc.) to automate a specific domain task.

## Skill Structure

Every skill follows this layout:

```
<skill-name>/
├── SKILL.md          # Formal skill definition with YAML front matter and workflow phases
├── README.md         # User-facing docs (features, installation, usage)
├── scripts/          # Python/Bash implementation
├── examples/         # Standalone usage demonstrations
└── references/       # Comparison matrices, reference docs
```

**SKILL.md** is the authoritative contract for a skill — it defines activation triggers, workflow phases, quality standards, and error handling. It's what a Claude Code instance reads at runtime to know how to behave.

## Architecture Patterns

**Tool auto-detection over configuration:** Skills detect available tools at runtime (e.g., `faster-whisper` vs. `openai-whisper`, Claude CLI vs. Copilot CLI) and degrade gracefully. Never hardcode paths or require environment setup beyond what install scripts handle.

**"Infer before asking":** Skills parse user input to infer intent, then propose a solution for confirmation. Avoid open-ended questions when the answer can be derived from context.

**Workflow-only skills:** Some skills (compare-policy-*) have no code — the entire implementation is the SKILL.md workflow that guides an AI assistant through a multi-phase research task. These are prompt-engineering artifacts, not software.

## Adding a New Skill

1. Create `<skill-name>/SKILL.md` with YAML front matter (`name`, `description`, `license`) and phased workflow
2. Add `README.md` with user-facing docs
3. Implement scripts in `scripts/` if code is needed; otherwise the SKILL.md workflow is sufficient
4. Register the skill with Claude Code via `.claude/settings.json` if it should be available as a slash command in this repo
