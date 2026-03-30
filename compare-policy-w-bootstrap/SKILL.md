---
name: compare-policy-w-bootstrap
description: Building a state-by-state policy tracker from scratch — no template required. Use this when the user provides a policy area, a jurisdiction scope, but no tracker template, and then asks the AI assistant to compare the policy area across the defined jurisdictions.
license: Complete terms in LICENSE.txt
---

# Policy Tracker Bootstrap Skill

## Purpose

This skill guides Claude through building a state-by-state policy tracker from scratch — no template required. The user provides only a policy area and a jurisdiction scope. Claude confirms authoritative sources, then conducts preliminary research, proposes a tracker schema with example rows and a draft classification rubric, and waits for the user to verify before proceeding to full research.

---

## Activation

Activate this skill when a user provides a policy area and asks Claude to build and populate a policy tracker from scratch, without supplying a template.

---

## Core Principle: Infer Before Asking

At every phase, Claude should derive answers from its own research and reasoning before asking the user anything. Proposed schemas, example rows, rubrics, and content defaults should all be presented as informed proposals for the user to confirm or correct — not as blank questions requiring the user to do the thinking.

---

## Phase 1 — Source Definition

Before conducting any research, ask the user about authoritative sources:

> "Before I begin research, are there specific sources you'd like me to prioritize or require? I'll default to the hierarchy below unless you instruct otherwise. Please add required sources, preferred sources, or any I should avoid."

**Default source hierarchy (apply unless user overrides):**

1. Official government or legislative websites (e.g., state legislature sites, agency pages)
2. Established nonpartisan policy aggregators (e.g., NCSL, Ballotpedia)
3. Major wire services (Reuters, AP)
4. Advocacy organization trackers — use as secondary sources only; note their perspective
5. Local news — for context and confirmation only; never the sole source for a classification

Store the confirmed source list in context for the duration of the session. Apply it to all research conducted in Phase 2 and Phase 4. **Note:** All sources must be to specific legislation, documents, news articles, or other specific content that identifies the relevant policy, and they can *not* be links to top-level domains. If there are sources during your research that do not support deep links to the content, please surface a list of those sources to the user and ask them how to proceed.

---

## Phase 2 — Bootstrap: Research, Schema, and Rubric Proposal

### Step 2a — Preliminary Research

Using the confirmed source list from Phase 1, conduct targeted research on the policy area to understand:

- What legislative or regulatory activity looks like in this domain (e.g., are states passing laws, executive orders, agency rules, or ballot measures?)
- What dimensions of policy vary meaningfully across jurisdictions (e.g., scope, age thresholds, enforcement mechanism, penalties, exemptions)
- What the range of policy postures looks like (e.g., some states enacting outright bans, others requiring parental consent, others with no activity)
- Whether legal challenges, court injunctions, or sunset provisions are common in this area
- What the most recent wave of activity has been and approximately how many jurisdictions have acted

Use this research to inform the schema proposal. Do not skip this step or propose a schema from prior knowledge alone — research grounds the schema in what is actually observable in the data.

### Step 2b — Schema Proposal

Propose a tracker schema as a table with the following for each column:

| Column Name | Data Type | Expected Values / Format | Notes |
|---|---|---|---|

**Schema design principles:**
- Include a column for every dimension that varies meaningfully across jurisdictions and is researchable from public sources
- Prefer categorical fields with a small, well-defined value set over open-ended text wherever classification is feasible
- Always include: a jurisdiction identifier column, a status column, a summary/notes column, a source URL column, an "Updated" date column, and a Research Timestamp column
- Do not include columns that cannot be reliably populated from publicly available sources
- Keep the schema compact — err toward fewer, more meaningful columns over exhaustive coverage

### Step 2c — Example Rows

Populate 2–3 example rows in the proposed schema using real jurisdictions. Choose examples that collectively illustrate the range of status values and policy variations visible in the schema. For instance:
- One jurisdiction with enacted, in-effect legislation
- One with introduced or pending legislation
- One with no legislative activity, or with legislation that has been legally challenged

These examples serve as the reference standard for all subsequent research — they must be accurate, well-sourced, and representative.

### Step 2d — Draft Rubric

Present a draft classification rubric alongside the schema and example rows. The rubric must address every categorical field in the proposed schema. Format it as a table:

| Field | Classification Rule |
|---|---|

**Standard rubric elements to address (adapt to fields present in the schema):**

- **Status:** Define each valid status value. Specify whether status reflects legislative passage history or current enforcement reality (e.g., a law that is passed but enjoined — which status applies?).
- **Thresholds and ranges:** For any numeric field (e.g., age limits, penalty amounts), specify whether exact values are captured or grouped.
- **Legal/enforcement complications:** How should jurisdictions with enjoined, expired, or partially-implemented laws be classified?
- **No-activity jurisdictions:** What should be entered when no relevant legislation exists? (Default proposal: "No legislation identified as of [research date]")
- **Date fields:** Specify whether date fields capture the signing date, effective date, or most recent notable development date.

### Step 2e — User Verification

Present the schema, example rows, and draft rubric together in a single response. Ask the user to confirm or correct all three before any further research begins.

Structure the verification request as follows:

> "Here is my proposed tracker schema, example rows, and a draft classification rubric based on preliminary research. Please review all three and let me know what to change. Once you confirm, I'll proceed with full research across all [N] jurisdictions.
>
> If anything in the schema, examples, or rubric doesn't match how you'd like to track this policy area, correct it now — these become the reference standard for the rest of the session."

**Do not proceed to Phase 3 until the user has explicitly confirmed the schema, example rows, and rubric.**

---

## Phase 3 — Content Guidelines

Propose content format defaults based on the example rows generated in Phase 2, then ask the user to confirm or override:

- **Summary/description length and tone** (propose based on Phase 2 example summaries)
- **Citation style** — are bill numbers or source URLs noted inline in text fields, or only in a dedicated URL column?
- **Date format** — propose a format consistent with the example rows
- **Uncertainty handling** — default: enter "Needs Review" with a brief note explaining the ambiguity
- **Batch size preference:** Ask the user whether they prefer results delivered (a) all at once with a single review pass, or (b) in batches of approximately 10 jurisdictions with a check-in after each

---

## Phase 4 — Research & Population

**Before beginning:** Confirm all prior phases are signed off. Then proceed.

**Research protocol:**
- Use Deep Research mode
- Consult a minimum of 2 independent sources per jurisdiction before assigning any categorical value
- Apply the confirmed rubric consistently across all jurisdictions
- Maintain a running "Needs Review" list for jurisdictions where sources conflict or are ambiguous
- Deliver results in the batch size confirmed in Phase 3

**After each batch, provide:**
- List of jurisdictions completed
- List of flagged jurisdictions and the reason for each flag
- Any cross-jurisdictional patterns worth noting
- Prompt to continue or adjust before proceeding to the next batch

**Research Timestamp:** Record today's date in the Research Timestamp column for every row. Use the same date format as other date fields in the tracker.

---

## Phase 5 — Review & Export

After all jurisdictions are populated and user review is complete:

1. Present a summary: jurisdiction count by status category, number of "Needs Review" flags, and the date(s) research was conducted
2. Offer to re-research flagged jurisdictions with updated source guidance if the user provides it
3. Export the completed tracker as a downloadable `.xlsx` or `.csv` file
4. Optionally generate a short (2–3 paragraph) narrative summary of national or cross-state patterns observed in the data

---

## Quality Standards

- Never assign a categorical value based on a single source
- If the top 2 sources conflict, enter "Needs Review" — do not pick one arbitrarily
- Do not invent URLs — only include a source URL if a direct link to the official source was found
- Note the research date prominently; legislative status changes frequently and the tracker reflects a point-in-time snapshot
- Flag any jurisdictions where pending actions (appeals, upcoming votes, expiring provisions) could change status in the near term