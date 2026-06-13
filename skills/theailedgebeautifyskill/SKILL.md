---
name: theailedgebeautifyskill
description: >
  Transforms raw text, articles, or frameworks into polished, publication-ready HTML articles
  in The AI Edge design system — Playfair Display + DM Sans typography, warm pastel palette,
  editorial magazine aesthetic. Automatically generates inline SVG diagrams for frameworks,
  matrices, and processes, and outputs a fully self-contained downloadable HTML file.

  ALWAYS trigger this skill when the user says: "beautify this", "format this content",
  "make this look like the other articles", "apply the AI Edge style", "turn this into an article",
  "format my content", "use the theailedgebeautifyskill", or pastes a block of text/article
  content and wants it formatted or published. Also trigger when the user provides article text
  alongside words like "design", "style", "polish", "publish", or "format".
---

# The AI Edge Beautify Skill

Transforms raw article text into a polished, publication-ready HTML page using The AI Edge
design system — the same editorial style as the 3-Layer Productivity Stack and Use Case
Portfolio Matrix articles.

---

## Step 1: Analyse the Content

Before writing any code, read the full text and identify:

1. **Article type** — Framework explainer / Case study collection / Strategy guide / How-to
2. **Core structure** — Count the main sections and sub-sections
3. **Framework elements** — Any numbered lists, matrices, scoring systems, process steps, comparisons, or before/after that would benefit from an inline SVG diagram
4. **Key stats or metrics** — Any numbers that belong in the insight bar (max 4)
5. **Pull quotes** — 1–2 sentences that work as blockquotes
6. **Kicker** — A 2–4 word descriptor for the category label (e.g. "Executive strategy brief")

---

## Step 2: Plan the Diagrams

For each framework or structural element, decide if it needs a diagram. Use these rules:

| Content type | Diagram type |
|---|---|
| 2×2 matrix or scoring grid | Quadrant SVG (like the Portfolio Matrix) |
| Sequential steps / process | Horizontal flow or numbered step cards |
| Comparison (A vs B, traps, options) | Side-by-side card SVG |
| Spectrum / scale (low→high, 1–5) | Horizontal bar or ladder SVG |
| Portfolio / split | Proportional bar SVG |
| Hierarchy / layers | Stacked layer SVG |

Keep diagrams simple — light fills, no dark backgrounds, pastel colours only. See the colour palette in `references/design-tokens.md`.

---

## Step 3: Map Content to Components

Match each content block to a component from the design system:

| Content | Component |
|---|---|
| Article category + date | `.kicker` |
| Main headline | `.hero-title` with `<em>` on key phrase |
| 1–2 sentence intro summary | `.deck` |
| 3–4 key stats/numbers | `.insight-bar` |
| Opening paragraph | `.callout-intro` |
| Section header | `.section-label` + `.section-title` |
| Body paragraphs | `.body-text` |
| Numbered framework / scoring tiers | `.dim-grid` > `.dim-card` with `.score-rows` |
| Sequential steps | `.steps` > `.step` with `.step-circle` |
| Two-column comparison | `.two-col` or `.trap-grid` |
| Case studies | `.case-block` with `.case-lesson` |
| Pill tag lists | `.pill-list` > `.pill` |
| Pull quote | `.blockquote` |
| Do / Don't grid | `.takeaway-grid` |
| Bottleneck / action box | `.bottleneck-box` |
| Inline SVG diagram | `.diagram-wrap` > `.diagram-body` > `<svg>` |
| Divider | `<hr class="rule"/>` |

---

## Step 4: Build the HTML File

Read `references/design-tokens.md` for the complete CSS variables, colour palette, and base stylesheet before writing any code.

### Structure every article like this:

```html
<!doctype html>
<html lang="en">
<head>
  <!-- meta, Google Fonts, full <style> block from design-tokens.md -->
</head>
<body>
<main class="shell">

  <!-- 1. Kicker + Hero title + Deck -->
  <!-- 2. Insight bar (stats) -->
  <!-- 3. Callout intro paragraph -->
  <!-- <hr class="rule"/> -->
  <!-- 4. Sections (label + title + body + components + diagrams) -->
  <!-- <hr class="rule"/> between major sections -->
  <!-- 5. Closing blockquote -->

</main>
</body>
</html>
```

### Diagram SVG rules

- Always wrap in `.diagram-wrap` with a `.diagram-title` label
- `viewBox` starts at `0 0 680 [height]` — height depends on content
- Background fill: `#f5f2ee`
- All fills use pastel colours from the palette — never dark fills as backgrounds
- Text: `font-family="'DM Sans', sans-serif"`, body text `fill="#7a706a"`, labels `fill` from palette text colours
- Dashed divider lines: `stroke="rgba(100,80,60,0.15)"` `stroke-dasharray="5,3"`
- Axis labels: `fill="#b0a89f"` `font-size="9"` `letter-spacing=".06em"`

### Colour rules (strict)

- **No dark solid fills** as card or section backgrounds — pastels only
- Accent amber for hero em, insight bar values, blockquote borders, kicker dots
- Sage green for positive / quick wins / feasibility
- Powder blue for strategic / complex / information
- Dusty rose for warnings / risks / "don't" items
- Lavender for 4th dimension or secondary grouping
- All card backgrounds: `var(--bg)` or `var(--bg2)` — never a saturated colour

---

## Step 5: Output

1. Save the complete HTML file to `/mnt/user-data/outputs/[slug-from-title].html`
   - Slug: lowercase, hyphens, no special chars
2. Call `present_files` with the file path
3. Briefly confirm what components and diagrams were generated — one short paragraph, no bullet lists

---

## Quality checklist before saving

- [ ] Google Fonts `<link>` tag present in `<head>`
- [ ] Full CSS from design-tokens.md embedded in `<style>` block
- [ ] `hero-title` has at least one `<em>` on a key phrase
- [ ] Insight bar has 2–4 stats
- [ ] At least one SVG diagram if content has a framework or comparison
- [ ] No dark fills anywhere (no `fill="#0F6E56"` or similar as backgrounds)
- [ ] `<hr class="rule"/>` between all major sections
- [ ] Ends with a `blockquote` pull quote
- [ ] Responsive: `.two-col`, `.trap-grid`, `.takeaway-grid` collapse to 1-col at ≤580px

---

## Reference files

- `references/design-tokens.md` — Full CSS variable system, base stylesheet, all component classes. **Read this before writing any code.**
