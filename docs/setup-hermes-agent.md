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

Before the agent writes to the vault, give it these files as required context:

```text
MEMORY_RULES.md
CAPTURE_PROTOCOL.md
KNOWLEDGE_SCHEMA.md
config/taxonomy.yaml
INDEX.md
```

The agent should understand:

- what should be saved
- what should not be saved
- how to filter private details
- how to route knowledge by semantic category
- how to avoid duplicate notes
- how to update existing pages
- how to update daily logs

## 5. Use a capture prompt

Example prompt:

```text
Save this to KnowledgeOS if it has long-term value.

Before writing:
1. Read MEMORY_RULES.md, CAPTURE_PROTOCOL.md, KNOWLEDGE_SCHEMA.md, config/taxonomy.yaml, and INDEX.md.
2. Decide whether this is worth saving.
3. Remove private or sensitive details.
4. Search for related existing notes.
5. Update an existing page if possible.
6. Create a new page only if needed.
7. Update today's daily log.
8. Report what changed.

Content:
[PASTE CONTENT HERE]
```

## 6. Use a project-memory prompt

Example prompt:

```text
Update the relevant project memory in KnowledgeOS.

Use the taxonomy config to find the projects folder.
Search for an existing project file first.
Update current status, decisions, timeline, open questions, or next actions as appropriate.
Do not create duplicates.
Update today's daily log after writing.

Project update:
[PASTE UPDATE HERE]
```

## 7. Use a weekly synthesis prompt

Example prompt:

```text
Create a weekly KnowledgeOS review.

Read the recent daily logs, active project files, and relevant workflow/research notes.
Synthesize:
- important changes
- decisions made
- repeated patterns
- stale or conflicting notes
- project next actions
- maintenance issues

Do not dump raw logs.
Write the weekly review under the reviews path from config/taxonomy.yaml.
Update the weekly review index if present.
```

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
