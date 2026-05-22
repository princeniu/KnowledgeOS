# Public Positioning Draft

This draft defines how to present KnowledgeOS Starter Vault publicly without reducing it to a generic note-taking template.

## Positioning decision

KnowledgeOS should be positioned as:

> A local-first personal knowledge system designed to be maintained by AI agents.

The public entry point is personal knowledge management. The differentiation is AI workflow infrastructure.

This means:

- It should be legible to people who understand Obsidian, Markdown, second brains, and personal knowledge systems.
- It should not compete as another static vault template.
- Its unique value is the maintenance protocol: capture rules, privacy filtering, taxonomy routing, deduplication, source provenance, daily/weekly synthesis, and audit loops.

## Primary audience

KnowledgeOS is for AI-heavy knowledge workers who already feel their context getting scattered across chats, notes, projects, and tools.

Good-fit users:

- people who use AI tools daily
- Obsidian or Markdown users
- solo builders, researchers, students, designers, engineers, consultants, or operators
- people running multiple projects, learning tracks, research threads, or product ideas
- people who want long-term ownership of their knowledge instead of another hosted SaaS silo

Not the first target:

- casual note-taking users
- people who want a polished hosted app
- teams needing enterprise collaboration features
- users who do not want to configure an AI agent or local Markdown workflow

## Core message

Most personal knowledge systems fail because humans have to maintain them manually.

KnowledgeOS uses Markdown, taxonomy rules, capture protocols, and review loops so an AI agent can classify, deduplicate, summarize, and synthesize knowledge over time.

You keep ownership of your files. The agent handles the maintenance work.

## GitHub README hero draft

```md
# KnowledgeOS Starter Vault

A local-first personal knowledge system designed to be maintained by AI agents.

Most knowledge bases fail because humans have to maintain them manually. KnowledgeOS gives AI-heavy users a Markdown-native system where agents can capture useful context, filter private details, route notes by taxonomy, deduplicate repeated ideas, and synthesize current judgment over time.

This is not a generic Obsidian template. It is a starter kit for building an agent-maintained knowledge workflow around files you own.

## What makes it different

- **Agent-maintained, not user-maintained** — the system is designed for agents to classify, merge, update, and review knowledge.
- **Local-first Markdown** — your files remain portable, inspectable, and usable with Obsidian, VS Code, Git, or any agent that can read files.
- **Bring your own taxonomy** — folder names are configurable through `config/taxonomy.yaml`; the reusable asset is the maintenance protocol.
- **Save less, maintain better** — capture rules filter for durable context instead of turning your vault into a transcript dump.
- **Review loops included** — daily capture, weekly synthesis, and maintenance audits keep the system alive as it grows.
```

## Portfolio bridge copy

### English

```text
After building KnowledgeOS as a live personal system, I extracted the reusable layer into KnowledgeOS Starter Vault: a privacy-safe, configurable template for people who want their own agent-maintained knowledge system.

The starter vault does not copy my private taxonomy or personal notes. Instead, it packages the transferable infrastructure: capture protocol, memory rules, source-backed knowledge schema, taxonomy configuration, daily and weekly review templates, optional domain packs, privacy scanning, and wikilink validation.

This turns the project from a private productivity system into a reusable design artifact: a way to explore how personal knowledge management changes when AI agents become responsible for maintenance, not just generation.
```

### Chinese

```text
在 KnowledgeOS 作为我的个人系统稳定运行后，我把其中可复用的一层抽离成了 KnowledgeOS Starter Vault：一个隐私安全、可配置的模板，面向想搭建 agent 维护型个人知识系统的人。

Starter Vault 不复制我的私人分类或个人笔记，而是封装可迁移的基础设施：采集协议、记忆规则、有源知识结构、taxonomy 配置、每日与每周复盘模板、可选领域包、隐私扫描和 wikilink 检查。

这让 KnowledgeOS 不只是一个私人效率系统，也变成了一个可复用的设计产物：它探索的是，当 AI agent 不只负责生成内容，而开始负责长期维护知识时，个人知识管理会如何变化。
```

## Launch post draft

### English short post

```text
I open-sourced KnowledgeOS Starter Vault.

It is a local-first personal knowledge system designed to be maintained by AI agents.

Most knowledge bases fail because humans have to maintain them manually. We capture notes, chats, research, project updates, and decisions, but the structure decays over time.

KnowledgeOS takes a different approach:

- Markdown remains the source of truth
- taxonomy is configurable
- agents decide what is worth saving
- private details are filtered before writing
- repeated ideas are deduplicated
- daily and weekly reviews synthesize scattered updates into current judgment
- audits keep the vault from drifting

This is not meant to be another Obsidian template. It is a starter kit for agent-maintained knowledge workflows.

If you use AI tools heavily and keep losing useful context across chats, projects, and notes, this is the problem KnowledgeOS is designed for.

Repo: [link]
```

### Chinese short post

```text
我开源了 KnowledgeOS Starter Vault。

它是一个本地优先、由 AI agent 维护的个人知识系统。

大多数知识库失败，不是因为不能存，而是因为没人长期维护。我们会记录笔记、AI 对话、研究、项目更新和决策，但结构会随着时间慢慢失效。

KnowledgeOS 的思路是：

- Markdown 作为真相来源
- taxonomy 可配置
- agent 判断什么值得保存
- 写入前过滤隐私信息
- 重复想法先去重
- 每日和每周复盘把零散更新综合成当前判断
- 审计机制防止知识库漂移

它不是另一个 Obsidian 模板，而是一个 agent-maintained knowledge workflow 的 starter kit。

如果你高频使用 AI 工具，并且经常发现有用上下文散落在聊天、项目和笔记里，KnowledgeOS 就是在解决这个问题。

Repo: [link]
```

## Soft commercial CTA

Use a light CTA. Do not make the first public release feel like a sales page.

### English

```text
If you are building your own AI-maintained knowledge system and want help adapting this workflow to your tools, taxonomy, and review habits, feel free to reach out.
```

### Chinese

```text
如果你也在搭建由 AI 维护的个人知识系统，并希望基于自己的工具、分类和复盘习惯做定制，可以联系我。
```

## Future monetization boundary

Keep the core starter vault open.

Potential paid layers later:

- advanced setup guide
- agent prompt pack
- domain-specific packs
- personal setup service
- vault migration and audit
- workflow automation setup
- workshop or cohort

Do not start with SaaS unless repeated external demand shows that setup friction, hosted execution, or dashboard visibility are the real bottlenecks.

## Public release stance

First release stance:

> Public learning artifact, not finished commercial product.

This keeps the commitment low while making the system discoverable, credible, and reusable.
