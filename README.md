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

## Core Capabilities
- **V4 Design System First**: Variables → Default Styles → Global Classes (`reorder-classes` priority: specific modifiers earlier, base classes later) → Pages/Templates.
- **Native Atomic Composition**: Reusable patterns for fixed headers, zero-JS mobile drawers (`e-accordion`), split editorial heroes, responsive `e-grid` layouts, lists, FAQs, Atomic Forms (`e-form`), and footers.
- **Elementor 4.4+ & MCP Safety**: Streamable HTTP `2025-11-25` support, `get-page-structure` pagination, staged Theme Builder edits, duplicate-draft safety checks, and `Agent Ready` launch checks.
- **Design & Responsive QA**: Anti-template visual planning, WCAG AA contrast validation, image ratio/alt text standards, zero-interaction first-paint check, and Core Web Vitals targets.

## Copy-Paste Starter Prompts (Any AI Agent)

### 1. Build a Complete Website (Design System → All Pages)
> Use the `elementor-v4-mcp-builder` skill to build a complete Elementor V4 website for **[Client Name]** ([industry], [city/language], [target audience], [primary goal: quote / booking / call / purchase]). First inspect the connected Elementor MCP site and Site Settings, create and validate the Design System (Variables → Default Styles → Global Classes ordered modifier→base), build the Header, Footer, Home, core inner pages, and Legal/Thank-You drafts, wire all links, run responsive QA, and pause for my approval before publishing.

### 2. Design System Only
> Use the `elementor-v4-mcp-builder` skill to set up a clean Elementor V4 Design System for **[Brand Name]** ([colors / personality / fonts]). Validate WCAG contrast and class ordering locally with `validate_elementor_plan.py` before updating Variables, Default Styles, and Global Classes.

### 3. Redesign / Upgrade an Existing Site
> Use the `elementor-v4-mcp-builder` skill to audit and redesign **[Site URL / existing pages]** in Elementor V4 without touching live pages directly. Keep changes in drafts, reuse brand assets, preserve existing URLs/SEO structure, and show preview links before publishing.
