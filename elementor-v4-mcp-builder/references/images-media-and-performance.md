# Images, Media & Performance Guide (Elementor V4)

Weak, stretched, mismatched, or unoptimized images destroy an otherwise great Elementor build. Treat visual media as a first-class engineering deliverable.

---

## 1. Media Sourcing & Upload Workflow

Always follow this priority order:
1. **Existing client assets first**: Call `elementor/list-assets` to inspect logos, brand photos, team headshots, product shots, and SVGs already in the WordPress Media Library.
2. **Generate or source cohesive custom imagery**:
   - Use image generation tools (if available in your agent environment) OR licensed stock imagery matching ONE consistent **art direction** (same lighting warmth, color grading, lens depth, and subject environment across all images on the site!).
   - Never mix sterile white-background stock cutouts with warm moody editorial photography on the same page.
3. **Upload natively to WordPress Media Library**:
   - Elementor **4.4+ MCP** supports uploading images directly to the Media Library — always use Media Library attachments (`image_id`) rather than hotlinking external temporary URLs!
   - If your MCP connection lacks direct upload, save/stage image specs with exact pixel dimensions, filenames, alt text, and placement slots for the user to upload (or use Angie / WP REST `/wp/v2/media`).

---

## 2. Exact Image Dimensions, Aspect Ratios & Formats

| Placement Slot | Recommended Aspect Ratio | Export Width (px) | Format | Max Target Size | Loading |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Hero Full-Bleed Background** | `16:9` (desktop) | `1920 × 1080` | WebP / AVIF | ≤ 220 KB | **Eager** (`fetchpriority="high"`) |
| **Hero Split Visual (Right/Left)** | `4:3` or `4:5` | `1200 × 900` or `960 × 1200` | WebP / AVIF | ≤ 150 KB | **Eager** (`fetchpriority="high"`) |
| **Feature / Spotlight Split** | `4:3` or `1:1` | `1000 × 750` or `1000 × 1000` | WebP / AVIF | ≤ 120 KB | Lazy |
| **Service / Blog Card Thumbnail** | `16:10` or `3:2` | `800 × 500` or `900 × 600` | WebP / AVIF | ≤ 80 KB | Lazy |
| **Team / Portrait / Headshot** | `4:5` or `1:1` | `600 × 750` or `600 × 600` | WebP / AVIF | ≤ 60 KB | Lazy |
| **Client Logo / Partner Mark** | Original SVG | Vector SVG (or 2x PNG) | SVG / WebP | ≤ 15 KB | Lazy |
| **Site Favicon** | `1:1` | `512 × 512` | PNG / WebP | ≤ 30 KB | Head |
| **Open Graph Social Share** | `1.91:1` | `1200 × 630` | JPG / WebP | ≤ 150 KB | Meta |

**CRITICAL Responsive Cropping Rules:**
- Set explicit `aspect-ratio` + `object-fit: cover` on `e-image` containers inside grids/cards so ALL cards align evenly regardless of raw photo dimensions.
- On **human portraits**, set `object-position: center top` (or `50% 20%`) so heads and faces are **never cropped off**!
- Never stretch small images beyond `1×` native resolution. Never load a `4000px` 6 MB raw camera photo into a `300px` card!

---

## 3. Text Over Images: Mandatory Contrast Overlay

Whenever placing text on top of a hero or banner photo (or background video):
- Add a **layered background** in Elementor V4 Style → Background:
  - Layer 1 (top): Gradient scrim — e.g. `linear-gradient(90deg, rgba(15,23,42,0.78) 0%, rgba(15,23,42,0.45) 55%, rgba(15,23,42,0.15) 100%)` for left-aligned text, OR uniform `rgba(0,0,0,0.52)` for centered text.
  - Layer 2 (bottom): The photo (`background-size: cover`, `background-position: center`).
- Verify headline & body text maintain **≥ 4.5:1 contrast** against the *brightest* area behind the text!
- For **background videos**, ALWAYS provide a lightweight **poster image** fallback (shows instantly before video loads and respects mobile/data-saver/reduced motion) + muted autoplay loop + accessible pause/play toggle button.

---

## 4. SVG Icon Hygiene (Elementor 4.4+ Font Awesome 7 & Custom SVGs)

- Prefer the built-in **Font Awesome 7 SVG Icon Library** (Elementor 4.4+) or clean single-weight Lucide/Phosphor-style outline SVGs (`stroke-width: 1.5`–`2`, matching `viewBox="0 0 24 24"`).
- **Keep icon style consistent** across the whole website — never mix filled solid cartoon icons, thin outline icons, and emojis!
- Use `currentColor` for `fill` or `stroke` so the `e-svg` element recolors effortlessly from Global Classes/Variables.
  - *Gotcha*: Hardcoded `fill="#000000"` inside an uploaded SVG overrides Elementor's Text Color setting! Strip hardcoded colors before uploading.
- Mark purely decorative icons with `aria-hidden="true"`. Standalone icon-only buttons MUST have an `aria-label`.
- Sanitize all custom SVGs (no `<script>`, no embedded raster `<image>`, no event handlers).

---

## 5. SEO, Accessibility & Alt Text Standards

- **Descriptive filenames** before upload: `modern-dental-clinic-reception.webp` (NOT `IMG_4920.webp` or `image1.png`).
- **Alt text**:
  - Informative photos: describe what's shown + natural context (`"Architectural steel staircase inside sunlit studio"`), ≤ 125 chars, no `"image of..."` filler, no keyword stuffing.
  - Decorative shapes/patterns/dividers: empty `alt=""`.
  - Logo in header link: `"Acme Studio — Home"`.
- **WCAG AA Color Contrast**:
  - Normal text (`< 24px` or `< 19px` bold): **≥ 4.5:1**
  - Large text (`≥ 24px` or `≥ 19px` bold) & UI borders/icons: **≥ 3:1**
- **Keyboard Focus**: Never remove focus outlines globally without replacing with a crisp `:focus-visible` style in Default Styles.

---

## 6. Performance & Elementor 4.4 Agent Ready Launch QA

### Core Web Vitals Checklist
- [ ] **LCP (< 2.5s)**: Hero image is eager-loaded (NOT lazy), sized ≤ 1920px WebP/AVIF, compressed; no giant render-blocking sliders/videos above the fold. Verify `fetchpriority="high"` is on the hero photo rather than the header logo (`e-image` has no native `fetchpriority` control).
- [ ] **CLS (< 0.1)**: All images have explicit `width`/`height` or `aspect-ratio`; fonts use `font-display: swap` (or preloaded local `.woff2`).
- [ ] **INP (< 200ms)**: Minimal JS bloat; native V4 Atomic Elements instead of heavy third-party widget packs; clean shallow DOM tree.
- [ ] **Single Cache Stack & No FOUC**: Keep **one** caching/optimization plugin (overlapping optimizers that defer Elementor CSS behind interaction cause unstyled first-paint FOUC). Avoid async/critical-CSS modes that flash V4 layouts; clear Elementor cache and page cache after publishing.
- [ ] **No 404s or Mixed Content**: Confirm every asset loads via HTTPS with HTTP 200 (zero broken image URLs or orphaned `post-*.css` 404s).
- [ ] **Media Library Alt Backfill**: Audit `/wp-json/wp/v2/media` and backfill blank alt text on real photos (skip internal `Elementor-post-screenshot_*.png` files).

### Elementor 4.4+ Agent Ready Check (Optional Client Bonus)
After visual QA passes on Elementor **4.4.3+**:
- Run **Elementor → Agent Ready → Readiness Score** to inspect **Find / Read / Act** scores (trigger `action: "run"` once and poll with `action: "read"` if your client times out).
- Enable **llms.txt** and **Markdown pages** only if the client wants AI discoverability (note: confirm `noindex` pages remain excluded — fixed in 4.4.3!).
- Verify every **Atomic Form (`e-form`)** has clear field labels & descriptions so automatic **WebMCP** discovery works cleanly.
- Configure **Bot Access** rules in `robots.txt` per client preference (Search / Answer / Train).
