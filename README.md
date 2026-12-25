# GATE DA 2027 Studio v4 — Visual Concept Atlas, Tanglish, GA Master Lab & 10K Verified Qs

An offline-ready, single-page study hub built for **GATE Data Science & Artificial Intelligence (DA) 2027** (Sunday, Feb 14, 2027 — IIT Madras), designed with Google Stitch's **Soft Paper Minimalism** aesthetic (Light & Dark modes).

## Live Site
- **GitHub Pages:** https://pradeep-0918.github.io/gate-da-2027-studio/

## Key Features (v4)
- **Visual Concept Atlas (103 Official Syllabus Topics):** 1-to-1 coverage of the official GATE 2027 DA & GA syllabi (`PS 19, LA 15, CO 6, PDSA 15, DBMS 14, ML 16, AI 8, GA 10`), complete with:
  - **EN | Tanglish | Both** global explanation mode toggle
  - Deep key points, proofs, career/interview relevance, and one-line exam formula cards
  - 4 graded worked examples + 2–3 real-time industry/everyday applications per topic
  - Structured **Question Types & Variations** matrix + exam angles, shortcuts, and traps
  - **36 interactive inline SVG visualizers** (Bayes Area, L1 Lasso vs L2 Ridge, Bayes-Ball d-separation, Animated Gradient Descent, Animated Sorting Stepper, Animated Train Relative Speed, Interactive Venn, Pie `% ↔ °`, Calendar Leap Inspector, and more)
  - Dedicated **10-question Concept Quiz** per topic (**1,030 unique verified Qs**)
- **General Aptitude Master Lab (`15M Fixed`):**
  - Printable **11-section GA Formula Sheet**
  - **32 recurring GA Patterns & Variations** (Quant, Analytical, Spatial, Verbal) with Tanglish hooks and inline interactive visualizers
  - **135 extra bespoke GA MCQ/MSQ/NAT questions** with instant grading & shortcuts
- **Master Formula Sheet (Printable):** All 8 syllabus sections + 103 formula cards + 11 GA formula packs with search & Print-to-PDF layout
- **1-Minute Revision Cards:** Printable flashcard grid across all 103 syllabus topics with mastery checkboxes and optional Tanglish hooks
- **10,000-Question Practice Arena:** Lazy-loaded per section (`1,250 × 8` in `data/bank/*.js`) — **800 curated editorial questions** + **9,200 solver-verified parametric drill problems** (authentic GATE MCQ/MSQ/NAT scoring, hints, bookmarks, flags, scientific calculator)
- **Predicted GATE DA 2027 Full Mock (`65Q / 100M / 180 min`):** Exact IIT Madras section layout (`GA: 15M`, `1M Core: 25M`, `2M Core: 60M`), TCS-iON 5-state palette, trend rationales, and a post-exam **Feb 14 Actual Match Tracker**
- **Notes & Playbook (`22` five-block guides):** Also exported as standalone Markdown under `notes/01–08*.md`
- **AIR-1 Roadmap & Resource Vault:** 48 curated external links (MIT, IISc, IITM, IITK, 3B1B, Seeing Theory, VisuAlgo, GATE Overflow, NCERT), 19 NCERT chapter checklist, 51-day sprint plan, and 2024–2026 topper/cutoff benchmarks

## Transparency & Disclaimers
- The **10,000-question bank** transparently separates **800 curated editorial questions** from **9,200 solver-verified parametric drill problems** (filterable via the `Origin` dropdown).
- The **Predicted GATE DA 2027 Paper** and historical **rank-band estimator** are illustrative trend-based study benchmarks based on 2024–2026 patterns — **not** official IIT Madras forecasts.
- All progress, attempts, bookmarks, mastered topics, sprint checkboxes, and mock history persist automatically in browser `localStorage` with JSON Export/Import.

## Run Locally
```bash
python -m http.server 8765 --bind 127.0.0.1
```
Then open `http://127.0.0.1:8765/` in any modern browser. (Works offline too; Google Fonts & KaTeX gracefully fall back if offline.)

## Architecture
- Zero build step — pure HTML, CSS, vanilla ES6, and inline SVG visualizers.
- `window.*` script bundles work seamlessly on `file://`, localhost, and GitHub Pages without CORS issues.
- Safe recursive-descent math parser powers the GATE quick calculator (zero `eval()`).
