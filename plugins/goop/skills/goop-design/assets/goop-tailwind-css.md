# goop-tailwind.css

The look's names for Tailwind v4: the code block below is `goop-tailwind.css`, whole.

```css
/* Goop look · MIT License · Copyright (c) 2026 Goop · https://github.com/Goop-so/skills */
/* Goop look for Tailwind CSS v4 — gives Tailwind the look's own names, so utilities and the g- classes share one set
   of values. Import it after Tailwind and goop.css:
     @import "tailwindcss";
     @import "./goop.css";
     @import "./goop-tailwind.css";
   Then write bg-background, text-muted-foreground, border-border, bg-primary, rounded-card, shadow-hairline …
   The values live in goop.css only; this file holds names, never values. */

@theme inline {
  --color-background: var(--background);
  --color-foreground: var(--foreground);
  --color-foreground-strong: var(--foreground-strong);
  --color-secondary-foreground: var(--secondary-foreground);
  --color-muted: var(--muted);
  --color-muted-foreground: var(--muted-foreground);
  --color-subtle: var(--subtle);
  --color-subtle-foreground: var(--subtle-foreground);
  --color-accent: var(--accent);
  --color-accent-strong: var(--accent-strong);
  --color-primary: var(--primary);
  --color-primary-hover: var(--primary-hover);
  --color-primary-foreground: var(--primary-foreground);
  --color-border: var(--border);
  --color-input: var(--input);
  --color-input-hover: var(--input-hover);
  --color-ring: var(--ring);
  --color-link: var(--link);
  --color-hairline: var(--hairline);
  --color-hairline-strong: var(--hairline-strong);
  --color-tint: var(--tint);
  --color-tint-strong: var(--tint-strong);
  --color-track: var(--track);
  --color-popover: var(--popover);
  --color-scrim: var(--scrim);
  --color-success: var(--success);
  --color-warning: var(--warning);
  --color-destructive: var(--destructive);
  --color-green: var(--green);
  --color-green-ink: var(--green-ink);
  --color-green-soft: var(--green-soft);
  --color-red: var(--red);
  --color-red-soft: var(--red-soft);
  --color-yellow: var(--yellow);
  --color-yellow-ink: var(--yellow-ink);
  --color-yellow-soft: var(--yellow-soft);
  --color-blue: var(--blue);
  --color-blue-ink: var(--blue-ink);
  --color-blue-soft: var(--blue-soft);
  --color-orange: var(--orange);
  --color-pink: var(--pink);
  --color-chart-1: var(--chart-1);
  --color-chart-2: var(--chart-2);
  --color-chart-3: var(--chart-3);
  --color-chart-4: var(--chart-4);
  --color-chart-5: var(--chart-5);

  --radius-field: var(--radius);
  --radius-card: var(--radius-card);
  --radius-panel: var(--radius-panel);

  --shadow-hairline: 0 0 0 0.5px var(--hairline), var(--shadow-xs);
  --shadow-raised: 0 0 0 0.5px var(--hairline), var(--shadow-md);
  --shadow-overlay: 0 0 0 0.5px var(--hairline), var(--shadow-lg);

  --ease-enter: var(--ease-enter);
}
```
