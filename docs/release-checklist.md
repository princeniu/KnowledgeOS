# Release Checklist

Use this checklist before sharing KnowledgeOS Starter Vault with another person or making the repository public.

## 1. Repository state

- [ ] Repository has a clean working tree.
- [ ] Default branch is `main`.
- [ ] README explains the system clearly for a new user.
- [ ] Quickstart can be followed without private context.
- [ ] Setup guide explains how to use the vault with an AI agent.
- [ ] Repository description and topics are set.
- [ ] Template repository mode is enabled only after final review.
- [ ] Visibility is changed to public only after explicit owner approval.

## 2. Privacy scan

Run from the repository root:

```bash
python3 docs/scripts/privacy_scan.py .
```

Expected output:

```text
Privacy scan passed: 0 findings.
```

Check manually for:

- [ ] personal names or aliases
- [ ] private email addresses
- [ ] local absolute paths
- [ ] private repository URLs
- [ ] Telegram, Discord, VPS, or server identifiers
- [ ] API keys, tokens, passwords, credentials, or env values
- [ ] private project details copied from a real vault
- [ ] psychological, financial, career, or trading details from a real user

## 3. Wikilink check

Run from the repository root:

```bash
python3 docs/scripts/check_wikilinks.py .
```

Expected output:

```text
Wikilink check passed: 0 broken links.
```

Check manually for:

- [ ] no broken wikilinks
- [ ] no relative wikilinks that depend on one user's folder layout
- [ ] index files use clear paths when needed
- [ ] example pages link only to starter-safe pages

## 4. Taxonomy portability

- [ ] Core folders are generic and small.
- [ ] Optional packs are clearly optional.
- [ ] User-specific domains are not forced into the default structure.
- [ ] `config/taxonomy.yaml` maps semantic categories to paths.
- [ ] Agent prompts tell agents to route by taxonomy config, not hardcoded paths.
- [ ] Folder renaming instructions are documented.

## 5. Template usefulness

A new user should understand:

- [ ] what KnowledgeOS is
- [ ] who it is for
- [ ] what problem it solves
- [ ] what is included
- [ ] what is intentionally not included
- [ ] how to customize the taxonomy
- [ ] how to capture a new note
- [ ] how daily and weekly reviews work
- [ ] how privacy filtering works
- [ ] how to run safety checks

## 6. Example quality

- [ ] Examples are synthetic.
- [ ] Examples show realistic workflows.
- [ ] Examples do not mention the original creator's private projects.
- [ ] Examples demonstrate update/maintenance behavior, not just static notes.
- [ ] Example names, companies, sources, and paths are fictional or generic.

## 7. Agent setup

- [ ] Setup guide lists the files an agent should read first.
- [ ] Capture protocol is actionable.
- [ ] Memory rules are clear about what not to save.
- [ ] Agent behavior includes deduplication before writing.
- [ ] Agent behavior includes daily log updates after manual saves.
- [ ] Agent behavior includes reporting what changed.

## 8. Public positioning

Before public release, confirm the positioning:

- [ ] KnowledgeOS is framed as an agent-maintained knowledge system.
- [ ] It is not framed as a generic Obsidian template.
- [ ] It is not framed as a SaaS product unless that product exists.
- [ ] It is not framed as a RAG/vector database demo.
- [ ] It emphasizes local-first ownership, Markdown portability, privacy, and maintenance.

Suggested one-line description:

> A local-first Markdown knowledge system designed to be maintained by an AI agent.

## 9. Final commands

For changes to the starter itself, run the [contributor contract tests](architecture.md#contributor-checks) as well.

Run:

```bash
git status --short
python3 docs/scripts/privacy_scan.py .
python3 docs/scripts/check_wikilinks.py .
```

Only proceed if:

```text
Privacy scan passed: 0 findings.
Wikilink check passed: 0 broken links.
```

## 10. Release note draft

For the first public release:

```md
# KnowledgeOS Starter Vault v0.1

KnowledgeOS Starter Vault is a local-first Markdown system for agent-maintained personal knowledge.

It includes:

- core folder structure
- optional domain packs
- capture protocol
- memory rules
- source-backed knowledge schema
- taxonomy configuration
- daily and weekly review templates
- privacy scan script
- wikilink check script
- AI-agent setup guidance

This release focuses on the maintenance protocol, not a fixed personal taxonomy.
```
