# Setup With an AI Agent

KnowledgeOS works best when an AI agent treats the vault as a maintained system, not as a folder of passive notes.

This guide explains the minimum setup for using the starter vault with Hermes Agent or another file-capable AI agent.

## 1. Clone or copy the vault

```bash
git clone <your-knowledgeos-repo-url> KnowledgeOS
cd KnowledgeOS
```

If you are using this as a GitHub template, create your own repository from the template first, then clone your copy.

## 2. Open the vault in your editor

Recommended options:

- Obsidian for browsing, graph view, backlinks, and manual editing
- VS Code for direct Markdown editing
- Terminal tools for validation and Git history
- Hermes Agent or another AI agent for maintenance operations

Markdown remains the source of truth. Other tools are views or operators on top of it.

## 3. Customize the taxonomy

Open:

```text
config/taxonomy.yaml
```

Update paths only if the default folders do not match your workflow.

The important rule:

> The agent should route by semantic category first, then look up the folder path in `config/taxonomy.yaml`.

Do not hardcode folder paths into prompts if you plan to rename categories later.

## 4. Give the agent operating context

Start with the vault's [capture protocol](../CAPTURE_PROTOCOL.md). It lists the operating files and the write procedure. Use the [capture prompt](agent-prompts.md#capture) for a first save.

## 5. Use a capture prompt

Give the agent a synthetic project decision and check the reported changed paths against the page and its daily entry.

## 6. Use a project-memory prompt

The [project update prompt](agent-prompts.md#project-update) targets an existing project. Inspect its current judgment and dated evidence after the update.

## 7. Use a weekly synthesis prompt

Use the [weekly review prompt](agent-prompts.md#weekly-review) once several daily records exist.

## 8. Validate the vault

Run these checks before sharing, publishing, or making large changes:

```bash
python3 docs/scripts/privacy_scan.py .
python3 docs/scripts/check_wikilinks.py .
```

Expected output:

```text
Privacy scan passed: 0 findings.
Wikilink check passed: 0 broken links.
```

## 9. Commit changes

Use Git to preserve the evolution of the vault:

```bash
git status --short
git add .
git commit -m "Update KnowledgeOS vault"
git push
```

Do not commit secrets, private credentials, local environment files, or raw personal exports.

## 10. Operating rule for agents

A good KnowledgeOS agent should be conservative about saving and aggressive about maintaining clarity.

It should prefer:

- updating over duplicating
- synthesis over dumping
- current judgment over archive
- privacy over completeness
- local ownership over platform lock-in
- explicit reports over silent changes
