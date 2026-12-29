# Elementor V4 Atomic Page Composition Patterns

Use these lean, semantic Atomic trees when composing sections via `elementor/build-composition` or `elementor/manage-elements`. Keep nesting shallow (≤ 4–5 levels) and always name elements clearly in the Structure panel.

---

## 1. Global Header (Theme Builder `header` — Pro)
```text
e-flexbox [tag=header, class="site-header", label="Site Header"]
└── e-flexbox [class="container cluster", justify=space-between, align=center]
    ├── e-image [alt="[Client] — Home", link="/", width=~140-180px SVG/WebP, label="Site Logo"]
    ├── e-flexbox [tag=nav, class="cluster", gap=var(--space-6), aria-label="Primary", label="Main Nav"]
    │   └── (4–6 nav links or allowlisted V3 nav-menu for built-in mobile drawer)
    └── e-button [class="btn btn--primary", text="Book a Consultation", link="/contact", label="Header CTA"]
```
- **Mobile (≤ 767px)**: Collapse links into accessible drawer/menu widget; ensure touch targets ≥ `44px`.
- **Sticky**: Set `position: sticky; top: 0; z-index: 100` with `background: var(--color-bg)` and `1px` bottom border `var(--color-border)`.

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
    └── e-grid [class="grid-3", cols="repeat(3, 1fr)", tablet="repeat(2, 1fr)", mobile="1fr", gap=var(--space-6), label="Services Grid"]
        ├── e-flexbox [tag=article, class="card card--bordered stack-sm", label="Service Card 1"]
        │   ├── e-svg [class="icon-md", aria-hidden="true", label="Service Icon"] // FA7 SVG library or clean outline SVG
        │   ├── e-heading [tag=h3, class="heading-sm", label="Service Title"]
        │   ├── e-paragraph [class="text-muted", label="Service Description"]
        │   └── e-button [class="btn btn--secondary", text="Learn more", link="/services/...", label="Service Link"]
        └── (Repeat 2 more cards with same classes; consider converting to Reusable Component if Pro!)
```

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
            ├── Visible labels for Name, Email, Phone (optional), Message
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
    ├── e-grid [cols="1.5fr 1fr 1fr 1fr", tablet="repeat(2, 1fr)", mobile="1fr", gap=var(--space-7), label="Footer Columns"]
    │   ├── Brand column (Logo inverse + 1-line summary + social icons)
    │   ├── Company links (Home, About, Work, Blog)
    │   ├── Services links
    │   └── Contact (mailto:, tel:, city/address)
    ├── e-divider [color=rgba(255,255,255,0.14)]
    └── e-flexbox [class="cluster", justify=space-between, wrap=wrap, label="Footer Legal"]
        ├── e-paragraph [class="text-sm text-inverse", text="© [Year] [Client Name]. All rights reserved."]
        └── e-flexbox [class="cluster", gap=var(--space-5)] → Privacy Policy / Terms links
```
