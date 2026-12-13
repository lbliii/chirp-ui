---
title: Get Started
description: Migrate an existing Chirp UI project
draft: false
weight: 10
lang: en
type: doc
keywords: [chirp-ui, installation, setup, quickstart]
category: get-started

cascade:
  type: doc
---

[Migrate one field](/docs/get-started/app-owned-field/) · Find the macro, styles and behavior behind an existing screen. Move a field into a template your app owns without changing how its form submits.


## Existing installations

**Chirp UI is deprecated.** Use HTML, Kida components and CSS owned by your application for new work. Existing releases and the component reference remain available for migration.

Keep the versions in your lockfile while you migrate. Replace one component at a time, verify form submission and keyboard behavior, then remove the integration helper, stylesheet links and package once the last import is gone.

Reference for existing projects

1. **In a Chirp app** — install the library and call `use_chirp_ui(app)` to get the Kida macros, filters, and assets. Start at [[/docs/get-started/installation/|Installation]].
2. **On a Bengal site** — apply the packaged **chirp-theme** by setting `theme: "chirp-theme"` in your site config. Requires Bengal **>=0.3.3** (for `library_asset_tags()`). See [[/docs/get-started/installation/#apply-the-chirp-theme-bengal-theme|Apply the chirp-theme Bengal theme]] and the [[/docs/theming/chirp-theme/|chirp-theme reference]].
