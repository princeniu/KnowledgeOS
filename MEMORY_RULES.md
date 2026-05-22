# KnowledgeOS Memory Rules

These rules define what an AI agent should and should not save into this vault.

## Save

Save durable, reusable information such as:

- project context, decisions, architecture, and milestones
- reusable workflows, prompts, automations, and operating procedures
- product, business, research, or writing ideas
- learning notes from courses, books, papers, talks, and experiments
- source-backed research and comparisons
- career material if the career optional pack is enabled
- daily / weekly review insights
- recurring personal patterns only if the self-reflection pack is enabled

A note should pass at least one quality bar:

- reduces future repeated explanation
- helps a project move forward
- improves future decisions
- becomes reusable workflow material
- preserves evidence or source provenance
- creates career, portfolio, or learning value

## Do not save

Do not save:

- low-value chat or idle conversation
- one-off command output
- unprocessed raw dumps
- duplicate information
- secrets, API keys, passwords, tokens, seed phrases
- banking, identity, address, or sensitive personal information
- other people's private information
- speculation with no action value

## Privacy filter

If information has long-term value but contains sensitive details:

1. Save only the abstract lesson or pattern.
2. Remove names, account details, locations, identifiers, credentials, and private context.
3. Prefer synthetic examples in public or template vaults.

## Classification

Agents must read `config/taxonomy.yaml` and route by semantic key:

- `projects` for long-running efforts
- `workflows` for reusable process knowledge
- `ideas` for product/research/business/writing ideas
- `learning` for study material
- `research` for source-backed compiled knowledge
- `reviews` for daily/weekly/audit outputs
- `archive` for stale material

Do not hardcode personal folder assumptions. Users may rename folders.

## Deduplication

Before writing:

1. Search the likely target folder.
2. If the topic exists, update the existing page.
3. If the content is repeated, do not save it again.
4. If the content adds a new decision or status change, append a dated entry.

## Standard note format

```md
## YYYY-MM-DD — Title

**Source:** Manual / Agent Session / Web / File / Research  
**Type:** project-memory / workflow / idea / learning-note / research-note / review  
**Tags:** #tag

### Summary
Short summary.

### Why it matters
Why this is worth preserving.

### Details
Structured reusable content.

### Reuse value
How this helps in the future.

### Next action
Small next step or "None".
```
