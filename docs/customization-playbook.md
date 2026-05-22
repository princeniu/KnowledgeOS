# Customization Playbook

Use this playbook when adapting KnowledgeOS Starter Vault to your own workflow.

The goal is to customize the system without breaking the maintenance protocol.

## Core principle

> Customize the taxonomy. Preserve the operating loop.

You can rename folders, remove optional packs, add domains, or change review cadence. But the agent should still follow the same loop:

1. decide whether content is worth saving
2. filter private details
3. route by semantic category
4. search before writing
5. update existing pages when possible
6. preserve source provenance when relevant
7. update daily or weekly synthesis
8. report what changed

## 1. Start with the default structure

Do not rename everything on day one.

Start with the default core folders:

```text
00-inbox/
02-projects/
03-workflows/
04-ideas/
05-learning/
06-research/
90-reviews/
99-archive/
```

Use the system for a week, then rename only the parts that create friction.

## 2. Rename folders through taxonomy config

If you rename a folder, update:

```text
config/taxonomy.yaml
```

Example:

```text
05-learning/ -> 05-studies/
```

Then update:

```yaml
taxonomy:
  learning: "05-studies"
```

Do not only change the prompt. The config is the source of truth for routing.

## 3. Keep semantic keys stable

Semantic keys are how agents reason about the vault.

Prefer keeping keys like:

```yaml
projects
workflows
ideas
learning
research
reviews
archive
```

You can change their paths without changing the keys.

Good:

```yaml
learning: "05-studies"
```

Risky:

```yaml
random_notes_about_stuff: "05-studies"
```

Clear semantic keys make the system easier for future agents to maintain.

## 4. Use optional packs only when needed

Optional packs are examples and starting points. They are not required categories.

Before enabling a pack, ask:

- Does this domain appear repeatedly?
- Does it need its own templates?
- Does mixing it into core folders create clutter?
- Would this pack improve retrieval or review quality?

If the answer is no, keep the pack disabled.

## 5. Add a new domain carefully

Add a new domain only when a recurring topic no longer fits the core structure.

Recommended process:

1. Route the topic to the closest existing folder first.
2. Observe repeated usage for a few weeks.
3. Create a new folder only if it reduces friction.
4. Add the new route to `config/taxonomy.yaml`.
5. Add a README, template, and example page.
6. Update agent prompts so the agent knows when to use it.

Example:

```yaml
optional_domains:
  client_work: "optional-packs/client-work"
```

## 6. Update agent prompts after structural changes

After changing taxonomy, update the instruction you give your agent.

Minimum agent instruction:

```text
Before writing to KnowledgeOS, read MEMORY_RULES.md, CAPTURE_PROTOCOL.md, KNOWLEDGE_SCHEMA.md, config/taxonomy.yaml, and INDEX.md. Route by semantic key from taxonomy config. Search before writing. Update existing pages when possible. Update today's daily log after manual captures. Report what changed.
```

If you add a domain, include when to use it:

```text
Use the client_work domain for active client projects, deliverables, stakeholder notes, and client-specific decisions. Do not mix client work with personal projects unless the note is a reusable workflow.
```

## 7. Preserve privacy boundaries

Do not weaken privacy rules when customizing.

Avoid saving:

- passwords or tokens
- private addresses
- raw transcripts
- banking or identity details
- private third-party information
- sensitive personal context that does not need to be stored

If a note has long-term value but includes sensitive details, save the abstract lesson and remove the raw details.

## 8. Preserve current judgment sections

For active project, research, or workflow pages, prefer sections like:

```md
## Current Status

## Current Judgment / Compiled Truth

## Key Decisions

## Evidence Timeline

## Open Questions

## Next Actions

## Relations
```

These sections help future agents understand what is currently true without rereading all history.

## 9. Keep examples synthetic

If you share or publish your customized vault, make sure examples are synthetic or sanitized.

Good examples:

- Example SaaS Project
- Local-First Habit Tracker
- Fictional Research Topic
- Demo Workflow

Avoid examples copied from a private vault unless they have been fully sanitized.

## 10. Validate after changes

After taxonomy or template changes, run:

```bash
python3 docs/scripts/privacy_scan.py .
python3 docs/scripts/check_wikilinks.py .
```

Expected:

```text
Privacy scan passed: 0 findings.
Wikilink check passed: 0 broken links.
```

Also check:

```bash
git status --short
```

Review every changed file before committing.

## Safe customization checklist

- [ ] Core folder changes are reflected in `config/taxonomy.yaml`.
- [ ] Agent prompts route by semantic key, not hardcoded paths.
- [ ] New domains have README, template, and example files.
- [ ] Optional packs are enabled only when useful.
- [ ] Examples are synthetic or sanitized.
- [ ] Privacy scan passes.
- [ ] Wikilink check passes.
- [ ] README or setup docs mention any major structural changes.
