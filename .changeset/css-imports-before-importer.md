---
"alliance-platform-frontend": patch
---

In production, the stylesheets of a bundle's imports are now linked before the bundle's own, as in the HTML Vite
generates and in the order the styles load in development. Before, an importer's stylesheet was linked first, so
the styles of a module it imports won where their selectors had equal specificity.

This showed when one bundle imports another entry. For example, alliance-platform-ui's server-rendered inputs
make `FormSection.css.ts` an entry of its own, and the `@alliancesoftware/ui` bundle then loaded Dialog's styles
before FormSection's, so a `Form` used as a Dialog wrapper was laid out as a flex column instead of the Dialog's
grid. A project that worked around this with its own rule can remove it.
