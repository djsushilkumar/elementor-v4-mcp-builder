# Elementor V4 + MCP Website Builder Skill

A reusable, progressive-disclosure AI agent skill (`SKILL.md` + references + examples + Python validator) for building **professional, agency-grade Elementor V4 (Atomic Editor) WordPress websites** via **Elementor MCP** (`elementor/*` official abilities, Angie, EMCP, or Respira).

## What's Included

```text
.
├── elementor-v4-mcp-builder.zip        # Ready-to-upload ZIP (Claude.ai, Desktop, ChatGPT, etc.)
└── elementor-v4-mcp-builder/           # Unpacked skill folder
    ├── SKILL.md                        # Main runbook (6 rules + 7-phase build pipeline)
    ├── references/
    │   ├── elementor-v4-architecture.md
    │   ├── elementor-mcp-playbook.md
    │   ├── design-system-and-site-settings.md
    │   ├── visual-design-and-copywriting.md
    │   └── images-media-and-performance.md
    ├── examples/
    │   ├── design-system-blueprint.json
    │   └── page-composition-patterns.md
    └── scripts/
        └── validate_elementor_plan.py  # Zero-dependency WCAG contrast + token + page JSON validator
```

## Quick Install

### Option 1: Upload ZIP (Claude.ai / Claude Desktop / ChatGPT / Skill Uploaders)
Download `elementor-v4-mcp-builder.zip` and upload it directly in your AI tool's **Skills** uploader.

### Option 2: Copy Skill Folder (Antigravity / Claude Code / Cursor / Codex)
Copy `elementor-v4-mcp-builder/` into your agent's `skills/` directory:
- **Antigravity (Workspace)**: `.agents/skills/elementor-v4-mcp-builder/`
- **Antigravity (Global)**: `~/.gemini/skills/elementor-v4-mcp-builder/`
- **Claude Code / Cursor**: `~/.claude/skills/elementor-v4-mcp-builder/` (or workspace `.claude/skills/`)

### Validate Your Client Design System Locally
```bash
python3 elementor-v4-mcp-builder/scripts/validate_elementor_plan.py \
  elementor-v4-mcp-builder/examples/design-system-blueprint.json

# With an optional Elementor page JSON export:
python3 elementor-v4-mcp-builder/scripts/validate_elementor_plan.py \
  my-client-design-system.json --page my-page-export.json
```

## What's New (Production Field Upgrades)
- **Fixed Header + Zero-JS Mobile Hamburger Drawer** (`e-accordion` `<details>`/`<summary>` overlay + `hdr-spacer` pattern) — solves Theme Builder `position: sticky` scroll-away and works with zero JS or WP menu dependency.
- **Elementor 4.4.x Gotchas**: `e-grid` phantom `repeat(2, 1fr)` rows fix, staged Theme Builder CSS leakage warning, stale `local-<id>-frontend-*.css` hash check, `svg_not_allowed` 4× PNG fallback, shared-hosting MCP concurrency rules, and 64-char MCP server key limit.
- **Mobile & Form Polish**: Alternating split-row `@media(--mobile) { order: -1; }`, `e-form-input` `min-height: 46px` override, and `390px` placeholder hygiene.
- **Rebrand & Zero-Custom-Code Audit**: Kit Default Styles re-pointing order (`h1`–`h3`, `p`, `a`, `button`), legacy variable/class pruning, `0` raw hex check, Google Font bloat check, and Agent Ready + `/wp-sitemap.xml` permalink verification.

## Usage Prompt Example
> Use the `elementor-v4-mcp-builder` skill to build a website for **[Client Name]** ([industry], [target audience], [goal]). First inspect the connected Elementor MCP site, verify Site Settings, create and validate the V4 Design System (Variables → Default Styles → Global Classes), prepare media specs/uploads, and build the pages as drafts for review.
