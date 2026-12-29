# Design System & Site Settings Guide (Elementor V4)

A professional Elementor V4 website NEVER starts by dropping widgets on a blank page and picking random hex colors. It starts with **Site Settings** + a complete **V4 Design System** (Variables → Default Styles → Global Classes → Reusable Components).

---

## 1. WordPress & Elementor Site Settings Checklist

Configure (or confirm with the client) before building page #1. Check which settings are accessible via MCP (WP core / Angie / EMCP) vs WP Admin manual confirmation:

### A. WordPress Core Settings
- **Site Title & Tagline**: Accurate client brand name & concise tagline (shows in `<title>`, OG tags, `llms.txt`).
- **Permalinks**: Post name (`/%postname%/`).
- **Reading Settings**: Assign Static Homepage (`Home`) and Blog page (`Blog` / `Insights`) once created.
- **Timezone & Language**: Client's locale; enable **RTL** awareness if Arabic/Hebrew/Urdu/Persian.
- **Search Engine Visibility**: Discourage indexing on **staging**; uncheck **only at live launch**.

### B. Elementor Settings (`WP Admin → Elementor → Settings`)
- **General**: Enable post types as needed (Pages, Posts, CPTs).
- **Disable Default Colors** & **Disable Default Fonts**: **CHECK BOTH** so Elementor's legacy blue/green/Roboto defaults never leak into headings or buttons!
- **Editor → Atomic Editor**: **Enabled**.
- **Performance / Features**:
  - Flexbox Containers: Active (auto-enabled with V4)
  - Nested Elements: Active (auto-enabled with V4)
  - Inline Font Icons: Active (renders SVGs inline, skips FA/eicons CSS bloat)
  - Element Caching: Active (reduces repeat rendering overhead)
  - Optimized Image Loading & Optimized Gutenberg Loading: Active
  - Google Fonts Load: `Swap` (or self-host fonts locally for GDPR & speed)
- **SVG Uploads**: Enabled (only for trusted admins; sanitize SVGs).

### C. Elementor Site Settings (Active Kit)
*(Accessible via Elementor top bar → Site Settings)*
- **Site Identity**: Site Name, Site Description, **Site Logo** (SVG or high-res transparent PNG/WebP), **Site Favicon** (512×512 PNG/WebP).
- **Layout**:
  - Content Width: `1200px`–`1280px` (standard business/SaaS), `1320px`–`1440px` (editorial/agency/portfolio)
  - Default Container Gaps: `20px`–`24px` (column/row)
  - Page Title Selector: `h1.entry-title` (Hello Theme default)
  - Default Page Layout: **Elementor Full Width** (uses Theme Builder Header/Footer with full-bleed sections) or **Elementor Canvas** (only for standalone distraction-free landing pages/funnels)
  - Breakpoints: Desktop (`>1024`), Tablet (`1024`), Mobile (`767`) — add Laptop (`1366`) or Widescreen (`1600`/`1920`) only if the design truly needs it.
- **Lightbox**: Match site backdrop color & disable unneeded icons.
- **Background**: Global site canvas background (`--color-bg`).
- **Theme Style (for V3 / Hybrid compatibility)** — only applies cleanly once Default Colors & Fonts are disabled:
  - Body Typography & Link colors
  - Headings (`H1`–`H6`)
  - Buttons (Normal + Hover)
  - Images (optional subtle radius/border)
  - Form Fields (labels, inputs, border, focus ring, padding)

---

## 2. V4 Design System Architecture (3-Layer Token Model)

Build in this **exact order** because Classes reference Variable IDs:

```text
Layer 1: VARIABLES (Single Values)
   ├── Colors   → Brand, Surfaces, Text, Borders, Semantic (WCAG AA checked!)
   ├── Fonts    → Display/Heading, Body, Mono (optional)
   └── Sizes    → Type scale, Spacing rhythm, Radii, Layout widths
         │
         ▼
Layer 2: DEFAULT STYLES (HTML Tag Baselines)
   └── h1–h6, p, a, div (padding: 0!), section, img, button, input, ul, li
         │
         ▼
Layer 3: GLOBAL CLASSES (Reusable Style Sets, ordered Modifier → Base so modifiers win!)
   ├── Layout     → .section--dark, .section--surface, .section, .container--narrow, .container, .stack-sm/md/lg, .grid-2/3/4, .cluster
   ├── Surface    → .surface-base, .surface-alt, .surface-dark, .surface-brand
   ├── Typography → .display-xl, .heading-lg/md/sm, .text-lead, .text-muted, .text-sm
   ├── Actions    → .btn--primary, .btn--secondary, .btn--ghost, .btn--sm, .btn--lg, .btn
   ├── Components → .card--elevated, .card--bordered, .card, .badge, .nav-link, .footer-link
   └── Media      → .img-portrait, .img-cover, .img-rounded, .media-16-9, .media-4-3, .media-1-1, .hero-overlay
```

### Variable Naming Convention (Clean, Semantic, Client-Proof)
Never name variables after their color (`--blue` breaks if the client rebrands to forest green!). Always name by **role**:

#### Colors (Minimum 10–14 tokens)
| Token Name | Role | Example Rule |
| :--- | :--- | :--- |
| `color-primary` | Main brand color (CTAs, links, key accents) | High contrast against white OR dark text |
| `color-primary-hover` | Hover/active shade of primary | 10–15% darker/lighter than primary |
| `color-primary-soft` | Subtle tinted background (badges, highlights) | Low saturation tint (5–12% opacity feel) |
| `color-secondary` | Supporting brand tone | Harmonizes with primary (not clashing) |
| `color-accent` | Selective high-impact highlight | Use sparingly (< 5–10% of screen area) |
| `color-bg` | Primary page background | Crisp white, warm stone, or intentional dark |
| `color-surface` | Card / panel / subtle section band | Slight tonal lift from `color-bg` |
| `color-surface-dark` | Dark contrast band / footer background | Rich deep charcoal/brand-dark (avoid pure `#000` unless brutalist) |
| `color-text` | Primary body & heading ink | ≥ 7:1 contrast on `color-bg` |
| `color-text-muted` | Secondary / meta / caption ink | ≥ 4.5:1 contrast on `color-bg` |
| `color-text-inverse` | Text on dark/primary backgrounds | ≥ 4.5:1 contrast on `color-surface-dark` |
| `color-border` | Hairline dividers & card borders | Subtle neutral with visible definition |
| `color-success` / `color-error` | Form feedback & status | Semantic green / red with AA contrast |

#### Fonts (1–2 families max!)
| Token Name | Role | Notes |
| :--- | :--- | :--- |
| `font-display` | Headings `h1`–`h4`, hero display text | Expressive, brand-aligned (distinct from body or same super-family) |
| `font-body` | Paragraphs, UI controls, nav, forms | Ultra-legible at `16px`–`18px` with weights 400, 500, 600 |

> Note: Elementor Variables Manager supports Color, Font, and Size variables (note: confirm Size variable availability if client is on Free vs Pro; if unavailable, store spacing/type scale directly in Global Classes cleanly).

#### Sizes & Spacing (8px-based rhythmic scale)
- **Spacing**: `space-1` (`4px`), `space-2` (`8px`), `space-3` (`12px`), `space-4` (`16px`), `space-5` (`24px`), `space-6` (`32px`), `space-7` (`48px`), `space-8` (`64px`), `space-9` (`96px`), `space-section` (`clamp(4rem, 7vw, 7rem)`)
- **Typography Scale** (1.25 Major Third or 1.333 Perfect Fourth ratio):
  - `text-xs`: `0.75rem` (12px) — legal/fine print only
  - `text-sm`: `0.875rem` (14px) — captions, meta, form labels
  - `text-base`: `1rem`–`1.0625rem` (16–17px) — body copy (`line-height: 1.6`)
  - `text-lg`: `1.25rem` (20px) — lead paragraphs (`line-height: 1.5`)
  - `text-h4`: `1.25rem`–`1.5rem` — card titles (`line-height: 1.3`)
  - `text-h3`: `clamp(1.5rem, 2.2vw, 2rem)` — subsection headings (`line-height: 1.2`)
  - `text-h2`: `clamp(2rem, 3.2vw, 2.75rem)` — section titles (`line-height: 1.15`)
  - `text-h1`: `clamp(2.5rem, 5vw, 4rem)` — hero title (`line-height: 1.05`, tight tracking `-0.02em` to `-0.03em`)
- **Border Radius**: Match brand personality (don't put `16px` on everything!)
  - Crisp/Editorial/Law/Luxury: `0px`–`4px`
  - Modern/Tech/Corporate: `6px`–`12px`
  - Friendly/Consumer/Health: `12px`–`20px` + pill buttons (`9999px`) if fitting
- **Layout Width**: `container-max`: `1240px`, `container-narrow`: `760px` (reading width ≤ 65–75ch!)

---

## 3. Essential Default Styles (`manage-default-styles`)

Set clean tag defaults once so every new Atomic Element looks sharp instantly:
- `div`: `padding: 0` (overrides Flexbox's legacy 10px default padding on **greenfield** builds; when retrofitting onto an *already-live* site with existing `local-*` classes, prefer `box-sizing: border-box;` first to avoid collapsing legacy spacing!)
- `body` / `p`: `font-family: var(--font-body)`, `font-size: 1rem`, `line-height: 1.65`, `color: var(--color-text)`, `margin-block: 0`
- `h1`–`h6`: `font-family: var(--font-display)`, `color: var(--color-text)`, `margin-block: 0`, balanced weights & tight line-heights
- `a`: `color: var(--color-primary)`, smooth hover transition, clear `:focus-visible` outline
- `img`: `max-width: 100%`, `height: auto`, `display: block`
- `button`: `font-family: var(--font-body)`, `font-weight: 600`, cursor pointer, visible `:focus-visible` ring
- `input`, `textarea`, `select`: consistent padding (`12px 16px`), border (`1px solid var(--color-border)`), radius, focus ring matching `--color-primary`

---

## 4. Rebrand Cleanup & Zero-Custom-Code Audit

When rebranding an existing Elementor V4 site (or finishing any build), run this exact verification & cleanup pass:
1. **Update Kit Default Styles FIRST (`h1`–`h3`, `p`, `a`, `button`)**:
   - Point every tag default strictly to the **new** `--brand-*` font & color variables (`mode: "replace"`). Leaving Default Styles on old tokens causes invisible headings on dark sections and wastes HTTP requests loading old Google Fonts (`Manrope`, `IBM Plex Sans`, etc.).
2. **Tokenize Every Single Color**:
   - Even minor accents (e.g., 5-star review gold `#F5A623`) belong in a named variable (`--brand-star-gold`) so compiled `local-*-frontend-*.css` files reach **`0` raw hex colors**.
3. **Prune Legacy Variables & Classes (ONLY After Step 1)**:
   - Confirm `0` live pages reference legacy variables or old classes (e.g., `v2-*`), then delete unused Global Classes (`manage-classes`) and unused legacy Variables (`manage-global-variable`) from the active Kit.
   - Re-check live `post-6.css` (`:root`) to confirm legacy tokens are gone and clear Elementor cache.
4. **Zero-Custom-Code & Font Audit**:
   - Confirm across every live page: **`0` raw HTML widgets**, **`0` `wp-custom-css` / Custom Code blocks**, **`0` custom JS** *(note: Elementor `4.4+` core handles like `v2-frontend-handlers-js`, `v2-alpinejs-js`, `v2-form-handlers-js` are built-in runtime scripts, not user JS!)*, **`0` raw hex colors**, and **only 2–3 Google Font families** loaded (enable **Disable Default Colors & Fonts** in Elementor Settings to drop stock `Roboto` / `Roboto Slab`; delete obsolete draft pages if old fonts stay enqueued).

---

## 5. V3 ↔ V4 Sync & Multi-Client Export

- **Syncing V4 Variables to V3 Globals** (for hybrid sites using V3 Theme/Woo widgets):
  In **Variables Manager** → click `⋮` on each Color or Font variable → **Sync to Global Colors** / **Sync to Global Fonts** → Save.
  *(Note: Font syncing carries family/typography; size/color/weight stay in classes.)*
- **Exporting / Importing Design System**:
  In **Elementor 4.4+**, Website Template export (**Settings & configurations**) carries **Variables, Global Classes, AND Default Styles** cleanly between staging and live or client projects.
- **RTL Support** (Arabic, Hebrew, Urdu, Persian):
  - Use CSS logical properties (`padding-inline-start`, `margin-inline-end`) inside Global Classes.
  - Let Flexbox `row` naturally reverse with `dir="rtl"` instead of hardcoding physical left/right margins.
  - Mirror directional icons (arrows/chevrons) and set explicit `dir="ltr"` spans for phone numbers, emails, SKUs, and mixed English brand names.

---

## 6. Client Discovery Brief → Design System Worksheet

Before creating ANY variable or class for a client, fill out this compact brief (ask the user if critical items are missing):

```markdown
1. Brand & Offer: [Client name, industry, core service/product, geography/language]
2. Audience & Primary Action: [Who visits, what 1 conversion action matters most (book call, buy, quote, WhatsApp)?]
3. Brand Personality & Visual Direction: [e.g., clinical calm, bold industrial, luxury editorial, playful family — NO generic SaaS defaults]
4. Existing Assets: [Logo URL/ID? Existing brand hex codes? Fonts? Real client photos vs generated/stock?]
5. Sitemap (Pages): [e.g., Home, About, Services (+ sub-pages?), Portfolio/Work, Pricing, Blog, Contact, Legal (Privacy/Terms)]
6. Dynamic / Pro Needs: [Theme Builder Header/Footer? Forms/WebMCP? Blog Loop? WooCommerce? ACF CPTs? Multilingual/RTL?]
7. Tech Environment: [Elementor version, Pro yes/no, Angie yes/no, Hello Theme yes/no, Staging URL vs Live]
```
