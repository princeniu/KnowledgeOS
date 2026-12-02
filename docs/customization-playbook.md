# Customization Playbook

Use this playbook when adapting KnowledgeOS Starter Vault to your own workflow.

The goal is to customize the system without breaking the maintenance protocol.

## Core principle

> Customize the taxonomy. Preserve the operating loop.

Folder names, optional domains and review cadence can change independently. Keep the [capture procedure](../CAPTURE_PROTOCOL.md#manual-capture) as the entry point for agents.

## 1. Start with the default structure

Do not rename everything on day one.

Use the routes in the [taxonomy](../config/taxonomy.yaml) for a week, then rename the ones that create friction.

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
5. Add a README, template and example page. Link the README from the appropriate section of `INDEX.md`. For a distributable optional pack, include an `agent-routing-rules.md` pointing to the optional-domain section of the capture protocol.
6. Update agent prompts so the agent knows when to use it.

Example:

```yaml
optional_domains:
  client_work: "optional-packs/client-work"
```

## 6. Update agent prompts after structural changes

The [agent prompts](agent-prompts.md) read routes through the capture protocol. After renaming a folder, update its config value and repair incoming links. A new domain may also need guidance about when it applies.

If you add a domain, include when to use it:

```text
Use the client_work domain for active client projects, deliverables, stakeholder notes, and client-specific decisions. Do not mix client work with personal projects unless the note is a reusable workflow.
```

## 7. Preserve privacy boundaries

Review [privacy filtering](../MEMORY_RULES.md#privacy-filter) when introducing new sources or sharing examples.

## 8. Preserve current judgment sections

Follow [the page conventions](../KNOWLEDGE_SCHEMA.md#maintained-judgment-pattern) and the selected type's section list. Preserve the dated evidence behind changes in judgment.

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
