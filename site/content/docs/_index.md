---
title: Documentation
description: Everything you need to know about chirp-ui
draft: false
weight: 10
lang: en
type: doc
keywords: [chirp-ui, documentation, components, chirp, kida]
category: overview

cascade:
  type: doc
---

**Chirp UI is deprecated.** Use HTML, Kida components and CSS owned by your application for new work. Existing releases and the component reference remain available for migration.

Keep the versions in your lockfile while you migrate. Replace one component at a time, verify form submission and keyboard behavior, then remove the integration helper, stylesheet links and package once the last import is gone.

[Move a field into your own template](/docs/get-started/app-owned-field/)

## Learn chirp-ui

<div class="chirpui-grid chirpui-grid--cols-2 chirpui-grid--gap-md chirp-theme-directive-cards">
  <article class="chirpui-card chirp-theme-directive-card">
    <header class="chirpui-card__header">
      <span class="chirpui-card__icon" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" fill="currentColor"><path d="M152,224a8,8,0,0,1-8,8H112a8,8,0,0,1,0-16h32A8,8,0,0,1,152,224ZM128,112a12,12,0,1,0-12-12A12,12,0,0,0,128,112Zm95.62,43.83-12.36,55.63a16,16,0,0,1-25.51,9.11L158.51,200h-61L70.25,220.57a16,16,0,0,1-25.51-9.11L32.38,155.83a16.09,16.09,0,0,1,3.32-13.71l28.56-34.26a123.07,123.07,0,0,1,8.57-36.67c12.9-32.34,36-52.63,45.37-59.85a16,16,0,0,1,19.6,0c9.34,7.22,32.47,27.51,45.37,59.85a123.07,123.07,0,0,1,8.57,36.67l28.56,34.26A16.09,16.09,0,0,1,223.62,155.83ZM99.43,184h57.14c21.12-37.54,25.07-73.48,11.74-106.88C156.55,47.64,134.49,29,128,24c-6.51,5-28.57,23.64-40.33,53.12C74.36,110.52,78.31,146.46,99.43,184Zm-15,5.85Q68.28,160.5,64.83,132.16L48,152.36,60.36,208l.18-.13ZM208,152.36l-16.83-20.2q-3.42,28.28-19.56,57.69l23.85,18,.18.13Z"/></svg></span>
      <div class="chirpui-card__header-content">
        <a class="chirpui-card__title" href="./get-started/">Get Started</a>
      </div>
    </header>
    <div class="chirpui-card__body">
      <p>Install chirp-ui and wire it into your Chirp app.</p>
    </div>
  </article>
  <article class="chirpui-card chirp-theme-directive-card">
    <header class="chirpui-card__header">
      <span class="chirpui-card__icon" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" fill="none"><title>Stack</title><path fill="currentColor" d="M230.91,172A8,8,0,0,1,228,182.91l-96,56a8,8,0,0,1-8.06,0l-96-56A8,8,0,0,1,36,169.09l92,53.65,92-53.65A8,8,0,0,1,230.91,172ZM220,121.09l-92,53.65L36,121.09A8,8,0,0,0,28,134.91l96,56a8,8,0,0,0,8.06,0l96-56A8,8,0,1,0,220,121.09ZM24,80a8,8,0,0,1,4-6.91l96-56a8,8,0,0,1,8.06,0l96,56a8,8,0,0,1,0,13.82l-96,56a8,8,0,0,1-8.06,0l-96-56A8,8,0,0,1,24,80Zm23.88,0L128,126.74,208.12,80,128,33.26Z"/></svg></span>
      <div class="chirpui-card__header-content">
        <a class="chirpui-card__title" href="/showcase/">Component showcase</a>
      </div>
    </header>
    <div class="chirpui-card__body">
      <p>Browse every macro and pattern in the live, interactive showcase.</p>
    </div>
  </article>
  <article class="chirpui-card chirp-theme-directive-card">
    <header class="chirpui-card__header">
      <span class="chirpui-card__icon" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" fill="none"><title>Puzzle</title><path fill="currentColor" d="M220.27,158.54a8,8,0,0,0-7.7-.46,20,20,0,1,1,0-36.16A8,8,0,0,0,224,114.69V72a16,16,0,0,0-16-16H171.78a35.36,35.36,0,0,0,.22-4,36.11,36.11,0,0,0-11.36-26.24,36,36,0,0,0-60.55,23.62,36.56,36.56,0,0,0,.14,6.62H64A16,16,0,0,0,48,72v32.22a35.36,35.36,0,0,0-4-.22,36.12,36.12,0,0,0-26.24,11.36,35.7,35.7,0,0,0-9.69,27,36.08,36.08,0,0,0,33.31,33.6,35.68,35.68,0,0,0,6.62-.14V208a16,16,0,0,0,16,16H208a16,16,0,0,0,16-16V165.31A8,8,0,0,0,220.27,158.54ZM208,208H64V165.31a8,8,0,0,0-11.43-7.23,20,20,0,1,1,0-36.16A8,8,0,0,0,64,114.69V72h46.69a8,8,0,0,0,7.23-11.43,20,20,0,1,1,36.16,0A8,8,0,0,0,161.31,72H208v32.23a35.68,35.68,0,0,0-6.62-.14A36,36,0,0,0,204,176a35.36,35.36,0,0,0,4-.22Z"/></svg></span>
      <div class="chirpui-card__header-content">
        <a class="chirpui-card__title" href="./components/">Components</a>
      </div>
    </header>
    <div class="chirpui-card__body">
      <p>Layout, UI, forms, streaming, and dashboard components.</p>
    </div>
  </article>
  <article class="chirpui-card chirp-theme-directive-card">
    <header class="chirpui-card__header">
      <span class="chirpui-card__icon" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" fill="none"><title>Palette</title><path fill="currentColor" d="M200.77,53.89A103.27,103.27,0,0,0,128,24h-1.07A104,104,0,0,0,24,128c0,43,26.58,79.06,69.36,94.17A32,32,0,0,0,136,192a16,16,0,0,1,16-16h46.21a31.81,31.81,0,0,0,31.2-24.88,104.43,104.43,0,0,0,2.59-24A103.28,103.28,0,0,0,200.77,53.89Zm13,93.71A15.89,15.89,0,0,1,198.21,160H152a32,32,0,0,0-32,32,16,16,0,0,1-21.31,15.07C62.49,194.3,40,164,40,128a88,88,0,0,1,87.09-88h.9a88.35,88.35,0,0,1,88,87.25A88.86,88.86,0,0,1,213.81,147.6ZM140,76a12,12,0,1,1-12-12A12,12,0,0,1,140,76ZM96,100A12,12,0,1,1,84,88,12,12,0,0,1,96,100Zm0,56a12,12,0,1,1-12-12A12,12,0,0,1,96,156Zm88-56a12,12,0,1,1-12-12A12,12,0,0,1,184,100Z"/></svg></span>
      <div class="chirpui-card__header-content">
        <a class="chirpui-card__title" href="./theming/">Theming</a>
      </div>
    </header>
    <div class="chirpui-card__body">
      <p>CSS variables, dark mode, and customization.</p>
    </div>
  </article>
  <article class="chirpui-card chirp-theme-directive-card">
    <header class="chirpui-card__header">
      <span class="chirpui-card__icon" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" fill="none"><title>Layout Template</title><path fill="currentColor" d="M216,40H40A16,16,0,0,0,24,56V200a16,16,0,0,0,16,16H216a16,16,0,0,0,16-16V56A16,16,0,0,0,216,40Zm0,16V88H40V56ZM40,104h64v96H40Zm176,96H120V104h96v96Z"/></svg></span>
      <div class="chirpui-card__header-content">
        <a class="chirpui-card__title" href="./app-shell/">App Shell</a>
      </div>
    </header>
    <div class="chirpui-card__body">
      <p>Sidebar, breadcrumbs, command palette, and layout patterns.</p>
    </div>
  </article>
</div>

---

## Reference

<div class="chirpui-grid chirpui-grid--cols-2 chirpui-grid--gap-md chirp-theme-directive-cards">
  <article class="chirpui-card chirp-theme-directive-card">
    <header class="chirpui-card__header">
      <span class="chirpui-card__icon" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" fill="none"><title>Info</title><path fill="currentColor" d="M128,24A104,104,0,1,0,232,128,104.11,104.11,0,0,0,128,24Zm0,192a88,88,0,1,1,88-88A88.1,88.1,0,0,1,128,216Zm16-40a8,8,0,0,1-8,8,16,16,0,0,1-16-16V128a8,8,0,0,1,0-16,16,16,0,0,1,16,16v40A8,8,0,0,1,144,176ZM112,84a12,12,0,1,1,12,12A12,12,0,0,1,112,84Z"/></svg></span>
      <div class="chirpui-card__header-content">
        <a class="chirpui-card__title" href="./about/">About</a>
      </div>
    </header>
    <div class="chirpui-card__body">
      <p>Architecture, Chirp integration, and thread safety.</p>
    </div>
  </article>
  <article class="chirpui-card chirp-theme-directive-card">
    <header class="chirpui-card__header">
      <span class="chirpui-card__icon" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" fill="currentColor"><path d="M208,24H72A32,32,0,0,0,40,56V224a8,8,0,0,0,8,8H192a8,8,0,0,0,0-16H56a16,16,0,0,1,16-16H208a8,8,0,0,0,8-8V32A8,8,0,0,0,208,24Zm-8,160H72a31.82,31.82,0,0,0-16,4.29V56A16,16,0,0,1,72,40H200Z"/></svg></span>
      <div class="chirpui-card__header-content">
        <a class="chirpui-card__title" href="./components/">Component Reference</a>
      </div>
    </header>
    <div class="chirpui-card__body">
      <p>Generated component categories, options, and manifest-backed reference surfaces.</p>
    </div>
  </article>
</div>
