# Quickstart

This guide gets you from an empty Starter Vault to your first agent-maintained note.

## 1. Choose your vault path

Place this folder wherever you want your long-term Markdown knowledge base to live.

Example:

```text
/path/to/KnowledgeOS-Starter-Vault
```

Open it in Obsidian, VS Code, or any Markdown editor.

## 2. Review the taxonomy

Open:

```text
config/taxonomy.yaml
```

The agent should route by semantic keys like `projects`, `workflows`, `ideas`, and `research`, not by hardcoded folder assumptions.

Default mappings:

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

## 3. Customize only if needed

If you like the default folders, do nothing.

If you prefer a different taxonomy, rename folders and update `config/taxonomy.yaml`.

Example:

```yaml
learning: "05-studies"
ideas: "04-opportunities"
```

The key rule: **change folder names in config, not in agent prompts only.**

## 4. Give your agent the operating context

Before asking the agent to save anything, tell it to read:

```text
MEMORY_RULES.md
CAPTURE_PROTOCOL.md
KNOWLEDGE_SCHEMA.md
config/taxonomy.yaml
```

Useful starter prompt:

```text
Use this folder as my KnowledgeOS vault. Before writing, read MEMORY_RULES.md, CAPTURE_PROTOCOL.md, KNOWLEDGE_SCHEMA.md, and config/taxonomy.yaml. Route notes by semantic key, deduplicate before writing, filter private information, and update the daily log after manual captures.
```

## 5. Try a first capture

Send your agent:

```text
Save to KnowledgeOS: I started a small project to test a local-first habit tracker. The key decision is to keep data in plain Markdown before building any app UI.
```

Expected behavior:

- classify it as a project or idea
- remove private details if any
- search for existing related notes
- create or update the right Markdown file
- update today's daily log under `90-reviews/daily/`
- report the changed path

## 6. Enable optional packs later

Optional packs are not active by default. Use them only when they match your life/work domain:

- `optional-packs/career/`
- `optional-packs/self-reflection/`
- `optional-packs/design-ux-hfe/`
- `optional-packs/trading-investing/`
- `optional-packs/startup-builder/`
- `optional-packs/content-creator/`
- `optional-packs/engineering/`
- `optional-packs/research-academic/`

Two ways to use a pack:

1. Keep it under `optional-packs/` and route to it via `config/taxonomy.yaml`.
2. Copy it into the root if it becomes a major area of your system.

## 7. Run validation

Before sharing or publishing the vault, run:

```bash
python3 docs/scripts/privacy_scan.py .
python3 docs/scripts/check_wikilinks.py .
```

Expected:

```text
Privacy scan passed: 0 findings.
Wikilink check passed: 0 broken links.
```

## 8. What to do next

After your first capture:

1. Save one real project decision.
2. Save one reusable workflow.
3. Save one learning or research note.
4. Ask your agent for a weekly synthesis after a few daily logs exist.

Do not automate everything immediately. First verify the capture quality.
