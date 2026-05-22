# Why KnowledgeOS

KnowledgeOS starts from a simple product belief:

> In an AI-heavy workflow, the bottleneck is no longer creating information. The bottleneck is maintaining useful context over time.

AI tools can generate plans, code, summaries, research notes, decisions, and reflections quickly. But without a maintenance layer, that output becomes scattered across chat threads, notes, project folders, screenshots, and half-finished documents. A traditional knowledge base gives you somewhere to store information, but it still asks the human to decide what matters, where it belongs, when it should be merged, and how old notes should change when the truth changes.

KnowledgeOS is designed around a different boundary:

- the human thinks, builds, decides, and gives feedback
- the agent maintains the knowledge layer

## The problem

Most personal knowledge systems fail for practical reasons:

1. **Capture is inconsistent.** Useful context appears during real work, not during scheduled note-taking sessions.
2. **Classification is tiring.** The user has to decide where every note belongs.
3. **Duplication accumulates.** Similar ideas get saved repeatedly across files and tools.
4. **Old notes go stale.** The system remembers what happened but not what is currently true.
5. **Search is not enough.** Finding a past fragment is weaker than retrieving the current judgment.
6. **Maintenance does not compound.** The more the vault grows, the more effort it takes to keep useful.

The result is a familiar pattern: the knowledge base grows, but trust in the knowledge base declines.

## The design shift

KnowledgeOS treats the vault as an operating system, not a folder tree.

The reusable value is not the exact taxonomy. Users should be able to rename folders, add domains, or remove categories. What must remain stable is the maintenance protocol:

1. decide whether something is worth saving
2. remove sensitive or irrelevant details
3. route by semantic category
4. search before writing
5. update existing pages when possible
6. preserve source provenance
7. synthesize daily and weekly patterns
8. audit structure health over time

This is why the starter vault uses `config/taxonomy.yaml`. Agents should route by meaning first, then resolve the target path from configuration.

## Why local-first Markdown

KnowledgeOS intentionally keeps the source layer simple.

Markdown is:

- readable by humans
- editable by agents
- portable across tools
- easy to version with Git
- inspectable without a SaaS account
- compatible with Obsidian, VS Code, terminal tools, and automation scripts

A database, dashboard, vector index, or SaaS layer can be added later. But the first durable layer should be something the user owns and can inspect directly.

## What the agent maintains

A KnowledgeOS agent is not just a writer. It behaves like a maintenance operator for the vault.

It should help maintain:

- project memory
- reusable workflows
- product and research ideas
- source-backed research notes
- daily and weekly reviews
- current judgments
- evidence timelines
- relations between concepts, projects, and decisions
- privacy and safety boundaries
- broken-link and structure health

The goal is not to save everything. The goal is to keep what future work can reuse.

## Current judgment over passive archive

A passive archive answers:

> What did I save?

A maintained knowledge system should answer:

> What is currently true, why do we believe it, and what should happen next?

That is why KnowledgeOS encourages pages to include:

- current synthesis
- evidence timeline
- related links
- next actions
- source references when applicable

This makes the vault more useful to both humans and future AI sessions.

## What this starter vault provides

KnowledgeOS Starter Vault provides a reusable starting point:

- a small core folder system
- optional domain packs
- capture rules
- memory rules
- source-backed knowledge schema
- daily and weekly review templates
- taxonomy configuration
- privacy scanning script
- wikilink checking script
- setup guidance for AI-agent-assisted maintenance

It is intentionally not a finished life-management system. It is a maintainable base layer that users can adapt to their own work.

## What this starter vault avoids

KnowledgeOS does not try to be everything at once.

It is not:

- a Notion clone
- a SaaS dashboard
- a vector database demo
- a content calendar
- a raw transcript archive
- a fixed productivity religion

Those can be separate products or later extensions. The starter vault focuses on the core layer: durable, local, agent-maintained context.

## The success condition

KnowledgeOS is working when the user no longer has to repeatedly explain the same context.

A good vault should help the agent understand:

- what projects exist
- what decisions were made
- what changed recently
- what ideas are still active
- what sources support a claim
- what the latest judgment is
- where the next useful action should happen

The system succeeds when knowledge maintenance becomes part of the workflow instead of another task the user has to manage.
