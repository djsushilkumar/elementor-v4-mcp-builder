# Visual Design, Layout & Copywriting Standards

Every website built with this skill must look **custom-designed by a senior studio**, tailored to the client's specific industry — never like an AI template or cookie-cutter Elementor starter kit.

---

## 1. Anti-Template ("No AI Slop") Discipline

Before building, inspect your planned design tokens and layout against these common AI clichés. Unless the **client's brief explicitly asks for them**, avoid:

1. **Default palettes**: Warm cream (`#F4F1EA`) + terracotta (`#D97757`), or pure black (`#000`/`#0B0B0B`) + neon acid green, or generic purple-to-blue gradients. Derive the palette from the client's real world (e.g., coastal blue/sand for hospitality, mineral sage/slate for architecture, deep forest/brass for legal/wealth, crisp white/cobalt for engineering).
2. **SaaS-card sameness**: Do NOT chop every single section into identical 3-column rounded white boxes with the exact same `border-radius` and `box-shadow`. Vary rhythm across sections (full-bleed editorial split → open hairline list → typographic pull-quote → bento/asymmetric photo grid → dark contrast band).
3. **Typography tells**:
   - Do NOT put one random word in a headline in *italic* or a different color unless the brand specifically uses it.
   - Do NOT sprinkle `ALL-CAPS TRACKED EYEBROW` pills above every single `H2`.
   - Do NOT append `→` arrows to every button and link.
   - Do NOT use `01 / 02 / 03` badges unless the content is genuinely an ordered sequence (process steps, timeline).
   - Do NOT join metadata with `A · B · C` dots everywhere.
4. **Decorative motion overload**: Do NOT put fade-and-slide-up entrance animations on every section or bounce hover effects on every card. Reserve subtle transitions (`150ms–250ms ease`) for interactive feedback (buttons, links, accordions, tabs) and at most one intentional hero moment.

---

## 2. Two-Pass Design Planning (Before Touching MCP!)

### Pass 1: Compact Design Concept
Draft a brief visual plan specific to the client:
- **Color Palette** (4–6 core named hex values + dark/light neutrals + verified WCAG contrast ≥ 4.5:1)
- **Typography Pairing** (1–2 deliberate Google/custom fonts — avoid defaulting blindly to Inter + Playfair for every site; pick fonts that fit the craft)
- **Page Rhythm & Wireframe** (section order + alternating background surfaces + alignment strategy: left-aligned body/hero vs selective centered headers)
- **Memorable Signature Element** (one strong focal point — e.g., dramatic editorial typography, full-bleed architectural photography, clean asymmetric bento showcase, interactive comparison tabs — keep everything else quiet and disciplined!)

### Pass 2: Brief Critique
Ask: *"Would I produce this exact same palette, font pair, and card layout for a completely different industry?"* If yes, revise the generic part before writing a single Variable or Class in Elementor.

---

## 3. Proven Typography Pairings by Industry

Choose fonts available in WordPress/Elementor Google Fonts (or client's custom uploaded `.woff2` fonts):

| Industry / Mood | Display Font | Body Font | Radius Character |
| :--- | :--- | :--- | :--- |
| **Architecture / Interior / Real Estate** | Cormorant Garamond / Syne / Space Grotesk | DM Sans / Plus Jakarta Sans | Sharp `0px`–`4px` |
| **Healthcare / Dental / Wellness** | Fraunces / Lora / Plus Jakarta Sans | Source Sans 3 / Nunito Sans | Soft `12px`–`20px` |
| **Law / Finance / Advisory** | Newsreader / Libre Baskerville | Public Sans / IBM Plex Sans | Crisp `2px`–`6px` |
| **SaaS / Engineering / B2B Tech** | Plus Jakarta Sans / Outfit / Bricolage Grotesque | Inter / IBM Plex Sans / Geist | Clean `6px`–`12px` |
| **Hospitality / Dining / Artisan** | Playfair Display / Instrument Serif | Work Sans / Karla | Classic `2px`–`8px` |
| **Fitness / Automotive / Trade** | Barlow Condensed / Oswald /Archivo | DM Sans / Roboto | Strong `0px`–`6px` |
| **Creative Agency / Portfolio** | Instrument Serif / Syne / Unbounded | Manrope / Satoshi / DM Sans | Intentional contrast |

**Typography Hygiene:**
- Body copy size: `16px`–`18px` (`1rem`–`1.125rem`), line-height `1.55`–`1.7` (serif slightly looser).
- Maximum reading width: `55–75ch` (`max-width: 68ch` or `680px` on body text containers).
- Headings: tight line-height (`1.05`–`1.2`), slightly negative letter-spacing (`-0.02em` on large `H1`/`H2`).
- Strict **SEO Heading Hierarchy**: Exactly **ONE `<h1>`** per page; never skip levels (`H1 → H2 → H3`, don't jump `H1 → H4` for visual size — use CSS class `.heading-sm` instead of changing semantic tag!).

---

## 4. Section Cadence & Conversion Architecture

A high-converting homepage balances clarity, visual variety, and breathing room:

1. **Header (Global Theme Builder)**: Logo left, 4–6 concise nav links center/right, 1 clear primary CTA button. Mobile hamburger menu with crisp accessible drawer. Sticky with subtle backdrop/border on scroll.
2. **Hero (Above the Fold)**: Clearly answers *"What is this, who is it for, and what should I do next?"* within 3 seconds. Headline (`H1`), 1–2 line lead, primary CTA (+ optional quiet secondary link), and ONE compelling visual (real photography, product shot, or editorial framing).
3. **Social Proof / Trust Strip**: Client logos, certifications, rating badge, or concise key credentials — quiet, muted styling so it supports rather than shouts.
4. **Core Offering / Services**: Clear scannable structure (asymmetric split rows, crisp hairline grid, or clean cards — max 3–6 items on homepage, linking to detail pages).
5. **Process / How It Works** *(only if sequential!)*: 3–4 numbered steps showing how effortless it is to work with the client.
6. **Differentiator / Feature Spotlight**: Alternating image + copy split sections with varied visual pacing (avoid identical 50/50 boxes repeated endlessly).
7. **Proof (Case Studies / Testimonials / Results)**: Real specific outcomes, full names/roles/companies (or authentic placeholders flagged clearly for client replacement).
8. **FAQ (`e-accordion` with Schema)**: 4–7 real objection-handling questions. First item can start open for readability.
9. **Closing CTA Band**: Strong high-contrast band (e.g., `--color-surface-dark` or `--color-primary`) with a single focused headline, short reassurance line, and action button.
10. **Footer (Global Theme Builder)**: Brand summary + logo, 2–3 logical link columns, contact details (clickable `tel:` and `mailto:`), legal links (Privacy, Terms), copyright.

**Surface Alternation Pattern** (creates natural visual rhythm without borders everywhere):
`Hero (Light / Full Photo)` → `Trust (Light Alt)` → `Services (Base)` → `Spotlight (Surface Tint)` → `Proof (Base)` → `FAQ (Surface Alt)` → `CTA (Dark / Brand)` → `Footer (Dark)`

---

## 5. Conversion Copywriting Rules

- **Write real, grounded copy** specific to the client's niche — NEVER leave "Lorem ipsum dolor sit amet" or fake buzzwords ("Unleash next-gen synergy", "Elevate your experience", "Revolutionary solutions").
- **Active, concrete headlines**: State the outcome clearly (*"Custom kitchens built to fit your home"* beats *"Crafting culinary dreams"*).
- **CTAs say what happens**: `"Book a free consultation"`, `"Request a quote"`, `"View pricing"`, `"Call +91 ..."` — NOT vague `"Submit"` or `"Click here"`.
- **Keep names consistent**: If the button says `"Schedule a demo"`, the form heading & thank-you message say `"Demo scheduled"`.
- **Short scannable copy**: 1–2 sentences per paragraph on landing pages; front-load the key benefit in every heading and card.
- **No unverified claims**: Never fabricate fake stats (`"10,000+ happy clients"`, `"#1 rated"`, `"99.9% uptime"`) or fake awards! Use either client-provided facts or clearly bracketed placeholders like `[Insert client count / review score]` flagged in your handoff notes.
- **Accessibility & Microcopy**: Every form field has a visible `<label>` (never placeholder-only!), clear inline error text, and specific submit feedback.
