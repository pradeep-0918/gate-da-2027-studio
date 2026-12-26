# GATE DA 2027 Studio v12.2 — Final Complete Edition (6 Solvers, SM-2 Queue, Error Tags, 103/103 Checks & 21K+ Qs)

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

## Key Features (v12.2 — Final Complete Edition)
- **Error-Reason Tagging + SM-2 Spaced-Repetition Due Queue:** One-tap `Concept Gap · Formula Forgot · Silly Calc · Misread MSQ/NAT · Guessed` tagging under wrong answers, live inline SVG Error Breakdown chart, auto-enrolled wrong Qs + starred formula / unmastered enrollment, and `Again / Hard / Good / Easy` SM-2 scheduling inside **Revision & Spaced-Repetition Deck**!
- **6 Interactive Mini-Solvers + Full `103/103` Coverage:** Added **ML Confusion Matrix & 1D Ridge/Lasso Solver** and **Normal `z`-Score / CI / Poisson Solver** alongside FD/BCNF, B+ Tree, 2×2/3×3 Matrix, and Bayes Tree! Expanded to **`24` foldable step-by-step Proof Accordions**, **`103/103` inline 1-Tap Micro Checks**, and **`77` domain-matched Solver Links** (`data/v12_coverage.js`)!
- **Faster Mobile Load (`53 → 26` Eager Local Assets) & 1-Tap Update Toast:** Concatenated the 32 small `atlas*` files into **4 clean bundles** (`data/bundles/*.js`) and updated `sw.js` (`gate-da-2027-v12-2`) with an automatic `"New update ready — Refresh"` toast and `Copy Link` on Solvers, Atlas & Notes.
- **Upgraded `concept_100` (`10,300` Unique Qs):** Now includes **`791` MSQs**, fenced **Python output-tracing snippets**, and **SQL query blocks** (`0` duplicates, `0` errors).
- **Offline PWA (`manifest.json` + `sw.js`), Hash Deep-Linking & `"Report Q"` Links:** Installable on Android/iOS with network-first caching for offline commutes; shareable deep links (`#atlas/ps-bayes/quiz`, `#solvers/fd`, `#notes/ps-bayes`) with browser Back/Forward + `Copy Link` button; one-click pre-filled GitHub `"Report Q"` links across Practice Arena, Concept Quiz, and `10,300` drill cards!
- **Built-in GATE Mini-Solvers (`assets/solvers.js` — Plug Your Own Numbers):** Interactive **FD / Closure / Candidate Keys / 1NF–BCNF Checker**, **B+ Tree & Disk Block I/O Calculator**, **2×2 & 3×3 Matrix Inspector** (exact det, rank, nullity, eigenvalues, Doolittle LU, symmetric Jacobi SVD & `κ₂`), and **Bayes Confusion Tree & Odds Solver** (live SVG probability tree + 2-test sequential update), all linked directly from matching Notes & Atlas topics!
- **10 Side-by-Side Concept Showdowns + 5 Inline SVG Decision Flowcharts (`data/v11_tools.js`, `assets/flowcharts.js`):** Compare confusable GATE pairs (*Eigen vs SVD, Ridge vs Lasso, BCNF vs 3NF, ME vs Independent, BFS/Dijkstra/BF/A\*, Precision/Recall/Spec, SQL NULL traps, Bias vs Variance, MLE vs MAP, BFS/DFS/IDS*) + instant flowcharts (*Distribution, Hypothesis Test, Normal Form, Graph Algo, ML Model*).
- **Pro Notes Upgrade (All 9 Features):** **3-Depth Reading Mode** (`Quick 30s | Exam 5m | Deep 15m`), **Active Recall KaTeX Cloze Mode** (tap-to-reveal `[?]` pills hiding inline code **and** KaTeX `$...$` / `$$...$$` formulas!), **24 Foldable Step-by-Step Proof Accordions**, **103/103 Inline 1-Tap Micro Checks**, **Auto-Saved Personal Margin Notes** (persisted + exported + printable), **ROI & Read-Time Badges**, **Sticky Mini Section TOC**, **Pre-Filled Solver Links**, and **`Print Cram Card`** condensed 1-page stylesheet!
- **Progressive 3-Step Hint Ladder:** Socratic hints (`Hint 1: Concept → Hint 2: Setup → Hint 3: Trap`) inside **Practice Arena** (`H` key cycles `0→1→2→3`) and **Concept Atlas Quizzes**!
- **+10,300 Extra Predictable Solved Q&As (`103 Concepts × 100`, Lazy-Loaded):** Inside **Concept Atlas → `4. Test Concept`**, every single syllabus topic (`PS, LA, CO, PDSA, DBMS, ML, AI, GA`) now ships **100 additional unique solver-verified predictable drills** (`data/concept_100/*.js`, `0` duplicates, `665 MCQ · 791 MSQ · 8,844 NAT`, 2.27 MB uncompressed / ~121–423 KB per lazy-loaded section). Includes **`Solved Study Mode` vs `Interactive Quiz Mode`**, `ALL | MCQ | MSQ | NAT | 1M | 2M` filters, search, `20/page` pagination, `Show All Solutions` toggle, and auto-saved progress!
- **Full Mobile Responsiveness (`320px–768px`):** Slide-out nav drawer with dimmed **`#navBackdrop`** scrim, swipeable single-row tab bars (`.atlas-tabs`, `.cat-pills`, `.tcs-tabs`, `.c100-filter-pills`), `≥40–44px` touch targets, `16px` mobile input font size (no iOS auto-zoom), **bottom-sheet GATE Calculator** with `safe-area-inset-bottom`, stacked full-width visualizer sliders, and `overflow-x: hidden` everywhere.
- **70 Interactive Visualizers (`26 PRO Realistic Animated + 44 Smooth Core`):** Added **16 more topic-specific PRO animated simulators** (`assets/sim_v9.js`) alongside the 10 flagship labs (`assets/sim_v8.js`), bringing **38 side-by-side `Standard vs Twist / Trap` Example Comparators** (`data/sim_examples.js`) and an **error-safe `try/catch` mount boundary** so visuals never crash or lose study progress!
- **All 103 Concept Atlas Topics + 22 Playbook Notes Upgraded:** Complete `data/topic_sims.js` mapping gives every single syllabus topic its best-matched PRO simulator, **multi-lab switcher pills**, a **friendly 3-step study bar (`1. Play Lab → 2. Compare Examples → 3. Take Quiz`)**, **inline `▶ Play Live Sim` inside Playbook Notes**, and automatic `Standard vs Twist` cards beneath every visual!
- **Zero-Jank Interactive Visual Lab (`44 Core + 26 PRO = 70 Live Simulators`):** Persistent DOM patching (`makeSmartTarget`), automatic `destroyAll()` animation cleanup on view switches, **7 upgraded interactive diagrams** (`la_subspaces`, `ds_tree_heap`, `db_er_star`, `db_bplus`, `db_norm`, `ml_bias_var`, `ml_mlp`), **guided `"Try This"` mini-experiments**, **`PRO`** spotlight filter, and **`Read Notes & Playlists ↗`** topic links on every card.
- **Curated Best YouTube Playlists (`data/playlists.js`):** Structured **`#1 Watch First → #2 Deep Dive → #3 Visual Recap / Interactive`** playlist decks across all 8 sections (`PS, LA, CO, PDSA, DBMS, ML, AI, GA`) embedded directly inside **Notes & Playbook**, **Visual Concept Atlas**, and **GA Master Lab**.
- **Master Formula Sheet v7 (`data/formula_sheets.js`):** Full **KaTeX-typeset quick-reference comparison tables** for all 8 sections + **103 upgraded topic formula cards** with split formula pills, optional **Trap Fix** & **Analogy** toggles, **one-click `Copy`**, **`★ Star` exam-eve filter**, **`Launch Sim`**, and **`Open Notes ↗`**.
- **Official 2024–2026 PYQ Hardness Report & Comparison Lab:** Exact breakdown of all **195 official questions** (`IISc 2024: 6.8/10 Moderate`, `IITR 2025: 8.1/10 MSQ-Heavy`, `IITG 2026: 8.9/10 Hard & NAT-Heavy`), Big-4 surge (`67.1% → 68.2% → 78.8%`), UR cutoff drop (`37.1 → 29.0 → 26.4`), animated inline SVG charts, cross-disciplinary summary (`16Q / 24M`), and an **honest side-by-side comparison** of Official PYQs vs our studio banks.
- **Visual Concept Atlas (103 Official Syllabus Topics · 1,200+ Examples · Concept Knowledge Graph):** 1-to-1 coverage of the official GATE 2027 DA & GA syllabi (`PS 19, LA 15, CO 6, PDSA 15, DBMS 14, ML 16, AI 8, GA 10`), complete with:
  - **EN | Tanglish | Both** global explanation mode toggle
  - **Everyday Visual Analogies + Tanglish Hooks**, **Mindset Flips** (`"Don't think X → Think Y"`), and **309+ clickable cross-topic Knowledge Graph links** (`data/atlas_v6/*.js`)
  - Deep key points, proofs, advanced exam-hall mastery notes, career/interview relevance, anti-error checklists & one-line exam formula cards
  - 4 graded worked examples + **5 variation-matched solved examples (`+515`)** + 2–3 real-time industry/everyday applications per topic
  - Dedicated **10-question Concept Quiz** per topic (**1,030 unique verified Qs**)
- **Real GATE DA Live Exam Center (`TCS-iON Simulator`):**
  - Pre-exam **official instructions & declaration screen** (editable candidate name, marking rules, 5-state palette legend)
  - **6 completely disjoint full-length `65Q / 100M / 180 min` Live Papers** (`Flagship Predicted 2027` + **`Set A, B, C, D, E`**) + fresh random 65Q generator + `30Q` sprint & `15Q` GA speed test
  - Per-question live timer, debounced NAT auto-save, Pause/Resume, Fullscreen, **Question Paper View modal**, inline virtual calculator, **inline SVG Section Score Chart**, printable scorecard, attempt history & Feb 14 Actual Match Tracker
- **Separate 1,000 Trend-Based Predictable Questions Pool** (`data/predicted_1000.js`, lazy-loaded, **zero overlap** with the 10K bank!): weighted to 2024–2026 patterns (`PS 190, PDSA 150, ML 150, DBMS 140, LA 100, AI 70, CO 50, GA 150`)
- **General Aptitude Master Lab v6 (`15M Fixed`):**
  - Printable **18-section GA Formula Sheet** (+Speed/Boats/Trains/Pipes Quick Table & Verbal Confusables/Roots)
  - **52 recurring GA Patterns & Variations** (Quant, Analytical, Spatial, Verbal) with Tanglish hooks wired to the new animated GA visualizers
  - **550 verified bespoke GA MCQ/MSQ/NAT questions** (heavily expanded Verbal, MSQ, DI, Spatial & Logic!)
  - Dedicated **`4. Animated Visual Sims (10)`** interactive tab inside GA Master Lab
- **UI/UX Polish & Reliability:** **`Ctrl+K` / `Cmd+K` Command Palette** jumping across all **13 views**, 4 mini-solvers, 10 showdowns, 5 flowcharts, 103 topics, 52 GA patterns & **70 simulators**; reading-progress bar; floating Back-to-Top pill; smooth entrance/bar animations (`prefers-reduced-motion` safe); privacy-respecting client-side **Health Diagnostics** modal (`assets/monitor.js`); `?v=11.1` cache-busting; and a daily **GitHub Actions CI & Live HTTP 200 Uptime Monitor** (`.github/workflows/site-monitor.yml`)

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
