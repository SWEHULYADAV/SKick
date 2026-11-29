# Modern Frontend Design, Anti-Slop & Component Architecture

Synthesized from **heydamir/unslop**, **google-labs-code/stitch-skills**, **nextlevelbuilder/ui-ux-pro-max-skill**, **shadcn/ui**, and **Framer Motion / GSAP ScrollTrigger**. Eliminates generic AI visual slop in favor of human aesthetic polish, design-contract enforcement, and production component engineering.

---

## 1. The Anti-Slop Quality Gate (heydamir/unslop)

AI coding assistants default to recognizable, lazy design clichés. Enforce this strict removal checklist:

| AI Visual Slop (Strictly Prohibited) | Intentional Human Design (Mandated Standard) |
| :--- | :--- |
| **Cliche Gradients:** `bg-gradient-to-r from-purple-500 to-indigo-500` on every heading. | Deep monochrome base with single purposeful brand accent or subtle linear specular highlights. |
| **Glow Overload:** Excessive neon colored borders on every single card. | Crisp `1px solid rgba(255, 255, 255, 0.08)` borders with localized cursor spotlight glows. |
| **Emoji Bullet Points:** 🚀, 💡, 🔥, ✨ as feature list indicators. | Clean, precision Lucide SVG icons with consistent stroke-width (1.5px) and muted tones. |
| **Repetitive Card Grid:** 3 identical feature cards with an icon, title, and 2 lines of lorem ipsum. | Asymmetric Bento Grids with varying col-spans (Span 8 + 4) and live interactive micro-previews. |
| **Floating Meaningless Shapes:** Random geometric SVG circles/triangles in the background. | Meaningful functional visuals: UI mockups, terminal outputs, or data architecture graphs. |

---

## 2. The Stitch Design Contract (`DESIGN.md`)

Following **Google Labs Stitch**, maintain a persistent `DESIGN.md` in the project root to guarantee that all subagents and turns adhere to a single visual contract:

```markdown
# Project Design System Contract (DESIGN.md)

## Color Palette
- Background: #09090b (Zinc 950)
- Surface: #121215 (Zinc 900 elevated)
- Border: rgba(255, 255, 255, 0.08)
- Text Primary: #f4f4f5 (Zinc 100)
- Text Muted: #71717a (Zinc 500)
- Accent: #3b82f6 (Blue 500)

## Typography Scales
- Display H1: font-sans font-bold text-4xl sm:text-6xl tracking-tight leading-none
- Section H2: font-sans font-semibold text-2xl sm:text-3xl tracking-tight
- Body Text: font-sans text-base text-zinc-400 leading-relaxed
- Code / Badges: font-mono text-xs uppercase tracking-wider text-zinc-300

## Component Radii & Shadows
- Cards: rounded-2xl border border-white/10 bg-zinc-900/60 backdrop-blur-xl
- Buttons: rounded-lg px-4 py-2 font-medium text-sm transition-all
```

---

## 3. shadcn/ui Component Architecture

Adhere to the copy-paste headless primitive pattern:
1. **Radix UI Primitives:** Never build accessible dialogs, dropdowns, tooltips, or popovers from scratch. Use `@radix-ui/react-*` for full WAI-ARIA compliance, keyboard navigation, and focus trapping.
2. **Class Variance Authority (`cva`):** Centralize component variants in single type-safe definitions:
   ```typescript
   import { cva, type VariantProps } from "class-variance-authority";

   export const buttonVariants = cva(
     "inline-flex items-center justify-center rounded-lg text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-2 disabled:pointer-events-none disabled:opacity-50",
     {
       variants: {
         variant: {
           default: "bg-primary text-primary-foreground hover:bg-primary/90",
           destructive: "bg-destructive text-destructive-foreground hover:bg-destructive/90",
           outline: "border border-input bg-background hover:bg-accent hover:text-accent-foreground",
           ghost: "hover:bg-accent hover:text-accent-foreground",
         },
         size: {
           default: "h-10 px-4 py-2",
           sm: "h-9 rounded-md px-3",
           lg: "h-11 rounded-md px-8",
           icon: "h-10 w-10",
         },
       },
       defaultVariants: {
         variant: "default",
         size: "default",
       },
     }
   );
   ```

---

## 4. Production Motion: Framer Motion & GSAP ScrollTrigger

### A. Framer Motion (Component-Level Choreography)
- **Exit Animations:** Always wrap conditional elements in `<AnimatePresence>`:
  ```tsx
  <AnimatePresence mode="wait">
    {isOpen && (
      <motion.div
        initial={{ opacity: 0, y: 8, scale: 0.98 }}
        animate={{ opacity: 1, y: 0, scale: 1 }}
        exit={{ opacity: 0, y: -8, scale: 0.98 }}
        transition={{ duration: 0.2, ease: [0.16, 1, 0.3, 1] }}
      />
    )}
  </AnimatePresence>
  ```
- **Layout Morphing:** Use `layoutId` for smooth shared-element transitions without manual pixel calculations.

### B. GSAP ScrollTrigger (Page-Level Pin & Scrub)
- When building complex scroll-bound product tours:
  - Use `gsap.timeline({ scrollTrigger: { trigger: container, pin: true, scrub: 1 } })`.
  - Always clean up instances in component unmount: `ScrollTrigger.getAll().forEach(t => t.kill())`.
