"""
GATE DA 2027 Studio v6 — Visual Analogy, Tanglish Hook, Mindset Flip & Concept Graph Generator
Generates data/atlas_v6/{ps,la,co,pdsa,dbms,ml,ai,ga}.js -> window.GATE_ATLAS_V6
Validates 103/103 exact topic coverage, valid connectsTo IDs, 0 ctrl chars, 0 odd $.
"""
import json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "data" / "atlas_v6"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Format: tid: (analogy, tanglishAnalogy, commonMistakeFix, [connectsTo...])
DATA = {
    # ==================== PS (19) ====================
    "ps-counting": (
        "Think of handing out 7 identical laddoos to 3 kids by dropping 2 wooden sticks between them — every stick placement is one unique split.",
        "7 laddoo-va 3 perukku pirika 2 stick naduvula vecha podhum — adhuvே Stars & Bars!",
        "Don't multiply n^r when items are identical → Think divider sticks C(n+k−1, k−1).",
        ["ps-axioms", "ps-discrete-pmfs", "ga-comb-geom"],
    ),
    "ps-axioms": (
        "Probability is 1 liter of paint spread across a sample-space floor: overlapping puddles must not be painted twice.",
        "Sample space-ngra floor-la 1L paint — overlap aana area-va oru thadava subtract pannanum.",
        "Don't treat P(A∪B) = P(A)+P(B) automatically → Always subtract P(A∩B) unless disjoint.",
        ["ps-indep-me", "ps-joint-cond", "ga-stat-prob"],
    ),
    "ps-indep-me": (
        "Mutually exclusive means two trains can't occupy the same track; independent means rain in Chennai doesn't change a coin toss in Delhi.",
        "Mutually exclusive-na orae time-la nadaka mudiyadhu; independent-na oru event inonnu-va affect pannadhu!",
        "Don't confuse disjoint with independent → Non-zero disjoint events are STRONGLY dependent (P(A|B)=0).",
        ["ps-axioms", "ps-joint-cond", "ps-cov-corr"],
    ),
    "ps-joint-cond": (
        "Conditional probability puts blinders on: you shrink the entire universe down to only the rows where B happened.",
        "B nadandhurchu-nu fix panni table-a crop panradhu dhaan P(A|B) — denominator full table illa, B mattum!",
        "Don't swap P(A|B) and P(B|A) → Always check which event is the GIVEN smaller universe.",
        ["ps-bayes", "ps-cond-pdf", "ai-bn-dsep"],
    ),
    "ps-bayes": (
        "Imagine 1,000 hospital patients split into two rooms (sick vs healthy): a rare disease makes even a 99% accurate test drown in false alarms.",
        "1,000 patients grid podu — disease rare-na false positive kootam dhaan true positive-a vida perusa irukkum!",
        "Don't read P(Test+|Disease)=0.99 as P(Disease|Test+) → Multiply by base rate P(Disease) first.",
        ["ps-joint-cond", "ml-nb", "ai-bn-dsep"],
    ),
    "ps-cond-exp-var": (
        "Total variance is like exam marks across schools: spread inside each classroom (E[Var]) plus spread between classroom averages (Var[E]).",
        "Class ullae ulla spread + class average-galukkulla ulla spread = total variance (EVE's Law)!",
        "Don't forget the Var(E[Y|X]) term → E[Var(Y|X)] alone strictly underestimates variance.",
        ["ps-joint-cond", "ps-cond-pdf", "ml-bv"],
    ),
    "ps-descriptive": (
        "Mean is a playground seesaw balance point (a heavy outlier yanks it far); median is the middle child standing in line.",
        "Mean-na seesaw balance point — outlier vandha saayum; median-na line naduvula nikra aal, asayadhu!",
        "Don't use mean for skewed salaries → Median minimizes L1 error; mean minimizes L2 (MSE).",
        ["ps-cov-corr", "dbms-normalization", "ml-reg-clf"],
    ),
    "ps-cov-corr": (
        "Covariance measures whether two friends walk together (scale-dependent); correlation divides by their stride lengths so it sits inside [−1, 1].",
        "Covariance-ku units problem irukku; correlation divide panni [−1, +1] pure score-a maathidum.",
        "Don't assume Corr=0 implies independence → Symmetric curves like Y=X² have zero linear correlation.",
        ["ps-indep-me", "ml-simple-lr", "ml-pca"],
    ),
    "ps-rv-overview": (
        "A discrete PMF is stacks of coins at exact spots; a continuous PDF is smooth sand thickness whose height can exceed 1 as long as total sand is 1.",
        "PMF height <= 1; aana PDF height > 1 aagalam — total area (sand volume) dhaan 1 irukanum!",
        "Don't read f(x) at a point as probability → Integrate area over an interval; P(X=x)=0 for continuous RVs.",
        ["ps-cdf", "ps-discrete-pmfs", "ps-cont-unif-exp"],
    ),
    "ps-discrete-pmfs": (
        "Bernoulli is one cricket ball (wicket or not); Binomial counts total wickets across n independent balls at fixed probability p.",
        "Oru coin toss = Bernoulli; n tosses-la k heads count panradhu = Binomial!",
        "Don't confuse Variance np(1−p) with Mean np → Remember Binomial always has Var < Mean.",
        ["ps-poisson", "ps-counting", "ml-nb"],
    ),
    "ps-poisson": (
        "Picture rain drops hitting a dry tile at steady average rate λ: Poisson counts how many drops land during one fixed window.",
        "Fixed time window-la rare events count (calls/min, bugs/page) = Poisson, inga Mean == Variance == λ!",
        "Don't reuse λ when window doubles → Always scale rate λ_new = k·λ first (e.g., 2 hours → 2λ).",
        ["ps-discrete-pmfs", "ps-cont-unif-exp", "ps-clt"],
    ),
    "ps-cont-unif-exp": (
        "Exponential waiting time is a goldfish with zero memory: waiting 5 extra minutes feels identical to starting fresh right now.",
        "Bus-ku 10 mins wait pannalum, memoryless-na adutha minute bus varum chance ippo start panna maadhiriye!",
        "Don't confuse rate λ with mean 1/λ → Double-check if the problem gives 'avg 5 min' (μ=5 ⇒ λ=1/5).",
        ["ps-poisson", "ps-rv-overview", "ps-cdf"],
    ),
    "ps-normal": (
        "Standardizing to Z turns every bell curve (heights, marks, noise) onto one universal ruler centered at 0 with tick marks of size 1σ.",
        "Z-score podradhu ellathaiyum oru common ruler-ku maathra maadhiri — ±1σ=68%, ±2σ=95%, ±3σ=99.7%!",
        "Don't add standard deviations directly → Add VARIANCES (σ₁² + σ₂²), then take √ even for X−Y!",
        ["ps-clt", "ps-t-chisq", "ml-lda"],
    ),
    "ps-t-chisq": (
        "Student's t is a normal bell with slightly fatter shoulders because you estimated σ from a small sample; χ² is the sum of squared Z-rulers.",
        "σ theriyama s vechu test panna t-curve konjam wide-a irukkum; Z² add panna Chi-square (always ≥ 0)!",
        "Don't treat χ² as symmetric → It is strictly right-skewed with mean = df and variance = 2·df.",
        ["ps-normal", "ps-ci", "ps-tests"],
    ),
    "ps-cdf": (
        "A CDF is a hiker's cumulative elevation tracker: it never walks downhill, jumps straight up at discrete stones, and tops out at 1.",
        "CDF eppovume mela dhaan pogum (non-decreasing); jump height = exact point probability!",
        "Don't drop discrete endpoints in P(a < X ≤ b) → Exact formula is F(b) − F(a) (watch strict < vs ≤!).",
        ["ps-rv-overview", "ps-cont-unif-exp", "ps-cond-pdf"],
    ),
    "ps-cond-pdf": (
        "Slicing a joint density hill with a vertical glass wall at X=x and re-scaling the slice so its area equals 1 gives the conditional PDF f(y|x).",
        "3D hill-a X=x knife vechu cut panni, andha flat slice area 1 aaga divide panna f(y|x)!",
        "Don't forget variable integration limits on triangles/circles → Check support inequality before integrating.",
        ["ps-joint-cond", "ps-cond-exp-var", "ps-cdf"],
    ),
    "ps-clt": (
        "Even tossing crooked dice turns the average score into a smooth Gaussian bell once n grows large enough (like stacking ripples into a mound).",
        "Original shape epdi irundhaalum, sample mean distribution n perusana Bell curve (Normal) aagidum!",
        "Don't forget the 1/√n factor in SE → To halve error width, you must quadruple sample size (4× n).",
        ["ps-normal", "ps-ci", "ps-tests"],
    ),
    "ps-ci": (
        "A 95% CI is a ring-toss game where the hoop moves with each sample while the fixed peg (true μ) stays put — 95% of hoops catch the peg.",
        "True mean fix aagirukku; namma interval dhaan toss aagudhu — 100 samples edutha 95 interval catch pannum!",
        "Don't confuse half-width (ME) with total width (2·ME) → Read 'width ≤ 0.2' vs 'margin ≤ 0.2' carefully.",
        ["ps-clt", "ps-tests", "ps-t-chisq"],
    ),
    "ps-tests": (
        "A courtroom trial assumes innocence (H₀) until evidence looks absurdly unlikely (small p-value); α is convicting an innocent person.",
        "Court maadhiri: H₀ innocent. p-value romba chinnadha irundha H₀ reject — aana P(H₀ true | data) illa!",
        "Don't read p-value as P(H₀ is true) → It is P(data this extreme OR MORE | assuming H₀ is true).",
        ["ps-ci", "ps-t-chisq", "ml-reg-clf"],
    ),

    # ==================== LA (15) ====================
    "la-vectorspace": (
        "A subspace is a flat sheet or line pinned right through the origin (0,0) — slide it off the origin and scaling/addition escapes the sheet.",
        "Subspace-na eppovume origin (0,0) vazhiya poganum — zero vector illama subspace-ae illa!",
        "Don't assume the union of two subspaces is a subspace → Only intersection & sum are guaranteed subspaces.",
        ["la-lin-indep", "la-rank-nullity", "la-projection"],
    ),
    "la-lin-indep": (
        "A basis is the minimum crew of compass arrows that can reach every spot on the map without one arrow secretly copying the others.",
        "Duplicate arrow illama full map-a reach panna thevaiyaana minimum team dhaan Basis!",
        "Don't count vectors without checking redundancy → k vectors in Rⁿ can never be LI if k > n.",
        ["la-vectorspace", "la-rank-nullity", "ml-multi-lr"],
    ),
    "la-matrices": (
        "Matrix multiplication is composing two machines back-to-back: feed x into B first, then push the output through A (so AB ≠ BA!).",
        "AB-na right side B machine first, apram A machine — dress potra order maadhiri reversible illa!",
        "Don't expand (A+B)² as A²+2AB+B² → Keep A² + AB + BA + B² because matrices don't commute.",
        ["la-det", "la-eigen", "la-idempotent"],
    ),
    "la-projection": (
        "Drop a flashlight beam straight down onto a desk: the shadow is Px, and the vertical air beam (x − Px) is strictly perpendicular to the desk.",
        "Desk mela vizhugra shadow dhaan Px; perpendicular error beam (I−P)x dhaan shortest distance!",
        "Don't assume P = A(AᵀA)⁻¹Aᵀ always has det ≠ 0 → A projection matrix is singular unless P = I.",
        ["la-orthogonal", "la-idempotent", "ml-multi-lr"],
    ),
    "la-orthogonal": (
        "An orthogonal matrix is a rigid camera tripod turn: lengths, angles, and distances stay frozen — the inverse is just reversing the turn (Qᵀ).",
        "Shape/length maatama rotate or mirror panra rigid transform — Q⁻¹ = Qᵀ effortless!",
        "Don't expect real eigenvalues for rotations → A 2D 90° rotation has ±i eigenvalues, yet still orthogonal!",
        ["la-projection", "la-svd", "la-eigen"],
    ),
    "la-idempotent": (
        "Stamping a page with an ink seal twice produces the exact same mark as stamping it once: P² = P (every eigenvalue collapses to 0 or 1).",
        "Oru stamp-a rendu thadava adichalum orae mark dhaan — eigenvalues 0 or 1 mattum!",
        "Don't assume idempotent means symmetric → Non-symmetric oblique projections satisfy A²=A too.",
        ["la-projection", "la-eigen", "ml-multi-lr"],
    ),
    "la-partition": (
        "Block matrices treat chunks of numbers like giant LEGO bricks so you can peel off Schur complements just like 2×2 elimination.",
        "Periya matrix-a 2×2 brick-a split panni elimination panra shortcut dhaan Schur complement!",
        "Don't swap anti-diagonal blocks blindly → det([[0,B],[C,0]]) = (−1)^{mn} det(B)det(C) (watch sign!).",
        ["la-det", "la-lu", "la-quad-forms"],
    ),
    "la-quad-forms": (
        "A quadratic form xᵀAx paints an energy landscape: PD is a soup bowl (one true valley), indefinite is a Pringle chip (saddle).",
        "PD-na soup bowl (unique min); indefinite-na Pringle saddle; check leading minors > 0!",
        "Don't check only diagonal entries for PD → Always verify ALL leading principal minors (or eigenvalues).",
        ["la-eigen", "la-lu", "co-max-min"],
    ),
    "la-systems": (
        "Solving Ax=b is checking whether target vector b lies inside the flat shadow painted by the columns of A.",
        "b vector A-oda column span-la irundha consistent; null space > 0 irundha infinite solutions!",
        "Don't confuse unique solution with consistency → Free variables exist whenever rank(A) < n.",
        ["la-gauss", "la-rank-nullity", "la-projection"],
    ),
    "la-gauss": (
        "Gaussian elimination tidies messy equations into a staircase (REF) without changing which x solves the system — just count stair steps (pivots).",
        "Row ops panni staircase kondu vandha pivots count = exact rank; swap panna det sign flip!",
        "Don't assume EROs preserve eigenvalues or column space → They preserve row space, rank & null space only.",
        ["la-systems", "la-lu", "la-det"],
    ),
    "la-eigen": (
        "Eigenvectors are the laser beams that stay on their exact same line after the matrix squishes space — eigenvalue λ is just the stretch factor.",
        "Space stretch pannalum direction maaramal irukura magic arrows = eigenvectors; scale = λ!",
        "Don't confuse algebraic & geometric multiplicity → Repeated λ is diagonalizable iff GM == AM.",
        ["la-svd", "la-quad-forms", "ml-pca"],
    ),
    "la-det": (
        "Determinant is the volume multiplier of a transformation box: det = 0 means your 3D box got crushed flat into a pancake or line.",
        "det-na area/volume scale factor; det=0 na box flat-a press aagi inverse poiduchu!",
        "Don't write det(A+B) = det(A)+det(B) or det(cA)=c·det(A) → It is cⁿ·det(A)!",
        ["la-eigen", "la-matrices", "la-partition"],
    ),
    "la-rank-nullity": (
        "A matrix maps n input dimensions into r surviving output dimensions (column space) and crushes the remaining n−r into zero (null space).",
        "Input n dimensions = surviving rank r + crushed nullity (n−r) — conservation law!",
        "Don't mix up left nullspace N(Aᵀ) with N(A) → dim N(A)=n−r while dim N(Aᵀ)=m−r.",
        ["la-systems", "la-vectorspace", "la-svd"],
    ),
    "la-lu": (
        "LU factors a slow multi-step recipe into two easy staircases (forward L, then backward U) so new right-hand sides b cost O(n²) instead of O(n³).",
        "Pudhu b varum podhellam O(n³) vendam — LU save panni vecha O(n²) forward/back sub!",
        "Don't assume LU always exists without row swaps → Zero leading principal minor breaks naive LU (needs PA=LU).",
        ["la-gauss", "la-quad-forms", "la-partition"],
    ),
    "la-svd": (
        "Every matrix does only three elementary moves: turn the room (Vᵀ), stretch along perpendicular axes (Σ), and turn again (U).",
        "Endha matrix-um = Rotate (Vᵀ) → Stretch (Σ) → Rotate (U)! Top-k singular values = best compression!",
        "Don't equate singular values σᵢ with eigenvalues of non-symmetric A → Even for symmetric A, σᵢ = |λᵢ|!",
        ["la-eigen", "la-orthogonal", "ml-pca"],
    ),

    # ==================== CO (6) ====================
    "co-single-var": (
        "Derivative is your car speedometer at an instant; integral is the odometer adding up tiny distance strips under the speed curve.",
        "Derivative = speedometer (slope); integral = odometer (total area)! Sigmoid deriv = σ(1−σ).",
        "Don't forget chain rule factor inside activations → max σ'(z) = 0.25 explains vanishing gradients!",
        ["co-limits", "ml-logreg", "ml-mlp"],
    ),
    "co-limits": (
        "A limit asks 'where are the road signs guiding you as you walk toward x=a from both sides?' — the pothole AT x=a itself doesn't matter.",
        "Left side-um right side-um orae spot-a point panna limit exist; exact hole value mukkiyam illa!",
        "Don't apply L'Hôpital before checking 0/0 or ∞/∞ → Plugging finite numbers wrongly ruins the answer.",
        ["co-cont-diff", "co-taylor", "co-single-var"],
    ),
    "co-cont-diff": (
        "Continuous means you draw the graph without lifting your pen; differentiable means no sharp V-corners where left and right slopes snap apart.",
        "Pen thookama varanja continuous; sharp V-corner (|x|) illama smooth-a irundha differentiable!",
        "Don't assume continuity gives differentiability → |x| is continuous at 0 yet fails differentiability.",
        ["co-limits", "co-max-min", "co-opt-1d"],
    ),
    "co-taylor": (
        "Taylor series builds a custom polynomial stunt-double that matches a curve's height, slope, bend, and twist near one anchor point x₀.",
        "x₀ pakkathula curve-a imitate panra polynomial clone — n-th term coefficient = f^(n)(x₀)/n!!",
        "Don't confuse Taylor coefficient with the derivative itself → Divide f^(n)(x₀) by n!.",
        ["co-limits", "co-opt-1d", "ml-bv"],
    ),
    "co-max-min": (
        "Finding global max on a closed mountain trail [a, b] requires checking flat peaks/valleys AND both trailhead cliff gates a and b.",
        "Closed interval [a,b]-na flat points mattum illa, boundary endpoints a and b-um kandipa check pannunga!",
        "Don't conclude f''(x)=0 means inflection point → Test x⁴ at 0 (it's a strict minimum!).",
        ["co-cont-diff", "co-opt-1d", "la-quad-forms"],
    ),
    "co-opt-1d": (
        "Gradient descent is a blindfolded hiker stepping downhill proportional to steepness — step too big (η > 2/L) and you leap higher up the opposite wall!",
        "Blindfold hiker downhill step — learning rate η perusa irundha valley thaandi opposite wall-la bounce!",
        "Don't expect convergence for any η > 0 → On convex L-smooth loss, strict stability requires 0 < η < 2/L.",
        ["co-max-min", "ml-logreg", "ml-mlp"],
    ),

    # ==================== PDSA (15) ====================
    "pdsa-python": (
        "Python names are sticky notes pasted onto objects, NOT boxes holding copies — two notes on one list mutate the exact same list!",
        "Python variable box illa — sticky tag! Mutable default list `=[]` ella calls-kum share aagum!",
        "Don't expect −7 // 2 = −3 → Python floors toward −∞ (−7 // 2 == −4, so −7 % 2 == +1!).",
        ["pdsa-stacks", "pdsa-ll", "pdsa-search"],
    ),
    "pdsa-stacks": (
        "A stack is a cafeteria plate spring tower: last plate placed on top is always the very first plate lifted off (LIFO).",
        "Cafeteria plate stack maadhiri — last-la vechadhu dhaan first veliya varum (LIFO)!",
        "Don't confuse valid stack permutations with n! → The exact count is the Catalan number C_n.",
        ["pdsa-queues", "pdsa-trees", "pdsa-traversals"],
    ),
    "pdsa-queues": (
        "A circular queue is a clock-face ticket booth: once a pointer passes slot N−1, modulo (% N) wraps it cleanly back to slot 0.",
        "Ticket counter queue (FIFO); array circular wrap panradhu `(rear + 1) % N`!",
        "Don't forget 1-slot ambiguity in circular arrays → Track size OR leave 1 slot empty to tell full vs empty.",
        ["pdsa-stacks", "pdsa-traversals", "ai-uninformed"],
    ),
    "pdsa-ll": (
        "A linked list is a scavenger hunt where every clue holds data plus the GPS address of the next clue — no jumping straight to clue #50!",
        "Scavenger hunt chain — direct index access illa, head-la irundhu follow panni poganum!",
        "Don't claim binary search on a sorted linked list is O(log n) → Reaching mid takes O(n), so it stays O(n)!",
        ["pdsa-search", "pdsa-stacks", "pdsa-queues"],
    ),
    "pdsa-trees": (
        "A BST sorts by left<root<right; a Min-Heap only promises each parent beats its own kids so the smallest element floats to the top.",
        "BST = full sorted order; Min-Heap = parent <= kids mattum (smallest element top-la ready)!",
        "Don't assume build_heap is O(n log n) → Bottom-up heapify sums to O(n) linear time!",
        ["pdsa-shortest-path", "pdsa-stacks", "dbms-indexing"],
    ),
    "pdsa-hash": (
        "A hash table is labeled apartment mailboxes: hash(key) sends you straight to slot i in O(1), with linear probing sliding next door if full.",
        "Direct mailbox lookup O(1)! Collision vandha linear probing pakkathu slot paarkum (tombstone mukkiyam!).",
        "Don't delete open-addressing slots to EMPTY → Mark a TOMBSTONE so later probes don't stop early!",
        ["pdsa-search", "pdsa-python", "dbms-fileorg"],
    ),
    "pdsa-search": (
        "Binary search is ripping a dictionary in half every guess — 1 million sorted entries collapse to 1 item in just 20 rips!",
        "Dictionary-a half half-a cut panna 10 lakh words-la 20 step-la kandupidikalam!",
        "Don't forget unsorted or linked-list prerequisites → Binary search needs sorted AND O(1) random access.",
        ["pdsa-ll", "pdsa-merge", "pdsa-hash"],
    ),
    "pdsa-selection": (
        "Selection sort scans the whole aisle to pick the single cheapest item and swaps it into slot i — minimal writes, always blind to sorted input.",
        "Full scan panni minimum pick panni swap — input sorted-a irundhaalum O(n²) comparisons pannum!",
        "Don't mark Selection sort as adaptive or stable → Standard swap breaks stability & always does n(n−1)/2 comps.",
        ["pdsa-insertion", "pdsa-bubble", "pdsa-quick"],
    ),
    "pdsa-bubble": (
        "Bubble sort lets heavy boulders sink one neighbor-swap at a time; each swap removes literally one out-of-order pair (inversion).",
        "Neighbor swap = 1 inversion kill! Flag irundha sorted input O(n)-la exit aagum.",
        "Don't report O(n) best-case without the early-exit flag → Naive Bubble stays Θ(n²) even if sorted.",
        ["pdsa-insertion", "pdsa-selection", "pdsa-merge"],
    ),
    "pdsa-insertion": (
        "Insertion sort is organizing playing cards in your hand: slide each newly drawn card left past taller cards until it snaps into place.",
        "Cards play panra maadhiri — puthu card-a left shift pannunga; nearly-sorted array-ku idhudhaan KING (O(n))!",
        "Don't confuse shifts with comparisons → On sorted array, comparisons = n−1 and shifts = 0!",
        ["pdsa-bubble", "pdsa-selection", "pdsa-quick"],
    ),
    "pdsa-merge": (
        "Mergesort splits the deck recursively and zips two already-sorted stacks cleanly together by peeking only at their top cards.",
        "Deck-a divide panni, two sorted half-a zip panradhu — worst case kooda rock-solid O(n log n)!",
        "Don't call Mergesort in-place → Standard array merge requires Θ(n) extra scratch space.",
        ["pdsa-quick", "pdsa-search", "pdsa-insertion"],
    ),
    "pdsa-quick": (
        "Quicksort picks a referee (pivot), throws smaller items left and larger right in one pass — unbalanced refereeing causes O(n²).",
        "Pivot vechu left/right partition; balanced pivot-na O(n log n), sorted input + last pivot = O(n²)!",
        "Don't forget all-equal keys with naive Lomuto partition → Produces Θ(n²) unless 3-way partition is used.",
        ["pdsa-merge", "pdsa-insertion", "pdsa-selection"],
    ),
    "pdsa-graph-intro": (
        "Every edge adds 1 bead to each endpoint's degree cup, so total degrees always equal 2E — odd-degree vertices must come in pairs!",
        "Oru edge 2 endpoints-ku degree +1 kudukum — sum of degrees eppovume even (2E)!",
        "Don't assume a graph with n−1 edges is a tree → It must ALSO be connected (or acyclic)!",
        ["pdsa-traversals", "pdsa-shortest-path", "ga-comb-geom"],
    ),
    "pdsa-traversals": (
        "BFS drops a pebble in a pond (ripples by distance layer using a queue); DFS hikes one cave tunnel all the way down (stack/recursion).",
        "BFS = ripple wave (Queue, unweighted shortest path!); DFS = deep tunnel (Stack, cycles/topo sort!).",
        "Don't use DFS for shortest path in unweighted graphs → Only BFS guarantees minimum-edge distance.",
        ["pdsa-queues", "pdsa-stacks", "ai-uninformed"],
    ),
    "pdsa-shortest-path": (
        "Dijkstra freezes the closest unlocked city forever — safe only when no negative-weight tunnel can offer a sneaky refund later.",
        "Dijkstra greedy-a lock pannidum; negative edge vandha shortcut miss aagum — apdi irundha Bellman-Ford!",
        "Don't add +C to every edge to remove negatives → Long paths pay +k·C, distorting the true shortest path!",
        ["pdsa-traversals", "pdsa-trees", "ai-informed"],
    ),

    # ==================== DBMS (14) ====================
    "dbms-er": (
        "ER modeling is an architect's blueprint: entities become tables, M:N diamonds spawn their own bridge table, and 1:N FKs live on the 'N' side.",
        "M:N eppovume puthu bridge table; 1:N-la Foreign Key eppovume 'Many (N)' side-la podunga!",
        "Don't create a separate table for every 1:1 / 1:N diamond → Merge FK into the total-participation side.",
        ["dbms-relmodel", "dbms-integrity", "dbms-dw-schema"],
    ),
    "dbms-relmodel": (
        "A candidate key is a minimal passport ID — no duplicate rows allowed, and deleting any single column breaks uniqueness.",
        "Candidate key = minimal unique ID; adhoda supersets ellame Superkeys!",
        "Don't count non-prime attributes in superkeys blindly → Prime = appears in AT LEAST ONE candidate key.",
        ["dbms-normal", "dbms-er", "dbms-integrity"],
    ),
    "dbms-ra": (
        "Relational algebra is an assembly line of table filters: σ removes rows, π slices columns, and division (÷) answers 'WHO bought ALL?'.",
        "σ = row filter, π = column cut, ÷ = 'FOR ALL' query (set subtraction shortcut)!",
        "Don't include ÷ or ⋈ in minimal core ops → Minimal complete basis is {σ, π, ∪, −, ×, ρ} (6 ops).",
        ["dbms-trc", "dbms-sql", "dbms-relmodel"],
    ),
    "dbms-trc": (
        "TRC writes declarative specs ('describe the row you want'), unlike RA which writes recipe steps ('how to build it').",
        "RA = how to cook (procedural); TRC = what dish you want (declarative)! Safety rule = finite domain!",
        "Don't write ∀t (P(t) ∧ Q(t)) → Universal quantifier ∀ almost always pairs with implication `→`!",
        ["dbms-ra", "ai-fol", "dbms-sql"],
    ),
    "dbms-sql": (
        "Think of SQL NULL as a sealed mystery envelope marked 'UNKNOWN': comparing X = NULL or X != NULL never returns TRUE — even NULL = NULL is UNKNOWN!",
        "NULL = UNKNOWN! `NOT IN (1, NULL)` oru single row kooda return pannadhu (empty result trap)!",
        "Don't filter the right table of a LEFT JOIN in WHERE → Filtering R.col in WHERE silently turns it into INNER JOIN!",
        ["dbms-ra", "dbms-integrity", "dbms-trc"],
    ),
    "dbms-integrity": (
        "Foreign Keys are airport boarding links: you can't board a flight (insert child) that doesn't exist, and deleting the flight cascades/blocks passengers.",
        "Parent delete panna child orphan aagum — NO ACTION blocks, CASCADE deletes child too, SET NULL nulls FK!",
        "Don't assume CHECK fails on NULL → SQL CHECK passes whenever predicate evaluates to UNKNOWN (NULL)!",
        ["dbms-sql", "dbms-relmodel", "dbms-er"],
    ),
    "dbms-normal": (
        "Normalization separates unrelated facts onto distinct index cards so changing one department phone number doesn't require editing 500 employee cards.",
        "BCNF-na left side eppovume Superkey! Update/Insert/Delete anomaly avoid panna split panrom.",
        "Don't assume every relation has a dependency-preserving BCNF split → Lossless is always guaranteed; DP is NOT!",
        ["dbms-relmodel", "dbms-er", "dbms-sql"],
    ),
    "dbms-fileorg": (
        "Blocking factor Bfr = ⌊B/R⌋ counts how many fixed-size pizza boxes stack flat inside one delivery crate (unspanned wastes leftover gap).",
        "Crate size B, box size R → unspanned-la floor(B/R) boxes; spanned-la box cut panni crate full fill!",
        "Don't forget integer floor inside ⌊B/R⌋ before dividing total records N → Never compute ⌈NR/B⌉ for unspanned!",
        ["dbms-indexing", "pdsa-hash", "dbms-relmodel"],
    ),
    "dbms-indexing": (
        "A B+ Tree is a library floor map: upper shelves store only short signpost keys (huge fan-out!) while ground-floor linked shelves hold all book pointers.",
        "B+ internal node-la data ptr illa → fanout super high → height super tiny; leaves linked for range scan!",
        "Don't mix B-Tree and B+ Tree internal capacities → B+ internal omits record pointers `P_r`, fitting more keys.",
        ["dbms-fileorg", "pdsa-trees", "pdsa-search"],
    ),
    "dbms-datatypes": (
        "NOIR scales decide legal math: Nominal = jersey numbers (no order!), Ordinal = race medals, Interval = °C (no true 0!), Ratio = kg/salary (ratios valid!).",
        "Jersey #10 ≠ 2 × #5 (Nominal); 20°C ≠ 2 × 10°C (Interval); 20kg = 2 × 10kg (Ratio)!",
        "Don't compute mean or ratio on Ordinal/Interval scales → 'Twice as hot' is invalid for °C/°F!",
        ["dbms-normalization", "ps-descriptive", "dbms-disc-samp-comp"],
    ),
    "dbms-normalization": (
        "Normalization puts giraffe height (cm) and ant weight (mg) on the same ruler so k-NN/SVM doesn't treat height as 1000× more important.",
        "Salary (lakhs) vs Age (25) — scale pannaama distance edutha Age completely vanish aagidum!",
        "Don't confuse Min-Max [0,1] outlier crushing with z-score → Scale inside CV fold only (avoid leakage!).",
        ["ml-knn", "ml-pca", "ml-cv"],
    ),
    "dbms-disc-samp-comp": (
        "Equal-width bins slice a loaf into identical cm slices (outliers leave empty slices!); equal-depth puts the same number of raisins in every bin.",
        "Equal-width = same range; Equal-depth = same count per bin; outlier-ku equal-depth robust!",
        "Don't leak test distribution during binning/sampling → Fit bin boundaries exclusively on training data.",
        ["dbms-normalization", "dbms-datatypes", "ml-trees"],
    ),
    "dbms-dw-schema": (
        "A Star Schema is a central sales receipt table surrounded by flat descriptive labels (easy joins); Snowflake normalizes those labels into nested chains.",
        "Star = fast OLAP queries (denormalized dims); Snowflake = normalized dims (more joins, less space)!",
        "Don't put volatile operational updates in OLAP Star schemas → OLTP optimizes writes; OLAP optimizes read aggregates.",
        ["dbms-olap", "dbms-er", "dbms-normal"],
    ),
    "dbms-olap": (
        "OLAP CUBE computes EVERY possible subtotal combination (2^d); ROLLUP computes only the progressive prefix stair-steps (d+1 levels).",
        "CUBE(a,b,c) = 2³ = 8 cuboids; ROLLUP(a,b,c) = 4 prefix levels! Median = holistic (no sub-merge!).",
        "Don't call AVG or STDDEV distributive → They are algebraic (need helper counts/sums); Median is holistic!",
        ["dbms-dw-schema", "dbms-sql", "dbms-datatypes"],
    ),

    # ==================== ML (16) ====================
    "ml-reg-clf": (
        "A fire alarm that never rings scores 99.9% accuracy in a city with 0.1% fires — that's why F1/Precision/Recall replace accuracy on imbalanced data!",
        "99% non-fraud dataset-la 'always NO' model 99% accuracy kudukkum — Fraud detect-ku F1/Recall mukkiyam!",
        "Don't assume R² is always ≥ 0 → On test data, a model worse than predicting ȳ yields NEGATIVE R²!",
        ["ml-logreg", "ml-bv", "ps-tests"],
    ),
    "ml-simple-lr": (
        "OLS drops vertical raindrop errors down onto the line (minimizing vertical Σ(y−ŷ)²), NOT perpendicular shadows like PCA.",
        "OLS = vertical error minimize; PCA = perpendicular error minimize! Always passes through (x̄, ȳ)!",
        "Don't expect slope(Y on X) = 1 / slope(X on Y) → Their product equals r² ≤ 1!",
        ["ml-multi-lr", "ml-pca", "ps-cov-corr"],
    ),
    "ml-multi-lr": (
        "Normal equations project the target vector y orthogonally onto the flat plane spanned by feature columns X — the hat matrix H is literally that projector!",
        "ŷ = Hy — H idempotent & symmetric projection matrix; tr(H) = exact effective parameters d!",
        "Don't invert XᵀX when d > n or features are collinear → Singular XᵀX requires Ridge (XᵀX + λI)!",
        ["la-projection", "ml-ridge-lasso", "ml-simple-lr"],
    ),
    "ml-ridge-lasso": (
        "Fitting inside a budget: L2 Ridge ties weights inside a smooth circular fence (shrinks gently); L1 Lasso uses a sharp diamond whose corners zero out features!",
        "Ridge = circle fence (weights small, rarely 0); Lasso = diamond corner (exact 0 → feature selection)!",
        "Don't skip feature scaling before Ridge/Lasso → Unscaled features get penalized unfairly by λ.",
        ["ml-multi-lr", "la-quad-forms", "ml-bv"],
    ),
    "ml-logreg": (
        "Logistic regression draws a linear score line z = wᵀx+b, then squashes it through an S-curve tube into (0,1) probability using convex BCE loss.",
        "Linear score-a probability (0,1)-la squash panra S-curve — BCE loss eppovume convex!",
        "Don't use MSE with Sigmoid → Non-convex flat plateaus stall gradient descent; BCE keeps it convex!",
        ["co-single-var", "ml-reg-clf", "ml-mlp"],
    ),
    "ml-knn": (
        "k-NN is a neighborhood poll: ask your k closest neighbors how they vote. k=1 listens to a single noisy neighbor; k=n votes with the global majority.",
        "Lazy learner — training zero, test time-la dhaan full distance calc! Scaling & curse of dim kavalai!",
        "Don't increase k thinking variance rises → Larger k SMOOTHS the boundary (higher bias, LOWER variance).",
        ["dbms-normalization", "ml-bv", "ml-kmeans"],
    ),
    "ml-nb": (
        "Naive Bayes treats every email word as an independent witness tipping a balanced Bayes scale — wrong assumption, yet amazingly sharp ranking!",
        "Features independent-nu naive assumption! Zero count vandha Laplace smoothing (+1) kaapaathum!",
        "Don't drop Laplace smoothing on unseen test words → One zero likelihood wipes out the entire product to 0.",
        ["ps-bayes", "ml-lda", "ml-logreg"],
    ),
    "ml-lda": (
        "Fisher LDA rotates your camera angle so class blobs appear maximally separated (wide between-class gap) yet tightly bunched internally.",
        "PCA = max variance (labels ignore); LDA = class blobs separation maximize! Max (C−1) axes!",
        "Don't ask for more than C−1 LDA components → For binary classification (C=2), LDA produces ONLY 1 axis!",
        ["ml-pca", "ml-nb", "la-eigen"],
    ),
    "ml-svm": (
        "SVM builds the widest possible highway stripe between two cities — only the few border houses touching the curb (support vectors) determine the road!",
        "Highway margin widen panradhu (2/||w||)! Moving non-support points outside changes NOTHING!",
        "Don't forget high C / high RBF γ overfits → Big C punishes margin slack harshly (low bias, high variance).",
        ["la-projection", "co-opt-1d", "ml-bv"],
    ),
    "ml-trees": (
        "A decision tree plays 20 Questions picking the sharpest question first (maximum Entropy/Gini drop) so mixed buckets turn pure fast.",
        "Pure bucket = Entropy 0! Monotonic feature scaling-ku decision tree completely blind (immune)!",
        "Don't normalize features expecting tree splits to improve → Trees only compare ordering thresholds.",
        ["ml-bv", "ml-cv", "dbms-disc-samp-comp"],
    ),
    "ml-bv": (
        "Bias is an archer hitting far from bullseye consistently (bad aim); variance is arrows scattering wildly around the target (shaky hands).",
        "Bias = consistently wrong (underfit); Variance = shaky sensitive model (overfit); Bagging kills Var, Boosting kills Bias!",
        "Don't forget irreducible noise σ² → Test MSE bottoms out at σ², never zero on noisy data.",
        ["ps-cond-exp-var", "ml-cv", "ml-ridge-lasso"],
    ),
    "ml-cv": (
        "k-Fold CV runs k dress rehearsals where every student takes turns being the unseen exam paper so one lucky split can't fool you.",
        "Preprocessing (scaler/PCA/SMOTE) k-fold loop ULLAE dhaan fit pannanum — veliya fit panna leakage!",
        "Don't assume LOOCV is low variance → Nearly identical n-1 training sets yield high variance & n fits!",
        ["ml-bv", "dbms-normalization", "ml-reg-clf"],
    ),
    "ml-mlp": (
        "An MLP is an assembly line of tiny linear calculators interleaved with non-linear kinks (ReLU) — without the kinks, 100 layers collapse into 1 line!",
        "Activation illama 100 layers stack pannalum orae linear matrix! ReLU/Sigmoid dhaan non-linearity tharum!",
        "Don't forget bias terms in parameter counts → Layer (n_in → n_out) has n_in×n_out + n_out params.",
        ["co-opt-1d", "co-single-var", "ml-logreg"],
    ),
    "ml-kmeans": (
        "k-Means drops k magnets onto a floor, snaps dots to nearest magnet, slides magnets to dot centers, and repeats until nothing moves.",
        "Lloyd loop monotonic-a SSE reduce pannum — aana local minimum-la stuck aagalam (scaling must!)!",
        "Don't assume k-Means finds global optimum or crescent shapes → It splits space into convex Voronoi cells only.",
        ["ml-hier", "ml-knn", "ml-pca"],
    ),
    "ml-hier": (
        "Agglomerative clustering builds a family tree bottom-up: single-link marries closest cousins (chain effect!), complete-link waits for farthest pair (tight!).",
        "Single link = chaining snake; Complete link = tight round ball; Cut dendrogram horizontally for k clusters!",
        "Don't re-run clustering for different k → Cut the same dendrogram at different heights instead.",
        ["ml-kmeans", "pdsa-trees", "ml-knn"],
    ),
    "ml-pca": (
        "PCA stands over a 3D cloud of bees holding a flat pane of glass and turns it until the shadow shows the widest spread (largest eigenvalue axis!).",
        "Largest variance direction = top eigenvector of centered covariance matrix! Mean-centering compulsory!",
        "Don't forget mean-centering before SVD/covariance → Uncentered PCA chases the origin instead of spread.",
        ["la-svd", "la-eigen", "ml-lda"],
    ),

    # ==================== AI (8) ====================
    "ai-uninformed": (
        "BFS floods level by level (shallowest path); UCS expands cheapest fuel gauge first; IDS restarts DFS deeper each pass using tiny linear memory.",
        "Unweighted = BFS optimal; Weighted positive = UCS optimal; Space bottleneck = DFS/IDS beats BFS!",
        "Don't claim BFS is optimal on weighted graphs → Fewer hops can still cost much higher total edge weight!",
        ["pdsa-traversals", "ai-informed", "pdsa-queues"],
    ),
    "ai-informed": (
        "A* scores each city by f = fuel spent so far (g) + optimistic crow-flies guess (h). Never overestimate h and A* never misses the cheapest path!",
        "Admissible h <= h* (tree-la optimal); Consistent h(u) <= c(u,v)+h(v) (graph search-la optimal)!",
        "Don't test goal when PUSHING onto the frontier → A* checks goal strictly when POPPING the min-f node!",
        ["ai-uninformed", "pdsa-shortest-path", "ai-adversarial"],
    ),
    "ai-adversarial": (
        "Alpha-Beta pruning is skipping reading the rest of a menu page once you already found a cheaper dish that the host won't let you beat.",
        "α = MAX-oda best guarantee; β = MIN-oda best guarantee. β <= α aana subtree waste — CUT!",
        "Don't expect pruning to change the root value → Alpha-Beta returns the EXACT same minimax value faster!",
        ["ai-informed", "pdsa-trees", "pdsa-traversals"],
    ),
    "ai-prop-logic": (
        "Resolution is logical dominoes: (A ∨ B) and (¬B ∨ C) cancel B to stamp (A ∨ C) until you hit the empty clause ⊥ (proof by contradiction!).",
        "Goal negate panni CNF-la resolve pannunga — empty clause ⊥ vandha proven!",
        "Don't confuse satisfiable with valid (tautology) → Valid means TRUE in ALL 2ⁿ rows; satisfiable needs ≥ 1 row.",
        ["ai-fol", "dbms-trc", "ga-logic"],
    ),
    "ai-fol": (
        "Propositional logic tracks named facts ('Rain'); FOL adds reusable stencils with ∀/∃ variables ('Every human is mortal') plus unification matching.",
        "∀ pairs with →, ∃ pairs with ∧! Unify panna occurs-check skip panna infinite loop x = f(x)!",
        "Don't forget Skolem functions depend on enclosing ∀ vars → ∀x∃y creates f(x), NOT constant c!",
        ["ai-prop-logic", "dbms-trc", "ga-logic"],
    ),
    "ai-bn-dsep": (
        "Bayes-Ball is a marble rolling down causal pipes: chains & forks pass freely unless observed; colliders (v-structures) block until observed!",
        "Collider A→C←B default BLOCKED; C observed panna OPEN aagum (explaining-away!).",
        "Don't forget a node's co-parents in its Markov Blanket → MB(X) = Parents + Children + Children's Other Parents!",
        ["ps-bayes", "ai-ve", "ai-sampling"],
    ),
    "ai-ve": (
        "Variable Elimination multiplies and sums out hidden letters early — like multiplying (a+b) before multiplying 100 huge sheets together.",
        "Order mukkiyam! Star hub node-a first eliminate panna factor explosion — small degrees first!",
        "Don't expect different VE orderings to change the answer → Exact inference stays identical; only speed changes.",
        ["ai-bn-dsep", "ai-sampling", "ps-joint-cond"],
    ),
    "ai-sampling": (
        "Rejection sampling throws away mismatched darts; Likelihood Weighting pins evidence darts and weights each throw by how plausible it was.",
        "Rejection samples waste panradhu; LW evidence fix panni weight multiply; Gibbs flips 1 node given MB!",
        "Don't forget LW suffers near leaf evidence → Early upstream samples miss rare leaf states causing tiny weights!",
        ["ai-bn-dsep", "ai-ve", "ps-bayes"],
    ),

    # ==================== GA (10) ====================
    "ga-grammar": (
        "Cross out distracting 'of / along with' phrases like noise filters so the true subject shakes hands directly with its verb.",
        "`along with` = first subject; `neither..nor` = pakkathula ulla nearest subject!",
        "Don't let plural words inside 'One of my friends ___' fool you → Subject is ONE, so verb is singular IS!",
        ["ga-vocab", "ga-rc", "ai-prop-logic"],
    ),
    "ga-vocab": (
        "Read sentence conjunctions like road signs: 'and' keeps polarity (+→+), while 'despite / although' flips the lane (+→−).",
        "Despite / although paatha sign flip pannunga! `stationERy` = papER; `complEment` = complEte!",
        "Don't confuse elicit (draw out) with illicit (illegal) → Check both spelling and (+/-) sentence polarity.",
        ["ga-grammar", "ga-rc", "ga-logic"],
    ),
    "ga-rc": (
        "Para-jumbles work like jigsaw magnets: lock one Noun → Pronoun ('model... this approach') pair before hunting the first sentence.",
        "Mandatory `Q→S` pair lock pannunga; RC-la `always/never/only` extreme options reject!",
        "Don't bring outside trivia into RC inferences → Only deductions strictly backed by passage text win.",
        ["ga-vocab", "ga-grammar", "ga-logic"],
    ),
    "ga-di": (
        "A pie slice is just a pizza wedge: inside one pie, degree ratios equal rupee ratios directly — only different-sized pizzas need multiplication!",
        "Same pie ratio = degree ratio direct! Two different pies-na rupee total multiply compulsory!",
        "Don't confuse percentage points (pp) with relative % → 20%→25% is +5 pp, yet +25% relative!",
        ["ga-arith", "ga-stat-prob", "ps-descriptive"],
    ),
    "ga-arith": (
        "Assume a convenient LCM tank volume so pipe fractions vanish into whole buckets per hour — and alligation tilts like a weighted seesaw!",
        "Pipe/Work fractions vendam — LCM tank edunga! Equal `+x%, −x%` eppovume loss `x²/100%`!",
        "Don't divide by 1000 for false weight gains → Divide by ACTUAL weight given w: (1000−w)/w × 100%.",
        ["ga-di", "ga-stat-prob", "ga-comb-geom"],
    ),
    "ga-comb-geom": (
        "Same-base solids stack cleanly in ratios 1:2:3 (Cone:Hemi:Cylinder); scaling a 3D model by k multiplies surface by k² and volume by k³!",
        "Side ×k → Perimeter ×k, Area ×k², Volume ×k³! Euler convex solid: `V − E + F = 2`!",
        "Don't scale volume linearly with % edge growth → +10% edge means +33.1% volume (1.1³ − 1)!",
        ["ps-counting", "ga-spatial", "ga-arith"],
    ),
    "ga-stat-prob": (
        "Average speed over equal distances is pulled down toward the slower leg (harmonic mean) because you spend far more TIME driving slowly!",
        "Equal distance = HM (`2v₁v₂/(v₁+v₂)`); Equal time = AM (`(v₁+v₂)/2`)! Venn center first fill!",
        "Don't average equal-distance speeds arithmetically → Round-trip at 40 & 60 km/h is 48, never 50!",
        ["ps-axioms", "ps-descriptive", "ga-arith"],
    ),
    "ga-logic": (
        "Treat 'A only if B' as a one-way toll gate (A→B): crossing A forces B, yet seeing B alone never guarantees A happened.",
        "`A only if B` = `A → B ≡ ¬B → ¬A`! `¬(All A are B)` = `Some A are not B`!",
        "Don't negate 'All' as 'No' → One single counterexample breaks 'All'!",
        ["ai-prop-logic", "ai-fol", "ga-num-rel"],
    ),
    "ga-num-rel": (
        "Clock hands race around a 360° track (minute wins by 5.5°/min!); pigeonhole assumes the unluckiest possible draws before the forced match.",
        "Clock angle `min(|30H−5.5M|, 360−θ)`; Mirror `11:60−H:M`; `1900` leap illa, `2000` leap!",
        "Don't forget Feb 29 boundary checking → Feb 14, 2027 → Feb 14, 2028 is +1 (NOT +2)!",
        ["ga-logic", "ga-comb-geom", "ga-spatial"],
    ),
    "ga-spatial": (
        "Peel a painted cube mentally into core (0f), face stickers (1f), edge sticks (2f), and 8 corners (3f) — mirror flips handedness, rotation preserves it!",
        "Cube sum check: `8 + 12(n−2) + 6(n−2)² + (n−2)³ == n³`! Net-la skip 1 square = opposite!",
        "Don't count crease punches twice → Folding then punching right ON the crease merges halves into 1 shape!",
        ["ga-comb-geom", "ga-num-rel", "la-orthogonal"],
    ),
}

def main():
    probe = r"""
const fs = require('fs'), vm = require('vm'), path = require('path');
const root = process.argv[1];
const sb = { window: {} }; vm.createContext(sb);
const secs = ['ps','la','co','pdsa','dbms','ml','ai','ga'];
for (const s of secs) vm.runInContext(fs.readFileSync(path.join(root,'data/atlas',s+'.js'),'utf8'), sb);
const out = {};
for (const c of ['PS','LA','CO','PDSA','DBMS','ML','AI','GA'])
  out[c.toLowerCase()] = (sb.window.GATE_ATLAS_PARTS[c]||[]).map(t => t.id);
console.log(JSON.stringify(out));
"""
    res = subprocess.run(["node", "-e", probe, str(ROOT)], capture_output=True, text=True, encoding="utf-8", check=True)
    sec_ids = json.loads(res.stdout)
    all_ids = [tid for lst in sec_ids.values() for tid in lst]
    id_set = set(all_ids)

    errs = []
    if set(DATA.keys()) != id_set:
        missing = sorted(id_set - set(DATA.keys()))
        extra = sorted(set(DATA.keys()) - id_set)
        if missing: errs.append(f"Missing IDs: {missing}")
        if extra: errs.append(f"Extra IDs: {extra}")

    for tid, (an, ta, mf, conn) in DATA.items():
        if not an or not ta or not mf or len(conn) < 2:
            errs.append(f"{tid}: incomplete tuple")
        for c in conn:
            if c not in id_set or c == tid:
                errs.append(f"{tid}: invalid connectsTo '{c}'")
        for txt in (an, ta, mf):
            if any(ord(ch) < 32 and ch not in "\n\t\r" for ch in txt):
                errs.append(f"{tid}: control char")
            if txt.count("$") % 2 == 1:
                errs.append(f"{tid}: odd $ in {txt!r}")

    if errs:
        print("ERRORS:", errs[:20])
        sys.exit(1)

    total_bytes = 0
    for sec, tids in sec_ids.items():
        obj = {}
        for tid in tids:
            an, ta, mf, conn = DATA[tid]
            obj[tid] = {
                "analogy": an,
                "tanglishAnalogy": ta,
                "commonMistakeFix": mf,
                "connectsTo": conn,
            }
        js = (
            "window.GATE_ATLAS_V6 = Object.assign(window.GATE_ATLAS_V6 || {}, "
            + json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
            + ");\n"
        )
        fp = OUT_DIR / f"{sec}.js"
        fp.write_text(js, encoding="utf-8")
        total_bytes += fp.stat().st_size
        print(f"  Wrote {fp.name:8s} -> {len(obj):2d} topics ({fp.stat().st_size/1024:.1f} KB)")

    print(f"ATLAS v6 INTUITION GRAPH OK: {len(all_ids)}/103 topics | {total_bytes/1024:.1f} KB total | 0 errors")

if __name__ == "__main__":
    main()
