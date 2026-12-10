---
"alliance-platform-frontend": patch
---

Link the stylesheets of a bundle's imports before the bundle's own, matching the order styles load in development.
Before, an imported bundle's styles could override the importer's in production.
