# Modern Web Platform Standards & Anti-Patterns Guide

Synthesizing official platform guidance from [GoogleChrome/modern-web-guidance-src](https://github.com/GoogleChrome/modern-web-guidance-src) (stewarded jointly by Google Chrome, Microsoft Edge, Mozilla Firefox, and MDN).

> **Core Philosophy:** *Platform Primitives Over Bloated Polyfills.* Never write 50 lines of custom JavaScript, focus-trapping scripts, or heavy CSS hacks for problems that the modern web platform solves natively in hardware-accelerated C++ with built-in accessibility.

---

## 1. Anti-Patterns vs. Modern Platform Standards

| Web Challenge | Legacy Anti-Pattern (Reject) | Modern Platform Standard (Adopt) |
| :--- | :--- | :--- |
| **Modals & Dialogs** | Custom `<div>` overlays, `z-index: 99999`, manual JS focus trapping, Escape-key listeners. | Native HTML `<dialog>` with `.showModal()`. Automatic top-layer rendering, native light-dismiss, and accessibility tree focus trap. |
| **Popovers & Tooltips** | Popper.js, Tippy.js, absolute JS coordinate calculations. | Native HTML `popover="auto"` + CSS Anchor Positioning (`position-anchor`, `position-area: top span-all`). |
| **Component Layouts** | Viewport media queries (`@media (max-width: 768px)`) or `ResizeObserver` loops that break modularity. | CSS Container Queries (`@container (inline-size > 400px)`). Components adapt to their parent container size. |
| **Scroll Animations** | `window.addEventListener('scroll', ...)` causing main-thread jank and layout thrashing. | CSS Scroll-Driven Animations (`animation-timeline: scroll()`, `animation-timeline: view()`). 60fps compositor thread. |
| **Relational Selectors** | Bloated wrapper elements, JS parent classes, or custom DOM state classes. | Native CSS `:has()` selector (e.g. `card:has(img)` or `form:has(:invalid)`). |
| **Grid Alignment** | Nested flexbox hacks and manual height synchronizations across card rows. | CSS Subgrid (`grid-template-rows: subgrid`). Nested items align across sibling cards automatically. |
| **Smooth Transitions** | Heavy SPA router animation libraries (Framer Motion page wrappers) that flash or desync. | Native View Transitions API (`document.startViewTransition()` and `@view-transition`). |
| **Form UX Validation**| Aggressive JS validation showing red errors on every keystroke before user finishes. | CSS `:user-valid` and `:user-invalid` pseudo-classes. Styles only trigger after user interaction/blur. |
| **Color Spaces** | Legacy `rgb()` or `hex` prone to clipping in high-gamut displays. | Modern `oklch()` color space for uniform perceived lightness and wide-gamut P3 displays. |
| **Loading & LCP** | Custom JS intersection observers for all images. | Native `<img loading="lazy" decoding="async">` and `fetchpriority="high"` on LCP hero assets. |

---

## 2. High-Impact Implementation Patterns

### Pattern 1: Accessible Modal with Native `<dialog>`
```html
<!-- Native HTML5: Zero JS focus traps, renders in the browser top-layer -->
<dialog id="user-dialog" class="dialog-modal">
  <form method="dialog">
    <h2>Confirm Action</h2>
    <p>Are you sure you want to proceed?</p>
    <button value="cancel">Cancel</button>
    <button value="confirm" autofocus>Confirm</button>
  </form>
</dialog>

<script>
  const dialog = document.getElementById('user-dialog');
  // Open as modal (traps focus, shades backdrop automatically)
  dialog.showModal();
</script>

<style>
  dialog::backdrop {
    background: oklch(0% 0 0 / 60%);
    backdrop-filter: blur(4px);
  }
</style>
```

### Pattern 2: Modular Card with CSS Container Queries
```css
/* Parent establishes container context */
.card-container {
  container-type: inline-size;
}

/* Component styles adapt to its container, NOT the global viewport */
@container (inline-size < 400px) {
  .product-card {
    flex-direction: column;
  }
}

@container (inline-size >= 400px) {
  .product-card {
    display: grid;
    grid-template-columns: 120px 1fr;
  }
}
```

### Pattern 3: Compositor Scroll-Driven Progress Bar
```css
/* 60fps smooth scroll progress: ZERO JavaScript execution on scroll */
.scroll-progress-bar {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 4px;
  background: oklch(65% 0.24 260);
  transform-origin: 0 50%;
  animation: scale-progress linear;
  animation-timeline: scroll(root block);
}

@keyframes scale-progress {
  from { transform: scaleX(0); }
  to { transform: scaleX(1); }
}
```

### Pattern 4: Frictionless Form Validation with `:user-valid` / `:user-invalid`
```css
/* Only shows green/red feedback AFTER user has interacted and blurred */
input:user-valid {
  border-color: oklch(62% 0.19 145);
}

input:user-invalid {
  border-color: oklch(55% 0.22 25);
}
```

---

## 3. Core Web Vitals & Asset Priority Protocol

1. **Largest Contentful Paint (LCP):**
   - The primary hero banner or image must NEVER be lazy-loaded:
     ```html
     <img src="/hero.webp" fetchpriority="high" loading="eager" alt="Hero banner">
     ```
2. **Cumulative Layout Shift (CLS):**
   - Always reserve aspect-ratio or explicit `width` and `height` attributes on images, videos, and canvas elements:
     ```css
     img { aspect-ratio: 16 / 9; width: 100%; height: auto; }
     ```
3. **Offscreen Rendering Optimization:**
   - Boost page scroll and initial render speed by skipping offscreen DOM rendering:
     ```css
     .offscreen-section {
       content-visibility: auto;
       contain-intrinsic-size: 0 600px;
     }
     ```
