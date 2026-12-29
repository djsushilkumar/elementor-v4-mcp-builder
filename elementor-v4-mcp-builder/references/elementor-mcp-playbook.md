# Elementor MCP Playbook

This playbook teaches any AI agent how to connect to, inspect, build, refine, and verify Elementor V4 websites using the **official Elementor MCP** (built into Elementor 4.3+) — and how to adapt cleanly when third-party MCP extensions (Angie, EMCP, Respira, WordPress Core Abilities) are present.

---

## 1. Prerequisites & Setup Verification

Before running any write operations, confirm the WordPress environment:

- **WordPress**: `6.8+` (`6.9+` recommended for core Abilities API; `7.0+` / `7.2+` supported in 4.4.1+)
- **Elementor Core**: `4.3.0+` (`4.4.3+` strongly recommended for media uploads, undo/revisions, `e-list`, FA7 SVG library, published-page overwrite fix)
- **Elementor Pro** *(optional, recommended for full client sites)*: `4.3.0+` — unlocks Theme Builder (`list-site-parts`, `manage-site-parts`), Components, Atomic Forms, Atomic Loop, Dynamic Tags, WooCommerce widgets
- **Angie plugin** *(optional, free)*: Extends MCP with custom widgets/code snippets, CPTs, WP Admin tasks, bulk edits, and bridges other plugins' WordPress Abilities
- **Atomic Editor**: Must be enabled (**Elementor → Editor → Settings → Atomic Editor**)
- **Theme**: **Hello Elementor** (recommended clean canvas for custom V4 sites) or Hello Biz
- **Auth**: WordPress **Application Password** over HTTPS (or local dev). Never store or print Application Passwords in chat, repos, or public docs.

### Official Elementor MCP Setup (For Guiding the Client/User)
1. **WP Admin → Elementor → Editor → Settings → Atomic Editor** → switch **ON**.
2. **WP Admin → Elementor → Elementor MCP** → pick AI client tab (Claude Code, Claude Desktop, Codex, Cursor, or **Other**).
3. Acknowledge creating an Application Password → **Generate Prompt** (or copy manual endpoint `/wp-json/elementor/mcp/` + username + app password).
4. Configure the MCP client and restart/reload.
5. Verify connection by running a **read-only** discovery check (listing pages, widget schemas, global classes, variables).

---

## 2. Official Elementor MCP Ability Catalog (`elementor/` prefix)

> Always inspect your **actual** connected MCP tool list first — tool counts and prefixes vary slightly by Elementor version (4.3 vs 4.4+), Pro status, and adapter/bridge prefix (e.g., `elementor/` vs `aafm-bridge-elementor-`).

### A. Read-Only Discovery Tools (Safe — Call First!)
| Ability | Purpose | Capability |
| :--- | :--- | :--- |
| `elementor/list-posts` | List WordPress posts/pages (find IDs, slugs, statuses) | Logged-in + `read_post` |
| `elementor/get-page-structure` | Read the full element tree of a document | `edit_posts` + `edit_post` |
| `elementor/list-widget-schemas` | List available V4 Atomic + allowlisted V3 widget types | `edit_posts` |
| `elementor/get-widget-schema` | Get exact typed JSON/prop schema for a single widget | `edit_posts` |
| `elementor/get-default-styles` | Read kit-wide HTML tag Default Styles | `edit_posts` |
| `elementor/list-components` | List reusable Atomic Components | `edit_posts` |
| `elementor/list-assets` | List Media Library images/SVGs/videos (get attachment IDs & URLs) | `edit_posts` |
| `elementor/list-resources` | List MCP reference resources exposed by Elementor | `edit_posts` |
| `elementor/read-resource` | Read a specific Elementor MCP resource URI | `edit_posts` |
| `elementor/list-site-parts` *(Pro)* | List Theme Builder templates (header, footer, single, archive, 404, popup) | `edit_posts` |

### B. Reference Resources (Read Before Building!)
| Resource / Ability | Purpose |
| :--- | :--- |
| `elementor/global-variables-resource` | Inspect existing Color, Font, and Size variables (never duplicate!) |
| `elementor/global-classes-resource` | Inspect existing Global CSS Classes + IDs + styles |
| `elementor/interactions-schema-resource` | Exact schema for native V4 Interactions |
| `elementor/list-dynamic-tags` | Available dynamic content tags (post fields, ACF/SCF, site info) |
| `elementor/manage-global-variable-guide` | Exact usage guide & schema for creating/updating variables |
| `elementor/style-best-practices` | Elementor's own live styling guidance |
| `elementor/wordpress-best-practices` | Elementor's own WordPress structure guidance |

### C. Write Tools (Design System, Drafts, Previews)
| Ability | Purpose | Capability |
| :--- | :--- | :--- |
| `elementor/create-page` | Create a new Elementor page (title, slug, template; starts as **draft**) | `edit_posts` |
| `elementor/create-preview-link` | Generate shareable preview URL for client/QA review | `edit_post` |
| `elementor/manage-global-variable` | Bulk create, update, or delete V4 design-token variables | `manage_options` |
| `elementor/manage-classes` | Bulk create, update, or delete Global CSS Classes | `elementor_global_classes_update_class` |
| `elementor/reorder-classes` | Change class priority order in Class Manager (cache invalidation) | `elementor_global_classes_update_class` |

### D. High-Impact / Destructive Write Tools (Snapshot / Confirm / Draft-First!)
| Ability | Purpose | Capability |
| :--- | :--- | :--- |
| `elementor/build-composition` | Build an element tree into a document from XML-like composition | `edit_posts` + `edit_post` |
| `elementor/manage-elements` | Bulk update, delete, move, duplicate elements (up to 50 ops/call) | `edit_posts` + `edit_post` |
| `elementor/update-page-settings` | Update document settings (page template: Canvas / Full Width / Default, hide title, etc.) | `edit_posts` |
| `elementor/manage-default-styles` | Modify kit-wide HTML tag Default Styles | `manage_options` |
| `elementor/manage-component` | Create, update, or delete Reusable Atomic Components (Pro) | `manage_options` |
| `elementor/manage-site-parts` *(Pro)* | Create/edit Theme Builder parts + display conditions | `edit_posts` + `edit_post` |
| `elementor/publish-document` | Publish a draft page/template live — **ONLY after explicit user sign-off** | `publish_post` |

### E. Elementor 4.4+ Additions (Check Live Tool Discovery)
Elementor 4.4 added abilities covering:
- **Media upload** to WordPress Media Library (for hero/card/section images)
- **Undo via revisions** (revert last MCP change safely)
- **Rename elements** in the Structure panel (clean semantic labels like `"Hero Section"`, `"Pricing Grid"`, `"Primary CTA"`)
- **System Info & license** read-only diagnostics
- **Experiments / Features** viewer & toggle
- **Clear Elementor cache** (mandatory if styles/CSS appear stale after kit changes)
- **Form submissions** management (Pro)
- **Legacy allowlisted widgets**: Counter, Progress Bar, Social Icons, Image Gallery, Image Carousel + WooCommerce widgets (Pro)

---

## 3. Standard MCP Execution Sequence (Never Skip Steps!)

### Phase A: Read-Only Discovery (Always First)
```text
1. list-posts                  → map existing pages, slugs, IDs, home/blog setup
2. list-site-parts (Pro)       → check existing Header, Footer, Single, Archive, 404
3. list-widget-schemas         → verify exact Atomic + V3 widgets available on THIS site
4. list-resources              → discover live guides & resources
5. read-resource / call:
   - global-variables-resource → read existing brand tokens
   - global-classes-resource   → read existing CSS class library
   - get-default-styles        → read HTML tag baseline styles
   - list-components           → read reusable components
   - list-assets               → inventory uploaded logos, photos, SVGs
   - style-best-practices      → read version-specific Elementor styling rules
   - wordpress-best-practices  → read version-specific WP rules
6. get-page-structure          → inspect target page (if editing an existing page)
```

### Phase B: Design System Setup (Variables → Default Styles → Classes)
Order matters! Variables MUST exist before Classes reference them.
```text
1. read manage-global-variable-guide   → confirm exact payload format for this version
2. manage-global-variable              → create Color, Font, and Size variables (semantic tokens)
3. manage-default-styles               → set tag baselines (h1–h6, p, a, div padding:0, img, button, input)
4. manage-classes                      → create reusable base + variant classes (referencing variable IDs)
5. reorder-classes                     → order specific/modifier BEFORE broad/base (earlier overrides later!)
```

> **Elementor Free vs Pro Adaptation**: On **Free** sites (no `manage-site-parts`, `manage-component`, `e-form`, or `e-collection-loop`), build pages cleanly with native V4 Atomic Elements, use Hello Elementor's header/footer or saved reusable sections, and flag forms/dynamic archives for a compatible free plugin (e.g., WPForms / Contact Form 7) or Pro upgrade.

### Phase C: Media Preparation
```text
1. list-assets                         → reuse existing client brand logo, favicon, real photography
2. Upload/generate missing images      → optimized WebP/AVIF, correct aspect ratios, descriptive filenames & alt text
   (If the connected MCP lacks media upload, generate/prepare exact image specs & ask user or use Angie/WP Media API.)
```

### Phase D: Build in Staged Drafts (Never Monolithic One-Shot!)
```text
1. create-page (draft!)                → set title, slug; configure template via update-page-settings
2. get-widget-schema (for new types)   → verify exact prop names & $$type shapes before composing
3. build-composition (section-by-section or outline → sections → polish):
   - Stage 1: Header / Navigation (Theme Builder site-part if Pro)
   - Stage 2: Hero + Trust Bar
   - Stage 3: Value Props / Services / Features (Grid/Flex + reusable card classes)
   - Stage 4: Proof (Case studies, Testimonials, Metrics)
   - Stage 5: Interactive (Tabs, FAQ Accordion with schema, Atomic Form)
   - Stage 6: Final CTA + Footer (Theme Builder site-part if Pro)
4. Rename Structure panel elements clearly (e.g., "Hero Section", "Services Grid", "FAQ Accordion")
5. Clear Elementor CSS cache (if tool available)
6. create-preview-link                 → return draft preview URL for visual QA
```

### Phase E: Verification, Refinement & Approval
```text
1. get-page-structure                  → verify clean nesting, semantic tags, zero orphan/empty containers, 1 H1 per page
2. Check responsive variants           → Desktop (>1024px), Tablet (≤1024px), Mobile (≤767px)
3. Visual screenshot / browser check   → inspect above-the-fold hero, card alignment, contrast, image cropping, mobile stack
4. manage-elements (targeted fixes)    → fix spacing, alignment, copy, contrast, or broken links
5. Present summary + preview link      → list all pages, variables, classes, components created
6. Wait for explicit approval          → ONLY call publish-document after user approves!
```

---

## 4. Handling Alternative / Extended MCP Servers

Some client sites use third-party MCP plugins alongside or instead of official Elementor MCP:

| MCP Server | Prefix / Tool Pattern | Key Differences & Tips |
| :--- | :--- | :--- |
| **Official Elementor MCP** | `elementor/*` | Native V4 Atomic, Classes, Variables, Default Styles, Components, Theme Builder (4.3+/4.4+). Best default for V4 builds. |
| **Elementor + Angie** | `elementor/*` + Angie WP Abilities | Adds custom widgets, CPTs, WP Admin menus, bulk operations, other plugin abilities. |
| **EMCP Tools** (`msrbuilds`) | `emcp-tools/*` | Call `detect-elementor-version` first. Has convenience shortcuts (`add-flexbox`, `add-atomic-heading`, `create-global-class`) that auto-wrap `$$type`. Also handles V3 + SEO plugins. |
| **Respira** | `respira_*` | Copy-first editing with 90-day snapshots. Always call `respira_get_builder_info` + `respira_elementor_design_system` first. Check `kind: "v3-widget"` vs `"v4-atomic"`. |
| **Agent Abilities Bridge** | `aafm-bridge-elementor-*` | Wraps official `elementor/*` abilities with per-tool allowlists, rate limits, and audit logs. Same underlying parameters. |
| **WordPress Core / SEO MCP** | `wp/*`, `yoast/*`, `rankmath/*`, `acf/*` | Use for WP Site Settings (reading settings, static homepage, menus, permalinks), CPTs, media uploads, and SEO meta titles/descriptions. |

> **Warning**: Never connect two overlapping Elementor MCP servers to write the same page simultaneously unless one explicitly governs the other (e.g., Bridge).

---

## 5. Safety Guardrails & Common Error Recovery

1. **Draft-first always**: Never overwrite a published homepage directly. Create a new draft page or duplicate first. Only call `publish-document` on explicit user confirmation.
2. **Design System mutations are live**: Changes to Global Classes, Variables, and Default Styles are **NOT** isolated inside page drafts/revisions — they affect the active Kit site-wide! Back up / record previous values before editing existing tokens on a live client site.
3. **Human edit conflict**: If Elementor reports a simultaneous editing conflict, STOP, inform the user, re-read the page tree (`get-page-structure`), and re-apply safely. Do not force overwrite.
4. **Element ID drift**: Elementor element IDs can change after a human saves in the Editor. Always match by Structure label / content + re-read before patching.
5. **Known 4.3/4.4 MCP & Production Gotchas (Battle-Tested)**:
   - Calling Atomic abilities when Atomic Editor is OFF returns an availability error → ask user to enable Atomic Editor in Elementor Settings.
   - `list-widget-schemas` / `get-widget-schema` failures in older 4.3.x builds → verify Elementor is updated to `4.4.3+`.
   - **Shared-hosting timeouts**: Don't fire `list-widget-schemas?summary=true` alongside heavy `get-page-structure(include_content=true)` calls. Batch max 1–3 lightweight calls, and pass explicit `widget_type: [...]` arrays to `get-widget-schemas`.
   - **MCP server key length / naming**: Some MCP clients enforce `^[a-zA-Z0-9_-]{1,64}$` — auto-generated WordPress names can silently drop all tools. Prefer short keys (e.g., `mysite`).
   - **Staged edit CSS leakage on live Header/Footer**: Editing a *published* Theme Builder site part (`232`) stages HTML in a draft, **but** Elementor 4.4.x can prematurely regenerate live `local-<id>-frontend-*.css` (e.g., hiding desktop nav on mobile before the new mobile drawer HTML goes live!). Clone to a new draft site part for risky live header/footer redesigns, or publish + clear cache immediately once verified.
   - **Stale `local-<id>-frontend-*.css` after publishing**: If live styles don't match edits (e.g., after `replace_children` or `publish-document`), inspect the `ver=` hash of `local-<id>-frontend-*.css`. Run `elementor-clear-cache` **once** to regenerate fresh CSS, then remind the user to purge page caches (LiteSpeed / WP Rocket / CDN).
   - **Theme Builder preview token caveat**: `create-preview-link` on a Header/Footer site part may render the published header inside the front page wrapper instead of the staged revision. Verify expected DOM markers before trusting a header preview.
   - **Clearing superseded site parts**: `manage-site-parts` with `conditions: []` can retain existing display conditions on some builds — move old headers/footers to **Trash** (`action: "delete"`) to eliminate conflicts cleanly.
   - **Direct SVG uploads blocked (`svg_not_allowed`)**: When unfiltered uploads are disabled, render crisp **4× transparent PNGs** (e.g., headless browser with transparent background) and upload natively to Media Library, then ask the user to assign the `512×512` Site Icon in WP Admin.
   - **`default_styles` vs `e-form` inputs**: `e-form-input` defaults to `height: 36px`; explicitly style `height: auto; min-height: 46px;` for mobile tap targets and keep placeholders short enough for `390px` screens.
   - **`e-svg` Font Awesome alias warnings**: Always visually verify rendered `e-svg` icons even when copied verbatim from `find-icons`; clean typographic badges or pure CSS bar icons are reliable fallbacks for UI chrome.
   - **Agent Ready 4.4+ & XML sitemap check**: Calling `elementor-enable-agent-ready` enables `llms_txt`, `markdown_content`, `bot_access_control`, `agent_discovery`, and `browser_tools` (WebMCP). Always probe `/sitemap.xml` and `/wp-sitemap.xml` (a `404` on `/wp-sitemap.xml` usually means **Settings → Permalinks → `Post name` → Save Changes** is needed to flush rewrite rules!). Note that caching plugins like LiteSpeed don't vary on `Accept` by default, so `/index.md` twin URLs work cleanly even when `Vary: Accept` isn't emitted.
   - **MCP `2025-11-25` header requirement**: WordPress MCP Adapter (`v1.0.0+`) requires `MCP-Protocol-Version: 2025-11-25` alongside `Mcp-Session-Id` on every request after `initialize`.
   - **`get-page-structure` requires `element_id` when `include_content: true`**: Fetch the skeleton first (`include_content: false`), then query individual node IDs with `include_content: true`.
   - **`elementor-agent-ready-scan` (`action: "run"`) timeouts**: Call `action: "run"` once (never retry in a loop!), let it finish server-side, then fetch the score with `action: "read"`.
   - **`manage-elements` staging & `reorder-classes` order**: `manage-elements` on a published Theme Builder part stages changes (`staged: true` + `undo_revision_id`) until `publish-document`. In `reorder-classes`, **classes earlier in the order override later ones** (put specific modifiers *before* broad bases).
   - **Safe duplicate draft cleanup**: Before trashing old drafts, confirm matching element count + newer live timestamp and check `wp/v2/settings → page_for_privacy_policy`.
   - Image validation errors on MCP updates in early 4.4.0 → fixed in `4.4.1+`; verify attachment IDs come from `list-assets` or valid uploaded media.
   - If a layout edit goes wrong on 4.4+ → use **Undo via revision** (`manage-revisions`) immediately rather than stacking compensating edits.
6. **Security**: Never expose Application Passwords, never run arbitrary raw SQL, never paste raw HTML/JS `<script>` blocks into `e-paragraph` or HTML widgets to bypass native Atomic elements.
