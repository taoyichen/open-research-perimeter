# Accessibility Statement (`WCAG 2.2 AA/AAA`)

`open-research-perimeter` is engineered from commit zero so **blind, low-vision, deaf, hard-of-hearing, and motor-disabled developers, researchers, and legal reviewers** can read, customize, audit, and deploy every legal and firewall artifact independently:

1. **Plain-Text & Semantic Markdown Legal Instruments:**
   - Both [LEGAL_CONTRACT.md](LEGAL_CONTRACT.md) (strict `h1 -> h2` heading hierarchy with explicit `[CLAUSE_1]`..`[CLAUSE_6]` trace anchors) and [LEGAL_CONTRACT.txt](LEGAL_CONTRACT.txt) (clean braille/screen-reader plain text) are compiled deterministically from the same verified source.
2. **Accessible Corporate-Closure Diagrams (`WCAG 2.2 AAA`):**
   - [docs/diagrams/corporate_closure_map.svg](docs/diagrams/corporate_closure_map.svg) includes `role="img"`, `aria-labelledby`, `aria-describedby`, `<title>`, `<desc>`, and `>= 12:1` AAA contrast (`#FFFFFF` / `#6FFFE9` on `#0B132B`).
   - [docs/diagrams/accessible_disqualification_schedule.html](docs/diagrams/accessible_disqualification_schedule.html) provides a standalone HTML5 screen-reader schedule with a `>= 48x48 CSS px` **"Skip to main content"** link (`<main id="main-content" tabindex="-1">`), `3px` `:focus-visible` focus indicator, `<caption>`, `<th scope="col">`, and `<th scope="row">`.
3. **Zero Audio-Only Signals:**
   - All verification outputs, error messages, and `HTTP 451` notices are deterministic plain text / JSON (`0` audio-only alerts).
