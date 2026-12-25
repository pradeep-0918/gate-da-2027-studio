/* ==========================================================================
   GATE DA 2027 Studio — Curated Resource Vault, NCERT Checklist,
   51-Day AIR-1 Sprint Plan (Dec 25, 2026 -> Sun, Feb 14, 2027),
   and Official 2024–2026 Benchmark Data
   ========================================================================== */
window.GATE_RESOURCES = {
  examMeta: {
    examName: "GATE DA 2027 (IIT Madras)",
    examDateIso: "2027-02-14T09:30:00+05:30",
    examDateLabel: "Sunday, February 14, 2027",
    sessionsNote: "Official GATE 2027 windows: Feb 6, 7, 13, 14, 20, 21, 2027 (DA scheduled Feb 14)",
    disclaimer: "The Predicted 2027 Paper, confidence tags, and AIR/Rank estimator are illustrative trend-based study benchmarks derived from 2024–2026 papers — NOT official IIT Madras forecasts or rank guarantees."
  },

  historicalBenchmarks: [
    { year: 2024, institute: "IISc Bengaluru", appeared: 39210, air1: 90.00, topper: "Ayyagari Sathya Sai Srikar", urCutoff: 37.1, obcCutoff: 33.3, scCutoff: 24.7 },
    { year: 2025, institute: "IIT Roorkee", appeared: 57054, air1: 96.33, topper: "Sadineni Nikhil Chowdary", urCutoff: 29.0, obcCutoff: 26.1, scCutoff: 19.3 },
    { year: 2026, institute: "IIT Guwahati", appeared: 69242, air1: 90.00, topper: "Yashwanth M S", urCutoff: 26.4, obcCutoff: 23.7, scCutoff: 17.5 }
  ],

  rankCurve: [
    { minScore: 88, label: "AIR 1–10 Trajectory", band: "Top 0.02%", note: "Matches 2024 (90.0), 2025 (96.3), 2026 (90.0) AIR-1 benchmarks" },
    { minScore: 80, label: "AIR 11–50 Trajectory", band: "Top 0.08%", note: "IISc / IITM / IITB top M.Tech/MS admission territory" },
    { minScore: 72, label: "AIR 51–200 Trajectory", band: "Top 0.3%", note: "Strong chance across old IITs & top PSU shortlists" },
    { minScore: 62, label: "AIR 201–600 Trajectory", band: "Top 0.9%", note: "Solid IIT/IISc interdisciplinary & NIT Surathkal/Trichy range" },
    { minScore: 50, label: "AIR 601–1800 Trajectory", band: "Top 2.6%", note: "Competitive for newer IITs & top NITs" },
    { minScore: 37, label: "Comfortably Qualified (UR+)", band: "Top ~10%", note: "Well above 2024–2026 UR cutoffs (26.4–37.1)" },
    { minScore: 26, label: "Borderline Qualifying Range", band: "UR Cutoff Zone", note: "Near 2025 (29.0) & 2026 (26.4) qualifying cutoffs" },
    { minScore: 0, label: "Foundation Build Zone", band: "Keep Drilling", note: "Focus on Big-4 (P&S, PDSA, ML, DBMS) + 15M GA first" }
  ],

  categories: [
    "All",
    "Mocks & PYQs",
    "PS",
    "LA",
    "CO",
    "PDSA",
    "DBMS",
    "ML",
    "AI",
    "Portals & Mindset"
  ],

  links: [
    // Mocks, PYQs & Reference Syllabus
    { id: "r-pp", cat: "Mocks & PYQs", type: "Mock Tests", title: "PracticePaper — GATE DA Mock Tests", url: "https://practicepaper.in/gate-da/gate-da-mock-test", hours: "Mocks", note: "Topic tests & full-length GATE DA mocks" },
    { id: "r-gfg", cat: "Mocks & PYQs", type: "Quizzes", title: "GeeksforGeeks — GATE DA Topic-Wise Quizzes", url: "https://www.geeksforgeeks.org/gate/gate-da-topic-wise-quizzes/", hours: "Quizzes", note: "Quick daily accuracy checks per subject" },
    { id: "r-go-ts", cat: "Mocks & PYQs", type: "Test Series", title: "GO Classes — GATE DA Test Series", url: "https://www.goclasses.in/s/pages/gate-da-test-series", hours: "Mocks", note: "High-difficulty conceptual MSQ/NAT practice" },
    { id: "r-iae", cat: "Mocks & PYQs", type: "Papers", title: "IAE Academy — GATE DA Papers", url: "https://iaeacademy.in/study/papers/da", hours: "PYQs", note: "Archive of DA sample & past papers" },
    { id: "r-mindspan", cat: "Mocks & PYQs", type: "Mock Tests", title: "Mindspan Education — Free Monthly All-India Mock", url: "https://mindspaneducation.com/testseries/free-gate-da-all-india-mock-test-monthly-edition/", hours: "AIMT", note: "Monthly free national-rank calibration" },
    { id: "r-piyush", cat: "Mocks & PYQs", type: "Mock Tests", title: "PiyushAI — Free GATE DA 2027 All-India Mock", url: "https://piyushai.com/gate-da-2027-free-all-india-mock-test/", hours: "AIMT", note: "Free 2027-specific mock test & analysis" },
    { id: "r-go", cat: "Mocks & PYQs", type: "Community", title: "GATE Overflow — Q&A & Verified Discussions", url: "https://gateoverflow.in/", hours: "Forum", note: "Gold-standard proofs & edge-case discussions" },
    { id: "r-go-pdf", cat: "Mocks & PYQs", type: "PYQ Books", title: "GATE Overflow Free PYQ Books (GitHub)", url: "https://github.com/GATEOverflow/GO-PDFs", hours: "PDFs", note: "Downloadable free PYQ compendiums" },
    { id: "r-xaiml", cat: "Mocks & PYQs", type: "Practice", title: "GateXAIML — DA Practice Bank", url: "https://www.gatexaiml.in/gatexaiml_black/da/index.php", hours: "Bank", note: "Topic-wise DA/AI/ML practice portal" },
    { id: "r-dsai", cat: "Mocks & PYQs", type: "Open Hub", title: "DSAI-GATE — Open-Source Hub", url: "https://ds-ai-gate.github.io/dsai-gate/", hours: "Hub", note: "Curated community notes & DA resources" },
    { id: "r-syl24", cat: "Mocks & PYQs", type: "Syllabus", title: "GATE 2024 Official DA Syllabus (IISc Reference PDF)", url: "https://gate2024.iisc.ac.in/wp-content/uploads/2023/08/GATE2024DataScienceAIsyllabus.pdf", hours: "PDF", note: "Baseline IISc syllabus for comparison with 2027" },

    // Probability & Statistics
    { id: "r-ps-mit", cat: "PS", type: "Playlist", title: "MIT RES.6-012 — Intro to Probability (Prof. Tsitsiklis)", url: "https://www.youtube.com/playlist?list=PLUl4u3cNGP60hI9ATjSFgLZpbNJ7myAg", hours: "30h", note: "Crystal-clear intuition for Bayes, conditioning & transforms" },
    { id: "r-ps-pc", cat: "PS", type: "Textbook", title: "ProbabilityCourse.com — Free Online Textbook", url: "https://www.probabilitycourse.com/", hours: "Book", note: "Best structured reference for RVs, CLT & inference" },
    { id: "r-ps-mos", cat: "PS", type: "Book", title: "50 Challenging Problems in Probability — F. Mosteller", url: "https://store.doverpublications.com/products/9780486653556", hours: "50 Qs", note: "Sharpens AIR-1 combinatorics & conditioning traps" },

    // Linear Algebra
    { id: "r-la-3b1b", cat: "LA", type: "Playlist", title: "3Blue1Brown — Essence of Linear Algebra", url: "https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab", hours: "3h", note: "Geometric intuition for rank, det, eigenvectors & projections" },
    { id: "r-la-mit", cat: "LA", type: "Playlist", title: "MIT 18.06SC — Linear Algebra (Prof. Gilbert Strang)", url: "https://www.youtube.com/playlist?list=PL221E2BBF13BECF6C", hours: "36h", note: "4 subspaces, LU, projections, SVD & quadratic forms" },

    // Calculus & Optimization
    { id: "r-co-3b1b", cat: "CO", type: "Playlist", title: "3Blue1Brown — Essence of Calculus", url: "https://www.youtube.com/playlist?list=PLZHQObOWTQDMsr9K-rj53DwVRMYO3t5Yr", hours: "4h", note: "Fast visual intuition for derivatives, Taylor & integrals" },
    { id: "r-co-iisc", cat: "CO", type: "Playlist", title: "IISc Numerical Optimization (Prof. Shirish Shevade)", url: "https://www.youtube.com/playlist?list=PL6EA0722B99332589", hours: "38h", note: "Convexity, KKT, GD stability & Lagrange multipliers" },

    // PDSA
    { id: "r-pdsa-mit", cat: "PDSA", type: "Playlist", title: "MIT 6.006 — Introduction to Algorithms (Spring 2020)", url: "https://www.youtube.com/playlist?list=PLUl4u3cNGP63EdVPNLG3ToM6LaEUuStEY", hours: "36h", note: "Hashing, heaps, sorting bounds, BFS/DFS, Dijkstra & MST" },
    { id: "r-pdsa-py", cat: "PDSA", type: "Playlist", title: "Python for Beginners — Full Course (Telusko)", url: "https://www.youtube.com/playlist?list=PLsyeobzWxl7poL9JTVyndKe62ieoN-MZ3", hours: "16h", note: "Python slicing, mutability, closures & recursion quirks" },
    { id: "r-pdsa-cph", cat: "PDSA", type: "Book", title: "Competitive Programmer's Handbook (Antti Laaksonen)", url: "https://github.com/pllk/cphb/blob/master/book.pdf", hours: "PDF", note: "Concise reference for graph algorithms, sorting & complexity" },

    // DBMS & DW
    { id: "r-db-iitm", cat: "DBMS", type: "Playlist", title: "IIT Madras — DBMS (Prof. Janakiram & Prof. Srinath)", url: "https://www.youtube.com/playlist?list=PL9426FE14B809CC41", hours: "41h", note: "RA, SQL, normalization, indexing, B+ trees & transactions" },
    { id: "r-db-dw", cat: "DBMS", type: "Playlist", title: "DBMS & Warehousing — Piyush Wairale (IIT Madras)", url: "https://www.youtube.com/playlist?list=PLNxx5gyq8aLCwY1SiyFKfnbPr3O3KZQ2V", hours: "7h", note: "Fast high-yield DW, star schema, OLAP CUBE & normalization" },

    // Machine Learning & Deep Learning
    { id: "r-ml-np", cat: "ML", type: "Course", title: "Deep Learning Prerequisites: NumPy Stack V2 (Udemy)", url: "https://www.udemy.com/course/numpy-python", hours: "Course", note: "Vectorized linear algebra & ML numerical intuition" },
    { id: "r-ml-3b1b", cat: "ML", type: "Playlist", title: "3Blue1Brown — Neural Networks", url: "https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi", hours: "2h", note: "Visual walkthrough of forward pass, loss & backprop" },
    { id: "r-ml-mit", cat: "ML", type: "Playlist", title: "MIT 6.S191 — Introduction to Deep Learning", url: "https://www.youtube.com/playlist?list=PLtBw6njQRU-rwp5__7C0oIVt26ZgjG9NI", hours: "~8h", note: "Modern DL intuition, activations, regularization & training" },
    { id: "r-ml-homl", cat: "ML", type: "Book", title: "Hands-On ML (3rd Ed.) — Aurélien Géron", url: "https://www.oreilly.com/library/view/hands-on-machine-learning/9781098125967/", hours: "Book", note: "Practical bias-variance, SVM, trees, ensembles & PCA" },
    { id: "r-ml-cs771", cat: "ML", type: "Playlist", title: "IIT Kanpur CS771 — Intro to ML (Prof. Piyush Rai)", url: "https://www.youtube.com/playlist?list=PLo2ytBRv4PLduxe4kaDRgc9lDHJGukPhr", hours: "28h", note: "Closest match to GATE DA ML rigor (MLE, Ridge/Lasso, SVM, PCA)" },
    { id: "r-ml-slides", cat: "ML", type: "Slides", title: "IITK CS771 Official Lecture Slides", url: "https://cse.iitk.ac.in/users/piyush/courses/ml_autumn20/index.html", hours: "Slides", note: "Fast exam-week revision decks matching CS771" },
    { id: "r-ml-iisc", cat: "ML", type: "Playlist", title: "IISc Pattern Recognition (Prof. P. S. Sastry)", url: "https://www.youtube.com/playlist?list=PLbMVogVj5nJSlpmy0ni_5-RgbseafOViy", hours: "40h", note: "Bayes decision theory, LDA, kernels & VC intuition" },
    { id: "r-ml-dl1", cat: "ML", type: "Playlist", title: "IIT Madras Deep Learning Part 1 (Prof. Mitesh Khapra)", url: "https://youtube.com/playlist?list=PLyqSpQzTE6M9gCgajvQbc68Hk_JKGBAYT", hours: "38h total", note: "MLP, backprop derivations, activations & optimization" },
    { id: "r-ml-dl2", cat: "ML", type: "Playlist", title: "IIT Madras Deep Learning Part 2 (Prof. Mitesh Khapra)", url: "https://youtube.com/playlist?list=PLyqSpQzTE6M-_1jAqrFCsgCcuTYm_2urp", hours: "incl. above", note: "Regularization, batch norm, PCA/SVD links & training" },

    // Artificial Intelligence
    { id: "r-ai-mit", cat: "AI", type: "Playlist", title: "MIT 6.034 — Artificial Intelligence (Fall 2010)", url: "https://www.youtube.com/playlist?list=PLUl4u3cNGP63gFHB6xb-kVBiQHYe_4hSi", hours: "OCW", note: "Search, α-β pruning, games & rule-based logic" },
    { id: "r-ai-iitd", cat: "AI", type: "Playlist", title: "IIT Delhi — An Introduction to AI (Prof. Mausam)", url: "https://www.youtube.com/playlist?list=PLp6ek2hDcoNB_YJCruBFjhF79f5ZHyBuz", hours: "33h", note: "Admissible heuristics, CSP, FOL & Bayesian networks" },
    { id: "r-ai-iitm", cat: "AI", type: "Playlist", title: "IIT Madras — AI Search Methods (Prof. Deepak Khemani)", url: "https://www.youtube.com/playlist?list=PLyqSpQzTE6M8N9lDWllq6NqB5dmpy6gtc", hours: "41h", note: "Direct IITM lens on A*, DFS/BFS, iterative deepening & α-β" },

    // General Portals & Mindset
    { id: "r-mitocw", cat: "Portals & Mindset", type: "Portal", title: "MIT OpenCourseWare (OCW)", url: "https://ocw.mit.edu/", hours: "Portal", note: "Problem sets & midterm exams for math/CS depth" },
    { id: "r-nptel", cat: "Portals & Mindset", type: "Portal", title: "NPTEL Course Portal (IIT/IISc)", url: "https://nptel.ac.in/", hours: "Portal", note: "Official IIT/IISc assignments matching GATE phrasing" },
    { id: "r-ibix", cat: "Portals & Mindset", type: "Practice", title: "IndiaBIX — Aptitude & Reasoning Drills", url: "https://www.indiabix.com/", hours: "GA", note: "Speed drills for 15M General Aptitude" },
    { id: "r-m1", cat: "Portals & Mindset", type: "Mindset", title: "The Slow Poison of Endless Fantasy — After Skool", url: "https://gist.github.com/sayandeep02/49394232d4e1c3f1be4651c51ca834ff#file-www-youtube-com-watch-v-ma4vz7rxgow", hours: "Break", note: "Anti-procrastination reset for daily execution" },
    { id: "r-m2", cat: "Portals & Mindset", type: "Mindset", title: "What \"Follow Your Dreams\" Misses — 3Blue1Brown", url: "https://gist.github.com/sayandeep02/49394232d4e1c3f1be4651c51ca834ff#file-www-youtube-com-watch-v-w3i3kag2j7w", hours: "Break", note: "Staying grounded on craft & deliberate problem solving" },

    // Newly Researched Visual & YouTube Learning Hubs (v3)
    { id: "r-seeing", cat: "PS", type: "Interactive", title: "Seeing Theory — Visual Probability Playground (Brown Univ.)", url: "https://seeing-theory.brown.edu/", hours: "Interactive", note: "Hands-on sliders for Bayes, distributions, CLT & regression" },
    { id: "r-statquest", cat: "ML", type: "Playlists", title: "StatQuest with Josh Starmer — Stats, ML & DL Playlists", url: "https://www.youtube.com/@statquest/playlists", hours: "Visual YT", note: "Crystal-clear visual intuition for p-values, MLE, SVM, Trees & NN" },
    { id: "r-immath", cat: "LA", type: "Interactive", title: "Immersive Math — Interactive 3D Linear Algebra Book", url: "http://immersivemath.com/", hours: "Interactive", note: "Manipulable 3D vectors, dot products, determinants & bases" },
    { id: "r-visualgo", cat: "PDSA", type: "Interactive", title: "VisuAlgo (NUS) — Animated DSA & Graph Algorithms", url: "https://visualgo.net/", hours: "Interactive", note: "Live animations for Sorting, Heaps, Hash Tables, BFS/DFS & Dijkstra" },
    { id: "r-abari", cat: "PDSA", type: "Playlist", title: "Abdul Bari — Algorithms Complete Playlist", url: "https://www.youtube.com/playlist?list=PLDN4rrl48XKpZkf03iYFl-O29szjTrs_O", hours: "YT Series", note: "Gold-standard intuition for D&C, sorting, MST & shortest paths" },
    { id: "r-gsmash-db", cat: "DBMS", type: "Playlist", title: "Gate Smashers — Complete DBMS Playlist", url: "https://youtube.com/playlist?list=PLxCzCOWd7aiFAN6I8CuViBuCdJgiOkT2Y", hours: "YT Series", note: "Fast exam-oriented ER, RA, TRC, SQL, Normalization & Indexing" },
    { id: "r-distill", cat: "ML", type: "Visual Lab", title: "Distill.pub — Interactive ML Explanations", url: "https://distill.pub/", hours: "Interactive", note: "Research-grade visual essays on momentum, feature attribution & DL" },
    { id: "r-setosa", cat: "ML", type: "Interactive", title: "Setosa — Explained Visually (PCA, OLS, Markov)", url: "http://setosa.io/ev/", hours: "Interactive", note: "Drag points live to understand PCA axes & linear regression" }
  ],

  ncertChecklist: [
    { id: "nc-11-1", cls: "Class 11", sec: "PS", title: "Ch 1. Sets", tip: "Cardinality, inclusion-exclusion & De Morgan laws" },
    { id: "nc-11-2", cls: "Class 11", sec: "PS", title: "Ch 2. Relations and Functions", tip: "Domain/range, injective/surjective intuition" },
    { id: "nc-11-6", cls: "Class 11", sec: "PS", title: "Ch 6. Permutations and Combinations", tip: "Solve end-of-chapter miscellaneous problems!" },
    { id: "nc-11-7", cls: "Class 11", sec: "PS", title: "Ch 7. Binomial Theorem", tip: "Coefficient extraction & binomial identities" },
    { id: "nc-11-8", cls: "Class 11", sec: "PS", title: "Ch 8. Sequences and Series", tip: "AP/GP sums & AM–GM inequality" },
    { id: "nc-11-9", cls: "Class 11", sec: "LA", title: "Ch 9. Straight Lines", tip: "Normal form & point-to-line distance (SVM link!)" },
    { id: "nc-11-12", cls: "Class 11", sec: "CO", title: "Ch 12. Limits and Derivatives", tip: "Standard trig/exp/log limits & product/quotient rules" },
    { id: "nc-11-13", cls: "Class 11", sec: "PS", title: "Ch 13. Statistics", tip: "Mean deviation, variance & scaling properties" },
    { id: "nc-11-14", cls: "Class 11", sec: "PS", title: "Ch 14. Probability", tip: "Sample spaces & complementary events" },
    { id: "nc-12-1", cls: "Class 12", sec: "PS", title: "Ch 1. Relations and Functions", tip: "Equivalence relations & inverse functions" },
    { id: "nc-12-3", cls: "Class 12", sec: "LA", title: "Ch 3. Matrices", tip: "Symmetric/skew-symmetric decomposition & transpose laws" },
    { id: "nc-12-4", cls: "Class 12", sec: "LA", title: "Ch 4. Determinants", tip: "Cofactors, adjoint properties & row-op invariants" },
    { id: "nc-12-5", cls: "Class 12", sec: "CO", title: "Ch 5. Continuity and Differentiability", tip: "Piecewise gluing, chain rule & Rolle's/MVT" },
    { id: "nc-12-6", cls: "Class 12", sec: "CO", title: "Ch 6. Application of Derivatives", tip: "Closed-interval extrema & concavity/inflection" },
    { id: "nc-12-7", cls: "Class 12", sec: "CO", title: "Ch 7. Integrals", tip: "Definite integral symmetry & King's rule" },
    { id: "nc-12-8", cls: "Class 12", sec: "CO", title: "Ch 8. Application of Integrals", tip: "Region slicing for joint PDF probabilities" },
    { id: "nc-12-9", cls: "Class 12", sec: "CO", title: "Ch 9. Differential Equations", tip: "Light background check (mostly outside DA core)" },
    { id: "nc-12-10", cls: "Class 12", sec: "LA", title: "Ch 10. Vector Algebra", tip: "Dot product, scalar projection & orthogonality" },
    { id: "nc-12-13", cls: "Class 12", sec: "PS", title: "Ch 13. Probability", tip: "Conditional prob, Bayes theorem & misc. problems!" }
  ],

  sprintPlan: [
    { id: "sp-w1", dates: "Dec 25 – Dec 31", phase: "Phase 1 · Big-4 Anchor", target: "P&S (19–21M) + DBMS & DW (14–18M)", tasks: [
      "Read all 5 P&S Playbooks + finish 100 editorial P&S + 250 parametric Bayes/CLT/CI/test drills",
      "Read all 3 DBMS & DW Playbooks + drill SQLite NULL, FD closures, B+ tree orders & OLAP ROLLUP/CUBE",
      "Complete NCERT Cl.11 Ch.6/13/14 & Cl.12 Ch.13 miscellaneous problems",
      "Take 1 baseline sectional mock (P&S + DBMS) and log weak subtopics"
    ]},
    { id: "sp-w2", dates: "Jan 1 – Jan 7", phase: "Phase 2 · Big-4 Completion", target: "PDSA (14–20M) + ML (14–16M)", tasks: [
      "Read all 3 PDSA Playbooks + trace 150 Python recursion/slicing, Insertion Sort, Heap, MST & Dijkstra NATs",
      "Read all 3 ML Playbooks + drill Lasso/Ridge, Logistic BCE/grad, Naive Bayes, SVM margin, Gini/IG & PCA",
      "Skim IITK CS771 slides for derivations (MLE ↔ Ridge/Lasso, dual SVM)",
      "Run a 30-Q Big-4 challenge mock (target ≥ 78% accuracy, zero silly NAT rounding errors)"
    ]},
    { id: "sp-w3", dates: "Jan 8 – Jan 14", phase: "Phase 3 · High-Leverage Trio", target: "LA (10–12M) + AI (7–10M) + C&O (5–9M)", tasks: [
      "Read all 3 LA Playbooks + drill Rank-1 lemma, Sylvester PSD, SVD Eckart–Young, projections & Schur complements",
      "Read both AI Playbooks + drill 3-ply α-β pruning, consistent A*, Markov blanket & Bayes-Ball d-separation",
      "Read both C&O Playbooks + drill Taylor limits, GD stability 2/L, closed-interval cubic & Lagrange",
      "Watch 3B1B Essence of LA (3h) + Essence of Calculus (4h) only on weak subtopics"
    ]},
    { id: "sp-w4", dates: "Jan 15 – Jan 21", phase: "Phase 4 · Full-Paper Transition", target: "GA (15M) + First 2 Full Mocks", tasks: [
      "Drill 150 GA NATs (ratios, trains, pipes, trailing zeros, painted cubes, clocks, DI base traps) + verbal",
      "Attempt GATE DA 2024 & 2025 full papers under strict 180-min clock (no pauses!)",
      "Complete error-log review: classify every miss into Concept / Silly Sign / Rounding / Time Trap",
      "Target zero-penalty discipline: 100% attempt rate on NAT + careful MSQ elimination"
    ]},
    { id: "sp-w5", dates: "Jan 22 – Jan 28", phase: "Phase 5 · Exam Simulation", target: "GATE 2026 + Predicted 2027 Paper", tasks: [
      "Attempt official GATE DA 2026 paper under 180-min conditions (check DBMS 18M readiness!)",
      "Sit the **Predicted GATE DA 2027 Paper (65Q / 100M)** in this hub without hints",
      "Take 1 external AIMT (Mindspan / PiyushAI / GO Classes) for live national-percentile calibration",
      "Drill 200+ bookmarked & flagged mistakes from Practice Arena (status = INCORRECT)"
    ]},
    { id: "sp-w6", dates: "Jan 29 – Feb 5", phase: "Phase 6 · AIR-1 Precision Tuning", target: "Speed + Overdue 2027 Topics", tasks: [
      "Deep-drill overdue topics: MLE/CI/z-t-χ² tests, Eckart–Young SVD, Dijkstra/Heap, SQL NULL/ROLLUP, Lasso, Bayes-Ball",
      "Run 2 full 65Q custom mocks targeting raw score ≥ 80/100 (Aiming 90+ AIR-1 zone)",
      "Print or review Look-Alike Terms Decoder tables from all 22 Playbooks",
      "Lock down rounding rules (2 vs 3 vs 4 decimals) & virtual calculator shortcuts"
    ]},
    { id: "sp-w7", dates: "Feb 6 – Feb 14", phase: "Phase 7 · Taper & Peak Execution", target: "Exam Readiness — Sunday Feb 14, 2027", tasks: [
      "Feb 6–10: Formula-sheet recall only + 20 mixed NATs/day (no heavy new textbooks!)",
      "Feb 11–12: Final light mistake-log pass + 15M GA warm-up set (confidence builders)",
      "Feb 13: Rest, logistics check (admit card, ID, exam center), sleep 8 hours",
      "Feb 14 (Exam Day): Round 1 = fast sure-shots (GA + 1M), Round 2 = 2M NAT/MSQ, Round 3 = MCQ checks. Verify post-exam vs Predicted 2027 tracker!"
    ]}
  ]
};
