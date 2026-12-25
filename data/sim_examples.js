/* ==========================================================================
   GATE DA 2027 Studio v8 — Side-by-Side Visual Example Comparisons
   Pairs every flagship simulator & key lab with Standard vs Twist Example!
   ========================================================================== */
window.GATE_SIM_EXAMPLES = {
  sim_bayes_crowd: [
    "Standard (Rare Disease, 2%): Sens=95%, Spec=90% ⇒ TP≈1.9, FP≈9.8 → P(D|+) = 1.9/11.7 ≈ 16.2% (mostly false alarms!).",
    "Contrast (Common, 30%): Same exact 95%/90% test ⇒ TP=28.5, FP=7.0 → P(D|+) = 28.5/35.5 ≈ 80.3%!",
  ],
  sim_gd_race: [
    "Standard (η=0.22 < 1/L): w₀=3 → 1.68 → 0.94 → 0.53 (monotonic smooth downhill convergence!).",
    "Twist (η=1.07 > 2/L): w₀=3 → −3.42 → +3.90 → BLOWS UP! Strict stability needs 0 < η < 2/L!",
  ],
  sim_eigen_warp: [
    "Standard (Symmetric [[1.7,0.4],[0.4,1]]): ALWAYS has 2 real perpendicular eigenvector lasers.",
    "Twist (90° Rotation [[0,−1],[1,0]]): Orthogonal matrix with ZERO real eigenvectors (λ = ±i!).",
  ],
  sim_pipe_realism: [
    "Standard (Together): A(+5/h) + Leak(−3/h) = +2/h net ⇒ 30/2 = 15.0 hours.",
    "Twist (Alternate hrs): Do NOT say 30/1 = 30h! At hr26 tank=26; hr27 Pipe A adds +5 → 31≥30 FULL at 27 h!",
  ],
  sim_train_station: [
    "Standard (Opposite 54 & 36 km/h, 150m each): rel = 90×5/18 = 25 m/s → 300/25 = 12.0 s.",
    "Twist (Same Direction): rel = 18×5/18 = 5 m/s → lengths STILL ADD (300/5 = 60.0 s!).",
  ],
  sim_btree_search: [
    "Standard (B+ Tree, B=4096, P=10, K=11): Internal fan-out p=195 → 1M rows takes ONLY 3–4 disk reads!",
    "Twist (Linear Full Scan): Unindexed 1M rows (~10,000 blocks) takes ~5,000 ms vs 1.5 ms on B+!",
  ],
  sim_astar_maze: [
    "Standard (A* admissible Manhattan h): Expands fewest nodes AND guarantees shortest optimal path.",
    "Twist (Greedy Best-First, h only): Races blindly straight into walls and can return a suboptimal detour!",
  ],
  sim_dijk_neg: [
    "Standard (Non-negative weights): Dijkstra locks min-distance node permanently in O((V+E) log V).",
    "Twist (Negative edge A→B=−6): Dijkstra locks B=2 & T=4 WRONG! Bellman-Ford updates B=−1 & T=1!",
  ],
  sim_svm_kernel: [
    "Standard (Linearly separable data): Raw 2D hyperplane achieves 100% accuracy cleanly.",
    "Twist (Concentric rings): NO 2D line beats ~50%! Lifting φ=(x₁,x₂,x₁²+x₂²) separates at 100%!",
  ],
  sim_dice_clt: [
    "Standard (1 fair die): Flat Uniform distribution (1/6 each), μ=3.5, Var=35/12≈2.92.",
    "Twist (5 dice average): Same μ=3.5, variance shrinks 5× (Var/5≈0.58) & shape becomes a Gaussian bell!",
  ],
  bayes_tree: [
    "Standard: Given P(D), P(+|D) & FPR=P(+|¬D) directly → plug into Bayes formula.",
    "Twist: Given Specificity=0.90 instead of FPR → MUST compute FPR = 1 − 0.90 = 0.10 first!",
  ],
  la_svd: [
    "Standard (PSD matrix): Singular values σᵢ equal eigenvalues λᵢ exactly.",
    "Twist (Indefinite symmetric [[−5,0],[0,3]]): λ=(−5,3) yet σ=(5,3) because σᵢ = |λᵢ| ≥ 0!",
  ],
  db_bplus: [
    "Standard (Internal node): Uses block pointer P & key K — IGNORE record pointer R!",
    "Twist (Leaf node): Uses record pointer R, key K, and sibling pointer S — IGNORE block pointer P!",
  ],
  db_norm: [
    "Standard (Min-Max [10,15,20,25,100]): Outlier 100 crushes 10..25 into [0, 0.17]!",
    "Twist (z-score / Robust IQR): Outlier doesn't destroy spacing of normal points!",
  ],
  ml_lasso_ridge: [
    "Standard (Ridge L₂, w=3, λ=1.2): 3 / 2.2 = 1.36 — shrinks smoothly, never exact 0.",
    "Twist (Lasso L₁, w=3, λ=4): max(|3|−4, 0) = 0 exact! Diamond corners force sparsity!",
  ],
  ml_roc: [
    "Standard (Balanced classes): Threshold τ=0 balances Recall & Precision well.",
    "Twist (Raise τ high): False positives drop (high Prec), yet Recall crashes (missed positives!).",
  ],
  ga_cube_net: [
    "Standard (Cross strip 1-2-3-4): Skip 1 square in straight row → 1↔3, 2↔4, outer flaps pair!",
    "Twist (Z-Stair net): No 4-square strip — visualize middle face as base to fold flaps mentally!",
  ],
  ga_alligation: [
    "Standard (₹40 & ₹60 → mean ₹46): Diagonal (60−46):(46−40) = 14:6 = 7:3 (more ₹40!).",
    "Twist (Mixed units!): Never mix '% milk' with '% water' — convert all 3 corners to SAME unit first!",
  ],
  ga_boats: [
    "Standard (D=18, U=10): Boat = (18+10)/2 = 14 km/h, Stream = (18−10)/2 = 4 km/h.",
    "Twist (Round-trip time): Stream ALWAYS slows total round-trip vs still water (2bd/(b²−s²) > 2d/b)!",
  ],
  ga_cisi: [
    "Standard (2-yr CI−SI, ₹10k @ 10%): P(r/100)² = ₹100.",
    "Twist (Half-yearly): Halve rate r→r/2 AND double time n→2n before applying!",
  ],
  ai_dsep: [
    "Standard (Chain/Fork A→C→B): Observing C BLOCKS dependence (A ⊥ B | C).",
    "Twist (Collider A→C←B): Observing C OPENS dependence (explaining-away effect!).",
  ],
  ai_ab_tree: [
    "Standard (Good move order): Alpha-Beta drops leaf evals from O(b^m) down to O(b^{m/2})!",
    "Twist (Result check): Root Minimax value NEVER changes — only wasted branches get skipped!",
  ],
};
