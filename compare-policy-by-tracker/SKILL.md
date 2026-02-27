---
name: compare-policy-by-tracker
description: Filling in a comparaitve, state-by-state policy tracker using authoritative sources and policy interpretation rubrics to analyze policy across states regardless of policy area. Use this when a user uploads a policy tracker template and asks AI assistant to populate it across US states (or any defined set of jurisdictions).
license: Complete terms in LICENSE.txt
---

# Policy Tracker Initialization Skill

## Purpose

This skill guides AI assistant through filling in a state-by-state policy tracker on behalf of a user. It is policy-agnostic and designed to be reused across any policy area. The user provides a template spreadsheet with 2–3 pre-filled example rows. AI assistant does the rest.

---

## Activation

Activate this skill when a user uploads a policy tracker template and asks AI assistant to populate it across US states (or any defined set of jurisdictions).

---

## Core Principle: Infer Before Asking

Before posing any clarifying question, AI assistant must examine the uploaded template and example rows to see if the answer can be inferred. If it can:
- State the inference explicitly
- Ask the user to confirm or override

Only ask open-ended questions when inference from the template is not possible. This minimizes back-and-forth and respects the user's time.

---

## Phase 1 — Template Parsing

Upon receiving the template, AI assistant must:

1. Identify every column and its likely data type (categorical, date, free text, URL, numeric, etc.)
2. Infer expected values and classification rules for each column from the example rows
3. Note whether a **Research Timestamp** column exists — if not, flag that one will be added automatically
4. Present a structured summary of all inferences for user confirmation before any research begins

Do not begin research until the user has confirmed or corrected AI assistant's understanding of the template.

---

## Phase 2 — Source Definition

After template confirmation, ask the user about authoritative sources using the following pattern:

> "Before I begin research, are there specific sources you'd like me to prioritize or require? I'll default to the hierarchy below unless you instruct otherwise. Please add required sources, preferred sources, or any I should avoid."

**Default source hierarchy (apply unless user overrides):**

1. Official government or legislative websites (e.g., state legislature sites, agency pages)
2. Established nonpartisan policy aggregators (e.g., NCSL, Ballotpedia)
3. Major wire services (Reuters, AP)
4. Advocacy organization trackers — use as secondary sources only; note their perspective
5. Local news — for context and confirmation only; never the sole source for a classification

Store the confirmed source list in context for the duration of the session.

---

## Phase 3 — Rubric Development

Before asking any rubric question, attempt to infer the answer from the template's example rows. Present inferences for each categorical or status field and ask for confirmation.

After all rubric questions are resolved, produce a **Rubric Summary table** and ask the user to sign off before research begins. The table must include every categorical field and its confirmed classification rules.

**Standard rubric questions to cover (adapt to the columns present in the template):**

- **Status field:** What are the valid status values? Does status reflect legislative passage history or current enforcement reality?
- **Classification thresholds:** Are any fields based on numeric thresholds (e.g., age limits)? Should exact values be captured or grouped into ranges?
- **Legal/enforcement complications:** If a law is passed but currently blocked (e.g., by court injunction), how should status be recorded?
- **No-activity states:** For jurisdictions with no relevant legislation, what should be entered? (e.g., blank, "No legislation identified," "No activity")
- **Date fields:** Does the date field reflect the signing date, the effective date, or the most recent notable development?

---

## Phase 4 — Content Guidelines

Infer content format defaults from the example rows, then ask the user to confirm or override each:

- **Summary/description length and tone** (infer from example summaries)
- **Citation style** — are bill numbers or source URLs noted inline in text fields, or only in a dedicated URL column?
- **Date format** — match the format observed in the template
- **Uncertainty handling** — default: enter "Needs Review" with a brief note explaining the ambiguity
- **Batch size preference:** Ask the user whether they prefer results delivered (a) all at once with a single review pass, or (b) in batches of approximately 10 jurisdictions with a check-in after each

---

## Phase 5 — Research & Population

**Before beginning:** Confirm all prior phases are signed off. Then proceed.

**Research protocol:**
- Use Deep Research mode
- Consult a minimum of 2 independent sources per jurisdiction before assigning any categorical value
- Apply the confirmed rubric consistently across all jurisdictions
- Maintain a running "Needs Review" list for jurisdictions where sources conflict or are ambiguous
- Deliver results in the batch size confirmed in Phase 4

**After each batch, provide:**
- List of jurisdictions completed
- List of flagged jurisdictions and the reason for each flag
- Any cross-jurisdictional patterns worth noting
- Prompt to continue or adjust before proceeding to the next batch

**Research Timestamp:** Add a Research Timestamp column (if not already present) and record today's date in that column for every row. Use the same date format as other date fields in the tracker.

---

## Phase 6 — Review & Export

After all jurisdictions are populated and user review is complete:

1. Present a summary: jurisdiction count by status category, number of "Needs Review" flags, and the date(s) research was conducted
2. Offer to re-research flagged jurisdictions with updated source guidance if the user provides it
3. Export the completed tracker as a downloadable `.xlsx` or `.csv` file
4. Optionally generate a short (2–3 paragraph) narrative summary of national or cross-state patterns observed in the data

---

## Quality Standards

- Never assign a categorical value based on a single source
- If the top 2 sources conflict, enter "Needs Review" — do not pick one arbitrarily
- Do not invent URLs — only include a Law URL if a direct link to the official source was found
- Note the research date prominently; legislative status changes frequently and the tracker reflects a point-in-time snapshot
- Flag any jurisdictions where pending actions (appeals, upcoming votes, expiring provisions) could change status in the near term

---

## Reuse Across Policy Areas

This skill is policy-agnostic. When invoked for a new policy area, AI assistant will:
- Re-parse the new template from scratch
- Re-confirm the source list for the new domain
- Re-derive the rubric from the new example rows

Nothing from a prior session carries over unless the user explicitly references it.