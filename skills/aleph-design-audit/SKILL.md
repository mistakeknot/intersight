---
name: aleph-design-audit
description: Automated UI/UX design system analyzer — extracts W3C DTCG tokens, component inventory, and layout analysis from any URL; supersedes intersight:analyze (design-analyze).
user_invocable: true
argument-hint: "<URL> [--depth tokens|standard|full] [--format json|markdown|tokens-only] [--fresh] [--pages /path1,/path2]"
allowed-tools: ["Bash", "Read", "Write", "mcp__playwright*"]
---

# Aleph Design Audit — W3C DTCG Token & Layout Analyzer

Analyze a live website and extract its design system as W3C DTCG tokens, component inventory, and layout structure.

## Resource Resolution & Browser Discovery

- Resolve `${CLAUDE_PLUGIN_ROOT}` (in Codex, resolve this `SKILL.md` symlink and set `INTERSIGHT_ROOT` two directories above the skill directory). Keep the target project as CWD.
- Discover available browser automation tools (Playwright MCP `browser_evaluate` or host preview browser) before extracting. If extraction capabilities are missing, report the phase gap honestly — never invent design tokens or silently install browser integrations.

## Arguments

- **`URL`** (required, positional): must start with `http://` or `https://` (ask if omitted; prepend `https://` with warning if scheme missing).
- **`--depth`** (`tokens` | `standard` [default] | `full`): controls extraction breadth (DTCG tokens only → + components/layout → + multi-state/accessibility).
- **`--format`** (`json` [default] | `markdown` | `tokens-only`): output format.
- **`--fresh`**: bypass any local output reuse and run full live extraction.
- **`--pages`**: comma-separated relative paths (e.g., `/,/dashboard,/settings`).

## Phased Execution Protocol

Load [references/extraction-protocol.md](references/extraction-protocol.md) for the exact JavaScript extraction snippets, DTCG schema mapping, confidence scoring, and output formatting across phases:
1. **Preflight:** Validate URL, verify browser & optional `dembrandt` availability, initialize `phases_completed` and `warnings`.
2. **Token Extraction:** Extract colors, typography, spacing, radii, shadows, and breakpoints via live computed styles (`scripts/extraction/`).
3. **Component & Layout Analysis (`standard` / `full`):** Inventory recurring UI primitives, navigation patterns, grid/flex layout structure, and responsive behavior across requested `--pages`.
4. **Emit & Report:** Write W3C DTCG JSON / Markdown output with explicit phase coverage and warnings (zero fabricated tokens).

## Legacy Compatibility

Supersedes `intersight:analyze` (`design-analyze`). For UI polish on local repos, pair with `clavain:ui-polish` and `Cujgel`.
