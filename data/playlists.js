/* ==========================================================================
   GATE DA 2027 Studio v7 — Curated Best YouTube Playlists & Visual Hubs
   ONLY verified URLs sourced directly from data/resources.js & official channels
   ========================================================================== */
window.GATE_PLAYLISTS = {
  PS: {
    name: "Probability & Statistics",
    watchTip: "Start with Seeing Theory to see distributions move, watch Tsitsiklis for rock-solid conditioning & Bayes intuition, then drill Mosteller & NCERT miscellaneous problems.",
    playlists: [
      { order: "#1 Watch First", title: "Seeing Theory — Visual Probability Playground", by: "Brown University", hours: "Interactive", url: "https://seeing-theory.brown.edu/", bestFor: "Bayes, PDF/PMF, CLT, confidence intervals & regression sliders" },
      { order: "#2 Deep Dive", title: "MIT RES.6-012 — Introduction to Probability", by: "Prof. John Tsitsiklis (MIT)", hours: "30 hrs", url: "https://www.youtube.com/playlist?list=PLUl4u3cNGP60hI9ATjSFgLZpbNJ7myAg", bestFor: "Bayes, total probability, EVE's law, Poisson, Exp, Normal & CLT" },
      { order: "#3 Visual Recap", title: "StatQuest — Stats & Probability Playlists", by: "Josh Starmer (YouTube)", hours: "Short Videos", url: "https://www.youtube.com/@statquest/playlists", bestFor: "p-values, z/t/χ² tests, CI meaning, covariance & correlation" },
      { order: "#4 Textbook", title: "ProbabilityCourse.com (Online Textbook)", by: "Hossein Pishro-Nik", hours: "Free Book", url: "https://www.probabilitycourse.com/", bestFor: "Clean worked examples on joint PDFs, CDFs & hypothesis tests" },
    ],
  },
  LA: {
    name: "Linear Algebra",
    watchTip: "Finish 3Blue1Brown (3 hrs!) FIRST so eigenvectors, determinants & projections click visually — then jump straight to Gilbert Strang's matching lecture for SVD, LU & 4 subspaces.",
    playlists: [
      { order: "#1 Watch First", title: "Essence of Linear Algebra", by: "3Blue1Brown (Grant Sanderson)", hours: "3 hrs", url: "https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab", bestFor: "Geometric meaning of span, rank, det, change-of-basis & eigen" },
      { order: "#2 Deep Dive", title: "MIT 18.06SC — Linear Algebra", by: "Prof. Gilbert Strang (MIT)", hours: "36 hrs", url: "https://www.youtube.com/playlist?list=PL221E2BBF13BECF6C", bestFor: "4 Fundamental Subspaces, projections, LU, PSD, quad forms & SVD" },
      { order: "#3 Interactive", title: "Immersive Math — 3D Linear Algebra Book", by: "Skala / Ström / Åström", hours: "Interactive", url: "http://immersivemath.com/", bestFor: "Draggable 3D vectors, orthogonal projections & determinants" },
    ],
  },
  CO: {
    name: "Calculus & Optimization",
    watchTip: "Watch 3Blue1Brown Essence of Calculus (4 hrs) for Taylor & derivatives intuition, then focus on Prof. Shirish Shevade lectures for convexity, gradient descent & Lagrange multipliers.",
    playlists: [
      { order: "#1 Watch First", title: "Essence of Calculus", by: "3Blue1Brown (Grant Sanderson)", hours: "4 hrs", url: "https://www.youtube.com/playlist?list=PLZHQObOWTQDMsr9K-rj53DwVRMYO3t5Yr", bestFor: "Limits, chain rule, maxima/minima, integrals & Taylor series" },
      { order: "#2 Deep Dive", title: "Numerical Optimization", by: "Prof. Shirish Shevade (IISc)", hours: "38 hrs", url: "https://www.youtube.com/playlist?list=PL6EA0722B99332589", bestFor: "Convexity, GD step-size stability, Hessian & Lagrange multipliers" },
    ],
  },
  PDSA: {
    name: "Programming (Python), DS & Algorithms",
    watchTip: "Use Abdul Bari for effortless sorting/graph/D&C intuition, VisuAlgo to animate every pointer & heap step, MIT 6.006 for asymptotic rigor, and Telusko for Python quirks.",
    playlists: [
      { order: "#1 Watch First", title: "Abdul Bari — Algorithms Complete Playlist", by: "Abdul Bari (YouTube)", hours: "YT Series", url: "https://www.youtube.com/playlist?list=PLDN4rrl48XKpZkf03iYFl-O29szjTrs_O", bestFor: "Recurrence trees, mergesort, quicksort, MST & Dijkstra intuition" },
      { order: "#2 Python", title: "Python for Beginners — Full Course", by: "Navin Reddy (Telusko)", hours: "16 hrs", url: "https://www.youtube.com/playlist?list=PLsyeobzWxl7poL9JTVyndKe62ieoN-MZ3", bestFor: "Slicing, aliasing, mutable defaults, closures & recursion" },
      { order: "#3 Deep Dive", title: "MIT 6.006 — Introduction to Algorithms", by: "MIT OpenCourseWare", hours: "36 hrs", url: "https://www.youtube.com/playlist?list=PLUl4u3cNGP63EdVPNLG3ToM6LaEUuStEY", bestFor: "Hashing, heaps, BSTs, BFS/DFS, Dijkstra & Bellman-Ford" },
      { order: "#4 Interactive", title: "VisuAlgo — Animated DS & Graph Algorithms", by: "NUS Singapore", hours: "Interactive", url: "https://visualgo.net/", bestFor: "Step-by-step live animations of sorting, heaps, BSTs & graphs" },
    ],
  },
  DBMS: {
    name: "Database Management & Warehousing",
    watchTip: "DBMS surged from 7M → 18M in 2026! Use Gate Smashers for quick exam-ready RA/SQL/NF rules, Piyush Wairale (7h) for Warehousing/OLAP, and IITM for deep B+ tree & indexing rigor.",
    playlists: [
      { order: "#1 Watch First", title: "Gate Smashers — Complete DBMS Playlist", by: "Varun Singla (YouTube)", hours: "YT Series", url: "https://youtube.com/playlist?list=PLxCzCOWd7aiFAN6I8CuViBuCdJgiOkT2Y", bestFor: "ER mapping, keys, FDs, 1NF–BCNF, SQL NULL & B+ trees" },
      { order: "#2 High-Yield DW", title: "DBMS & Warehousing (GATE DA Focused)", by: "Piyush Wairale (IITM Alumni)", hours: "7 hrs", url: "https://www.youtube.com/playlist?list=PLNxx5gyq8aLCwY1SiyFKfnbPr3O3KZQ2V", bestFor: "Star/Snowflake, OLAP CUBE/ROLLUP, normalization & scaling" },
      { order: "#3 Deep Dive", title: "IIT Madras — DBMS Full Course", by: "Prof. Janakiram & Prof. Srinath", hours: "41 hrs", url: "https://www.youtube.com/playlist?list=PL9426FE14B809CC41", bestFor: "RA/TRC proofs, lossless joins, indexing & file organization" },
    ],
  },
  ML: {
    name: "Machine Learning & Deep Learning",
    watchTip: "Pair StatQuest (visual concept first) + 3Blue1Brown Neural Nets (2 hrs) with Prof. Piyush Rai's IITK CS771 — CS771 matches GATE DA's exact mathematical depth better than any other playlist!",
    playlists: [
      { order: "#1 Watch First", title: "StatQuest — ML, Regression & Trees", by: "Josh Starmer (YouTube)", hours: "Visual YT", url: "https://www.youtube.com/@statquest/playlists", bestFor: "Bias-variance, Lasso/Ridge, LogReg, SVM, Entropy/Gini & ROC" },
      { order: "#2 Deep Dive", title: "IIT Kanpur CS771 — Intro to Machine Learning", by: "Prof. Piyush Rai (IITK)", hours: "28 hrs", url: "https://www.youtube.com/playlist?list=PLo2ytBRv4PLduxe4kaDRgc9lDHJGukPhr", bestFor: "GATE-level MLE, Ridge/Lasso, NB, LDA, SVM dual, PCA & k-Means" },
      { order: "#3 Neural Nets", title: "Neural Networks Visual Series", by: "3Blue1Brown (Grant Sanderson)", hours: "2 hrs", url: "https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi", bestFor: "Forward pass, loss surface, gradient descent & backprop" },
      { order: "#4 DL Rigor", title: "IIT Madras Deep Learning (Part 1 & 2)", by: "Prof. Mitesh Khapra (IITM)", hours: "38 hrs", url: "https://youtube.com/playlist?list=PLyqSpQzTE6M9gCgajvQbc68Hk_JKGBAYT", bestFor: "MLP, backprop math, activations, regularization & softmax" },
      { order: "#5 Interactive", title: "Setosa — Explained Visually (PCA & OLS)", by: "Victor Powell & Lewis Lehe", hours: "Interactive", url: "http://setosa.io/ev/", bestFor: "Drag data points live for PCA eigenvectors & OLS lines" },
      { order: "#6 Pattern Rec", title: "IISc Pattern Recognition", by: "Prof. P. S. Sastry (IISc)", hours: "40 hrs", url: "https://www.youtube.com/playlist?list=PLbMVogVj5nJSlpmy0ni_5-RgbseafOViy", bestFor: "Bayes optimal error, discriminant functions & kernel methods" },
    ],
  },
  AI: {
    name: "Artificial Intelligence",
    watchTip: "GATE DA 2027 is run by IIT Madras — Prof. Deepak Khemani's AI Search Methods (IITM) gives direct insight into how A*, heuristics, and alpha-beta pruning are phrased!",
    playlists: [
      { order: "#1 Watch First", title: "MIT 6.034 — Artificial Intelligence", by: "Prof. Patrick Winston (MIT)", hours: "OCW YT", url: "https://www.youtube.com/playlist?list=PLUl4u3cNGP63gFHB6xb-kVBiQHYe_4hSi", bestFor: "BFS/DFS/A*, Minimax, Alpha-Beta pruning & logic intuition" },
      { order: "#2 IITM Lens", title: "AI Search Methods for Problem Solving", by: "Prof. Deepak Khemani (IITM)", hours: "41 hrs", url: "https://www.youtube.com/playlist?list=PLyqSpQzTE6M8N9lDWllq6NqB5dmpy6gtc", bestFor: "Exact IITM terminology for admissibility, consistency & search" },
      { order: "#3 Deep Dive", title: "An Introduction to AI (incl. Bayes Nets)", by: "Prof. Mausam (IIT Delhi)", hours: "33 hrs", url: "https://www.youtube.com/playlist?list=PLp6ek2hDcoNB_YJCruBFjhF79f5ZHyBuz", bestFor: "FOL, unification, resolution, Bayesian nets, VE & sampling" },
    ],
  },
  GA: {
    name: "General Aptitude (15 Marks Fixed!)",
    watchTip: "GA is the highest ROI 15 marks in GATE DA. Learn patterns in the GA Master Lab (18 FS · 52P · 550 Qs · 10 Animated Sims), then drill daily timed speed sets!",
    playlists: [
      { order: "#1 Speed Drills", title: "IndiaBIX — Aptitude & Reasoning Bank", by: "IndiaBIX", hours: "Daily 20m", url: "https://www.indiabix.com/", bestFor: "Pipes, trains, boats, CI/SI, clocks, calendars & verbal drills" },
      { order: "#2 Topic Quizzes", title: "GeeksforGeeks — GATE DA & GA Quizzes", by: "GeeksforGeeks", hours: "Quizzes", url: "https://www.geeksforgeeks.org/gate/gate-da-topic-wise-quizzes/", bestFor: "Quick timed accuracy checks for all aptitude topics" },
      { order: "#3 PYQ Proofs", title: "GATE Overflow — Verified GA PYQs", by: "GATE Overflow Community", hours: "Forum", url: "https://gateoverflow.in/", bestFor: "Official past GATE GA discussions & shortcut tricks" },
      { order: "#4 Full Mocks", title: "PracticePaper — GATE DA Mock Portal", by: "PracticePaper", hours: "Mocks", url: "https://practicepaper.in/gate-da/gate-da-mock-test", bestFor: "Timed 10-Q GA section warm-ups matching exam pressure" },
    ],
  },
};
