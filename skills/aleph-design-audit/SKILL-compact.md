---
name: aleph-design-audit
description: W3C DTCG design-token, component, and layout extractor from any URL; supersedes intersight:analyze.
---

# Aleph Design Audit (Compact)

Args: `<URL> [--depth tokens|standard|full] [--format json|markdown|tokens-only] [--fresh] [--pages /a,/b]`.

1. Resolve plugin root (`${CLAUDE_PLUGIN_ROOT}` or 2 dirs above resolved `SKILL.md` symlink) and check available browser tools (Playwright MCP / host browser). Never invent tokens or silently install browser packages if unavailable.
2. Follow [references/extraction-protocol.md](references/extraction-protocol.md) for live computed-style extraction (`scripts/extraction/`), DTCG token formatting, component/layout inventory, and explicit phase-coverage reporting.

Supersedes `intersight:analyze` (`design-analyze`).
