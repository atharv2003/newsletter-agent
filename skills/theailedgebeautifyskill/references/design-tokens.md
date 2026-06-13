# The AI Edge — Design Tokens & Base Stylesheet

This file contains the complete CSS to embed in every article's `<style>` block.
Copy the full block, then add any article-specific component CSS beneath it.

---

## Google Fonts (always include in `<head>`)

```html
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,900;1,700&family=DM+Sans:wght@300;400;500&display=swap" rel="stylesheet"/>
```

---

## CSS Variables & Colour Palette

```css
:root {
  /* ── Base surfaces ── */
  --fg:    #2c2825;   /* warm near-black — body text */
  --fg2:   #7a706a;   /* mid-grey — secondary text, captions */
  --fg3:   #b0a89f;   /* light grey — labels, kicker lines, axis text */
  --bg:    #fdfcfa;   /* warm off-white — page background, card fill */
  --bg2:   #f5f2ee;   /* parchment — surface cards, diagram backgrounds */
  --bg3:   #ede9e3;   /* toasted — deeper surface, hover states */
  --border:  rgba(100,80,60,0.10);  /* hairline borders */
  --border2: rgba(100,80,60,0.18);  /* slightly heavier borders */

  /* ── Amber / warm gold — primary accent ── */
  --amber:       #c97d20;   /* text on white, dots, kicker line */
  --amber-light: #fdf3e3;   /* card fill, blockquote bg */
  --amber-mid:   #fce8c0;   /* tag bg, score-3 badge, bar fills */
  --amber-text:  #8a5210;   /* tag text, score-3 text */

  /* ── Sage green — positive, quick wins, feasibility ── */
  --sage:       #5a8a6a;
  --sage-light: #edf5ef;   /* card fill */
  --sage-mid:   #d2e9d8;   /* tag bg, score-5 badge, bar fills */
  --sage-text:  #2e6040;   /* tag text, score-5 text */

  /* ── Powder blue — strategic, complex, information ── */
  --blue:       #5b7fa6;
  --blue-light: #edf2f8;
  --blue-mid:   #ccdaed;
  --blue-text:  #2d4f73;

  /* ── Dusty rose — warnings, risks, "don't" items ── */
  --rose:       #a06070;
  --rose-light: #f8eff1;
  --rose-mid:   #eacdd3;
  --rose-text:  #6e3040;

  /* ── Lavender — 4th dimension, secondary grouping ── */
  --lav:       #7a72a8;
  --lav-light: #f0eff8;
  --lav-mid:   #d8d5ed;
  --lav-text:  #3d3870;

  --radius:    8px;
  --radius-lg: 14px;
}
```

---

## Base Reset & Body

```css
* { box-sizing: border-box; margin: 0; padding: 0; }

body {
  font-family: 'DM Sans', sans-serif;
  font-weight: 400;
  color: var(--fg);
  line-height: 1.7;
  background: var(--bg);
}

.shell {
  max-width: 720px;
  margin: 0 auto;
  padding: 3.5rem 2rem 5rem;
}
```

---

## Typography Components

```css
/* Kicker — category label above the headline */
.kicker {
  font-size: 10px; font-weight: 500; letter-spacing: .22em;
  text-transform: uppercase; color: var(--fg2);
  display: flex; align-items: center; gap: 10px;
  margin-bottom: 1.5rem;
}
.kicker::before {
  content: ''; display: block;
  width: 28px; height: 1px; background: var(--fg3);
}

/* Hero headline */
.hero-title {
  font-family: 'Playfair Display', serif;
  font-size: clamp(2.1rem, 5vw, 3.1rem);
  font-weight: 900; line-height: 1.1;
  letter-spacing: -.02em; margin-bottom: 1.25rem; color: var(--fg);
}
.hero-title em { font-style: italic; color: var(--amber); }

/* Deck — subtitle below headline */
.deck {
  font-size: 1rem; color: var(--fg2);
  max-width: 540px; line-height: 1.85; margin-bottom: 2rem;
}

/* Section label — small all-caps above section titles */
.section-label {
  font-size: 10px; letter-spacing: .2em;
  text-transform: uppercase; color: var(--fg3);
  font-weight: 500; margin-bottom: .6rem;
}

/* Section titles */
.section-title {
  font-family: 'Playfair Display', serif;
  font-size: 1.45rem; font-weight: 700;
  line-height: 1.2; margin-bottom: .75rem; color: var(--fg);
}
.section-title-sm {
  font-family: 'Playfair Display', serif;
  font-size: 1.1rem; font-weight: 700;
  line-height: 1.3; margin-bottom: .6rem; color: var(--fg);
}

/* Body text */
.body-text {
  font-size: .9rem; color: var(--fg2);
  line-height: 1.85; margin-bottom: .8rem;
}
.body-text:last-child { margin-bottom: 0; }

/* Opening paragraph — slightly larger */
.callout-intro {
  font-size: 1.02rem; color: var(--fg);
  line-height: 1.9; margin-bottom: 2rem;
}
.callout-intro strong { font-weight: 500; color: var(--fg); }

/* Horizontal rule between sections */
.rule {
  border: none;
  border-top: .5px solid var(--border);
  margin: 2.75rem 0;
}

/* Pull quote */
.blockquote {
  font-family: 'Playfair Display', serif;
  font-size: 1.1rem; font-style: italic; line-height: 1.7;
  padding: 1.35rem 1.75rem;
  border-left: 2px solid var(--amber-mid);
  background: var(--amber-light);
  border-radius: 0 var(--radius) var(--radius) 0;
  margin: 2rem 0; color: var(--fg);
}
```

---

## Insight Bar

```css
/* Stat bar below the deck — max 4 stats */
.insight-bar {
  display: flex; gap: 2.5rem; flex-wrap: wrap;
  padding: 1.35rem 1.6rem;
  border: .5px solid var(--border2);
  border-radius: var(--radius-lg);
  margin-bottom: 2.5rem;
  background: var(--bg2);
}
.ins-label {
  font-size: 10px; letter-spacing: .12em;
  text-transform: uppercase; color: var(--fg3);
  display: block; margin-bottom: 3px;
}
.ins-val {
  font-family: 'Playfair Display', serif;
  font-size: 1.45rem; font-weight: 700; color: var(--amber);
}
```

---

## Card Grids

```css
/* Stacked card grid — for framework dimensions, layers */
.dim-grid {
  display: flex; flex-direction: column;
  gap: 1px;
  border: .5px solid var(--border);
  border-radius: var(--radius-lg);
  overflow: hidden; margin: 1.5rem 0;
  background: var(--border); /* gap colour */
}
.dim-card {
  padding: 1.75rem 2rem;
  background: var(--bg); position: relative;
}

/* Large ghost number in top-right of card */
.dim-num {
  font-family: 'Playfair Display', serif;
  font-size: 5rem; font-weight: 900; line-height: 1;
  color: rgba(100,80,60,0.05);
  position: absolute; top: .75rem; right: 1.25rem;
  user-select: none; pointer-events: none;
}

/* Dimension tag — coloured pill at top of card */
.dim-tag {
  display: inline-block; font-size: 10px; font-weight: 500;
  letter-spacing: .15em; text-transform: uppercase;
  padding: 3px 12px; border-radius: 99px; margin-bottom: .8rem;
}
.tag-amber { background: var(--amber-light); color: var(--amber-text); border: .5px solid var(--amber-mid); }
.tag-sage  { background: var(--sage-light);  color: var(--sage-text);  border: .5px solid var(--sage-mid); }
.tag-blue  { background: var(--blue-light);  color: var(--blue-text);  border: .5px solid var(--blue-mid); }
.tag-lav   { background: var(--lav-light);   color: var(--lav-text);   border: .5px solid var(--lav-mid); }
.tag-rose  { background: var(--rose-light);  color: var(--rose-text);  border: .5px solid var(--rose-mid); }

.dim-name {
  font-family: 'Playfair Display', serif;
  font-size: 1.25rem; font-weight: 700;
  margin-bottom: .25rem; color: var(--fg);
}
.dim-question {
  font-size: .83rem; font-style: italic;
  color: var(--fg2); margin-bottom: 1rem;
  font-family: 'Playfair Display', serif;
}
.dim-body {
  font-size: .88rem; color: var(--fg2);
  line-height: 1.8; margin-bottom: 1.1rem;
}
```

---

## Score Rows (1–5 scoring tiers inside dim-card)

```css
.score-rows { display: flex; flex-direction: column; gap: 6px; }
.score-row {
  display: grid; grid-template-columns: 2rem auto 1fr;
  gap: .75rem; align-items: start;
  padding: .8rem 1rem;
  border-radius: var(--radius); background: var(--bg2);
}
.score-badge {
  font-family: 'Playfair Display', serif;
  font-size: .85rem; font-weight: 700;
  width: 1.6rem; height: 1.6rem; border-radius: 50%;
  display: flex; align-items: center; justify-content: center;
  flex: none;
}
.sb-5 { background: var(--sage-mid); color: var(--sage-text); }  /* best */
.sb-3 { background: var(--amber-mid); color: var(--amber-text); } /* mid */
.sb-1 { background: var(--rose-mid); color: var(--rose-text); }  /* worst */

.score-label {
  font-size: .77rem; font-weight: 500;
  text-transform: uppercase; letter-spacing: .07em;
  color: var(--fg); white-space: nowrap; padding-top: .2rem;
}
.score-desc { font-size: .8rem; color: var(--fg2); line-height: 1.65; }
```

---

## Steps (sequential process)

```css
.steps {
  display: flex; flex-direction: column;
  border: .5px solid var(--border);
  border-radius: var(--radius-lg);
  overflow: hidden; margin: 1.5rem 0;
}
.step {
  display: flex; gap: 1rem;
  padding: 1.2rem 1.5rem;
  background: var(--bg); align-items: flex-start;
}
.step + .step { border-top: .5px solid var(--border); }

.step-circle {
  flex: none; width: 1.9rem; height: 1.9rem; border-radius: 50%;
  display: flex; align-items: center; justify-content: center;
  font-size: .78rem; font-weight: 500;
  font-family: 'Playfair Display', serif;
}
/* Circle colour variants */
.sc-a { background: var(--amber-mid); color: var(--amber-text); }
.sc-s { background: var(--sage-mid);  color: var(--sage-text); }
.sc-b { background: var(--blue-mid);  color: var(--blue-text); }
.sc-l { background: var(--lav-mid);   color: var(--lav-text); }
.sc-r { background: var(--rose-mid);  color: var(--rose-text); }

.step-name { font-weight: 500; font-size: .9rem; margin-bottom: .2rem; color: var(--fg); }
.step-desc { font-size: .82rem; color: var(--fg2); line-height: 1.7; }
```

---

## Two-Column Layouts

```css
/* Generic two-column — comparisons, traps, info pairs */
.two-col, .trap-grid, .warn-grid {
  display: grid; grid-template-columns: 1fr 1fr;
  gap: 1rem; margin: 1.5rem 0;
}

/* Trap cards */
.trap-card {
  padding: 1.5rem; border-radius: var(--radius-lg);
  border: .5px solid var(--border);
}
.trap-amber { background: var(--amber-light); border-color: var(--amber-mid); }
.trap-sage  { background: var(--sage-light);  border-color: var(--sage-mid); }
.trap-blue  { background: var(--blue-light);  border-color: var(--blue-mid); }
.trap-rose  { background: var(--rose-light);  border-color: var(--rose-mid); }

.trap-head {
  font-family: 'Playfair Display', serif;
  font-size: 1rem; font-weight: 700;
  margin-bottom: .35rem; color: var(--fg);
}
.trap-sub {
  font-size: .72rem; font-weight: 500;
  text-transform: uppercase; letter-spacing: .12em; margin-bottom: .75rem;
}
.trap-body { font-size: .82rem; color: var(--fg2); line-height: 1.75; }
.trap-body strong { color: var(--fg); font-weight: 500; }

/* Info card — plain bordered card */
.info-card {
  padding: 1.25rem 1.5rem;
  border: .5px solid var(--border);
  border-radius: var(--radius-lg); background: var(--bg);
}
```

---

## Portfolio / Split Columns

```css
.portfolio-cols {
  display: grid; grid-template-columns: 1fr 1fr;
  gap: 1px; border: .5px solid var(--border);
  border-radius: var(--radius-lg); overflow: hidden;
  background: var(--border); margin: 1.5rem 0;
}
.port-col { padding: 1.5rem 1.75rem; background: var(--bg); }
.port-head {
  font-family: 'Playfair Display', serif;
  font-size: 1.05rem; font-weight: 700;
  margin-bottom: .25rem; color: var(--fg);
}
.port-sub {
  font-size: .72rem; font-weight: 500;
  text-transform: uppercase; letter-spacing: .12em; margin-bottom: 1rem;
}
.port-note { font-size: .8rem; color: var(--fg3); line-height: 1.65; font-style: italic; }
```

---

## Pills

```css
.pill-list { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 1rem; }
.pill {
  font-size: .75rem; padding: 3px 10px; border-radius: 99px;
  background: var(--bg2); border: .5px solid var(--border2); color: var(--fg2);
}
.pill-sage  { background: var(--sage-light);  border-color: var(--sage-mid);  color: var(--sage-text); }
.pill-blue  { background: var(--blue-light);  border-color: var(--blue-mid);  color: var(--blue-text); }
.pill-amber { background: var(--amber-light); border-color: var(--amber-mid); color: var(--amber-text); }
.pill-rose  { background: var(--rose-light);  border-color: var(--rose-mid);  color: var(--rose-text); }
```

---

## Case Study Block

```css
.case-block {
  padding: 1.75rem 2rem; border-radius: var(--radius-lg);
  background: var(--bg2); border: .5px solid var(--border);
  margin: 1.25rem 0;
}
.case-eyebrow {
  font-size: 10px; letter-spacing: .2em; text-transform: uppercase;
  color: var(--fg3); display: flex; align-items: center;
  gap: 7px; margin-bottom: .75rem;
}
.case-dot { width: 6px; height: 6px; border-radius: 50%; flex: none; }
.cd-amber { background: var(--amber); }
.cd-sage  { background: var(--sage); }
.cd-blue  { background: var(--blue); }
.cd-rose  { background: var(--rose); }

.case-title {
  font-family: 'Playfair Display', serif;
  font-size: 1.25rem; font-weight: 700;
  margin-bottom: .75rem; color: var(--fg);
}
.case-body { font-size: .88rem; color: var(--fg2); line-height: 1.85; }
.case-body p { margin-bottom: .6rem; }
.case-body p:last-child { margin-bottom: 0; }
.case-body strong { color: var(--fg); font-weight: 500; }

/* Lesson callout inside case block */
.case-lesson {
  margin-top: 1rem; padding: .85rem 1.1rem;
  border-radius: var(--radius); background: var(--bg);
  border: .5px solid var(--border);
  font-size: .82rem; color: var(--fg2); line-height: 1.65;
}
.case-lesson strong {
  color: var(--amber-text); font-weight: 500;
  text-transform: uppercase; font-size: .7rem;
  letter-spacing: .1em; display: block; margin-bottom: .25rem;
}
```

---

## Bottleneck / Action Box

```css
.bottleneck-box {
  margin: 1.75rem 0; padding: 1.5rem 1.75rem;
  border-radius: var(--radius-lg); border: .5px solid var(--border);
  background: var(--bg2); position: relative; overflow: hidden;
}
/* Ghost number watermark — set content to relevant number/text */
.bottleneck-box::before {
  content: attr(data-watermark);
  font-family: 'Playfair Display', serif;
  font-size: 7rem; font-weight: 900;
  color: rgba(180,130,60,0.08);
  position: absolute; top: -.5rem; right: 1rem;
  line-height: 1; pointer-events: none;
}
.bottleneck-items {
  display: grid; grid-template-columns: 1fr 1fr;
  gap: 4px; margin-top: .75rem;
}
.bni {
  font-size: .82rem; color: var(--fg2);
  padding: .35rem .5rem;
  display: flex; align-items: center; gap: .5rem;
}
.bni::before {
  content: ''; width: 4px; height: 4px;
  border-radius: 50%; background: var(--amber);
  flex: none; opacity: .7;
}
```

---

## Takeaway Grid (Do / Don't)

```css
.takeaway-grid {
  display: grid; grid-template-columns: 1fr 1fr;
  gap: .75rem; margin: 1.5rem 0;
}
.tg-item {
  padding: 1rem 1.25rem; border-radius: var(--radius);
  border: .5px solid var(--border); background: var(--bg2);
}
.tg-item p { font-size: .85rem; color: var(--fg2); line-height: 1.75; }
.tg-item strong {
  display: block; font-size: .72rem; font-weight: 500;
  text-transform: uppercase; letter-spacing: .1em; margin-bottom: .3rem;
}
.tg-do   strong { color: var(--sage-text); }
.tg-dont strong { color: var(--rose-text); }
```

---

## Diagram Wrapper

```css
.diagram-wrap {
  margin: 1.75rem 0; border: .5px solid var(--border);
  border-radius: var(--radius-lg); overflow: hidden;
}
.diagram-title {
  padding: .7rem 1.25rem; border-bottom: .5px solid var(--border);
  font-size: .75rem; font-weight: 500;
  text-transform: uppercase; letter-spacing: .13em;
  color: var(--fg3); background: var(--bg);
}
.diagram-body { padding: 1.25rem; background: var(--bg2); }
svg.matrix-svg { width: 100%; height: auto; display: block; }
```

---

## Responsive

```css
@media (max-width: 580px) {
  .shell { padding: 2.5rem 1.25rem 4rem; }
  .two-col, .trap-grid, .warn-grid,
  .portfolio-cols, .takeaway-grid,
  .bottleneck-items { grid-template-columns: 1fr; }
  .insight-bar { gap: 1.25rem; }
  .score-row { grid-template-columns: 2rem 1fr; }
  .score-desc { grid-column: 1 / -1; }
}
```

---

## SVG Colour Quick Reference

Use these hex values directly in SVG attributes (CSS variables don't work inside SVG `fill` attributes in all contexts):

| Token | Hex | Use for |
|---|---|---|
| `--bg2` | `#f5f2ee` | SVG background rect |
| `--amber-light` | `#fdf3e3` | Amber quadrant/card fill |
| `--amber-mid` | `#fce8c0` | Amber header fill, bar fill |
| `--amber-text` | `#8a5210` | Amber text labels |
| `--sage-light` | `#edf5ef` | Sage quadrant/card fill |
| `--sage-mid` | `#d2e9d8` | Sage header fill, bar fill |
| `--sage-text` | `#2e6040` | Sage text labels |
| `--blue-light` | `#edf2f8` | Blue quadrant/card fill |
| `--blue-mid` | `#ccdaed` | Blue header fill, bar fill |
| `--blue-text` | `#2d4f73` | Blue text labels |
| `--rose-light` | `#f8eff1` | Rose quadrant/card fill |
| `--rose-mid` | `#eacdd3` | Rose header/badge fill |
| `--rose-text` | `#6e3040` | Rose text labels |
| `--lav-light` | `#f0eff8` | Lavender card fill |
| `--lav-mid` | `#d8d5ed` | Lavender header fill |
| `--lav-text` | `#3d3870` | Lavender text labels |
| Body text | `#7a706a` | SVG body/caption text |
| Axis/label | `#b0a89f` | SVG axis labels, section labels |
| Divider line | `rgba(100,80,60,0.15)` | Dashed lines, axis lines |
