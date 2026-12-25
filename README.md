# GATE DA 2027 Studio v5 — Live Exam Center, 1,000 Predictable Qs, Visual Atlas & 10K Bank

[![Live Demo](https://img.shields.io/badge/Live_Site-GitHub_Pages-022448?style=flat-square&logo=githubpages)](https://pradeep-0918.github.io/gate-da-2027-studio/)
[![Site Monitor](https://github.com/pradeep-0918/gate-da-2027-studio/actions/workflows/site-monitor.yml/badge.svg)](https://github.com/pradeep-0918/gate-da-2027-studio/actions/workflows/site-monitor.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-0F6B4E?style=flat-square)](LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/pradeep-0918/gate-da-2027-studio?style=flat-square&color=AC3400)](https://github.com/pradeep-0918/gate-da-2027-studio/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/pradeep-0918/gate-da-2027-studio?style=flat-square&color=1E3A5F)](https://github.com/pradeep-0918/gate-da-2027-studio/network/members)

An open-source, offline-ready, single-page study hub built for **GATE Data Science & Artificial Intelligence (DA) 2027** (Sunday, Feb 14, 2027 — IIT Madras), designed with Google Stitch's **Soft Paper Minimalism** aesthetic (Light & Dark modes).

## Live Site
- **Open Studio (GitHub Pages):** https://pradeep-0918.github.io/gate-da-2027-studio/
- **Repository:** https://github.com/pradeep-0918/gate-da-2027-studio

> Found this helpful for your GATE DA 2027 prep? Give it a **Star** ⭐ and **Fork** it to customize your own study plan or contribute fixes/questions!

## Key Features (v5)
- **Visual Concept Atlas (103 Official Syllabus Topics · 1,200+ Examples):** 1-to-1 coverage of the official GATE 2027 DA & GA syllabi (`PS 19, LA 15, CO 6, PDSA 15, DBMS 14, ML 16, AI 8, GA 10`), complete with:
  - **EN | Tanglish | Both** global explanation mode toggle
  - Deep key points, proofs, advanced exam-hall mastery notes, career/interview relevance, anti-error checklists & one-line exam formula cards
  - 4 graded worked examples + **5 variation-matched solved examples (`+515` new in v5!)** + 2–3 real-time industry/everyday applications per topic
  - Structured **Question Types & Variations** matrix + exam angles, shortcuts, and traps
  - **36 interactive inline SVG visualizers** (Bayes Area, L1 Lasso vs L2 Ridge, Bayes-Ball d-separation, Animated Gradient Descent & Sorting, Animated Train Relative Speed, Interactive Venn, Pie `% ↔ °`, Calendar Leap Inspector, and more)
  - Dedicated **10-question Concept Quiz** per topic (**1,030 unique verified Qs**)
- **Real GATE DA Live Exam Center (`TCS-iON Simulator`):**
  - Pre-exam **official instructions & declaration screen** (editable candidate name, marking rules, 5-state palette legend)
  - **6 completely disjoint full-length `65Q / 100M / 180 min` Live Papers** (`Flagship Predicted 2027` + **`Set A, B, C, D, E`**) + fresh random 65Q generator + `30Q` sprint & `15Q` GA speed test
  - Per-question live timer, debounced NAT auto-save, Pause/Resume, Fullscreen, **Question Paper View modal**, inline virtual calculator, **inline SVG Section Score Chart**, printable scorecard, attempt history & Feb 14 Actual Match Tracker
- **Separate 1,000 Trend-Based Predictable Questions Pool** (`data/predicted_1000.js`, lazy-loaded, **zero overlap** with the 10K bank!): weighted to 2024–2026 patterns (`PS 190, PDSA 150, ML 150, DBMS 140, LA 100, AI 70, CO 50, GA 150`)
- **General Aptitude Master Lab v5 (`15M Fixed`):**
  - Printable **16-section GA Formula Sheet**
  - **52 recurring GA Patterns & Variations** (Quant, Analytical, Spatial, Verbal) with Tanglish hooks and inline interactive visualizers
  - **450 verified bespoke GA MCQ/MSQ/NAT questions** with instant grading & shortcuts
- **Master Formula Sheet (Printable)** & **103 1-Minute Revision Cards** with optional Tanglish hooks
- **10,000-Question Practice Arena:** Lazy-loaded per section (`1,250 × 8` in `data/bank/*.js`) — **800 curated editorial questions** + **9,200 solver-verified parametric drill problems**
- **Reliability & Continuous Monitoring (v5):** Built-in privacy-respecting client-side error boundary & **Health Diagnostics** modal (`assets/monitor.js`), `?v=5` cache-busting, responsive mobile tables, and a daily **GitHub Actions CI & Live HTTP 200 Uptime Monitor** (`.github/workflows/site-monitor.yml`)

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

## Star, Fork & Contribute
This project is **public and open for everyone** to use, star, and fork:
1. **Star** the repo if it helps your preparation.
2. **Fork** [`pradeep-0918/gate-da-2027-studio`](https://github.com/pradeep-0918/gate-da-2027-studio/fork) to build your own customized version or enable GitHub Pages on your fork (`Settings → Pages → main / root`).
3. Found a typo, math bug, or want to add a topic visualizer or Tanglish refinement? Open an [Issue](https://github.com/pradeep-0918/gate-da-2027-studio/issues) or Pull Request!

## License
Licensed under the **[MIT License](LICENSE)** © 2026 [pradeep-0918](https://github.com/pradeep-0918).
External courses, textbooks, and portals linked inside the Resource Vault belong to their respective owners and institutions.
