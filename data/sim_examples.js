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
  sim_cond_prob: [
    "Standard (P(A|B)): Shrink universe strictly to B=40 rows → 24/40 = 60%.",
    "Twist (Swap trap P(A|B) vs P(B|A)): Same numerator P(A∩B), completely DIFFERENT denominator when P(A) ≠ P(B)!",
  ],
  sim_poisson_rain: [
    "Standard (1h @ λ=2): Mean = Var = 2, P(0) = e⁻² ≈ 0.135.",
    "Twist (3h window): MUST scale rate λ_eff = 3×2 = 6 first → P(0) = e⁻⁶ ≈ 0.0025!",
  ],
  sim_normal_z: [
    "Standard (±2σ band): P(−2 ≤ Z ≤ 2) = 95.45% (classic 68-95-99.7% anchor).",
    "Twist (Variance vs SD): Var(X−Y) = σ₁² + σ₂² (ALWAYS add variances even when subtracting!).",
  ],
  sim_proj_shadow: [
    "Standard (Pythagoras): ||Pb||² + ||(I−P)b||² = ||b||² always holds for orthogonal projection.",
    "Twist (Oblique projection): P²=P with Pᵀ≠P breaks the right angle — Pythagoras fails!",
  ],
  sim_svd_compress: [
    "Standard (Rank-1 approx): Drops σ₂..σ_r → exact spectral error σ₂, Frobenius error √(σ₂²+...+σ_r²).",
    "Twist (Zero singular value): Adding rank k past actual matrix rank r gains ZERO extra energy!",
  ],
  sim_taylor_morph: [
    "Standard (e^x): 1 + x + x²/2! + x³/3! — matches tightly near x₀=0 with tiny degree.",
    "Twist (Coeff trap): Term x⁴ coeff is f⁽⁴⁾(0)/4! — don't forget to divide by 24!",
  ],
  sim_python_stack: [
    "Standard (Return value): fib(4) returns the scalar number 3.",
    "Twist (Call count trap): Total recursive stack activations = 9 (NOT 3 and NOT 4!)!",
  ],
  sim_hash_probe: [
    "Standard (Insert into DEL): Reuses deleted tombstone slots safely to keep table compact.",
    "Twist (Delete to EMPTY): Breaks probe chains for later keys, falsely returning NOT FOUND!",
  ],
  sim_sort_race: [
    "Standard (Almost sorted): Insertion Sort finishes in O(n) — unbeatable for nearly sorted arrays!",
    "Twist (Selection Sort): Still burns ALL n(n−1)/2 comparisons even on already-sorted input!",
  ],
  sim_sql_null: [
    "Standard (Clean subquery): NOT IN and NOT EXISTS return the exact same rows.",
    "Twist (Single NULL in subquery): NOT IN collapses to 0 rows; NOT EXISTS stays 100% correct!",
  ],
  sim_olap_rollup: [
    "Standard (CUBE(A,B,C)): Generates all 2³ = 8 cuboids → Π(|Dᵢ|+1) total rows.",
    "Twist (Partial A, ROLLUP(B,C)): Drops the grand-total row → strictly 1 fewer than full ROLLUP!",
  ],
  sim_lasso_race: [
    "Standard (Small λ): Both L1 and L2 gently shrink weights toward zero.",
    "Twist (λ ≥ |w_OLS|=3): Lasso snaps EXACTLY to 0 (feature selection!); Ridge stays nonzero!",
  ],
  sim_tree_split: [
    "Standard (Pure child): Entropy = 0 bits, Gini = 0 (leaf needs zero more splits!).",
    "Twist (Scaling features): Multiplying x by 1,000 leaves IG and optimal split completely unchanged!",
  ],
  sim_pca_shadow: [
    "Standard (Max variance): Top eigenvector of centered Σ simultaneously maximizes shadow spread AND minimizes ⊥ SSE!",
    "Twist (Forgetting centering): Uncentered PCA points toward the dataset mean instead of true variance!",
  ],
  sim_alphabeta_live: [
    "Standard (β ≤ α): Immediately prunes remaining sibling leaves safely.",
    "Twist (Minimax equality): Pruning NEVER alters the root's final value — just skips dead branches!",
  ],
  sim_clock_race: [
    "Standard (4:20 angle): |120 − 110| = 10° (already ≤ 180°).",
    "Twist (Mirror 12:xx): Use 23:60 − 12:20 = 11:40 (never get negative hours from 11:60!).",
  ],
};
