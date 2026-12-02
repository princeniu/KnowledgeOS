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

The current paths are listed under `taxonomy` in the [configuration](config/taxonomy.yaml).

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

Give the agent access to this vault and ask it to follow [the capture protocol](CAPTURE_PROTOCOL.md), starting with its required first reads.

## 5. Try a first capture

Send your agent:

```text
Save to KnowledgeOS: For the local-first habit tracker, we decided to record skipped days explicitly so the weekly review can distinguish a missed habit from missing data.
```

Expected behavior:

- classify it as a project or idea
- remove private details if any
- search for existing related notes
- create or update the right Markdown file
- update today's daily log under the daily path in [the daily index](DAILY_LOG.md)
- report the changed path

## 6. Enable optional packs later

Find available domains under `optional_domains` in the config and open their READMEs from the [vault index](INDEX.md#optional-packs). Follow the [optional-domain rule](CAPTURE_PROTOCOL.md#optional-domains) to enable one.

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
