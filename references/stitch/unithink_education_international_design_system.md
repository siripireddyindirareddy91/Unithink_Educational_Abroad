---
name: "Unithink Education International"
description: "Warm, trustworthy international education consultancy design system pairing Unithink's signature crimson and warm cream paper surfaces with Plus Jakarta Sans and Inter."
---

## Overview

Unithink Education International's design system balances **academic authority** with **warm, parent-and-student-friendly clarity**. Built for Indian students, parents, and working professionals navigating high-stakes career and admission decisions (both in India and across 29 countries abroad), the interface feels like an editorial, trustworthy counselling studio rather than a noisy EdTech marketplace.

The visual language pairs **warm off-white paper surfaces** (`#FBF9F6`) and **crisp white elevated cards** (`#FFFFFF`) with Unithink's signature **crimson brand accent** (`#A51217`), **deep academic navy** (`#1E3A5F`) for global credibility, and **warm amber** (`#9B4500`) for awards and highlights. Layouts are spacious, structured on a clean 12-column grid, and use clear typographic hierarchy so families can scan pricing, country guides, and next steps without overwhelm.

## Colors

The palette preserves Unithink's authentic brand colors—warm cream paper (`#FBF9F6`), deep charcoal ink (`#1B1A19`), muted stone (`#6B645D`), and signature crimson (`#A51217`)—refined with complementary academic navy and warm amber for international credibility and recognition badges.

- **Primary (`#A51217`):** Unithink Crimson. Used for primary CTAs ("Book a free call"), active navigation indicators, and key highlights.
- **Secondary (`#1E3A5F`):** Academic Navy. Used for international university trust signals, secondary callouts, and structured informational headers.
- **Tertiary (`#9B4500`):** Warm Amber. Used sparingly for awards, recognition badges, and "New" mentorship tags.
- **Surface (`#FBF9F6`):** Warm Paper. The signature Unithink canvas background that feels approachable and editorial rather than clinical.

```yaml
colors:
  primary: "#A51217"
  on-primary: "#FFFFFF"
  primary-container: "#FFEDEA"
  on-primary-container: "#7D0009"
  secondary: "#1E3A5F"
  on-secondary: "#FFFFFF"
  secondary-container: "#EBF1FF"
  on-secondary-container: "#133155"
  tertiary: "#9B4500"
  on-tertiary: "#FFFFFF"
  tertiary-container: "#FFEDE5"
  on-tertiary-container: "#532200"
  error: "#BA1A1A"
  on-error: "#FFFFFF"
  error-container: "#FFDAD6"
  on-error-container: "#93000A"
  success: "#166534"
  on-success: "#FFFFFF"
  success-container: "#DCFCE7"
  whatsapp: "#075E54"
  on-whatsapp: "#FFFFFF"
  surface: "#FBF9F6"
  surface-dim: "#EBE1D8"
  surface-container-lowest: "#FFFFFF"
  surface-container-low: "#F7F3EE"
  surface-container: "#F1ECE5"
  surface-container-high: "#EBE1D8"
  on-surface: "#1B1A19"
  on-surface-variant: "#6B645D"
  outline: "#8A6C69"
  outline-variant: "#E2D8CF"
  inverse-surface: "#1B1A19"
  inverse-on-surface: "#FBF9F6"
```

## Typography

**Plus Jakarta Sans** drives all display and section headings with confident geometric warmth and tight tracking, while **Inter** handles all body copy, pricing tables, form labels, and navigation items for effortless legibility across desktop, tablet, and mobile. Numeric figures (statistics, ₹ pricing, GST notes, counts) use `tabular-nums`.

```yaml
typography:
  display-lg:
    fontFamily: "Plus Jakarta Sans"
    fontSize: 56px
    fontWeight: 800
    lineHeight: 64px
    letterSpacing: -1.2px
  display-lg-mobile:
    fontFamily: "Plus Jakarta Sans"
    fontSize: 32px
    fontWeight: 800
    lineHeight: 38px
    letterSpacing: -0.6px
  display-md:
    fontFamily: "Plus Jakarta Sans"
    fontSize: 44px
    fontWeight: 700
    lineHeight: 52px
    letterSpacing: -0.8px
  display-md-mobile:
    fontFamily: "Plus Jakarta Sans"
    fontSize: 28px
    fontWeight: 700
    lineHeight: 34px
    letterSpacing: -0.5px
  headline-lg:
    fontFamily: "Plus Jakarta Sans"
    fontSize: 36px
    fontWeight: 700
    lineHeight: 44px
    letterSpacing: -0.6px
  headline-lg-mobile:
    fontFamily: "Plus Jakarta Sans"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 30px
    letterSpacing: -0.3px
  headline-md:
    fontFamily: "Plus Jakarta Sans"
    fontSize: 28px
    fontWeight: 700
    lineHeight: 36px
    letterSpacing: -0.4px
  headline-sm:
    fontFamily: "Plus Jakarta Sans"
    fontSize: 22px
    fontWeight: 600
    lineHeight: 30px
    letterSpacing: -0.2px
  title-lg:
    fontFamily: "Plus Jakarta Sans"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 26px
    letterSpacing: -0.1px
  title-md:
    fontFamily: "Inter"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: 0px
  body-lg:
    fontFamily: "Inter"
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28px
    letterSpacing: 0px
  body-md:
    fontFamily: "Inter"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0px
  body-sm:
    fontFamily: "Inter"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 0px
  label-lg:
    fontFamily: "Inter"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0.1px
  label-md:
    fontFamily: "Inter"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: 0.4px
  label-sm:
    fontFamily: "Inter"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: 0.6px
```

## Layout & Spacing

Desktop layouts use a **Fixed-Max-Width 12-Column Grid** (`max-w-7xl` / `1280px` container with `32px` horizontal padding on desktop, `24px` on tablet, and `16px` on mobile). Sections alternate cleanly between warm paper (`surface`) and crisp white (`surface-container-lowest`) or subtle sand (`surface-container-low`) bands with generous vertical rhythm (`64px`–`96px` section padding on desktop, `48px` on mobile).

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 16px
  gutter-lg: 24px
  gutter-xl: 32px
  section-sm: 48px
  section-lg: 80px
```

## Elevation & Depth

Hierarchy is established primarily through **tonal surface contrast** (`surface` vs `surface-container-lowest` vs `surface-container-low`) and **hairline warm borders** (`outline-variant`), paired with soft, diffused ambient shadows (`0 4px 20px -2px rgba(27, 26, 25, 0.06)`) on interactive cards and floating navigation. Avoid heavy drop shadows or harsh black borders.

## Shapes

Cards and containers use generous, approachable rounded corners that feel modern and student-friendly without looking toy-like. Buttons use pill or soft-rounded corners (`12px` for primary actions, `9999px` for badges, chips, and floating WhatsApp/sticky pills).

```yaml
rounded:
  sm: 6px
  DEFAULT: 12px
  md: 16px
  lg: 20px
  xl: 24px
  full: 9999px
```

## Motion & Micro-interaction

Interactions are crisp, reassuring, and purposeful. Hovering cards lifts them subtly (`-translate-y-0.5`) with a gentle border tint; dropdowns and FAQ accordions open smoothly without layout jank. Nothing loops distractingly or obscures content.

```yaml
motion:
  state-change:
    duration: 150ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 240ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
  surface-exit:
    duration: 150ms
    delay: 0ms
    timingFunction: cubic-bezier(0.3, 0, 1, 1)
```

## Voice & Content Strategy

- **Tone of voice:** Warm, candid, and grounded—"counsellors first." Speak directly to students and parents in plain English without corporate jargon or exaggerated promises ("No guarantees we cannot keep").
- **Capitalisation:** Sentence case for headings, navigation items, and buttons (e.g., "Book a free call", "Find your happy path.", "Plans & prices").
- **Numbers & Pricing:** Always show Indian Rupee (`₹`) prices with `+ GST` clarity (e.g., `₹3,500 + GST per session`, `₹25,000 + GST per admission cycle`, `From ₹48,500 + GST per intake`).
- **Action Labels:** Clear, outcome-oriented verbs ("Book a free call", "Take the quiz", "Predict my colleges", "Request a callback").

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Accordion** → `@components/accordion.html` — `accordion-single`, `accordion-group`
- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html` — `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **Dropdown Menu** → `@components/dropdown-menu.html` — `dropdown-menu-standard`, `dropdown-menu-with-icon`, `dropdown-menu-with-submenu`
- **Input Field** → `@components/input-field.html` — `input-field-text`, `input-field-icon`
- **Typography** → `@components/typography.html` — `typography-display`, `typography-body`, `typography-label`
