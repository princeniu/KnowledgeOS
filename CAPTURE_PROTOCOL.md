# KnowledgeOS Capture Protocol

## Required first reads

Read this protocol, the [memory rules](MEMORY_RULES.md), [page conventions](KNOWLEDGE_SCHEMA.md) and [taxonomy](config/taxonomy.yaml). Use the [index](INDEX.md) to locate existing pages.

## Manual capture

“Save to KnowledgeOS”, “Capture this into my knowledge base” and “Update project memory” all use this procedure.

1. Apply the memory rules and privacy filter. Discard repeated information. Preserve the source of a new fact or decision.
2. Choose a configured `page_types` entry by meaning. Check its `quality_bar`, then resolve its `path_key` through `taxonomy` and append its optional `path_suffix`.
3. Search the target area and adjacent pages. Classify the evidence using `retrieval_evidence.labels` and apply the corresponding decision under `retrieval_evidence.create_safety`. Inspect uncertain matches before creating a page.
4. Apply the page type's `update_policy`. For a new page, use the template in the resolved directory if present, otherwise the area template. Use the configured `required_sections`. For an existing page, preserve its history, headings used by other notes, and unrelated edits.
5. For a manual capture, record the change in the [daily log](DAILY_LOG.md) as configured by `routing_rules`. Report status, changed paths, classification, summary and next action.

### Optional domains

A listed optional domain is available for use when its owner enables it or explicitly requests that capture. Look up its current path under `optional_domains` and use that pack's README and template. Moving a pack changes its configured path.

### Concurrent edits

Agents can independently prepare changes in different pages. Coordinate one writer for each shared destination, including the day's log. Before applying an edit, read the current file again. Reconcile intervening edits with the owner before replacing any affected passage. Record the updated path after the page write succeeds. On retry, check the page and daily entry first so the same capture is recorded once.

## Source-backed ingest

For articles, papers, videos and documentation, record the source title, URL, author or publisher, date and source type when available. Summarize the source in your own words. Keep provenance in the research area. Apply the manual capture procedure to any durable concept, entity, comparison or query synthesis. Save a full transcript only on explicit request and subject to the memory rules.

## Project memory update

Use the project page type for status and decisions. Rewrite the current judgment when evidence changes and append the dated evidence. Keep relevant problems solved and open questions alongside the required sections.

## Daily log update

The [daily index](DAILY_LOG.md) defines the period path. Use the review template in the configured reviews area. Record a short summary and the changed paths. Note any pattern or open question, or write “None” when appropriate.
