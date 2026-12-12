# Xscriptor Skills

Knowledge layer for [OpenCode](https://opencode.ai) and [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview): full-stack project skills, content systems, and senior reference packs.

## Contents

| Directory | Contents | Items | How it is consumed |
|---|---|---|---|
| `web-fullstack/` | Full-stack web project skills by archetype: `portfolio/xscriptor`, `devtools/devx`, `platform/samurai`, `design/xglassmorphism` | 4 | Loaded on demand by the native `skill` tool |
| `content/` | Content systems: `linkedin` (post copies, hashtags, cadence, image generator) plus the writing suite (`writing-craft`, `scientific-writing`, `technical-writing`, `literary-writing`) and the documentation suite (`documentation-levels`, `code-to-docs`, `plain-prose`) | 8 | Loaded on demand by the native `skill` tool |
| `senior/` | Exhaustive per-domain reference packs (language, platform, practice) | 28 | Loaded on demand by agents or the orchestrator; optional via a stable port |

```
skills/
  web-fullstack/
    portfolio/xscriptor/     SKILL.md + references/
    devtools/devx/           SKILL.md + README.md + references/
    platform/samurai/        SKILL.md + references/
    design/xglassmorphism/   SKILL.md + README.md + references/
  content/
    linkedin/                SKILL.md + README.md + references/ + scripts/
    writing-craft/           SKILL.md + references/   (shared prose craft)
    scientific-writing/      SKILL.md + references/   (papers and peer review)
    technical-writing/       SKILL.md + references/   (product and developer docs)
    literary-writing/        SKILL.md + references/   (fiction and creative nonfiction)
    documentation-levels/    SKILL.md + references/   (L0-L4 levels, coverage, governance)
    code-to-docs/            SKILL.md + references/   (extraction, evidence, drift control)
    plain-prose/             SKILL.md + references/   (prosaic register, anti-poetic, anti-normalized)
  senior/
    <pack>/                  SKILL.md + references/   (28 packs)
    README.md                contract, port spec, registry
```

## Content Writing and Documentation Suite

Seven skills share one contract for document work:

| Skill | Scope | Typical consumers |
|---|---|---|
| `writing-craft` | Synthesis ladder, voice and rhythm, anti-generic prose, revision, evidence and language ethics | All writing agents |
| `scientific-writing` | IMRaD and variants, abstracts, statistics reporting, citations and venues, peer review and revision | `scientific-writer`, `scientific-reviewer`, `scientific-researcher` |
| `technical-writing` | Diataxis, READMEs, procedures, reference, style, runbooks, docs-as-code, maintenance | `technical-writer`, `technical-docs-reviewer`, `docs-writer`, `markdown-architect` |
| `literary-writing` | Voice and POV, scene and structure, dialogue and subtext, prose rhythm, revision and line editing | `literary-writer`, `literary-editor`, `content-editor` |
| `documentation-levels` | L0-L4 ladder, coverage matrices, authoring per level, promotion and demotion, ownership and freshness | `documentation-architect`, `code-docs-extractor`, `technical-writer` |
| `code-to-docs` | Code reading strategy, evidence grades and anchors, contract extraction, architecture and rationale, docs-as-code drift checks | `code-docs-extractor`, `documentation-architect`, `technical-writer` |
| `plain-prose` | Prosaic register, anti-poetic rules, anti-normalized patterns, rhythm and precision, rewriting protocol | `plain-prose-writer`, all writing agents |

The suite defaults to a compact, plain-language answer, expands to full depth when the task or the user asks for it, writes in the user's language, and forbids emojis and generic model prose. Every skill is optional: agents degrade gracefully and state the degraded mode when a pack is not installed.

## Senior Reference Packs

Every pack under `senior/` is a standard skill that exposes a stable, optional port:

- **Port declared in frontmatter** — `metadata` carries `port`, `port-version`, `kind`, `domain`, `consumers`, `optional`, `entrypoint`, and `stability`.
- **Three load modes** — installed agent (`skill({ name: "<pack>" })`), orchestrator (reads `SKILL.md` and only the references the task needs), and degraded mode when the pack is not installed.
- **Single source of truth** — the contract, authoring rules, and registry live in [`senior/README.md`](./senior/README.md).

Consumers are listed per pack in the registry; packs never assume they are installed.

## Installation

The installer, the agent registry, and the npm packages live in the companion repos:

- [xscriptor-ai/scripts](https://github.com/xscriptor-ai/scripts) — `install-agents.sh` for OpenCode (agents, skills, commands)
- [xscriptor-ai/packages](https://github.com/xscriptor-ai/packages) — `npx @xscriptor/ai-agents` (OpenCode and Claude Code)
- [xscriptor-ai/agents](https://github.com/xscriptor-ai/agents) — agent definitions and Claude Code mirror

## Related

- [xscriptor-ai/agents](https://github.com/xscriptor-ai/agents) — specialized and senior agents
- [xscriptor-ai/environments](https://github.com/xscriptor-ai/environments) — per-desktop environment packs
- [xscriptor-ai/research](https://github.com/xscriptor-ai/research) — research space for AI mechanisms

## License

- Code (scripts and tooling): [GPL-3.0-or-later](LICENSE)
- Documentation and content (skills, references): [CC BY-SA 4.0](LICENSE-CONTENT)

Reuse and redistribution are welcome under those terms. Attribution is
required; see [NOTICE](NOTICE) for the preferred credit and the
attribution-preservation term for code (GPL-3.0 §7(b)).
