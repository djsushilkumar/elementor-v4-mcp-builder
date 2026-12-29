# Elementor V4 Architecture Reference (Elementor 4.3 – 4.4+)

This reference covers Elementor Editor V4's CSS-first Atomic architecture, data structures, element catalog, styling system, and hybrid V3/V4 coexistence rules. Verified against Elementor 4.3–4.4.3 documentation and developer specs (late 2026).

---

## 1. Core Shift: Elementor V3 vs V4

| Dimension | Elementor V3 (Classic) | Elementor V4 (Atomic Editor) |
| :--- | :--- | :--- |
| **Building blocks** | Heavy pre-bundled widgets (`heading`, `icon-box`, `section`, `column`, `container`) | Primitive Atomic Elements (`e-div-block`, `e-flexbox`, `e-grid`, `e-heading`, `e-paragraph`, `e-button`, `e-image`, `e-svg`, etc.) |
| **HTML output** | Multiple wrapper `<div>` layers (e.g., V3 button ≈ 6 nested layers) | Lean semantic output — 1 HTML tag per Atomic Element (user/agent picks the tag) |
| **Panel tabs** | Content / Style / Advanced | **General** (element-specific) + **Style** (standardized across all elements) |
| **Styling model** | Per-widget control overrides | CSS-first: **Default Styles** → **Global Classes** → **Variables** → **Local Class** |
| **Reusability** | Global Colors/Fonts, Global Widgets, Templates | **Variables** (1 value), **Global Classes** (style sets), **Components** (synced Atomic structures, Pro) |
| **Responsive** | Select controls have device toggles | Switch responsive mode; **any** style property can be overridden per breakpoint |
| **States** | Widget-specific hover controls | Pseudo-states (`normal`, `hover`, `focus`, `active`, plus `selected` on Accordion 4.4+) on any class or Default Style |
| **Motion** | Motion Effects | **Interactions** (event-driven triggers, standardized schema) |
| **Data shape** | Flat key-value JSON settings | Typed `{ "$$type": "...", "value": ... }` envelopes + separate `styles` variant map |
| **MCP support** | Limited (6 allowlisted classic widgets + Theme/Woo in 4.4+) | Full native read/write/build/design-system access via Elementor MCP |

> **Version & Activation Check**
> - Sites created after April 2026 have Atomic Editor ON by default.
> - Older upgraded sites: enable at **WP Admin → Elementor → Editor → Settings → Atomic Editor → Activate**.
> - Elementor **4.3.0+** is required for native MCP; **4.4.3+** is strongly recommended (adds `e-list`, FA7 SVG Icon Library, WebMCP forms, media uploads, undo via revisions, Agent Ready, and published-page overwrite security/bug fixes).

---

## 2. Atomic Element Catalog

### A. Layout Elements (`elType: "e-..."`)
These hold nested children inside `elements: []`:

| Element (`elType`) | Purpose | Default Tag / Semantic Options | When to Use |
| :--- | :--- | :--- | :--- |
| `e-div-block` | General wrapper / container (no flex by default) | `div`, `section`, `article`, `aside`, `header`, `footer`, `main`, `nav` | Outer page section wrappers, card inner wrappers, semantic landmarks |
| `e-flexbox` | 1D Flexbox layout (row or column) | `div`, `section`, `header`, `footer`, `nav`, `article`, etc. | Navbars, hero splits, button rows, icon+text pairs, vertical card stacks |
| `e-grid` | 2D CSS Grid layout (rows + columns) | `div`, `section`, `ul`, etc. | Feature cards (3-col), bento grids, portfolios, galleries, pricing tables |

**Flexbox vs Grid Rule:**
- **1 axis (row OR column)** → `e-flexbox`
- **2 axes (rows AND columns simultaneously)** → `e-grid`
- Keep nesting shallow: avoid redundant wrappers (`section` → `inner-container` → `row` is usually enough; target ≤ 4–5 levels).

### B. Content Atomic Widgets (`elType: "widget"`, `widgetType: "e-..."`)

| Widget (`widgetType`) | Purpose | Key Controls / Notes |
| :--- | :--- | :--- |
| `e-heading` | Semantic headings & display text | `tag`: `h1`–`h6`, `span` (added in 4.4), `p`; `title`: `html-v3` rich text; `link` |
| `e-paragraph` | Body copy & inline rich text | `paragraph`: `html-v3`; `link` |
| `e-button` | Action button or CTA link | `text`, `link` (URL or dynamic `query` post link), accessible label |
| `e-image` | Responsive raster images | Media attachment ID/URL, `alt` text, `link`, aspect ratio / `object-fit` in Style |
| `e-svg` | Inline colorable vector icons / illustrations | Built-in **Font Awesome 7 SVG Icon Library** (4.4+) or uploaded SVG; inherits CSS `color` / Text color |
| `e-divider` | Visual hairline / separator | Semantic `<hr>` or decorative divider |
| `e-youtube` | YouTube embed | Video URL, lazy/privacy options |
| `e-self-hosted-video` | Self-hosted MP4/WebM video | Video ID/URL, poster image |
| `e-background-video` | Section looping background video (4.3+) | Muted autoplay loop, play/pause accessibility control, pair with dark overlay |
| `e-component` | Instance of a Reusable Component (Pro) | Synced master layout with allowed per-instance property overrides |

### C. Composite & Dynamic Atomic Elements

| Element | Availability | Purpose & Architecture |
| :--- | :--- | :--- |
| `e-accordion` | Free (4.3+; enhanced 4.4+) | Collapsible FAQ/content rows. 4.4 adds separate open/closed icons, configurable icon rotation, and `Selected` state styling. Enable FAQ JSON-LD schema when used for FAQs. |
| `e-tabs` (`e-tabs-menu`, `e-tab`, `e-tabs-content-area`, `e-tab-content`) | Free | Accessible tabbed content switcher with any nested Atomic elements inside tabs. |
| `e-list` | Free (**4.4+**) | Replaces V3 Icon List. Each list item holds nested Atomic elements (e.g., `e-svg` + `e-paragraph`, plus optional badges/sub-lists) with custom markers. |
| `e-form` (`e-form-success-message`, `e-form-error-message`) | Pro (4.3+; WebMCP in 4.4+) | Native Atomic Form with Redirect After Submit (4.4+) and automatic **WebMCP** tool exposure for browser AI agents. |
| `e-collection-loop` (`e-collection-loop-layout`, `e-collection-loop-item`) | Pro | Atomic Loop: 1) content query, 2) layout (Grid/Flex), 3) reusable item template. Supports taxonomy filtering, alternating templates, and empty states. |
| `e-google-maps` | Free (4.4+; note: non-atomic in some builds — inspect schema) | Address + zoom map embed; check MCP widget schema before assuming atomic vs classic. |

### D. Allowlisted V3, Theme & WooCommerce Widgets in Official Elementor MCP (4.4+)
Use Atomic Elements whenever available. Only use these allowlisted V3 widgets when no native Atomic equivalent exists (always verify via `elementor/list-widget-schemas`):
- **Classic V3**: Image Gallery (basic), Counter, Progress Bar, Social Icons, Gallery, Nav Menu, Countdown, Progress Tracker, Image Carousel (4.4+).
- **Theme Elements (Pro)**: Post Title, Post Excerpt, Post Content, Featured Image, Archive Title.
- **WooCommerce (Pro, 4.4+)**: Add To Cart, Product Images, Menu Cart, Cart, Checkout, My Account, Purchase Summary, WooCommerce Notices.

> **Important Coexistence Rule**: Classic V3 widgets (`heading`, `text-editor`, `button`, `section`, `column`, `container`) **cannot** receive V4 Global Classes or V4 Variables directly. Sync V4 Color/Font Variables to V3 Global Colors/Fonts in Variables Manager when building hybrid pages. Do **not** blindly convert an existing client's V3 page to V4 without explicit approval and a staging backup.

---

## 3. Styling Hierarchy & Conflict Resolution

Elementor V4 resolves style rules from **lowest** to **highest** priority:

1. **Theme Baseline / Built-in Element Fallback** (e.g., Flexbox default `10px` padding, Hello Elementor reset)
2. **Default Styles** (Site-wide HTML tag defaults managed in Design System → Defaults: `h1`–`h6`, `p`, `span`, `a`, `div`, `header`, `section`, `article`, `aside`, `footer`, `main`, `nav`, `form`, `input`, `textarea`, `select`, `label`, `button`, `ul`, `li`, `details`, `summary`, `hr`, `img`, `video`; supports `normal`, `hover`, `focus`, `active`)
3. **Global Classes** (Ordered in Class Manager / `reorder-classes` — **classes earlier in the order override later ones** when two classes conflict on the same property; place specific modifiers *before* base classes)
4. **Local Class** (Pink indicator in editor — unique to that single element; **always overrides** Default Styles and Global Classes)

**Editor Conflict Indicators:**
- **Pink**: Set on `local` class (highest priority)
- **Green**: Winning value from the currently selected Global Class
- **Gray**: Determined by another Global Class
- **Orange**: Overridden by another class or `local` class

**Golden Rules for Clean CSS:**
- Put **1 value** in a **Variable** (color, font family, size/spacing token).
- Put **reusable rule sets** in a **Global Class** (referencing Variables).
- Keep Global Classes **non-overlapping** (e.g., base class `.btn` + modifier `.btn--primary`, `.btn--outline`, ordered `.btn--primary` **before** `.btn`).
- Use `local` class **only** for true one-off exceptions (like one hero container's specific background image or one unique alignment tweak).
- Use **Logical Properties** (`inset-inline-start`, `margin-inline-start`, `margin-inline-end`) where RTL mirroring matters; use standard `padding`/`margin`/`border-*` where the V4 schema emits cleaner native CSS without `custom_css` fallback strings.
- Hard cap on Global Classes in Elementor storage: **1000 classes** per site — stay well under **60–120 clean classes** for most client sites!

---

## 4. Standardized V4 Style Tab Controls

Every Atomic Element shares the exact same Style tab groups:
- **Layout**: `display` (block, flex, grid, inline-flex), `flex-direction`, `justify-content`, `align-items`, `flex-wrap`, `gap`, CSS Grid `grid-template-columns`, `grid-template-rows`
- **Spacing**: `padding` and `margin` (using logical properties where supported)
- **Size**: `width`, `min-width`, `max-width`, `height`, `min-height`, `max-height`, `overflow`, `object-fit`, `aspect-ratio`
- **Position**: `position` (`static`, `relative`, `absolute`, `fixed`, `sticky`), `inset`, `z-index` (Note: Atomic containers default closer to plain CSS; explicitly set `relative` when placing `absolute` children!)
- **Typography**: `font-family` (variable), `font-size` (`rem`, `clamp()`, `px`), `font-weight`, `line-height`, `letter-spacing`, `text-align`, `color` (variable), `text-decoration`, `text-transform`
- **Background**: Layered backgrounds (image + gradient overlay + base color — ideal for readable hero text over photos!)
- **Border**: `border-width`, `border-style`, `border-color`, `border-radius` (per-corner)
- **Effects**: `opacity`, `box-shadow`, `filter`, `backdrop-filter`, `transform` (translate, scale, rotate), `transition`
- **Custom CSS** (Pro): Escape hatch for `::before`, `::after`, complex selectors — use sparingly.

---

## 5. Breakpoints & Responsive Editing

Default Elementor breakpoints (configurable in Site Settings → Layout → Breakpoints):
- **Desktop**: `> 1024px` (base styles)
- **Tablet (Portrait)**: `≤ 1024px`
- **Mobile (Portrait)**: `≤ 767px`

Optional extra breakpoints (up to 6 total): `widescreen`, `laptop`, `tablet_extra`, `mobile_extra`.

**Responsive Rules:**
- Style desktop first, then override down at Tablet and Mobile.
- Switch multi-column grids (`repeat(3, 1fr)` → Tablet `repeat(2, 1fr)` → Mobile `1fr`).
- **Always declare `grid-template-rows: auto; grid-auto-rows: auto;`** on single-row `e-grid` containers — Elementor V4 `e-grid` defaults can emit `repeat(2, 1fr)`, creating giant phantom empty rows below cards!
- Switch row flexboxes to `column` on mobile. On **alternating desktop split rows** (Image-Left / Text-Right on rows 2 & 4), add `@media(--mobile) { order: -1; }` on the **text column** so mobile always stacks **Heading/Copy → Image** instead of two back-to-back images.
- **Sticky Theme Builder Headers**: `position: sticky; top: 0;` inside a Theme Builder Header (`<header data-elementor-type="header">`) only sticks inside the header wrapper's own height and scrolls away! Use `position: fixed; inset-block-start: 0; inset-inline-start: 0; inset-inline-end: 0; width: 100%; z-index: 9999;` paired with a decorative `hdr-spacer` container directly underneath matching the header height on Desktop & Mobile (e.g., `97px` / `85px`).
- Reduce section vertical padding on mobile via variables (`--space-section-desktop` → `--space-section-mobile`).
- Scale headings fluidly using `clamp()` or explicit tablet/mobile `font-size` overrides.
- Guarantee touch targets ≥ `44px × 44px` for all buttons, nav links, and form inputs (`height: auto; min-height: 46px;` overrides `.e-form-input-base`'s `36px` default!).
- Keep mobile form placeholders short enough to fit `~290px` width at `390px` viewport without clipping.
- Prefer standard atomic-friendly CSS declarations (`padding`, `border-width`/`border-style`/`border-color`, single-value `gap`) over `padding-block:`/`padding-inline:`/per-side border shorthands to minimize Elementor auto-generating `custom_css` fallback rules with `\n` escapes.
- Prevent horizontal scroll (`overflow-x: clip` / no fixed `px` widths wider than `100%`).

---

## 6. Atomic Data Structure (`_elementor_data` JSON)

Always prefer Elementor MCP's high-level composition abilities (`elementor/build-composition`, `elementor/manage-elements`) over raw JSON. When inspecting or validating trees, understand the native schema:

### Layout Element (`e-div-block`, `e-flexbox`, `e-grid`)
```json
{
  "id": "6edaa5b1",
  "version": "0.0",
  "elType": "e-flexbox",
  "isInner": false,
  "interactions": [],
  "settings": {},
  "editor_settings": { "title": "Hero Section" },
  "styles": {},
  "elements": []
}
```

### Atomic Widget (`e-heading`, `e-paragraph`, `e-button`, `e-image`, etc.)
```json
{
  "id": "662f0d0d",
  "version": "0.0",
  "elType": "widget",
  "widgetType": "e-heading",
  "isInner": false,
  "settings": {
    "tag": { "$$type": "string", "value": "h1" },
    "title": {
      "$$type": "html-v3",
      "value": {
        "content": { "$$type": "string", "value": "Built for clarity" },
        "children": []
      }
    },
    "link": { "$$type": "link", "value": [] }
  },
  "editor_settings": { "title": "Hero Title" },
  "interactions": [],
  "styles": {},
  "elements": []
}
```

### Key Schema Facts
- **IDs**: Unique 7–8 hex characters (`a-f0-9`). Never reuse IDs. After a human edits a page in the editor, **re-read** the page tree before referencing IDs.
- **Typed Values**: Every control value uses `{ "$$type": "<type>", "value": <val> }` (e.g., `string`, `html-v3`, `color`, `size`, `number`, `link`, `query`, `dynamic`, `classes`). Never invent shapes — call `elementor/get-widget-schema` first!
- **Global Classes Storage**: Stored on `e_global_class` posts (`id`, `label`, `type`, `variants`). Elements reference class IDs (e.g., `g-037bb9c`) while the active Kit stores display order, `class_id → label` map, and sync map.
- **Global Variables Storage**: Stored in the active Kit with unique IDs. **Always create Variables BEFORE Classes** so classes can bind to variable IDs cleanly.
- **Two Contexts**: `frontend` (published) vs `preview` (editor draft). Elementor MCP writes drafts/autosaves safely; publishing requires `elementor/publish-document`.

---

## 7. Dynamic Tags, Components & Agent Ready (4.4+)

- **Dynamic Tags in V4**: Bind headings, paragraphs, images, buttons, and links to post titles, excerpts, featured images, site title, ACF/SCF custom fields, and taxonomies. Inspect available tags via `elementor/list-dynamic-tags`.
  - *Gotcha (4.x)*: Binding ACF/SCF URL dynamic tags directly to `e-svg` can render empty in some 4.x builds — test rendered frontend output when wiring dynamic SVGs!
- **Components (Pro)**: Admin-only (`manage_options`). Built exclusively from Atomic Elements. Expose only approved content props (e.g., plan name, price, CTA label) so clients can safely swap content without breaking styling.
- **Agent Ready (4.4+, Free)**: Under **Elementor → Agent Ready**:
  - Scans site across **Find / Read / Act** (score out of 100).
  - Generates `/llms.txt`, `/llms-full.txt`, clean Markdown versions of pages, AI crawler `robots.txt` rules, and read-only WebMCP tools.
  - Every `e-form` automatically registers as a **WebMCP** tool for compatible browser agents.
  - *Gotcha*: Ensure Elementor is **4.4.3+** before enabling Agent Ready (fixes caching Markdown for normal visitors, `noindex` leaks, and login redirects).
