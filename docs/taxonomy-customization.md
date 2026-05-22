# Taxonomy Customization

KnowledgeOS separates the maintenance system from the user's personal taxonomy.

The default folders are intentionally small and generic. You can rename or extend them as long as the semantic mapping in `config/taxonomy.yaml` stays accurate.

## Core principle

> The agent routes by meaning, not fixed path names.

For example, the agent should think “this is a project memory” and then look up the `projects` path in `config/taxonomy.yaml`.

## Default core taxonomy

```yaml
taxonomy:
  inbox: "00-inbox"
  projects: "02-projects"
  workflows: "03-workflows"
  ideas: "04-ideas"
  learning: "05-learning"
  research: "06-research"
  reviews: "90-reviews"
  archive: "99-archive"
```

## Renaming a folder

If you rename:

```text
05-learning/ -> 05-studies/
```

Update:

```yaml
learning: "05-studies"
```

## Adding a new domain

If a topic becomes frequent enough to deserve its own area:

1. Start with the closest existing category.
2. Observe whether the topic repeats over time.
3. Add a new folder only when it reduces friction.
4. Add the new route to `config/taxonomy.yaml`.
5. Update agent prompts so the agent knows when to use it.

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
