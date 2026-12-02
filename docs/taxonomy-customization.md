# Taxonomy Customization

KnowledgeOS separates the maintenance system from the user's personal taxonomy.

The default folders are intentionally small and generic. You can rename or extend them as long as the semantic mapping in `config/taxonomy.yaml` stays accurate.

`config/taxonomy.yaml` is now a lightweight schema pack: it defines routes, page types, quality bars, required sections, update policies, retrieval evidence labels, and create-safety states. See `docs/schema-pack-pattern.md` for the agent-facing pattern.

## Core principle

> The agent routes by meaning, not fixed path names.

For example, the agent should think “this is a project memory” and then look up the `projects` path in `config/taxonomy.yaml`.

## Default core taxonomy

Read the current mappings under `taxonomy` in the [configuration](../config/taxonomy.yaml).

## Schema pack-lite

Beyond folder names, `config/taxonomy.yaml` also defines agent-readable maintenance rules:

- `page_types` — semantic note types and their target route.
- `quality_bar` — why a note deserves to exist.
- `required_sections` — sections durable pages should maintain.
- `update_policy` — whether to update, append, rewrite a judgment, or create.
- `retrieval_evidence` and `create_safety` — labels for explainable deduplication and new-page creation.

See `docs/schema-pack-pattern.md` for the full pattern.

## Renaming a folder

If you rename:

```text
05-learning/ -> 05-studies/
```

Update:

```yaml
learning: "05-studies"
```

Update the affected navigation links in `INDEX.md` and in any notes that refer to the old folder. Verify the result using the release checks.

## Adding a new domain

If a topic becomes frequent enough to deserve its own area:

1. Start with the closest existing category.
2. Observe whether the topic repeats over time.
3. Add a new folder only when it reduces friction.
4. Add the new route to `config/taxonomy.yaml`.
5. Follow the [domain setup steps](customization-playbook.md#5-add-a-new-domain-carefully) to register its README and pack guidance.

## Optional packs

Optional packs are templates, not mandatory categories.

Examples:

```yaml
optional_domains:
  career: "optional-packs/career"
  engineering: "optional-packs/engineering"
```

Enable a pack when:

- the domain appears repeatedly
- it has distinct templates or review needs
- mixing it into core folders creates clutter

Do not enable every pack by default.
