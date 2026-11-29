# Design Taste, Art Direction & Editorial Diagram Systems

Synthesized from **Leonxlnx/taste-skill**, **cathrynlavery/diagram-design**, and **LinklyAI/best-skills**. Enforces human-grade aesthetic discernment, art direction, and editorial SVG/HTML diagram architecture without AI visual clichés.

---

## 1. The Design Taste Standard (Leonxlnx/taste-skill)

AI generates mediocre designs by defaulting to safe, uninspired averages. The Design Taste standard elevates frontends to human agency quality:

### A. Whitespace Rhythm & Grid Mathematics
- **4px / 8px Base Spacing Grid:** Every margin, padding, gap, and height must be an exact multiple of 4px (4, 8, 12, 16, 24, 32, 48, 64, 96).
- **Whitespace Restraint:** Give high-value content room to breathe. Crowded interfaces look cheap; balanced generous whitespace signals premium quality.

### B. Typographic Polish & Optical Kerning
- **Headline Tracking:** Tighten letter spacing on large display titles (`letter-spacing: -0.025em` to `-0.04em`).
- **Body Leading:** Maintain relaxed line heights (`line-height: 1.6` to `1.75`) for continuous prose reading comfort.
- **Maximum Line Width:** Constrain body paragraphs to `max-w-prose` (60–75 characters per line) to prevent eye fatigue.

### C. Color Restraint & Intentional Accentuation
- Never use more than 1 primary brand color and 1 subtle status accent on a single screen.
- 90% of the surface must be composed of neutral tonal layers (Zinc, Slate, or Off-black).
- Color must indicate interactivity (buttons, links) or state (error, success), never random decoration.

---

## 2. Editorial Diagram Design (cathrynlavery/diagram-design)

Replace messy "Mermaid slop" (muddy default drop shadows, colliding text boxes, illegible arrows) with clean, editorial HTML + SVG diagrams.

### A. Core Diagram Design Principles
1. **Zero Muddy Shadows:** Eliminate heavy dark drop shadows (`filter: drop-shadow(0 20px ...)`). Use clean `1px` borders and subtle ambient backdrops.
2. **High-Contrast Topology:** Keep node containers neutral with high-contrast labels and clear directional flow (Left-to-Right or Top-to-Bottom).
3. **Structured Semantic Visuals:** Color-code nodes by architectural role:
   - Client / Entrypoints: Neutral Cyan or Ice Blue.
   - Core Processing / Services: Deep Indigo or Violet.
   - Storage / Databases: Emerald or Amber.

### B. Self-Contained SVG Diagram Template
```html
<svg viewBox="0 0 800 300" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="cardGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#18181b" />
      <stop offset="100%" stop-color="#09090b" />
    </linearGradient>
  </defs>
  <!-- Node 1: Client -->
  <rect x="50" y="100" width="180" height="80" rx="12" fill="url(#cardGrad)" stroke="#27272a" stroke-width="1.5" />
  <text x="140" y="145" fill="#f4f4f5" font-family="system-ui, sans-serif" font-size="14" font-weight="600" text-anchor="middle">Client App</text>

  <!-- Arrow -->
  <path d="M 230 140 L 320 140" stroke="#3f3f46" stroke-width="2" stroke-dasharray="4 4" marker-end="url(#arrow)" />

  <!-- Node 2: API Gateway -->
  <rect x="330" y="100" width="180" height="80" rx="12" fill="url(#cardGrad)" stroke="#6366f1" stroke-width="1.5" />
  <text x="420" y="145" fill="#f4f4f5" font-family="system-ui, sans-serif" font-size="14" font-weight="600" text-anchor="middle">API Gateway</text>
</svg>
```

---

## 3. Best-Skills Meta Curation Standards (LinklyAI)

From LinklyAI's top-performing skill patterns:
1. **Self-Documenting CLI Commands:** Provide unambiguous command arguments with explicit dry-run capabilities.
2. **Context Compression:** Return tabular summaries and diffs rather than verbose narrative logs.
3. **Failure Recovery Signposts:** Whenever a command or check fails, provide the immediate command to diagnose or unblock the issue.
