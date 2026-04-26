---
name: gh-issue-planner
description: Use when creating a new GitHub issue or refining an ambiguous existing GitHub issue to make it ready for implementation by a new coding agent.
---

# GitHub Issue Planner

Produce implementation-ready GitHub issues: specific enough that a brand-new coding agent can pick up the issue and implement it with zero clarifying questions.

<HARD-GATE>
Do NOT create or update any GitHub issue until you have:
1. Confirmed the goal with the user
2. Asked all necessary clarifying questions
3. Committed to a single solution approach

An issue with open questions or competing implementation options is not implementation-ready.
</HARD-GATE>

## Workflow

**REQUIRED SUB-SKILL:** Use `superpowers:brainstorming` to explore requirements before touching any issue.

**REQUIRED SUB-SKILL:** Use `superpowers:writing-plans` to produce the implementation steps that will form the Solution section.

### Step 1 — Gather context

- If the user describes a new task: use that description as the starting point.
- If the user points to an existing ambiguous issue: run `gh issue view <number>` to read it first.

### Step 2 — Brainstorm (use `superpowers:brainstorming`)

Invoke the brainstorming skill. It will guide you to:
- Understand the user's intent
- Ask clarifying questions one at a time
- Propose 2-3 solution approaches with trade-offs
- Get user approval on a single approach before proceeding

Do not skip this even if the request seems simple. Unexamined assumptions produce vague issues.

**HARD GATE:** Do not proceed to Step 3 until the user has selected a single approach.

### Step 3 — Plan the solution (use `superpowers:writing-plans`)

Invoke the writing-plans skill to produce ordered implementation steps for the **confirmed approach only**.

The plan becomes the `## Solution` section of the issue. Steps must:
- Be ordered and discrete
- Include specific file paths, component names, or code pointers where relevant
- Reflect only the single confirmed approach (no alternatives)
- Be detailed enough that a new agent needs no clarification

### Step 4 — Write the issue body

Use the exact template below. Do not add or remove top-level sections.

### Step 5 — Create or update the issue

**Create:** `gh issue create --title "..." --body "..." --assignee mjmor`

**Update:** `gh issue edit <number> --title "..." --body "..." --assignee mjmor`

Always run in the current repo (no `--repo` flag needed).

---

## Issue Template

```markdown
## Issue / Goal

2-3 sentences describing the bug or feature goal.

Any relevant pointers: file paths, component names, external links, data.

## Solution

2-3 sentences describing the chosen solution approach.

### Step 1: <Do X>

Description of step including any relevant file paths, function names, or instructions.

### Step 2: <Do Y>

...
```

**Notes on template usage:**
- Section heading: `## Issue` for bugs, `## Goal` for features/improvements.
- Pointers block: include only what directly helps an implementer — file paths, line numbers, external docs, API references. Omit if nothing specific to add.
- If steps are short (one sentence each with no pointers), use a simple numbered list instead of H3 subsections.
- Use H3 subsections (`### Step N: ...`) whenever any step requires more than one sentence or has its own pointers/instructions.

---

## Common Failures (from baseline testing)

| Failure | Fix |
|---------|-----|
| Jumped straight to issue creation | Always use `superpowers:brainstorming` first |
| Proceeded to planning before user chose an approach | HARD GATE: user must select one approach before Step 3 |
| Listed "Option A or Option B" in the issue body | Issue body uses only the user-confirmed approach |
| Forgot `--assignee mjmor` | It's in every `gh` command above |
| Used free-form sections instead of template | Copy the exact template above |
| Steps too vague for a new agent | Each step must name specific files/functions |
| Read ambiguous issue, immediately rewrote it | Confirm understanding with user before editing |
