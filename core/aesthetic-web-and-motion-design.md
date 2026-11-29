# Aesthetic Web, Motion Design & UI Prompting Engine

Production design standards synthesized from **MotionSites.org**, **Dribbble Web UI trends**, **WebsitePrompts.com**, and **GeneratePrompt.net**. Bridges high-end visual aesthetics, 60fps kinetic motion design, and deterministic prompting for modern web builders (v0, Bolt, Lovable, Cursor, Claude).

---

## 1. Modern Visual Design System (Dribbble Web UI Standards)

Move beyond bland, generic AI layouts by enforcing modern surface elevation, bento architecture, and typographic hierarchy:

### A. Dark Mode Luxury & Surface Elevation
- **Base Background:** Deep neutral `#09090b` or `#0a0a0c` (never pure `#000000` which destroys depth).
- **Elevated Card Surface:** `#121215` with subtle border:
  ```css
  background: rgba(18, 18, 21, 0.7);
  backdrop-filter: blur(16px);
  border: 1px solid rgba(255, 255, 255, 0.08);
  box-shadow: 0 4px 24px -1px rgba(0, 0, 0, 0.4);
  ```
- **Radial Spotlight Glow:** Interactive cursor or section-top illumination:
  ```css
  background: radial-gradient(800px circle at 50% 0%, rgba(120, 119, 198, 0.12), transparent 70%);
  ```

### B. Bento Grid Layout Hierarchy
Structure features in asymmetric, visually engaging bento grids instead of repetitive 3-column rows:
- **Hero Bento Card (Col Span 8 / Row Span 2):** Primary capability with live interactive component preview.
- **Metric Bento Card (Col Span 4):** Key statistic with animated counter or mini sparkline chart.
- **Integration Bento Card (Col Span 4):** Icon marquee or circular connection graph.
- **Workflow Bento Card (Col Span 8):** Step-by-step interactive timeline or micro-terminal.

### C. Typographic Triad
1. **Display Heading:** High-character modern geometric sans (`Inter Display`, `Geist`, `Clash Display`, `Satoshi`) with tight tracking (`letter-spacing: -0.03em`).
2. **Body Prose:** Legible neutral sans (`Inter`, `SF Pro Text`) with relaxed line-height (`line-height: 1.6`).
3. **Technical Badges/Chips:** Precision monospace (`Geist Mono`, `JetBrains Mono`) with uppercase small caps (`text-xs uppercase tracking-wider`).

---

## 2. Motion Design Hierarchy (MotionSites.org Standards)

Every animation must serve spatial awareness, feedback, or narrative flow. Pure decorative motion that blocks user action is an anti-pattern.

### A. The 60fps Hardware-Acceleration Invariant
- **PERMITTED ANIMATIONS (GPU Composited):**
  - `transform: translate3d(...)` (translations)
  - `transform: scale(...)` (scaling)
  - `opacity: 0 -> 1` (fades)
  - `transform: rotate(...)` (rotations)
- **STRICTLY PROHIBITED IN ANIMATIONS:**
  - `top`, `left`, `right`, `bottom`
  - `width`, `height`
  - `margin`, `padding`
  - *Reason:* Animating box-model properties triggers browser layout reflows and frame drops.

### B. Natural Spring Physics & Micro-Interactions
- **Button Press Feedback:**
  ```css
  button:active {
    transform: scale(0.98);
    transition: transform 0.1s cubic-bezier(0.16, 1, 0.3, 1);
  }
  ```
- **Card Hover Elevation:**
  ```css
  .bento-card {
    transition: transform 0.3s cubic-bezier(0.16, 1, 0.3, 1), border-color 0.3s ease;
  }
  .bento-card:hover {
    transform: translateY(-4px);
    border-color: rgba(255, 255, 255, 0.2);
  }
  ```

### C. Staggered Choreography & Viewport Triggers
When elements enter the viewport:
- Stagger siblings by `0.06s`–`0.08s` so content cascades naturally rather than popping in simultaneously.
- Easing curve: `cubic-bezier(0.16, 1, 0.3, 1)` (snappy entry, smooth deceleration).

### D. Accessibility & Reduced Motion
Mandatory media query guardrail:
```css
@media (prefers-reduced-motion: reduce) {
  *, ::before, ::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

---

## 3. Production Website Prompting Blueprint (WebsitePrompts & GeneratePrompt)

When directing AI web generators (v0, Bolt.new, Lovable, Cursor), use this deterministic 7-element prompt structure:

```text
[ARCHETYPE & AUDIENCE]
Create a high-conversion SaaS landing page for an AI-powered data observability platform targeting senior infrastructure engineers.

[DESIGN SYSTEM & THEME]
- Visual Style: Dark mode luxury minimalism with frosted glassmorphism and subtle gradient borders.
- Background: #09090b with a top radial spotlight (rgba(99, 102, 241, 0.15)).
- Cards: #121215, 1px solid rgba(255, 255, 255, 0.08), rounded-2xl, backdrop-blur-md.
- Palette: Slate-50 (Headings), Slate-400 (Body), Indigo-500 (Primary Action), Emerald-400 (Status/Success).
- Typography: Inter tight tracking for headings, Geist Mono for metric chips.

[SECTION INVENTORY & LAYOUT]
1. Header: Sticky blurred navigation with logo, nav links, and "Book Demo" pill CTA.
2. Hero Section:
   - Micro-pill badge: "v2.0 Released: Real-time Kernel Tracing" with subtle shine effect.
   - H1 Headline: Bold, two-tone with gradient text accent.
   - Subheadline: 2-line concise value proposition.
   - Dual CTAs: Primary glow button + secondary "Read Whitepaper" with play icon.
   - Hero Graphic: Framed interactive dashboard mockup with live synthetic latency metrics.
3. Social Proof Marquee: Infinite horizontal scrolling marquee of tech partner logos.
4. Feature Bento Grid:
   - 4-card asymmetric bento layout (Span 8 + 4, Span 4 + 8).
   - Interactive hover cards with subtle glow follows cursor position.
5. Interactive Pricing Matrix: Monthly/Annual toggle with 20% discount badge and recommended tier highlight.
6. Conversion Footer: 4-column navigation, email subscribe with validation, system status indicator.

[MOTION & INTERACTIONS]
- Framer Motion / CSS staggered fade-up on viewport scroll.
- Button hover micro-lift and active press scale (0.98).
- GPU-accelerated transforms only; full prefers-reduced-motion compliance.

[TECH STACK & CODE QUALITY]
- Next.js (App Router), Tailwind CSS, Lucide Icons.
- Accessible ARIA labels, semantic HTML5, zero inline styles.
```
