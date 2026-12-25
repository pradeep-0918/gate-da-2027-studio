---
name: "GATE DA 2027 Studio"
description: "An archival-paper and Prussian-ink academic design system engineered for long, fatigue-free deep-study sessions, dense mathematical notation, and analytical exam readiness."
---

## Overview

GATE DA 2027 Studio is built for serious aspirants preparing for the GATE 2027 Data Science & Artificial Intelligence paper (Organizing Institute: IIT Madras). The interface embodies the calm authority of an academic monograph paired with the precision of a technical instrument.

- **Brand Personality:** Focused, scholarly, disciplined, and unhurried.
- **Target Audience:** Engineering and data science aspirants conducting multi-hour reading, problem-solving, and timed mock-test sessions.
- **Design Style:** **Soft Paper Minimalism** — cool limestone drafting surfaces (`#F8F9FB` / `#FFFFFF`), deep Prussian ink (`#022448` / `#1E3A5F`) for primary structure, and restrained vermilion (`#AC3400`) reserved strictly for high-yield alerts, exam-angle callouts, and active focus states.

## Colors

The palette avoids harsh pure-black-on-white glare and over-saturated SaaS blues. Cool limestone surfaces reduce visual fatigue during long analytical reading, while Prussian ink anchors navigation and primary actions.

- **Primary (Prussian Ink):** Anchors navigation active states, primary CTAs, and mastery progress indicators.
- **Secondary (Vermilion Ochre):** Reserved for high-yield 2027 focus callouts, exam-twist highlights, and overdue revision indicators.
- **Tertiary (Scholarly Amber):** Used for streak indicators, 2-mark weightage badges, and pattern-angle hints.
- **Semantic Status:** `success` (forest teal `#0F6B4E`) denotes solved/mastered concepts; `warning` (amber `#9A5B00`) denotes flagged or review-needed items; `error` (`#BA1A1A`) denotes incorrect responses and negative marking deductions.

```yaml
colors:
  success: "#0F6B4E"
  on-success: "#FFFFFF"
  success-container: "#D3F4E5"
  on-success-container: "#063D2B"
  warning: "#8F5400"
  on-warning: "#FFFFFF"
  warning-container: "#FFE8C8"
  on-warning-container: "#4D2B00"
  primary-tint: "#EBF1FF"
  on-primary-tint: "#022448"
  secondary-tint: "#FFEDE8"
  on-secondary-tint: "#5D1800"
  light:
    primary: "#022448"
    on-primary: "#FFFFFF"
    primary-container: "#1E3A5F"
    on-primary-container: "#EBF1FF"
    secondary: "#AC3400"
    on-secondary: "#FFFFFF"
    secondary-container: "#FFDBD0"
    on-secondary-container: "#5D1900"
    tertiary: "#60410C"
    on-tertiary: "#FFFFFF"
    tertiary-container: "#FFEEDC"
    on-tertiary-container: "#452B00"
    error: "#BA1A1A"
    on-error: "#FFFFFF"
    error-container: "#FFDAD6"
    on-error-container: "#93000A"
    background: "#F8F9FB"
    on-background: "#191C1E"
    surface: "#F8F9FB"
    surface-dim: "#D9DADC"
    surface-bright: "#FFFFFF"
    surface-container-lowest: "#FFFFFF"
    surface-container-low: "#F2F4F6"
    surface-container: "#EDEEF0"
    surface-container-high: "#E7E8EA"
    surface-container-highest: "#E1E2E4"
    on-surface: "#191C1E"
    surface-variant: "#E0E2EB"
    on-surface-variant: "#43474E"
    outline: "#74777F"
    outline-variant: "#C4C6CF"
    inverse-surface: "#2E3132"
    inverse-on-surface: "#F0F1F3"
    inverse-primary: "#ADC8F5"
  dark:
    primary: "#ADC8F5"
    on-primary: "#133155"
    primary-container: "#1E3A5F"
    on-primary-container: "#D5E3FF"
    secondary: "#FFB59D"
    on-secondary: "#5D1800"
    secondary-container: "#832600"
    on-secondary-container: "#FFD8CC"
    tertiary: "#EDBF7F"
    on-tertiary: "#452B00"
    tertiary-container: "#60410C"
    on-tertiary-container: "#FFEEDC"
    error: "#FFB4AB"
    on-error: "#690005"
    error-container: "#93000A"
    on-error-container: "#FFDAD6"
    background: "#111415"
    on-background: "#E1E2E4"
    surface: "#111415"
    surface-dim: "#111415"
    surface-bright: "#37393B"
    surface-container-lowest: "#0C0F10"
    surface-container-low: "#191C1E"
    surface-container: "#1D2022"
    surface-container-high: "#282A2C"
    surface-container-highest: "#323537"
    on-surface: "#E1E2E4"
    surface-variant: "#43474E"
    on-surface-variant: "#C4C6CF"
    outline: "#8E9199"
    outline-variant: "#43474E"
    inverse-surface: "#E1E2E4"
    inverse-on-surface: "#2E3132"
    inverse-primary: "#455F87"
```

## Typography

A three-family academic hierarchy pairs **Fraunces** for scholarly headings and concept titles, **Recursive** for crisp UI controls and long-form analytical reading, and **Azeret Mono** for Python, SQL, mathematical expressions, and tabular exam metrics. All numeric metrics, timers, accuracy percentages, and question indices use `tabular-nums`.

```yaml
typography:
  display-lg:
    fontFamily: "Fraunces"
    fontSize: 36px
    fontWeight: 600
    lineHeight: 44px
    letterSpacing: -0.5px
  display-lg-mobile:
    fontFamily: "Fraunces"
    fontSize: 28px
    fontWeight: 600
    lineHeight: 36px
    letterSpacing: -0.25px
  headline-lg:
    fontFamily: "Fraunces"
    fontSize: 26px
    fontWeight: 600
    lineHeight: 34px
    letterSpacing: -0.25px
  headline-md:
    fontFamily: "Fraunces"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 28px
    letterSpacing: 0px
  title-lg:
    fontFamily: "Recursive"
    fontSize: 17px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: 0px
  title-md:
    fontFamily: "Recursive"
    fontSize: 15px
    fontWeight: 600
    lineHeight: 22px
    letterSpacing: 0px
  body-lg:
    fontFamily: "Recursive"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0px
  body-md:
    fontFamily: "Recursive"
    fontSize: 13.5px
    fontWeight: 400
    lineHeight: 21px
    letterSpacing: 0px
  body-sm:
    fontFamily: "Recursive"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 18px
    letterSpacing: 0.1px
  label-lg:
    fontFamily: "Recursive"
    fontSize: 13px
    fontWeight: 600
    lineHeight: 18px
    letterSpacing: 0.1px
  label-md:
    fontFamily: "Recursive"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0.2px
  label-sm:
    fontFamily: "Recursive"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 14px
    letterSpacing: 0.4px
  mono-md:
    fontFamily: "Azeret Mono"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 0px
  mono-sm:
    fontFamily: "Azeret Mono"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0px
```

## Layout & Spacing

Desktop screens target a `1440x900` frame with a persistent `224px` left navigation rail and a fluid main workspace (`1216px`) structured on a 12-column grid. A compact-analytical rhythm (`12px`–`16px` card gutters, `24px` page padding) allows dense multi-panel views—such as the Practice Arena with its question palette and the Theory Reader with its concept outline—to remain scannable without crowding. Long-form theory prose is constrained to `68ch` (`max-w-prose`) for comfortable eye tracking.

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 12px
  gutter-lg: 16px
  gutter-xl: 24px
  section: 32px
  page-margin: 24px
```

## Elevation & Depth

Hierarchy is established through **Tonal Layering** and **Hairline Dividers** rather than heavy drop shadows. The canvas sits on `surface` (`#F8F9FB`), primary cards sit on `surface-container-lowest` (`#FFFFFF`) with a `1px` `outline-variant` (`#C4C6CF`) border, and recessed code/formula blocks or secondary panels sit on `surface-container-low` (`#F2F4F6`). Drop shadows are omitted to preserve a crisp, printed-page feel.

## Shapes

Containers use **Soft Paper Cards** geometry: `10px`–`12px` corners for primary cards and panels, `8px` for buttons and inputs, and `6px` for compact question-palette cells and status badges. Nested elements step down in radius (`inner ≈ outer - padding`).

```yaml
rounded:
  sm: 6px
  DEFAULT: 8px
  md: 10px
  lg: 12px
  xl: 16px
  full: 9999px
```

## Motion & Micro-interaction

Motion is crisp, understated, and functional. Interactive state changes (hover, option selection, bookmark toggles) settle in `120ms`. Collapsible solution drawers and outline panels use a `220ms` decelerating curve. Nothing loops or pulses decoratively.

```yaml
motion:
  state-change:
    duration: 120ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 220ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
  surface-exit:
    duration: 150ms
    delay: 0ms
    timingFunction: cubic-bezier(0.3, 0, 1, 1)
```

## Voice & Content Strategy

- **Tone:** Calm, precise, exam-literate, and encouraging without hype. Never use marketing buzzwords.
- **Capitalisation:** Title case for section names and primary navigation; sentence case for descriptions, hints, and question prompts.
- **Terminology:** Always use the exact 8 official GATE DA syllabus section names. Use standard GATE question abbreviations (`MCQ`, `MSQ`, `NAT`) and mark values (`1M`, `2M`, `+1 / -0.33`, `+2 / -0.67`).
- **Action Labels:** Use specific verb phrases (`Resume Bayes Theorem`, `Check Answer`, `Start 65-Question Mock`, `Retry Incorrect`).
- **Numbers & Formatting:** All percentages, accuracies, countdowns, and scores use `tabular-nums` (e.g., `74.2%`, `412 / 800`, `42:18`).

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Badge** → `@components/badge.html` — `badge-numeric`, `badge-dot`
- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html` — `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **Table** → `@components/table.html` — `table-standard`, `table-interactive`, `table-selectable`
- **Typography** → `@components/typography.html` — `typography-display`, `typography-body`, `typography-label`
