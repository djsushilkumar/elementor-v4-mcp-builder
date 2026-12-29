---
name: elementor-v4-mcp-builder
description: >-
  Build, redesign, and launch professional, agency-grade WordPress websites using
  Elementor V4 (Atomic Editor) connected via Elementor MCP (official elementor/*
  abilities, Angie, EMCP, or Respira). Use this skill whenever the user asks to
  create, design, or update an Elementor V4 website, landing page, header/footer,
  Theme Builder template, design system (Variables, Global Classes, Default Styles,
  Site Settings), or connect an AI agent to WordPress/Elementor through MCP.
---

# Elementor V4 + MCP Website Builder

Build **100% native, editable, client-ready Elementor V4 (Atomic) websites** via MCP — with a clean design system, proper Site Settings, cohesive imagery, strong conversion copy, WCAG accessibility, and responsive QA across Desktop, Tablet, and Mobile.

## Non-Negotiable Rules

1. **Discover before writing**: Always run read-only MCP discovery (`list-posts`, `list-site-parts`, `list-widget-schemas`, `global-variables-resource`, `global-classes-resource`, `get-default-styles`, `list-components`, `list-assets`, `style-best-practices`) before changing anything.
2. **Design System first, pages second**: Never scatter inline hex colors or random font sizes. Always create in strict order: **Site Settings → Variables → Default Styles → Global Classes → Pages/Templates**.
3. **Native V4 Atomic Elements only (no HTML blobs)**: Build with `e-div-block`, `e-flexbox`, `e-grid`, `e-heading`, `e-paragraph`, `e-button`, `e-image`, `e-svg`, `e-list` (4.4+), `e-accordion`, `e-tabs`, `e-form` (Pro), and `e-collection-loop` (Pro). Never dump raw HTML/CSS into an HTML widget when native elements exist.
4. **Draft-first & human approval**: Save every new page/template as a **draft**. Never call `publish-document` or overwrite a live client homepage without explicit user approval. Remember: **Global Classes, Variables, and Default Styles mutate the active Kit live** — back up or record prior values before modifying an existing client site.
5. **No generic AI templates or fabricated claims**: Design distinctively for the client's specific industry. Avoid cliché palettes/layouts and never invent fake stats, awards, or lorem ipsum. Flag missing client facts clearly.
6. **Protect secrets & respect conflicts**: Never expose Application Passwords. If Elementor flags a simultaneous human editing conflict, STOP, re-read `get-page-structure`, and reconcile cleanly.

## Progressive Disclosure References

Load **only** the reference you need for the current phase:

| Phase / Topic | Reference File |
| :--- | :--- |
| V4 Atomic Elements, JSON `$$type` schema, styling priority, breakpoints, 4.4 Agent Ready | [elementor-v4-architecture.md](./references/elementor-v4-architecture.md) |
| Official Elementor MCP abilities, setup, call order, Angie/EMCP/Respira adapters, troubleshooting | [elementor-mcp-playbook.md](./references/elementor-mcp-playbook.md) |
| WordPress + Elementor Site Settings, Variable tokens, Default Styles, Class taxonomy, V3↔V4 sync, RTL, Client Brief | [design-system-and-site-settings.md](./references/design-system-and-site-settings.md) |
| Anti-slop UI/UX standards, 2-pass design plan, typography pairings, section cadence, copywriting | [visual-design-and-copywriting.md](./references/visual-design-and-copywriting.md) |
| Image sourcing/uploads, aspect ratios, dark overlays, SVG icon hygiene, alt text, Core Web Vitals & Agent Ready QA | [images-media-and-performance.md](./references/images-media-and-performance.md) |
| Starter Design System JSON token template | [design-system-blueprint.json](./examples/design-system-blueprint.json) |
| Reusable Atomic page section trees (Header, Hero, Grid, List, FAQ, Form, CTA, Footer) | [page-composition-patterns.md](./examples/page-composition-patterns.md) |
| Pre-build WCAG contrast, token & page JSON validator | [validate_elementor_plan.py](./scripts/validate_elementor_plan.py) |

---

## End-to-End Build Workflow (7 Phases)

### Phase 1: Client Brief & Environment Audit
1. Gather the essentials (ask briefly only for missing critical items): client name, industry, target audience, primary conversion goal, pages needed, existing brand assets (logo/colors/fonts/photos), language/LTR vs RTL, and staging vs live site.
2. Verify MCP connectivity and inspect the live WordPress environment using read-only tools:
   - Check Elementor version (`4.3+` required; `4.4.3+` recommended), Pro availability, Atomic Editor enabled, active theme (prefer Hello Elementor), existing plugins (Angie / SEO / Woo / ACF).
   - Detect which MCP prefix is active (`elementor/*`, `emcp-tools/*`, `respira_*`, or `aafm-bridge-elementor-*`) and read [elementor-mcp-playbook.md](./references/elementor-mcp-playbook.md) for the exact tool mapping.
   - Inventory existing pages, Theme Builder parts, Media Library assets, Global Variables, Global Classes, Default Styles, and Components.
3. If the site uses **classic V3 pages**, do NOT bulk-convert them — confirm hybrid strategy with the user.

### Phase 2: Two-Pass Visual Design Plan & Site Settings
1. Read [visual-design-and-copywriting.md](./references/visual-design-and-copywriting.md) and draft a compact, client-specific plan:
   - **Palette** (4–6 named brand colors + neutrals; check WCAG AA ≥ 4.5:1 text contrast)
   - **Typography** (1–2 deliberate Google/custom font families + fluid type scale)
   - **Layout concept** (section rhythm, alternating surfaces, 1 memorable focal point)
   - **Brief critique**: revise anything that feels like a generic AI default.
2. Run the Site Settings checklist from [design-system-and-site-settings.md](./references/design-system-and-site-settings.md):
   - Confirm WP Site Title, Tagline, Permalinks (`/%postname%/`), Reading Settings, and staging `noindex`.
   - Confirm Elementor **Disable Default Colors & Fonts** are ON, Atomic Editor is ON, Inline Font Icons & Element Caching are ON.
   - Confirm Kit **Site Identity** (logo, favicon), **Layout** (`1200–1280px` content width, breakpoints `>1024 / 1024 / 767`, default page layout Full Width).

### Phase 3: Create & Validate the V4 Design System
1. Adapt [design-system-blueprint.json](./examples/design-system-blueprint.json) to the client's palette, fonts, spacing, radii, and classes.
2. Validate tokens & WCAG contrast locally before mutating the site:
   ```bash
   python3 scripts/validate_elementor_plan.py <client-design-system.json>
   ```
   Fix all `[ERROR]` items before proceeding.
3. Push to Elementor in **exact dependency order**:
   1. Read `manage-global-variable-guide` to confirm exact payload shape for the installed version.
   2. Create **Variables** (`manage-global-variable`) — Colors, Fonts, and Sizes (if supported on client's plan).
   3. Set **Default Styles** (`manage-default-styles`) — `div` (`padding: 0`), `p`, `h1`–`h6`, `a`, `img`, `button`, `input`.
   4. Create **Global Classes** (`manage-classes`) referencing Variable IDs — base classes first, modifiers second.
   5. Order priority cleanly (`reorder-classes`) from broad/base → specific/modifier.
   6. If hybrid V3 widgets exist (e.g., Nav Menu, WooCommerce, Theme widgets), advise syncing V4 color/font variables to V3 Global Colors/Fonts.

### Phase 4: Media & Image Production
Follow [images-media-and-performance.md](./references/images-media-and-performance.md):
1. Reuse real client photos/logo/SVGs from `list-assets` whenever high-quality.
2. Fill gaps with cohesive, matching-art-direction images (exact aspect ratios: Hero `16:9` ≤ 1920px, Split `4:3` ≤ 1200px, Cards `16:10` ≤ 800px, Portraits `4:5` with `object-position: center top`).
3. Upload natively to WordPress Media Library (WebP/AVIF, descriptive filenames, concise alt text ≤ 125 chars). If direct MCP upload isn't available on the connected server, deliver an exact media upload manifest (filename, dimensions, ratio, alt text, target slot).
4. Use **Font Awesome 7 SVG Icon Library** (4.4+) or clean `currentColor` outline SVGs — never mix icon styles or emojis.

### Phase 5: Build Templates & Pages in Staged Drafts
Use [page-composition-patterns.md](./examples/page-composition-patterns.md) as structural reference:
1. Check exact widget schemas via `elementor/get-widget-schema` before composing any element type you haven't inspected this session.
2. Build **Global Header & Footer** first via Theme Builder (`manage-site-parts`, Pro) or reusable Components.
3. For each page:
   - Create as **draft** (`create-page`), set template via `update-page-settings`.
   - Build in clear stages using `build-composition` (e.g., Hero + Trust → Services/Features → Proof → Interactive Tabs/FAQ/Form → Final CTA).
   - Write grounded, client-specific conversion copy with **exact 1 `<h1>` per page** and valid heading order (`H1 → H2 → H3`).
   - Add layered gradient scrims behind any text over photos/videos (`≥ 4.5:1` contrast).
   - Configure **Atomic Forms (`e-form`)** with visible labels, redirect after submit (4.4+), and clear success/error messages (auto-exposed as WebMCP in 4.4+).
   - Assign clear **Structure panel labels** (`"Hero Section"`, `"Services Grid"`, `"FAQ Accordion"`).
   - Build reusable **Components** (Pro) for repeating complex blocks (pricing card, testimonial card, CTA strip).
4. Apply **responsive overrides** across Tablet (`≤ 1024px`) and Mobile (`≤ 767px`): grid columns stack, flex rows become columns, section padding tightens, touch targets ≥ `44px × 44px`, zero horizontal overflow.

### Phase 6: Inspect, Validate & Refine
1. Call `get-page-structure` on each built page to verify clean DOM hierarchy, zero empty/orphan containers, semantic tags (`header`, `main`, `section`, `article`, `footer`, `nav`), and class reuse (minimal `local` overrides).
2. If you exported a page JSON tree, run:
   ```bash
   python3 scripts/validate_elementor_plan.py <client-design-system.json> --page <page-export.json>
   ```
3. Clear Elementor CSS cache (if available) and generate preview links (`create-preview-link`).
4. If browser preview tools are available, inspect **Desktop (1440px)**, **Tablet (768px)**, and **Mobile (390px)** visually: hero framing, text readability over images, card height alignment, portrait crops, form labels, menu usability, broken links, and console/image 404s.
5. Fix defects surgically with `manage-elements` (or undo via revision on 4.4+ if a layout mutation went sideways).

### Phase 7: Client Handoff & Approval Gate
Deliver a crisp summary (do **NOT** auto-publish!):
- **Preview links** for every draft page and template built.
- **Design System summary**: Variables created, Default Styles set, Global Classes created, Components built.
- **Manual/Pending items**: placeholders needing real client facts/photos, WP Admin settings the MCP couldn't reach (e.g., Disable Default Colors/Fonts, Reading static homepage, SMTP/reCAPTCHA for forms, SEO meta titles), and Elementor 4.4 **Agent Ready** scan recommendations (`llms.txt`, Markdown pages, bot rules).
- Ask clearly for **approval before calling `publish-document`**.
