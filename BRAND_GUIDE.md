# ZushaTools — Master Brand Guide

**Version:** 1.2 | **Status:** Final consolidated reference | **Date:** 2026-12-14  
**Approved identity:** Variation 01 — Intelligent Technology / Teal & Lime  
**Purpose:** One source of truth for humans, designers and coding agents.

This guide consolidates the approved v1.1 PDF and Markdown guide and retains their visual identity. The additional implementation rules are practical defaults, not a rebrand. Variations 02 and 03 are not approved. No other brand guide or separate token file is required to implement these standards.

## 0. Start here — instructions for every project

1. Read this file before designing, writing customer-facing content or implementing UI.
2. Identify the deliverable: spreadsheet, dashboard, app, website, marketplace listing, banner or document.
3. Apply the approved colors, typography, logo and semantic roles in this guide. Reuse the existing project's components and tokens where consistent with this guide; avoid duplicate systems.
4. Make the product simple, intuitive, useful and accessible. Functionality comes before decoration.
5. Verify the actual output against the release checklist in section 12 before claiming completion.

**Priority:** Correct functionality, safety and accessibility first; explicit owner-approved requirements next; this guide for all brand decisions; project-specific design defaults last. Do not silently change the brand or scope. If an existing product conflicts with the guide, document the conflict and propose the smallest compatible correction. Do not rewrite working business logic merely to apply branding.

**Agent usage:** Place this file at the project root as `BRAND_GUIDE.md` and reference it in the agent's project instructions (for example `AGENTS.md`). Markdown does not automatically configure an agent; instruct the agent to read it. The fenced SVG and CSS blocks below are ready to extract into source files when needed.

## 1. Brand at a glance

| Attribute | Approved standard |
|---|---|
| Brand name | ZushaTools — exact capitalization |
| Brand tagline | Clarity in every click. |
| Supporting line | Digital tools for work and everyday life. |
| Positioning | Accessible Premium: premium presentation, practical functionality, approachable pricing |
| Brand promise | Make complex everyday tasks simpler |
| Personality | Intelligent, clear, reliable, practical, friendly, optimistic |
| Audience | International individuals, students, freelancers, professionals, entrepreneurs, small businesses and teams |
| Scope | Etsy and future marketplaces; spreadsheets, planners, trackers, calculators, templates and interactive digital tools as the catalogue develops |
| Design language | Minimal, modern, geometric, clean, purposeful |
| Brand font | Inter; Arial or system sans-serif fallback |
| Marketing theme | Light dominant; dark shop icon |
| Product theme | Light by default; approved dark theme where appropriate |
| Customer-facing language | Plain, professional English |

Do not invent claims, sales numbers, testimonials, product functionality, compatibility or guaranteed outcomes. Communicate benefits, what is included, setup requirements and limitations honestly.

## 2. Official colors

| Color | HEX | RGB | Role |
|---|---|---|---|
| Deep Teal | `#006D63` | 0, 109, 99 | Primary actions, active states, key graphics |
| Forest Ink | `#142E2C` | 20, 46, 44 | Main text, logo background, strong hierarchy |
| Electric Lime | `#D7F56B` | 215, 245, 107 | Signature accent, selective highlights |
| Warm Ivory | `#F8F6EF` | 248, 246, 239 | Main light canvas |
| Paper White | `#FFFFFF` | 255, 255, 255 | Cards, product surfaces |
| Muted Slate | `#526662` | 82, 102, 98 | Secondary text |

**Marketing balance:** approximately 60% light neutrals, 25% ink, 10% teal, 5% lime. This is a compositional starting point, not a required pixel ratio. Use flat colors, whitespace and simple geometric shapes. Keep lime as a signature accent; never use it as small text on a white or ivory background. Use dark text on lime and white text on deep teal. Functional status colors are allowed as defined in section 5, not as replacement brand colors. Exact HEX values override colors sampled from generated raster assets.

## 3. Logo identity and reproducible master

The approved mark is the original **Modular Z**: two geometric pieces in warm ivory and electric lime, on a Forest Ink square. Preserve the geometry. Do not stretch, rotate, trace a generated approximation, randomly recolor, add shadows, gradients, strokes or effects.

| Rule | Standard |
|---|---|
| Shop icon | Dark square background; original Modular Z centered |
| Clear space | At least one-quarter icon tile width around a lockup |
| Suggested minimum icon | 24 px; check legibility at real size |
| Suggested minimum full lockup | 160 px |
| Wordmark | `ZushaTools`, Inter Bold 700, exact capitalization |
| Light lockup | Dark tile / original mark with Forest Ink wordmark |
| Dark lockup | Original mark and Warm Ivory wordmark; preserve tile contrast |
| Transparent / monochrome | Only when necessary; retain original paths; ensure contrast |

### Exact editable SVG — copy directly

The following is the original vector master, not a new interpretation. Save it as `zushatools-logo.svg` and render to the required PNG dimensions. Increase output resolution through vector rendering, not raster stretching. For a transparent symbol, remove only the background `rect`; for a one-color mark, change both path fills to the same approved contrasting color. Keep the paths and transforms intact.

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="500" height="500" viewBox="0 0 500 500"><rect x="0" y="0" width="500" height="500" rx="0" fill="#142E2C"/><g transform="translate(55,55) scale(3.25)"><path fill="#F8F6EF" d="M24 24 H96 V41 L52 79 L38 65 L65 42 H24 Z"/><path fill="#D7F56B" d="M24 81 L38 69 L49 81 H96 V98 H24 Z"/></g></svg>
```

For new artwork this vector is authoritative. The previously selected 1254 × 1254 raster shop logo has minor shape and color differences; it may remain on the current storefront. The actual uploaded live logo was not retrieved. This file contains the vector master, not the old raster binary.

## 4. Typography, spacing and layout

| Style | Size (px) | Weight |
|---|---:|---:|
| Display / marketing headline | 48 | 700 |
| Main page heading | 32 | 700 |
| Section heading | 24 | 600–700 |
| Intermediate heading (optional) | 20 | 600 |
| Standard body | 16 | 400 |
| Compact labels / body | 14 | 400–500 |
| Caption | 12 | 400–500 |

Font stack: `Inter, Arial, sans-serif`. Approved weights: 400 regular, 500 medium, 600 semibold, 700 bold. Body line height 1.4–1.6. Use sentence case and readable text, not all caps everywhere. Adapt sizes to the medium and viewport; do not force web pixel sizes into a spreadsheet or print document. Use native units there and preserve the hierarchy.

| Layout token | Values (px) |
|---|---|
| Spacing | 4, 8, 12, 16, 24, 32, 48, 64 |
| Corner radii | 4, 8, 12, 16, 24 |

Use an 8 px rhythm with 4 px fine details. Recommended defaults: 8 px controls, 12 px cards, 16 px section padding (increase to 24 or 32 when space permits). These component defaults are implementation guidance, not fixed requirements. Avoid unnecessary cards, overly rounded elements and heavy shadows. Use alignment and whitespace before decorative borders. Use real text rather than images of text when feasible.

## 5. Semantic color system — light and dark

| Token | Light | Dark | Use |
|---|---|---|---|
| canvas | `#F8F6EF` | `#102321` | Page background |
| surface | `#FFFFFF` | `#142E2C` | Cards, tables, panels |
| text | `#142E2C` | `#F8F6EF` | Primary content |
| text-muted | `#526662` | `#B1C5BF` | Secondary content |
| brand | `#006D63` | `#81D8C4` | Primary action and selection |
| on-brand | `#FFFFFF` | `#102321` | Text on brand fill |
| accent | `#D7F56B` | `#D7F56B` | Signature highlight |
| on-accent | `#142E2C` | `#102321` | Text on accent fill |
| border | `#DCE6E0` | `#33514C` | Decorative dividers |
| control-border | `#738A81` | `#809D94` | Visible control boundaries |
| success | `#176B43` | `#83E3AD` | Positive status |
| warning | `#805000` | `#F7C56A` | Attention / warning |
| error | `#B4233B` | `#FF9AA9` | Error / destructive status |
| info | `#2457A7` | `#A4C9FF` | Information |

### Copy-ready CSS tokens

Use the following as the canonical implementation values. Map to the framework's theme system if needed. Do not create competing palettes. Theme selection must update all semantic roles, not just the canvas.

```css
:root {
  --zt-canvas: #F8F6EF;
  --zt-surface: #FFFFFF;
  --zt-text: #142E2C;
  --zt-text-muted: #526662;
  --zt-brand: #006D63;
  --zt-on-brand: #FFFFFF;
  --zt-accent: #D7F56B;
  --zt-on-accent: #142E2C;
  --zt-border: #DCE6E0;
  --zt-control-border: #738A81;
  --zt-success: #176B43;
  --zt-warning: #805000;
  --zt-error: #B4233B;
  --zt-info: #2457A7;
  --zt-font: Inter, Arial, sans-serif;
}
[data-theme="dark"] {
  --zt-canvas: #102321;
  --zt-surface: #142E2C;
  --zt-text: #F8F6EF;
  --zt-text-muted: #B1C5BF;
  --zt-brand: #81D8C4;
  --zt-on-brand: #102321;
  --zt-accent: #D7F56B;
  --zt-on-accent: #102321;
  --zt-border: #33514C;
  --zt-control-border: #809D94;
  --zt-success: #83E3AD;
  --zt-warning: #F7C56A;
  --zt-error: #FF9AA9;
  --zt-info: #A4C9FF;
}
```

### Accessibility and QA

Target WCAG AA for web UI: normal text at least 4.5:1, large text at least 3:1, and applicable non-text UI boundaries/graphics at least 3:1 against adjacent colors. Test actual font sizes and backgrounds. Do not rely on color alone: add text, icons, labels or patterns. Use visible keyboard focus, meaningful control names and labels. Decorative borders are not a substitute for visible interactive boundaries.

Recalculated reference contrast ratios (sRGB):

| Pair | Ratio |
|---|---:|
| Forest Ink on Warm Ivory | 13.33:1 |
| Paper White on Deep Teal | 6.24:1 |
| Forest Ink on Electric Lime | 11.78:1 |
| Muted Slate on Warm Ivory | 5.65:1 |
| Warm Ivory on dark canvas | 15.12:1 |
| Dark canvas on dark-theme brand | 9.77:1 |
| Light control-border on white surface | 3.70:1 |
| Light control-border on ivory canvas | 3.42:1 |
| Dark control-border on dark surface | 4.92:1 |

These checks cover the listed pairs, not every screen or complete WCAG compliance. Check focus, hover, disabled, error and other states individually. WCAG reference: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum

## 6. Product UX and components — implementation defaults

These are additional implementation defaults to operationalize the approved identity. Adapt to actual product needs, not to decorative preferences.

| Component | Treatment |
|---|---|
| Primary button | brand fill + on-brand text; concise action verb |
| Secondary button | surface + primary text + control-border |
| Accent highlight | accent + on-accent; sparingly |
| Form fields | surface, visible boundary, persistent label, readable value |
| Cards | surface, primary text, optional decorative border, modest radius |
| Tables | Clear headings, aligned data, meaningful totals, readable row spacing |
| Charts | Teal as primary series, lime for selective emphasis, distinguish other series with labels and accessible colors |
| Status messages | Semantic status color plus meaningful text/icon |
| Navigation | Clear location and active state; avoid unnecessary navigation levels |
| Empty/loading/error states | Explain what is happening and offer a relevant next action |

- Make the most common customer task immediately discoverable. Use clear labels and sensible defaults. Reveal advanced controls only when needed.
- Use responsive layouts without horizontal overflow except intentional data tables; preserve content and controls on narrow screens.
- Avoid placeholder-only labels and vague buttons. Use descriptive validation errors near affected inputs. Preserve user data when validation fails.
- Use restrained animation and respect reduced-motion settings. Do not introduce motion just for decoration.
- For web apps, reuse shared components and semantic tokens. Support keyboard navigation and appropriate focus order. Do not claim a dark theme works unless all screens and states have been tested.
- Keep business logic, data, formulas and presentation separate where practical. Do not hardcode demo data into production behavior.

## 7. Spreadsheet, tracker and dashboard standards

The following defaults apply to Google Sheets and Excel products where supported. Adapt to the product, platform and real user workflow.

| Area | Standard |
|---|---|
| Workbook structure | Start/Instructions, Input or Transactions, Dashboard/Reports and supporting configuration where useful; avoid unnecessary tabs |
| Dashboard | Key metrics first, clear date range, relevant charts, actionable summaries |
| Input cells | Clear labels and a consistent visible input style; identify editable cells in a legend |
| Calculated cells | Distinguish from editable cells; protect where appropriate without blocking legitimate use |
| Table headers | Forest Ink or Deep Teal with high-contrast text; consistent alignment |
| Canvas | Warm Ivory with white data surfaces; use neutral gridlines sparingly |
| Number formats | Correct dates, currencies, percentages and units; consistent decimals |
| Status and validation | Meaningful text plus semantic colors; helpful dropdowns and validation where needed |
| Charts | Accurate scales, readable labels and legends, consistent series colors; no misleading axes |
| Instructions | Short setup steps, input examples, explanation of outputs and supported platforms |

Use realistic sample data only when clearly labeled and easy to remove. Test formulas with normal values, empty inputs, zeros, invalid inputs, negative values and relevant boundary cases. Check totals, filters, charts, dates and dependencies. Verify the actual supported platform (Google Sheets or Excel); do not promise cross-platform formula compatibility unless tested. Avoid unnecessary scripts or macros, and disclose permissions/dependencies if required. Dark theme is optional for spreadsheets and must not complicate usability. Test export or print views where relevant. Never sacrifice formula correctness for visual polish.

## 8. Marketplace visuals and export standards

### Etsy storefront

| Asset | Recommended dimensions | Direction |
|---|---|---|
| Shop icon | 500 × 500 px (1:1) | Original dark Modular Z; render high-resolution master when needed |
| Big banner | 1600 × 400 px (4:1) | Approved light theme |
| Big banner backup | 2160 × 540 px (4:1) | Previously resized backup, not additional original detail |
| Mini banner | 1600 × 213 px | Optional alternative, not selected main banner |
| Receipt banner | 760 × 100 px | Optional legacy format |
| Listing image working canvas | 2400 × 2000 px (6:5) | Reusable design starting point, not a mandatory Etsy size |

**Approved big banner direction:** Warm Ivory dominant; original dark Modular Z and ZushaTools wordmark; tagline “Clarity in every click.”; supporting line “Digital tools for work and everyday life.”; restrained Deep Teal and Electric Lime accents; abstract spreadsheet/calendar/chart illustrations; flat geometry, generous breathing room. Keep text and symbol readable under desktop and mobile crops. Do not introduce gradients, fake sales badges or misleading product screenshots. The existing approved light banner is a raster asset; this brief specifies how to create new matching banners, not a pixel-exact reconstruction of that raster. To reuse the exact previously approved banner, retain the existing `ZushaTools_Final_Light_Banner_1600x400.png` asset. No image binary is embedded here.

Export crisp, correctly sized sRGB graphics, preferably PNG for flat branding. Keep editable vector/source when feasible. Check pixel dimensions, visual edges, small-size readability and mobile/desktop crops before upload. Do not stretch a design to change its aspect ratio. Verify current Etsy requirements before publishing: https://help.etsy.com/hc/en-us/articles/115015663347-Requirements-and-Best-Practices-for-Images-in-Your-Etsy-Shop

### Product listing sequence

1. Clear, genuine product preview: the product is the hero; minimal overlays; readable thumbnail.
2. Main customer benefits.
3. Key features.
4. Detailed genuine screenshots.
5. How it works.
6. Compatibility and requirements.
7. Included files and deliverables.
8. Download/setup instructions.

Use light-theme dominant brand framing; do not obscure the product with decoration. Show real functionality and actual included files. Illustrative mockups must not imply unsupported features. Suggested shop categories: Business & Finance; Personal & Life; Productivity & Planning; Calculators & Utilities; Apps & Interactive Tools. Use only relevant categories and eligible products.

### Featured media (optional)

Wait for real products. Suggested featured photos: brand introduction, real product collection, genuine development process, actual quality checks and everyday use cases. Suggested shop video: 1920 × 1080, 16:9, about 30 seconds, MP4, 30 fps, English; licensed music if used. Show brand opening, real product previews, screen recordings of working features, factual benefits and branded outro. These are production defaults, not mandatory Etsy limits. No fabricated team, workspace or functionality.

## 9. Approved storefront copy and voice

Etsy tagline (descriptive shop title): Digital Tools, Spreadsheets, Planners & Templates

About Your Shop (single paragraph, no reliance on bold or line breaks; adapt category mentions to the real catalogue):

Welcome to ZushaTools — where smart design meets everyday functionality. Our mission is to simplify the way you work, manage your finances, grow your business, and organize your everyday life. We focus on thoughtfully designed digital tools, Excel spreadsheet templates, Google Sheets templates, budget planners, expense trackers, financial dashboards, small business templates, inventory trackers, digital planners, project management tools, and productivity solutions. Our approach combines modern design, intuitive functionality, and practical features to help individuals, entrepreneurs, freelancers, and business owners save time and stay organized. At ZushaTools, we believe that powerful digital solutions should be simple to use and accessible to everyone. We are committed to thoughtful design, continuous improvement, and creating meaningful solutions for everyday challenges. Thank you for supporting our growing digital brand. ZushaTools — Clarity in every click.

Shop announcement (draft; adapt to live catalogue): Welcome to ZushaTools! We create practical digital tools designed to simplify everyday tasks, organize your work, and make information easier to manage. Explore our collection and check each product listing for compatibility, included files, and easy-to-follow instructions. ZushaTools — Clarity in every click.

### Writing and SEO rules

Use natural English, clear benefits and accurate product-specific phrases. Relevant examples: Google Sheets templates, Excel spreadsheet templates, budget planners, expense trackers, financial dashboards, small business templates, inventory trackers and productivity planners. Mention only relevant products and confirmed compatibility. Do not stuff keywords, invent search volume or guarantee ranking. Keep the About section plain text and readable even when line breaks are collapsed. Product listing titles, tags, attributes and descriptions must be researched and optimized for each actual product; the brand guide is not a verified keyword database.

## 10. Agent implementation workflow

1. Inspect the existing project, platform, files and requirements; identify any brand conflicts. Do not assume access or tools that are unavailable.
2. Implement one semantic theme source using section 5. Copy the exact SVG from section 3 when a logo is needed. For spreadsheets map semantic colors into the platform's formatting APIs.
3. Build reusable components and layouts, apply typography and spacing, and preserve existing working functionality.
4. Use actual product data for previews, or clearly label demo data. Keep the customer workflow simple and verify accessibility.
5. Test the actual deliverable in its intended environment where available. Inspect exported images at actual size and check file dimensions. If a test cannot be run, report it as unverified.
6. Deliver source and final export when appropriate to the task; report what changed, tests run, results, assumptions and unresolved issues. Do not publish or modify a live shop unless the owner explicitly authorizes that action.

If using another agent, instruct it to follow this same file. Do not create a second brand authority or silently change the palette. A framework adapter or generated token file is implementation output derived from this guide, not a replacement for it.

## 11. Governance and evidence

- Approved visual identity remains Variation 01; request owner approval before any changes to core colors, logo geometry, tagline, font or positioning.
- Exact HEX values and vector master take priority over raster sampling. Current generated storefront assets may differ slightly.
- The original research observed two accessible competitor storefronts (TheWeeklyCrew and SimplyOrganizedPro). Observations are not causal sales-conversion evidence. No trademark clearance or live buyer testing has been completed.
- Monitor visits, orders and conversion over comparable periods. Test one creative variable at a time; account for price, traffic sources, ads and seasonality. Do not fabricate performance figures.
- Research foundations retained from prior guide: Etsy [branding handbook](https://www.etsy.com/seller-handbook/article/350364246510), [IBM color](https://www.ibm.com/design/language/color/), [Atlassian foundations](https://atlassian.design/foundations/), [Primer primitives](https://github.com/primer/primitives), [Radix Colors](https://github.com/radix-ui/colors), [WCAG contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum) and [Baymard list design](https://baymard.com/research-articles/list-item-design-ecommerce). These are references for further reading, not dependencies or proof of conversion uplift. Marketplace rules and external documentation should be rechecked when needed.
- Source lineage: approved `ZushaTools_Final_Master_Brand_Guide_v1.1.pdf` and `ZushaTools_Final_Brand_Guide.md`, original v1.0 SVG and CSS tokens. This v1.2 consolidation retains their approved identity and adds implementation defaults for product UX, spreadsheets and agent workflows. No live shop changes made.

## 12. Release checklist — verify before delivery

Mark each applicable item Pass / Fail / Not tested / N/A. Never mark an unperformed test as passed.

- [ ] Exact brand name, tagline, approved palette and semantic color roles.
- [ ] Original logo geometry; correct proportions and sufficient clear space.
- [ ] Inter or documented fallback; readable typography, spacing and hierarchy.
- [ ] Appropriate contrast, clear interactive boundaries, meaningful labels and keyboard focus where applicable.
- [ ] Simple customer workflow; meaningful empty, loading, error and success states where applicable.
- [ ] Light and dark themes verified if offered; responsive layouts tested where applicable.
- [ ] Formula, calculation, chart and data correctness verified for the intended platform.
- [ ] Real product screenshots, accurate features, included files and compatibility; no fake claims.
- [ ] Correct asset dimensions, export quality, small-size readability and marketplace crops.
- [ ] Relevant marketplace requirements checked; customer-facing English reviewed.
- [ ] Final source/export validated, limitations reported and owner approval obtained for any core brand changes.

**End of master guide.**
