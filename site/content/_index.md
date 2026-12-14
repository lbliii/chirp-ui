---
title: Chirp UI | Deprecated
description: Find the macro, styles and behavior behind an existing screen. Move a field into a template your app owns without changing how its form submits.
layout: home
# The packaged Chirp theme still renders its own home template in compatibility tests.
template: home.html
weight: 100
type: page
draft: false
lang: en
keywords: [chirp-ui, components, ui, htmx, kida, chirp, templates, alpine, marketing pages]
category: home

blob_background: false

hero_eyebrow: chirp-ui
hero_summary: Chirp UI is deprecated. Keep existing screens working while you move their markup and styles into your app.
hero_points:
  - Server-rendered HTML
  - Optional htmx and Alpine

cta_buttons:
  - text: Migrate one field
    url: /docs/get-started/app-owned-field/
    style: primary
  - text: Browse components
    url: /docs/components/
    style: secondary

hero_preview:
  eyebrow: Example interface
  title: Common app screens, ready to render.
  summary: Use ready-made UI for common screens, then customize the rendered HTML and CSS for your app.
  nav_items: [Overview, Docs, Settings]
  proof_items: [Forms, Navigation, Content]
  feature_title: Account settings
  feature_text: Labels, inputs, validation messages, and actions render as normal HTML.
  cta_text: Open the docs
  cta_url: /docs/
  resource_text: API reference

proof_metrics:
  - value: 100+
    label: components and patterns
    hint: Forms, cards, nav, overlays, and shell UI.
  - value: 0
    label: utility classes
    hint: Compose with components, not class strings.
  - value: HTML
    label: by default
    hint: Add htmx or Alpine only where interaction needs it.

marketing_shapes:
  - eyebrow: Pages
    title: Product and documentation pages
    description: Start with page sections for headings, feature blocks, proof points, resource cards, and calls to action.
    href: /docs/patterns/product-pages/
    layout: hero
  - eyebrow: Apps
    title: Application screens
    description: Use forms, drawers, navigation, modals, tabs, and command surfaces for everyday product UI.
    href: /docs/components/
    layout: feature
  - eyebrow: Data
    title: Status and summary views
    description: Show counters, badges, tables, timelines, and resource lists without designing each screen from scratch.
    href: /showcase/
    layout: proof
  - eyebrow: Docs
    title: Guides and reference surfaces
    description: Build catalog pages, release lists, API references, and long-form documentation with consistent navigation.
    href: /docs/
    layout: links
  - eyebrow: CTA
    title: Next-step sections
    description: Give people a clear path to install, read, browse, or open a working example.
    href: /docs/app-shell/
    layout: cta

feature_sections:
  - eyebrow: Server-rendered pages
    title: Use components where you already render HTML
    description: Chirp UI fits static sites, docs, and Python web apps that return HTML first. Add interaction only where the screen needs it.
    label: Page patterns
    href: /docs/patterns/product-pages/
    reverse: false
    visual_title: Page kit
    visual_items:
      - Hero and section headers
      - Feature and resource cards
      - Metrics and calls to action
  - eyebrow: App interfaces
    title: Keep common product screens consistent
    description: Forms, navigation, overlays, and app-shell layouts use the same component library, so docs and product screens do not drift apart.
    label: App shell guide
    href: /docs/app-shell/
    reverse: true
    visual_title: App kit
    visual_items:
      - Forms and validation
      - Sidebar and page map
      - Command palette

ecosystem_logos:
  - name: Bengal
    href: https://lbliii.github.io/bengal/
    external: true
  - name: Chirp
    href: https://lbliii.github.io/chirp/
    external: true
  - name: Kida
    href: https://lbliii.github.io/kida/
    external: true
  - name: Pounce
    href: https://lbliii.github.io/pounce/
    external: true
  - name: Patitas
    href: https://lbliii.github.io/patitas/
    external: true
  - name: Rosettes
    href: https://lbliii.github.io/rosettes/
    external: true

quick_links:
  - title: Component library
    href: /docs/components/
    description: Browse reusable UI for layout, forms, navigation, overlays, and data display.
  - title: Pattern recipes
    href: /docs/patterns/
    description: See how components combine into product, media, forum, and workspace screens.
  - title: Release notes
    href: /releases/
    description: Track shipped changes and migration notes.

final_cta:
  title: Move one field into your app.
  description: Capture the label, validation and form behavior before changing the field. Verify the same behavior after the move.
  primary_text: Migrate one field
  primary_url: /docs/get-started/app-owned-field/
  secondary_text: Open the API reference
  secondary_url: /api/

show_recent_posts: false
---

**Chirp UI is deprecated.** Use HTML, Kida components and CSS owned by your application for new work. Existing releases and the component reference remain available for migration.

Keep the versions in your lockfile while you migrate. Replace one component at a time, verify form submission and keyboard behavior, then remove the integration helper, stylesheet links and package once the last import is gone.

Keep the app's existing integration and assets while replacing one component.
Start with the [email field walkthrough](/docs/get-started/app-owned-field/).
For a new app use [Chirp's templates and HTML](https://lbliii.github.io/chirp/docs/get-started/).
The component reference remains available for existing users.

## Continue

- [Migrate one field](/docs/get-started/app-owned-field/)
- [Browse components](/docs/components/)
- [Browse the documentation](/docs/)
- [How Chirp UI works](https://github.com/lbliii/chirp-ui/blob/main/docs/architecture-guide.md)
