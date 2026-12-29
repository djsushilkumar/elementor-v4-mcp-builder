# Elementor V4 Atomic Page Composition Patterns

Use these lean, semantic Atomic trees when composing sections via `elementor/build-composition` or `elementor/manage-elements`. Keep nesting shallow (≤ 4–5 levels) and always name elements clearly in the Structure panel.

---

## 1. Global Header — Fixed Bar + Zero-JS Mobile Hamburger Drawer (Theme Builder `header` — Pro)
```text
e-div-block [tag=header, class="site-header", position=fixed, top=0, left=0, right=0, z-index=9999, label="hdr-shell"]
└── e-div-block [class="container", display=flex, justify=space-between, align=center, mobile="position: static; min-height: 64px; flex-wrap: nowrap;", label="hdr-row"]
    ├── e-image [alt="[Client] — Home", link="/", width=192px (mobile 148px), label="hdr-logo"]
    ├── e-div-block [tag=nav, display=flex, gap=28px, mobile="display: none;", label="hdr-links"]
    │   └── (4–6 e-button links — Home, About, Services, Pricing, Contact)
    ├── e-button [class="btn btn--primary", mobile="display: none;", text="Free Checkup", link="/contact/", label="hdr-cta"]
    └── e-accordion [default_state="all_collapsed", show_icon=false, display=none, mobile="display: flex; width: auto; position: static; margin-inline-start: auto;", label="mob-acc"]
        └── e-accordion-item [position=static, label="mob-item"]
            ├── e-accordion-item-header [min-height=44px, padding="0 14px", list-style=none, label="mob-btn"]
            │   └── e-accordion-item-title [display=flex, gap=8px, align=center, label="mob-title"]
            │       ├── e-div-block [display=flex, flex-direction=column, gap=4px, label="mob-bars"]  // 3 decorative 18x2px CSS bars
            │       └── e-paragraph [tag=span, text="Menu", label="mob-lbl"]                          // Accessible name!
            └── e-accordion-item-content [position=fixed, inset-block-start=84px, inset-inline=12px, width=auto, z-index=1000, label="mob-content"]
                ├── (6 full-width e-button nav links, min-height: 48px, bottom hairline divider)
                └── e-div-block [stack] → Primary CTA + Secondary CTA (min-height: 46px)

e-div-block [decorative=true, width=100%, height="97px", mobile="height: 85px;", bg=var(--surface-header), label="hdr-spacer"]
```
- **Why `position: fixed` + `hdr-spacer` (NOT `sticky`):** Inside Theme Builder's `<header data-elementor-type="header">` wrapper, `position: sticky` stops sticking at the wrapper's own height (`~97px`). Fixed + an exact-height spacer keeps the bar pinned at `y = 0` on every page and viewport without touching individual pages.
- **Frosted header pill opacity:** Use `0.95–0.98` background opacity + `backdrop-filter: blur(14px)` so scrolled dark text never bleeds behind nav links.
- **Why `e-accordion` for mobile drawer:** Uses native `<details>`/`<summary>` — **zero JS**, zero dependency on a WordPress menu existing, and works cleanly even when `e-svg` icon aliases warn.
- **Mobile drawer overlay rule:** Set `position: static;` on `hdr-row`, `mob-acc`, and `mob-item`, and `position: fixed; inset-block-start: 84px; inset-inline: 12px; width: auto;` on `mob-content` so the drawer renders as a clean full-width floating card on `390px` viewports instead of a narrow inline box.

---

## 2. Hero Section — Split Editorial (Preferred Default)
```text
e-div-block [tag=section, class="section", label="Hero Section"]
└── e-grid [class="container split-hero", cols="1.1fr 0.9fr", tablet="1fr", gap=var(--space-8), align=center]
    ├── e-flexbox [class="stack-md", label="Hero Copy"]
    │   ├── e-heading [tag=h1, label="Hero Title"]            // Only 1 H1 per page!
    │   ├── e-paragraph [class="text-lead text-muted", label="Hero Lead"]
    │   └── e-flexbox [class="cluster", gap=var(--space-4), wrap=wrap, label="Hero Actions"]
    │       ├── e-button [class="btn btn--primary", label="Primary CTA"]
    │       └── e-button [class="btn btn--secondary", label="Secondary CTA"]
    └── e-div-block [class="media-frame media-4-3", label="Hero Media Frame"]
        └── e-image [class="img-cover", loading=eager, fetchpriority=high, alt="...", label="Hero Image"]
```

### Alternative: Hero Section — Full-Bleed Photo + Layered Overlay
```text
e-flexbox [tag=section, class="hero-overlay", min-height="80vh", align=center, label="Full-Bleed Hero"]
  // Style → Background: Layer 1 gradient scrim (≥4.5:1 contrast), Layer 2 hero photo (cover, center)
└── e-div-block [class="container", label="Hero Inner"]
    └── e-flexbox [class="stack-md container--narrow", label="Hero Content"]
        ├── e-heading [tag=h1, class="text-inverse", label="Hero Title"]
        ├── e-paragraph [class="text-lead text-inverse", label="Hero Lead"]
        └── e-button [class="btn btn--inverse", label="Primary CTA"]
```

---

## 3. Services / Features Grid (`e-grid` + Reusable `.card`)
```text
e-div-block [tag=section, class="section section--surface", label="Services Section"]
└── e-flexbox [class="container stack-lg", label="Services Container"]
    ├── e-flexbox [class="stack-sm container--narrow", label="Services Header"]
    │   ├── e-heading [tag=h2, label="Services Heading"]
    │   └── e-paragraph [class="text-muted", label="Services Intro"]
    └── e-grid [class="grid-3", cols="repeat(3, 1fr)", rows="auto", auto-rows="auto", tablet="repeat(2, 1fr)", mobile="1fr", gap=var(--space-6), label="Services Grid"]
        ├── e-flexbox [tag=article, class="card card--bordered stack-sm", label="Service Card 1"]
        │   ├── e-svg [class="icon-md", aria-hidden="true", label="Service Icon"] // FA7 SVG library or clean outline SVG
        │   ├── e-heading [tag=h3, class="heading-sm", label="Service Title"]
        │   ├── e-paragraph [class="text-muted", label="Service Description"]
        │   └── e-button [class="btn btn--secondary", text="Learn more", link="/services/...", label="Service Link"]
        └── (Repeat 2 more cards with same classes; consider converting to Reusable Component if Pro!)
```
> Always declare `grid-template-rows: auto; grid-auto-rows: auto;` on single-row `e-grid` containers to prevent phantom blank rows.

---

## 4. Feature Checklist (Elementor 4.4+ Atomic `e-list`)
```text
e-list [class="stack-sm", label="Benefits List"]
├── item (li) → e-flexbox [class="cluster", gap=var(--space-3), align=start]
│   ├── e-svg [class="icon-sm", color=var(--color-primary), aria-hidden="true"]
│   └── e-paragraph [text="Concrete benefit statement without fluff."]
└── (Repeat items cleanly inside e-list)
```
> On Elementor `< 4.4`, use an `e-flexbox` column of `e-flexbox` rows (`e-svg` + `e-paragraph`) with semantic `ul` / `li` HTML tags.

---

## 5. FAQ Section (`e-accordion` with Schema, 4.3+/4.4+)
```text
e-div-block [tag=section, class="section", label="FAQ Section"]
└── e-grid [class="container", cols="0.4fr 0.6fr", tablet="1fr", gap=var(--space-8), label="FAQ Split"]
    ├── e-flexbox [class="stack-sm", position=sticky (desktop), label="FAQ Heading"]
    │   ├── e-heading [tag=h2, label="FAQ Title"]
    │   └── e-paragraph [class="text-muted", label="FAQ Subtext"]
    └── e-accordion [faq_schema=true, first_open=true, label="FAQ Accordion"]
        └── (4–7 real client questions; style Selected state & open/closed icons in 4.4+)
```

---

## 6. Contact / Lead Capture Section (`e-form`, Pro — Auto WebMCP in 4.4+)
```text
e-div-block [tag=section, class="section section--surface", label="Contact Section"]
└── e-grid [class="container", cols="0.45fr 0.55fr", tablet="1fr", gap=var(--space-8), label="Contact Split"]
    ├── e-flexbox [class="stack-md", label="Contact Details"]
    │   ├── e-heading [tag=h2, label="Contact Heading"]
    │   ├── e-paragraph [class="text-muted", label="Contact Intro"]
    │   └── (e-list with clickable tel:, mailto:, address/hours)
    └── e-div-block [class="card card--bordered", label="Contact Form Card"]
        └── e-form [label="Contact Form", redirect_after_submit="/thank-you" (4.4+)]
            ├── Visible labels for Name, Email, Phone (optional), Message (`height: auto; min-height: 46px;`, short `390px` placeholders)
            ├── Action button matching page CTA ("Request a Quote")
            ├── e-form-success-message
            └── e-form-error-message
```

---

## 7. Closing CTA Band
```text
e-div-block [tag=section, class="section section--dark", label="Final CTA Section"]
└── e-flexbox [class="container stack-md", align=center, text-align=center, label="CTA Inner"]
    ├── e-heading [tag=h2, class="text-inverse", label="CTA Title"]
    ├── e-paragraph [class="text-lead text-inverse container--narrow", label="CTA Subtitle"]
    └── e-button [class="btn btn--inverse", text="Book a Consultation", link="/contact", label="CTA Button"]
```

---

## 8. Global Footer (Theme Builder `footer` — Pro)
```text
e-div-block [tag=footer, class="section section--dark site-footer", label="Site Footer"]
└── e-flexbox [class="container stack-lg", label="Footer Inner"]
    ├── e-grid [cols="1.5fr 1fr 1fr 1fr", rows="auto", auto-rows="auto", tablet="repeat(2, 1fr)", mobile="1fr", gap=var(--space-7), label="Footer Columns"]
    │   ├── Brand column (Logo inverse + 1-line summary + social icons)
    │   ├── Company links (Home, About, Work, Blog)
    │   ├── Services links
    │   └── Contact (mailto:, tel:, city/address)
    ├── e-divider [color=rgba(255,255,255,0.14)]
    └── e-flexbox [class="cluster", justify=space-between, wrap=wrap, label="Footer Legal"]
        ├── e-paragraph [class="text-sm text-inverse", text="© [Year] [Client Name]. All rights reserved."]
        └── e-flexbox [class="cluster", gap=var(--space-5)] → Privacy Policy / Terms links
```

---

## 9. Whole-Website Sitemaps & Inner-Page Blueprints

Pick the closest archetype, confirm slugs with the client, and reuse 90%+ of Homepage Global Classes across every page:

### Recommended Sitemaps by Site Type
| Site Type | Core Pages | Optional Pages |
| :--- | :--- | :--- |
| **Local Service / Clinic / Trade** | Home, About, Services (+ detail pages), Contact | Reviews/Results, Pricing, FAQ, Blog |
| **Hospitality / Hotel / Dining** | Home, Rooms/Menu, Gallery/Experiences, Location/About, Booking/Contact | Dining/Events, Policies/House Rules |
| **SaaS / B2B / Tech** | Home, Product/Features, Pricing, About, Contact/Demo | Case Studies, Integrations, Docs/Blog |
| **Agency / Studio / Portfolio** | Home, Work (+ Case Study template), Services, About, Contact | Insights/Blog, Pricing/Process |
| **Ecommerce (WooCommerce)** | Home, Shop, Product Single, Cart, Checkout, My Account, About, Contact | Shipping/Returns, FAQ |

> **Always include:** `Privacy Policy` (assign in `page_for_privacy_policy`), `Terms` (or Booking/Refund Terms), `Thank You` (for form redirect), and a clean `404` page (Pro Theme Builder). Never publish placeholder legal policies without owner-approved terms!

### Inner-Page Section Blueprints (Lean, High-Converting)
- **About**: Compact Hero (`H1` mission statement) → Story Split (`4:3` real photo + copy) → Values/Principles (`grid-3` or `e-list`) → Team/Credentials → Closing CTA.
- **Service / Offering Detail**: Hero (`H1` + primary CTA) → Who It's For / Problem → Deliverables (`e-list` or `grid-3`) → Process (only if sequential) → Proof/Testimonial → FAQ (`e-accordion`) → Closing CTA.
- **Work / Gallery / Rooms**: Compact Hero → Filterable Grid (`e-grid` or `e-collection-loop` Pro; consistent `aspect-ratio` + `object-fit: cover`) → Featured Spotlight → Closing CTA.
- **Pricing**: Compact Hero → Tier Cards (`grid-3`, `margin-top: auto` on buttons for aligned bottoms) → Comparison Table/Checklist → Billing FAQ (`e-accordion`) → Closing CTA.
- **Contact**: Compact Hero → Split (`tel:`, `mailto:`, address, hours + `e-form` or booking CTA) → Optional Map (`e-google-maps`) → Short Response-Time Note.
- **Legal (Privacy / Terms)**: Narrow Reading Container (`container--narrow`, `≤ 740px`, `text-align: left`) → `H1` + Effective Date → Clear `H2` sections with `e-paragraph` / `e-list` → Real Contact Block.
- **Thank You / 404**: Centered `stack-md` band → Clear confirmation or `"Page not found"` (`H1`) → 1–2 recovery buttons (`Back to Home`, `Contact Us`).
