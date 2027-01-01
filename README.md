# kati-legal

Privacy policy, terms of use and data-deletion page for **Kati AI Photo Editor** (`com.kati.photo`),
in 8 languages: en, th, id, vi, ms, ar (right to left), es (Latin America), pt-BR.

- Edit `src/<lang>.md` (three parts: `=== privacy`, `=== terms`, `=== delete`), then build:
  `python build.py "9 December 2026"` (the effective date of the policy; a second argument sets a different date for the terms).
- Output: `<lang>/privacy.html`, `<lang>/terms.html`, `<lang>/delete.html`, plus `index.html` and short links
  `privacy.html` / `terms.html` / `delete.html` that open the English page.
- Served with GitHub Pages from the `main` branch root, like lingora-legal.
- Play Console: Privacy policy URL = `.../privacy.html`; Data deletion URL = `.../delete.html`.
