# Maintaining the Starter Vault

## Architecture and state

The shipped product is a collection of editable files. An external agent reads the capture protocol and writes Markdown on the owner's behalf. Opening the vault requires no installation. Git and Obsidian consume the same files.

| Authority | Owns | Consumers |
| --- | --- | --- |
| `MEMORY_RULES.md` | Admissibility, privacy and general note format | Capture protocol, external operator |
| `config/taxonomy.yaml` | Routing, page types, section names, per-type quality and update policies, retrieval labels | Operator, templates and examples |
| `CAPTURE_PROTOCOL.md` | Ordered capture, source ingest and reporting procedure | Setup instructions and prompts |
| `KNOWLEDGE_SCHEMA.md` | Provenance, frontmatter and interpretation of current judgment versus history | Operator and page authors |
| Routed Markdown files | Durable content, dated evidence and current judgment | Editor, operator, reviews |
| Daily and weekly indexes | Navigation to period records | Operator and reader |
| Optional packs | Domain-specific guidance and starter content | Operator after owner enablement |
| `docs/scripts/` | Read-only release diagnostics | Documented CLI commands and contributors |

```mermaid
flowchart LR
    Input --> Agent
    Rules[Memory rules and capture protocol] --> Agent
    Schema[Taxonomy and page conventions] --> Agent
    Agent --> Pages[Routed Markdown pages]
    Agent --> Reviews[Daily and weekly records]
    Pages --> Reviews
    Pages --> Editor[Markdown editor or Obsidian]
    Pages --> Checks[Release checks]
    Schema --> Checks
    Reviews --> Checks
```

The two Python commands share file discovery and root validation through `vault_files.py`. Link resolution belongs to the wikilink checker. Pattern matching and diagnostic categories belong to the privacy scanner. Both commands accept an optional vault root and return 0 on success, 1 for findings and 2 for invalid input or an I/O failure. No check writes notes. The operator owns write authorization and serialization when several agents edit a live vault.

There is no application UI, network API, database, cache, authentication service or retry worker in the starter. The WebP assets illustrate the guide. File permissions and Git access belong to the host. The release diagnostics use stdout for findings and stderr for input errors. Private installations may supply additional runtime components outside this repository.

## Decisions and work queue

| Batch | Evidence and decision | Verification |
| --- | --- | --- |
| File discovery | Both commands implemented the same six exclusions against absolute path components. A vault nested under a directory named build was silently skipped. Share one root-relative, pruned traversal and CLI input boundary. Keep each command's own extensions, matching logic and output. A single combined scanner would couple unrelated policies. | CLI fixtures cover default and explicit roots, typed discovery, exclusions, resolution, output and invalid roots. Independent review identified host-dependent Markdown matching and diagnostic separators on Windows. Tests now use native paths and run under default unittest discovery. |
| Privacy rules | Limit the public identity exemption to the actual public reference. A line-wide exemption hid other identities and unrelated categories. Preserve the diagnostic format and category names. | A mixed-content fixture checks both identity and credential diagnostics alongside allowed project references. |
| Schema and starter content | Keep the YAML editable and the templates directly usable in Markdown. Use the template in the resolved subtype directory when present, otherwise the area template. Concept and entity share the existing research template. Comparison and query each need a different outline. A generator would add a build step for vault authors. | All nine page types resolve to templates with their required sections. Typed examples and index routes are checked against the same YAML. The original content failed 15 checks. |
| Capture and review | Route all operational prompts through the capture protocol. Use the YAML vocabulary directly and resolve the daily and weekly paths from the configured reviews area. Keep a routing file in each optional pack because users copy individual packs; each points to the same consent rule in the vault. The worked example retains concrete default paths. | Every shipped pack references the same protocol heading. The period indexes refer to the configured route. |
| Verification | Preserve the two standalone Python commands and add a contributor-only YAML dependency. CI exercises their actual entry points on Linux and Windows, checks templates and vocabulary, and guards the one-way import graph. No vault-specific package or build step is required for readers. | Run the commands below in a clean checkout. CI runs the privacy gate before any content-reporting step and suppresses its diagnostics in shared logs. |

## Contributor checks

From the root, use Python 3.9 or newer in a development environment outside the vault.

```sh
python -m pip install -r requirements-dev.txt
python -m unittest discover
python docs/scripts/check_wikilinks.py .
python docs/scripts/privacy_scan.py .
```

The CLI and template tests use synthetic files or the shipped starter. After changing route values, repair incoming links and run these checks before shipping.

## Verification record

The initial inventory covered 89 tracked files at `0f4e2e1`, including 79 Markdown files, two Python commands, one YAML schema and five illustration assets. The release checklist, README, quickstart, customization playbook and agent setup guide call the two CLI entry points. The previous schema update introduced typed section lists after the generic templates had shipped.

Independent review covered the complete branch as well as the initial file-discovery change. Regression cases cover failed directory reads, legacy locale decoding, native path matching, public reference boundaries and direct CLI execution without creating bytecode in the vault. The clean-copy exercise changes the reviews path, opens the period indexes and runs the contracts and release commands against the customized vault.

## Retained contracts and open decisions

- Keep the generic inbox and archive templates. They represent staging and retention and have no durable page type in the schema.
- Keep the editable templates inside each optional domain. A pack can be copied independently and its owner may change it without affecting other domains.
- A live capture daemon, distributed write coordinator or owner-specific scheduler would introduce a new runtime and authorization model. The starter supplies an operator procedure. Any such product change requires a separate decision.
