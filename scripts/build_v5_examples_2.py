"""
GATE DA 2027 Studio v5 — Deep Notes Variation-Matched Examples (Part 2: PDSA=15, DBMS=14)
Output: data/atlas_deep_v5/{pdsa,dbms}.js -> window.GATE_ATLAS_EXTRA
"""
import json, math, pathlib

OUT = pathlib.Path(r"c:\New folder\gate-da-2027-hub\data\atlas_deep_v5")
OUT.mkdir(parents=True, exist_ok=True)

def E(var_ex, extra_pts, chk):
    return {"varExamples": var_ex, "extraPoints": extra_pts, "checklist": chk}

# Quick Python verification for insertion sort comparisons on [5, 2, 4, 6, 1, 3]
def ins_stats(a):
    arr = list(a); comps = 0; shifts = 0
    for i in range(1, len(arr)):
        k = arr[i]; j = i - 1
        while j >= 0:
            comps += 1
            if arr[j] > k:
                arr[j+1] = arr[j]; shifts += 1; j -= 1
            else:
                break
        arr[j+1] = k
    return comps, shifts

ins_c, ins_s = ins_stats([5, 2, 4, 6, 1, 3])

PDSA = {
"pdsa-python": E([
    ("NAT (Recursion Call Count)", "Count calls to `f(4)` where `def f(n): return 1 if n<=1 else f(n-1)+f(n-2)`: `f(4)→f(3)+f(2)` = `1+f(3)+f(2)` = **`9` calls** (general: `2·fib(n+1) − 1`!)."),
    ("NAT (Negative `//` and `%`)", f"In Python (floor division toward `−∞`): `-7 // 3 = {-7//3}`, `-7 % 3 = {-7%3}`, `7 // -3 = {7//-3}`, `7 % -3 = {7%-3}`! Always verify `(a//b)*b + (a%b) == a`!"),
    ("NAT (Reverse Slicing)", f"`s = 'ABCDEF'`: `s[::-2]` = **`{'ABCDEF'[::-2]}`**, `s[4:1:-1]` = **`{'ABCDEF'[4:1:-1]}`** (`stop=1` excluded!), `s[1:4:-1]` = **`''`** (wrong direction!)."),
    ("MCQ (Aliasing / Mutable Default)", "`def add(x, L=[]): L.append(x); return L` — calling `add(1); add(2)` returns **`[1, 2]`** (default list created ONCE at `def` time!). Same for `a = [[0]*2]*3`: mutating `a[0][0]=9` mutates ALL 3 rows!"),
    ("MCQ (Shallow vs Deep Copy)", "`b = a.copy()` creates a new outer list, **yet inner nested lists remain shared**! Only `copy.deepcopy(a)` isolates nested mutables.")
], [
    "Python `%` ALWAYS takes the **sign of the divisor `b`** (unlike C/Java which truncate toward 0!).",
    "`is` checks **memory identity (`id`)**, `==` checks **value equality** (`[1,2] == [1,2]` is `True`, `is` is `False`!).",
    "Tuple immutability trap: `t = ([1,2], 3); t[0].append(4)` **SUCCEEDS** (the list inside is mutable, only the slot reference is fixed!)."
], ["Did I evaluate `//` toward `−∞` (NOT `0`) for negatives?", "Did I trace shared references on `[[0]*m]*n` and default `L=[]`?"]),

"pdsa-stacks": E([
    ("NAT (Postfix / Prefix Eval)", "Eval postfix `6 2 3 + - 3 8 2 / + *`: push `6,2,3`, `+→5`, `-→6−5=1`, push `3,8,2`, `/→4`, `+→7`, `*→1×7=` **`7`**! (Order matters on `-` and `/`: `second_pop OP first_pop`!)"),
    ("MCQ (Valid Stack Permutations)", "Input `1,2,3,4`: is `4,1,2,3` valid? Push `1,2,3,4`, pop `4` → top is `3` (cannot pop `1` first!) → **INVALID**! (Forbidden `3-1-2` pattern: no larger-then-smaller-then-middle!)"),
    ("NAT (Catalan Count)", f"Distinct valid stack permutations of `n=4` items (and distinct BSTs of `4` keys): $C_4 = \\frac{{1}}{{5}}\\binom{{8}}{{4}} = {math.comb(8,4)//5}$! Memorize `C₁=1, C₂=2, C₃=5, C₄=14, C₅=42`!"),
    ("MCQ (Infix → Postfix)", "`A + B * C ^ D ^ E`: remember **`^` is RIGHT-associative** while `+,-,*,/` are LEFT-associative → `A B C D E ^ ^ * +`!"),
    ("NAT (Max Stack Size / Recursion)", "Balanced parentheses check `((())())`: max depth = **`3`** (minimum stack capacity needed!).")
], [
    "In **Prefix** evaluation, scan **RIGHT → LEFT** and pop `first_pop OP second_pop` (opposite of postfix!).",
    "Quick invalid-stack test: pick any `k`, look at elements **smaller** than `k` appearing **after** `k` — they MUST be in strictly **descending** order!",
    "Min-stack supporting `getMin()` in `O(1)` stores an auxiliary running-min stack."
], ["For `-` and `/` in postfix, did I compute `second_pop OP first_pop`?", "Did I handle `^` as right-associative?"]),

"pdsa-queues": E([
    ("NAT (Circular Index Arithmetic)", "Circular queue of array size `M = 8`, `front = 6`, `rear = 2`: occupied count `= (2 - 6 + 8) % 8 + 1` (if inclusive `rear` holds last item) `= 5`; next insert goes to `(2 + 1) % 8 = 3`! Check `empty` vs `full` sentinel!"),
    ("MCQ (Amortized vs Worst-case)", "Queue built with **2 stacks** (`in`, `out`): single `dequeue` can take **`O(n)` worst-case** (pouring `in → out`), yet across `m` ops each element moves at most once → **`O(1)` amortized**!"),
    ("MCQ (Stack via 2 Queues)", "To implement Stack using 2 Queues: either `push` is `O(n)` & `pop` `O(1)` (rotate `n-1`), OR `push` is `O(1)` & `pop` `O(n)` — you CANNOT make both `O(1)`!"),
    ("MCQ (BFS Queue Link)", "BFS uses a **FIFO Queue** (explores layer-by-layer → guarantees shortest hop count in unweighted graphs!). Swapping Queue→Stack turns BFS into DFS!"),
    ("NAT (Empty Slot Convention)", "In array size `M = 10` distinguishing Full vs Empty via 1 wasted slot (`(rear+1)%M == front`), max storable elements = **`9`** (NOT `10`!).")
], [
    "Deque (`collections.deque` in Python) gives true **`O(1)`** push/pop at **both** ends (unlike `list.pop(0)` which is **`O(n)`**!).",
    "Double-check inclusive vs exclusive `rear` convention in circular-queue formulas!",
    "Priority Queue is NOT FIFO — highest priority leaves first regardless of arrival time."
], ["Is `rear` pointing to the last item or next free slot?", "Did I distinguish `O(1)` amortized vs `O(n)` worst-case?"]),

"pdsa-ll": E([
    ("MCQ (Complexity Matrix)", "Singly LL with `head` only: insert head `O(1)`, delete head `O(1)`, insert **tail** `O(n)` (needs `tail` ptr for `O(1)`!), **delete tail `O(n)`** even WITH `tail` ptr (need `prev` — use Doubly LL for `O(1)`!)."),
    ("NAT (Pointer Tracing)", "Reverse a singly LL `1→2→3→NULL` iteratively (`prev, cur, nxt`): exact 3 pointers; after 2 iterations `2→1→NULL` and `cur=3`. Total time `O(n)`, space `O(1)`!"),
    ("MCQ (Sorted LL Binary Search)", "Binary search on a **sorted linked list** still takes **`O(n)`** (NOT `O(log n)`!) because jumping to the middle node requires `O(n)` traversal!"),
    ("MSQ (Edge Cases)", "Deleting a node given ONLY a pointer `p` to it (no `head`!): copy `p.val = p.next.val; p.next = p.next.next` works in `O(1)` for internal nodes — **FAILS if `p` is the tail node**!"),
    ("NAT (Floyd Cycle Check)", "Fast moves `+2`, slow moves `+1`: inside a cycle of length `L`, gap closes by `1` per step → guaranteed meeting in `≤ L` steps (`O(n)` time, `O(1)` space!).")
], [
    "Circular LL with single `tail` pointer gives **`O(1)`** insert at head (`tail.next`), insert at tail, AND delete head!",
    "Always handle `head == NULL`, single-node list, and deleting `head`/`tail` when tracing pointer code!",
    "Space-time: DLL stores 2 pointers per node (`prev, next`) vs 1 in SLL (or XOR linked list uses 1)."
], ["Did I check `delete tail` is `O(n)` on Singly LL even with a `tail` pointer?", "Did I avoid claiming binary search is `O(log n)` on a LL?"]),

"pdsa-trees": E([
    ("NAT (BST Height / Traversals)", "Insert `40, 20, 60, 10, 30, 50, 70`: Preorder=`40,20,10,30,60,50,70`, Inorder=`10,20,30,40,50,60,70` (always **sorted**!), Postorder=`10,30,20,50,70,60,40`. Skewed worst-case BST height `= n−1`!"),
    ("NAT (Heap Extract-Min / Max Slot)", "In a **Min-Heap** of size `n = 15`, where can the **MAXIMUM** element live? Only in the **leaves** (`⌊n/2⌋+1` to `n`, i.e., indices **`8..15`**)! Searching for max in a min-heap takes **`O(n)`**!"),
    ("MCQ (`build_heap` Complexity)", "Inserting `n` items sequentially into an empty heap = **`O(n log n)`**; bottom-up Floyd `build_heap` (sift-down from `⌊n/2⌋` to `1`) = **`O(n)`** (exact tight bound!)."),
    ("NAT (Full Binary Tree Count)", "Full (strict) binary tree where every internal node has `0` or `2` children: if `I = 12` internal nodes, leaves **`L = I + 1 = 13`**, total nodes **`2I + 1 = 25`**!"),
    ("NAT (AVL Minimum Nodes)", "Min nodes in AVL tree of height `h` (`h=0` single node): `N(0)=1, N(1)=2, N(2)=4, N(3)=7, N(4)=12, N(5)=20` (`N(h) = 1 + N(h−1) + N(h−2)`!).")
], [
    "Unique binary tree reconstruction requires **Inorder + (Preorder OR Postorder)**! Preorder + Postorder alone is **ambiguous** (unless tree is full!).",
    "In 1-indexed array heap: `parent = ⌊i/2⌋`, `left = 2i`, `right = 2i+1` (0-indexed: `(i−1)//2, 2i+1, 2i+2`).",
    "Max number of **internal** nodes of height `h` is `2^h − 1`; total nodes of complete tree with height `h`: `[2^h, 2^{h+1} − 1]`."
], ["Is height measured in edges (`root=0`) or nodes (`root=1`)?", "Did I remember `build_heap` is `O(n)`, NOT `O(n log n)`?"]),

"pdsa-hash": E([
    ("NAT (Linear / Double Probe Index)", "Table size `m=7`, `h₁(k)=k%7`, `h₂(k)=5−(k%5)`. Insert `k=12` (collision at `5`): `h₂(12)=3` → probes `5, (5+3)%7=1, (5+6)%7=4`!"),
    ("NAT (Expected Probe Bounds)", "Load factor `α = n/m = 0.75`: Chaining unsuccessful **`1 + α = 1.75`**, successful **`1 + α/2 = 1.375`**. Linear probing unsuccessful ≈ `½(1 + 1/(1−α)²) = 8.5` (blows up near `α → 1`!)."),
    ("MCQ (Clustering & Tombstones)", "Linear probing suffers **primary clustering**; quadratic probing removes primary yet keeps **secondary clustering**; double hashing fixes both! Deleting in open addressing requires **tombstone** markers (never set to plain `EMPTY`!)."),
    ("MCQ (Worst Case & Ranges)", "All `n` keys hashing to 1 bucket gives **`O(n)` worst-case** lookup even in chaining! Quadratic probing `h(k)+i² mod m` guarantees hitting an empty slot when `m` is **prime** AND `α < 0.5`!"),
    ("NAT (Birthday Collision Odds)", "Hash space `m = 365`: with just `n = 23` keys, `P(≥1 collision) > 50%` (approx `√(2m ln 2) ≈ 1.18√m`!).")
], [
    "In **Open Addressing**, load factor `α` can **never exceed `1.0`** (`n ≤ m`), while in **Chaining**, `α` can be `> 1`!",
    "Double hashing requires `h₂(k) ≠ 0` and `gcd(h₂(k), m) = 1` (easy when `m` is prime and `h₂(k) = R − (k % R)` with `R < m`).",
    "Uniform Simple Hashing assumption gives `O(1)` expected ops as long as `α = O(1)` (resizing doubles table at `α ≈ 0.7`)."
], ["Did I check if `h₂(k)` can ever return `0`?", "Did I use `tombstone` on open-addressing delete?"]),

"pdsa-search": E([
    ("NAT (Exact Absent Comparisons)", "Binary search on sorted array of size `n = 15`: worst-case unsuccessful (`absent`) probes = `⌊log₂(15)⌋ + 1 =` **`4`**! For `n = 16`: **`5`**!"),
    ("MCQ (Sorted LL Trap)", "Linear search works on unsorted arrays (`O(n)`); Binary search needs **BOTH sorted order AND `O(1)` random access** (fails on Linked Lists!)."),
    ("MCQ (Recurrence)", "`T(n) = T(n/2) + O(1)` → `Θ(log n)` (Master Case 2: `a=1, b=2, d=0`). Contrast `T(n) = 2T(n/2) + O(1)` → `Θ(n)`!"),
    ("NAT (Lower/Upper Bound)", "Sorted `[1, 2, 2, 2, 5]`: `bisect_left(2) = 1` (first `≥ 2`), `bisect_right(2) = 4` (first `> 2`), count of `2`s = `4 − 1 = 3`!"),
    ("MCQ (Overflow-Safe Mid)", "Use **`mid = lo + (hi − lo) // 2`**, NOT `(lo + hi) // 2` (prevents 32-bit int overflow in C/Java!).")
], [
    "Successful binary search averages `≈ log₂ n − 1` comparisons; **min** is `1` (exact root match!).",
    "In an infinite/unbounded sorted array, **exponential search** (`1,2,4,8,...`) then binary search finds target at index `p` in **`O(log p)`**!",
    "Ternary search `T(n) = T(n/3) + 2` does `2 log₃ n ≈ 1.26 log₂ n` comparisons — **SLOWER** than binary search for sorted lookup!"
], ["Did I distinguish `bisect_left` vs `bisect_right`?", "Did I verify `n=16` takes `5` worst-case probes (`⌊log₂n⌋+1`)?"]),

"pdsa-selection": E([
    ("NAT (Comparison Count)", f"Selection sort on ANY array of size `n = 10` (sorted, reversed, or random!) ALWAYS makes exactly **`{10*9//2}`** comparisons (`n(n−1)/2`)."),
    ("NAT (Swap Count)", "Selection sort performs **at most `n − 1` swaps** (`O(n)` writes!) — ideal when writing to Flash/EEPROM memory is expensive!"),
    ("MCQ (Prefix Invariant vs Insertion)", "After `k` passes of Selection Sort, the first `k` slots hold the **`k` globally smallest elements** in final sorted positions! (Insertion's first `k+1` items are sorted only *relative to each other*!)"),
    ("MCQ (Stability Counterexample)", "Standard Selection Sort on `[2a, 2b, 1]` swaps `2a` past `2b` to place `1` at index 0 → `[1, 2b, 2a]` (**UNSTABLE**!)."),
    ("MCQ (Best = Worst = Avg)", "Time complexity is strictly **`Θ(n²)`** in ALL cases (not adaptive!). Extra space: `O(1)` in-place.")
], [
    "Exam shortcut: `'After 3 passes, elements 0..2 are globally smallest'` → **Selection**; `'After 3 passes, elements n-3..n-1 are globally largest'` → **Bubble**!",
    "Selection sort can be made stable if you *shift* instead of swap (costing `O(n²)` writes!).",
    "Minimum writes among `O(n²)` sorts = **Selection Sort** (`≤ n − 1` swaps; Cycle Sort achieves theoretical min!)."
], ["Remember: Selection sort ALWAYS makes `n(n−1)/2` comparisons!", "Did I remember standard Selection Sort is UNSTABLE?"]),

"pdsa-bubble": E([
    ("NAT (Total Swaps = Inversions)", "Array `[4, 2, 1, 3]`: inversions are `(4,2),(4,1),(4,3),(2,1)` = **`4`** → Bubble Sort performs EXACTLY **`4`** adjacent swaps!"),
    ("NAT (Early-Exit Comps)", "With `swapped` flag on **already-sorted** `n = 10` array: Pass 1 checks `9` pairs, makes `0` swaps, **stops immediately** → **`n − 1 = 9`** comparisons (`O(n)`!)."),
    ("MCQ (Best-Case Flag Trap)", "**Without** the `swapped` early-exit flag, Bubble Sort runs **`Θ(n²)`** even on already-sorted input!"),
    ("MCQ (Stability Check)", "Swapping strictly on `a[j] > a[j+1]` (NOT `≥`) keeps Bubble Sort **STABLE**!"),
    ("NAT (Reverse Array Worst Case)", "Reverse-sorted `n = 6`: inversions = `6×5/2 = 15` swaps AND `15` comparisons.")
], [
    "Every adjacent-swap sorting algorithm (Bubble, Insertion) MUST take **`Ω(#inversions)`** time!",
    "After `k` passes, the `k` **largest** items sit permanently at the **right end**.",
    "Max inversions in size `n` array = `n(n−1)/2`; expected inversions in random permutation = `n(n−1)/4`."
], ["Did the prompt specify an early-exit `swapped` flag?", "Use `>` (not `≥`) for stability!"]),

"pdsa-insertion": E([
    ("NAT (Exact Comparisons — 2026 Q.49)", f"Trace `[5, 2, 4, 6, 1, 3]`: exact key-to-array comparisons = **`{ins_c}`**, shifts = **`{ins_s}`** (every element `k` stops after hitting `≤ k` OR index `0`!)."),
    ("NAT (Shifts/Swaps = Inversions)", "Exact #element shifts equals `#inversions`. For `[3, 2, 1]`: `2+1 = 3` shifts (and `3` comparisons!)."),
    ("MCQ (Almost-Sorted Complexity)", "If every element is at most **`k`** spots from its final place (`k`-sorted), Insertion Sort finishes in **`O(n·k)`** — linear for small `k`!"),
    ("MCQ (Prefix vs Selection)", "Insertion is **online** (can sort elements as they stream in!) and **adaptive** (`O(n)` best-case on sorted input!), whereas Selection is neither!"),
    ("MCQ (Binary Insertion Sort Trap)", "Using binary search drops **comparisons** to `O(n log n)`, yet **shifting** elements still costs **`O(n²)`** total time!")
], [
    "Formula for exact Insertion comparisons on an array with `I` inversions: **`I + (n − 1 − Z)`** where `Z` = count of insertions that fell all the way to index `0` (`j == -1`)!",
    "Why real standard libraries (`Timsort`, `Introsort`) call Insertion Sort on tiny subarrays (`n ≤ 32`): tiny constant factor + cache locality + adaptive!",
    "Insertion Sort is strictly **STABLE** (`while arr[j] > key`, never `≥`)."
], ["On `arr[j] <= key` stopping, remember to count THAT failing comparison too!", "Notice `I` shifts = `#inversions`!"]),

"pdsa-merge": E([
    ("NAT (Merge Comparisons)", "Merging two sorted lists of size `m=5` and `n=5`: **minimum** comparisons `= min(5,5) = 5`; **maximum** comparisons `= m + n − 1 = 9`!"),
    ("MCQ (Space Complexity)", "Standard array Mergesort requires **`O(n)`** auxiliary buffer (NOT `O(1)` in-place!), plus `O(log n)` recursion stack (`O(n)` total). For **Linked Lists**, Mergesort needs only `O(1)` extra node links!"),
    ("MCQ (Stability & Tie-Break)", "Stable **iff** tie-break favors the **LEFT** subarray (`if L[i] <= R[j]: take L[i]`)!"),
    ("MCQ (Sorted Input Trap)", "Even on already-sorted input, textbook Mergesort runs **`Θ(n log n)`** (except natural Mergesort/Timsort which detect runs!)."),
    ("NAT (Inversion Counting)", "Modifying merge to add `mid − i + 1` whenever `R[j] < L[i]` counts ALL inversions in **`O(n log n)`**!")
], [
    "Mergesort beats Quicksort on **Linked Lists** (no random access needed!) and **external disk sorting** (`k`-way merge!).",
    "Total levels = `⌈log₂ n⌉`, work per level = `Θ(n)` → rock-solid worst-case **`Θ(n log n)`**!",
    "Notice: min comparisons to merge `[1,2,3]` & `[4,5,6]` = `3` (exhaust left first)."
], ["Did I use `m + n − 1` for worst-case merge comparisons?", "Did I remember `O(n)` auxiliary array space?"]),

"pdsa-quick": E([
    ("MCQ (Fixed-Ratio Split)", "Even an unbalanced **`99 : 1`** split at every level gives recurrence `T(n) = T(0.99n) + T(0.01n) + cn`, which STILL solves to **`Θ(n log n)`**! (Tree height `= log_{100/99} n = Θ(log n)`!)"),
    ("MCQ (Randomized Worst Case)", "Randomizing the pivot does **NOT** change the theoretical worst case (still `O(n²)`!), it ensures **`O(n log n)` expected time on EVERY input** (defeats adversary sorted arrays!)."),
    ("NAT (Quickselect / Stack)", "Expected time of **Quickselect** (`k`-th smallest) is **`O(n)`** (`T(n) = T(n/2) + n = 2n`), worst-case `O(n²)`. Tail-rec optimization on larger side keeps stack depth **`O(log n)`** even in worst case!"),
    ("MCQ (All-Equal Keys Trap)", "Naive **2-way Lomuto/Hoare** on `[7,7,7,...,7]` hits **`O(n²)`** on Lomuto! **3-way Dutch National Flag** partition fixes all-equal inputs to **`O(n)`**!"),
    ("MCQ (Stability)", "Standard in-place Quicksort is **UNSTABLE** (long-distance swaps reorder equal keys).")
], [
    "Expected number of comparisons in Randomized Quicksort ≈ **`2n ln n ≈ 1.39 n log₂ n`** (tight!).",
    "**Worst-case** comparison count = **`n(n−1)/2`** (always picks min or max pivot).",
    "**BFPRT (Median-of-Medians)** guarantees deterministic **`O(n)`** selection worst-case!"
], ["Did I distinguish worst-case `O(n²)` from expected `O(n log n)`?", "Did I spot the 2-way all-equal-keys trap?"]),

"pdsa-graph-intro": E([
    ("NAT (Handshaking / Forest / Disconn)", "Forest with `V = 20` vertices and `k = 4` connected components has exactly **`E = V − k = 16`** edges! Handshaking: `∑ deg(v) = 2E` (always **EVEN**!)."),
    ("MCQ (Valid Degree Sequence)", "Test `[3, 3, 2, 1]`: sum = `9` (**ODD**!) → **IMPOSSIBLE** instantly! Test `[3, 3, 3, 1]`: Havel–Hakimi → `[2, 2, 0]` → `[1, -1]` → **IMPOSSIBLE**!"),
    ("MSQ (MST Properties)", "MST is **unique** whenever all edge weights are **distinct**! Adding `+C` to every edge preserves MST (since every spanning tree has exact `V−1` edges!). Multiplying positive weights by `C` also preserves MST!"),
    ("MCQ (Adj List vs Matrix Costs)", "Sparse graph (`E = O(V)`): Adj List uses `O(V+E)` space, faster iteration! Checking edge `(u,v)` exists: Matrix **`O(1)`**, List **`O(deg(u))`**!"),
    ("NAT (Max Edges Simple Graph)", "Simple undirected `n=10`: max edges `= C(10,2) = 45`. Disconnected simple graph max edges = `C(n−1, 2) = 36` (isolate 1 vertex, make rest `K₉`!).")
], [
    "Every connected graph on `n` vertices has **`E ≥ n − 1`**; a tree hits equality and has exact `1` unique path between any two nodes!",
    "Cut Property & Cycle Property: **min edge across any cut** belongs to some MST; **strictly max edge on any cycle** is in NO MST!",
    "Bipartite check: graph is bipartite **iff** it contains **NO odd-length cycles** (`2`-colorable!)."
], ["Is the degree sum EVEN?", "For disconnected max edges, isolate 1 vertex (`C(n−1, 2)`), NOT two equal cliques!"]),

"pdsa-traversals": E([
    ("NAT (DFS Discovery Order)", "In DFS, every node gets discovery `d[u]` and finish `f[u]` (`1..2V`). **Parenthesis Theorem:** intervals `[d, f]` are either completely disjoint or strictly nested (descendant inside ancestor)!"),
    ("MCQ (Edge Classification)", "Undirected DFS has **ONLY Tree & Back edges** (NO Forward, NO Cross!). Directed DFS has Tree, Back, Forward, AND Cross!"),
    ("MCQ (Cycle Detection)", "Directed graph has a cycle **iff DFS encounters a Back edge** (edge to a currently `GRAY`/active ancestor!). Cross edge to a `BLACK` node is **NOT** a cycle!"),
    ("MSQ (BFS vs DFS Properties)", "Both take **`O(V + E)`** on adj list (`O(V²)` on matrix!). BFS finds unweighted shortest paths; DFS yields **Topological Sort** (reverse finish-time order on DAG!)."),
    ("NAT (Tree Edge Count)", "BFS/DFS spanning tree of a connected graph (`V=12, E=25`) has exact `11` Tree edges and `14` non-tree (Back/Cross) edges!")
], [
    "Number of distinct **Strongly Connected Components (SCCs)** = Tarjan / Kosaraju in **`O(V + E)`** (2 DFS passes!).",
    "BFS **never** connects vertices whose levels differ by `> 1` in an undirected graph!",
    "A **DAG** has a topological ordering iff DFS has **zero Back edges**."
], ["Undirected DFS = ONLY Tree & Back edges!", "In Directed DFS, remember Cross edge ≠ cycle!"]),

"pdsa-shortest-path": E([
    ("NAT (Dijkstra Shortest Dist)", "Graph `S→A(4), S→B(1), B→A(2), A→T(1), B→T(5)`: Pop `S(0)`, relax `A=4, B=1`. Pop `B(1)`, relax `A=3, T=6`. Pop `A(3)`, relax `T=4`. Pop `T(4)` → **`d[T]=4`**!"),
    ("MCQ (Negative-Edge Failure)", "`S→A(5), S→B(2), A→B(-4)`: Dijkstra locks `B(2)` permanently **before** discovering `S→A→B = 1`! **Negative edge breaks greedy finality!**"),
    ("MCQ (Adding Constant +C)", "Adding `+C` to EVERY edge weight **CAN change the shortest path** (a 4-edge path pays `+4C` vs a 1-edge path paying `+C`!). **Contrast:** MST is preserved because every ST has exact `V−1` edges!"),
    ("MCQ (Algorithm Matching)", "Unweighted → **BFS `O(V+E)`**; Non-neg weights → **Dijkstra `O((V+E) log V)`**; Negative edges / detect neg cycle → **Bellman-Ford `O(VE)`**; DAG (even negative!) → **Topo DP `O(V+E)`**; All-Pairs → **Floyd-Warshall `O(V³)`**!"),
    ("NAT (Bellman-Ford Passes)", "If a graph has `V=6` vertices and NO negative cycle, Bellman-Ford guarantees convergence in at most **`V−1 = 5`** passes; any relaxation on pass **`6`** proves a reachable negative cycle!")
], [
    "Multiplying ALL positive edge weights by `C > 0` DOES preserve shortest paths (unlike adding `+C`!).",
    "Wait: **Johnson's algorithm** handles sparse all-pairs with negative edges in `O(V² log V + VE)` via reweighting!",
    "Zero-weight cycles are fine for both Dijkstra and Bellman-Ford (only **negative** cycles make shortest path `−∞`)."
], ["Did I distinguish `+C` preserves MST vs **breaks** Shortest Path?", "Did I check for negative edges before using Dijkstra?"]),
}

DBMS = {
"dbms-er": E([
    ("NAT (Minimum Relational Tables)", "`3` strong entities `A, B, C` with `1:N` (`A→B`), `M:N` (`B↔C`): `A` (1), `B` absorbs `A`'s FK (1), `C` (1), `M:N` spawns junction table `BC` (1) → **`4` tables** total!"),
    ("MCQ (FK Placement in 1:1 / 1:N)", "In `1:N`, put FK on the **`N`-side** (never comma-separated list on `1`-side!). In `1:1` with **total participation** on one side, put FK on the **total-participation side** to eliminate NULLs!"),
    ("MCQ (ER Symbol ID)", "**Double rectangle** = Weak Entity; **Double diamond** = Identifying Relationship; **Dashed ellipse** = Derived attribute; **Double ellipse** = Multivalued attribute (spawns its own table!)."),
    ("MSQ (Mandatory Extra Table)", "Always need a separate table for: (1) **`M:N`** relationships, (2) **multivalued** attributes, (3) **ternary `M:N:P`** relationships. Weak entities merge? **NO** — they get their own table (`OwnerPK + PartialKey`)!"),
    ("NAT (Weak Entity Key)", "Weak entity `DEPENDENT(dname, age)` owned by `EMPLOYEE(emp_id)`: table `DEPENDENT` PK is **`(emp_id, dname)`** (composite!) — partial key alone is NOT unique!")
], [
    "Merge rule: `1:1` with **both sides total** can collapse into **1 single table**!",
    "Remember: `derived` attributes (like `age` from `dob`) are **NOT** stored as base columns.",
    "Check every **multivalued** attribute (`phone_nums`) — it adds `+1` table with PK `(owner_pk, value)`!"
], ["Did I add `+1` table for every `M:N` AND every multivalued attribute?", "Did I place `1:N` FK on the `N` side?"]),

"dbms-relmodel": E([
    ("NAT (Count Superkeys)", "Schema `R(A,B,C,D,E)` (`n=5`), ONLY candidate key `AB` (`k=2`): superkeys = **`2^{5-2} = 8`**. With TWO disjoint keys `A` and `B`: `2^4 + 2^4 − 2^3 = 24`! (Use Inclusion-Exclusion!)"),
    ("NAT (Max CKs via Sperner)", "Maximum candidate keys in a table of `n=4` attributes: **Sperner's theorem** `C(n, ⌊n/2⌋) = C(4, 2) =` **`6`**! (For `n=5`: `C(5,2)=10`!)"),
    ("MCQ (Prime Attribute Trap)", "An attribute is **prime** iff it belongs to **AT LEAST ONE** candidate key (not just the chosen Primary Key!)."),
    ("MCQ (Set vs Bag)", "Pure **Relational Algebra & TRC** operate on **SETS** (no duplicates!). **SQL** operates on **BAGS / multisets** (duplicates kept unless `DISTINCT` or `UNION`!)."),
    ("NAT (Degree vs Cardinality)", "Table with `6` columns and `500` rows: **degree (arity)** = `6`, **cardinality** = `500`. Cross join with `4` cols × `20` rows → degree **`10`**, cardinality **`10,000`**!")
], [
    "Superkey formula with overlapping CKs `K₁, K₂`: `2^{n−|K₁|} + 2^{n−|K₂|} − 2^{n−|K₁∪K₂|}` (**union**, NOT intersection!).",
    "Null values are permitted in UNIQUE columns (SQL standard treats multiple NULLs as distinct) — **NEVER** in Primary Key columns!",
    "`Degree` = columns, `Cardinality` = rows (never swap them!)."
], ["In superkey Inclusion-Exclusion, did I subtract `2^{n − |K₁∪K₂|}`?", "Did I include ALL candidate keys when listing prime attributes?"]),

"dbms-ra": E([
    ("MCQ (Minimal Complete Basis)", "The **5** fundamental operators: `{σ, π, ∪, −, ×}` (plus rename `ρ`). **Redundant** (derived): `∩` (`R−(R−S)`), `⋈` (`σ(R×S)`), `÷` (`π(R) − π((π(R)×S) − R)`)!"),
    ("MSQ (Algebraic Equivalence)", "`σ_{p∧q}(R) ≡ σ_p(σ_q(R))` ✓. `π_A(R ∪ S) ≡ π_A(R) ∪ π_A(S)` ✓. **TRAP:** `π_A(R − S) ≢ π_A(R) − π_A(S)` (fails when same `A` appears with different `B`!)!"),
    ("NAT (Join / Cross Degree & Rows)", "`R(a,b)` has `5` rows (`a` unique PK); `S(b,c)` has `8` rows (all `b` values match `R.b`). Natural join `R ⋈ S`: degree = `3`, min rows = `0` (if `b` values don't match!), max rows (if all `S.b` match PK `R.b`) = `8`!"),
    ("MCQ ('FOR ALL' Translation)", "'Students enrolled in **ALL** courses': RA **Division `Enrolls ÷ Courses`** (double-negation in SQL: `NOT EXISTS (Course EXCEPT Enrolled)`!)."),
    ("NAT (Self-Join Max Query)", "Find max `x` in `R(x)` using pure RA (no aggregates!): `π_x(R) − π_{R1.x}(σ_{R1.x < R2.x}(ρ_R1(R) × ρ_R2(R)))`! (Remove every value beaten by a larger one!)")
], [
    "Trap: `π_A(R ∩ S)` is **NOT** always equal to `π_A(R) ∩ π_A(S)` (only `⊆`!).",
    "**Tuple counts:** `R(m) ⋈ S(n)` ranges `[0, m·n]` with no key; `[0, n]` when join attr is FK in `S` referencing PK in `R` (`[n, n]` if NOT NULL FK!).",
    "Selection pushes past union/diff/join whenever predicate touches only one side's columns (major query-optimizer rule!)."
], ["Did I test `π_A(R−S)` with a counterexample before accepting equivalence?", "Check whether join attr is a PK/FK before bounding rows!"]),

"dbms-trc": E([
    ("MCQ (Safe vs Unsafe)", "`{ t | ¬(t ∈ Student) }` is **UNSAFE** — produces an infinite set of non-students outside the active domain!"),
    ("MCQ (`∀+→` vs `∃+∧` Trap)", "**Classic pairing rule:** ALWAYS pair **`∀` with `→`** (`∀x (P(x) → Q(x))`) and **`∃` with `∧`** (`∃x (P(x) ∧ Q(x))`)! Using `∀x (P(x) ∧ Q(x))` forces EVERYTHING in the universe to be `P`!"),
    ("MCQ (Double Negation Rewrite)", "`∀x (Course(x) → Enrolled(s,x))` ≡ **`¬∃x (Course(x) ∧ ¬Enrolled(s,x))`** — exact blueprint for SQL `NOT EXISTS`!"),
    ("MSQ (Codd's Equivalence)", "Safe TRC, Safe DRC, and basic Relational Algebra (`σ, π, ∪, −, ×, ρ`) all have the **exact same expressive power** (Codd's Theorem — Relational Completeness!)."),
    ("MCQ (Free vs Bound Variable)", "In `{ t | ∃s ∈ Emp (s.dept = t.dept) }`, `t` is **free** (output tuple!) and `s` is **bound** by `∃` (never appears outside!).")
], [
    "Basic TRC/RA **cannot** compute transitive closure (arbitrary-depth manager chain) or aggregates (`SUM`, `AVG`)!",
    "Test `∃x (P(x) → Q(x))` trap: satisfied trivially by ANY non-`P` object (`False → False = True`!) — almost always a bug!",
    "Safety ensures query output depends ONLY on constants & tuples actually in the DB."
], ["Did I pair `∀` with `→` and `∃` with `∧`?", "Is the query guaranteed finite (safe)?"]),

"dbms-sql": E([
    ("NAT (Live Table Execution)", "`T(x) = {10, 20, NULL, 20}`: `COUNT(*)=4`, `COUNT(x)=3`, `COUNT(DISTINCT x)=2`, `AVG(x)=(10+20+20)/3=16.67` (**ignores NULL completely**!), `SUM(x)=50`!"),
    ("MCQ (`NOT IN` NULL Wipeout)", "`SELECT * FROM A WHERE id NOT IN (SELECT x FROM B)`: if subquery returns **`{1, NULL}`**, `id <> 1 AND id <> NULL` evaluates to `UNKNOWN` for EVERY row → returns **`0` rows**! Fix with **`NOT EXISTS`**!"),
    ("NAT (Self-Join Pairs)", "Employee `E` has `5` rows with distinct salaries: `E1 JOIN E2 ON E1.sal < E2.sal` produces `C(5,2) =` **`10` pairs** (using `<>` produces `5×4 = 20`!)."),
    ("MCQ (`LEFT JOIN` + `WHERE` Trap)", "`LEFT JOIN B ON A.id=B.id WHERE B.col = 5` **kills unmatched NULL rows**, silently turning `LEFT JOIN` into an **`INNER JOIN`**! Move `B.col = 5` inside the `ON` clause!"),
    ("NAT (Second Highest Salary)", "`SELECT MAX(sal) FROM E WHERE sal < (SELECT MAX(sal) FROM E)` safely handles ties AND returns `NULL` if table has 1 distinct salary (unlike naive `OFFSET 1 LIMIT 1`!).")
], [
    "**SQL execution order:** `FROM/JOIN → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT`!",
    "Aliases defined in `SELECT` CANNOT be used in `WHERE` (and usually not `GROUP BY`/`HAVING` in strict SQL!).",
    "`SUM` of an empty set = **`NULL`** (NOT `0`!); `COUNT(*)` of an empty set = **`0`**!"
], ["Did I check for `NULL` inside `NOT IN (...)`?", "Did I check `WHERE` filtering right-side columns after `LEFT JOIN`?"]),

"dbms-integrity": E([
    ("MCQ (4 FK Violation Ops)", "Child FK `Emp.dno → Dept.dno`: **Insert** into Child (reject if missing!), **Update** Child FK (reject if missing!), **Delete** from Parent (CASCADE / SET NULL / RESTRICT!), **Update** Parent PK! Insert into Parent NEVER violates FK!"),
    ("NAT (Recursive `CASCADE` Rows)", "Self-referencing FK `emp(id, mgr_id REFERENCES emp ON DELETE CASCADE)`: tree `1→2→3, 1→4`. Deleting `id=1` cascades and deletes **all `4` rows**!"),
    ("MCQ (`CHECK` + `NULL` Trap)", "`CHECK (age >= 18)`: inserting `age = NULL` gives `UNKNOWN`, and SQL **`CHECK` passes `UNKNOWN`!** (Must add `NOT NULL` explicitly!)."),
    ("MSQ (`PK` vs `UNIQUE` vs `FK`)", "Table has **at most 1 `PRIMARY KEY`** (NOT NULL + unique); **multiple `UNIQUE`** allowed (NULLs permitted!); `FK` can reference either a `PK` OR a `UNIQUE` key!"),
    ("MCQ (`SET NULL` vs `NOT NULL`)", "Defining `ON DELETE SET NULL` on a column marked `NOT NULL` causes deletion of the referenced parent row to **FAIL** with a constraint error!")
], [
    "Mnemonic: `WHERE` rejects `UNKNOWN`, **`CHECK` accepts `UNKNOWN`** (only fails on explicit `FALSE`!).",
    "Deleting from **child** NEVER violates the FK pointing to parent (only deleting from **parent** does!).",
    "Assertions & Triggers handle cross-table constraints when simple `CHECK` isn't enough."
], ["Did I allow `NULL` to sneak past `CHECK`?", "Did I check self-referencing `CASCADE` chains recursively?"]),

"dbms-normal": E([
    ("NAT (Candidate Key Count)", "`R(A,B,C,D)` with `AB→C, C→D, D→A`: `B` is on NO RHS ⇒ `B` MUST be in every CK! Test `AB⁺={A,B,C,D}`, `BC⁺={A,B,C,D}`, `BD⁺={A,B,C,D}` → **`3` CKs**!"),
    ("MCQ (Highest Normal Form)", "Same `R(A,B,C,D)` (`AB, BC, BD` CKs): every attribute is **prime**! So NO partial dep (2NF ✓), NO non-prime transitive dep (3NF ✓!). Check `C→D`: `C` is NOT a superkey → **fails BCNF**! Highest = **`3NF`**!"),
    ("MSQ (Lossless & Dep-Preserving)", "`R(A,B,C)` with `AB→C, C→B` split into `R1(A,C)` and `R2(B,C)`: common `C`, `C⁺={B,C} ⊇ R2` → **lossless ✓**! Yet `AB→C` is lost → **NOT dep-preserving ✗**! (BCNF always lossless, NOT always dep-preserving; 3NF guarantees **both**!)"),
    ("MCQ (Minimal Cover / Armstrong)", "3 steps: (1) split RHS to singletons, (2) drop extraneous LHS attributes (test closure without attr), (3) drop redundant FDs (test if RHS still in LHS⁺ without that FD)!"),
    ("MCQ (Binary Table Auto-BCNF)", "EVERY `2`-attribute relation `R(A, B)` is **AUTOMATICALLY in BCNF** (no nontrivial FD can violate superkey rule!).")
], [
    "Shortcut to find CKs: put attrs **never on RHS** into the mandatory core (`Essential`); test supersets of that core!",
    "Binary lossless join test: `R1 ∩ R2 → R1` **OR** `R1 ∩ R2 → R2` (at least one must be a superkey of its own table!).",
    "Hierarchy: **`BCNF ⊂ 3NF ⊂ 2NF ⊂ 1NF`**! Always remember a table with ALL prime attributes is automatically `3NF` (even if not `BCNF`!)."
], ["Did I list ALL candidate keys (check RHS cycles!)?", "Did I check `'prime attr on RHS'` exemption for 3NF?"]),

"dbms-fileorg": E([
    ("NAT (Unspanned Block Count)", "Block `B=4096 B`, record `R=100 B`, `N=1000` records: `Bfr = ⌊4096/100⌋ = 40` rec/block (`96 B` wasted/block). Blocks `= ⌈1000/40⌉ =` **`25`**!"),
    ("NAT (Spanned vs Unspanned Savings)", "With `B=1000, R=600, N=100`: unspanned `Bfr = 1 → 100` blocks (`40%` wasted!). Spanned `= ⌈100×600/1000⌉ =` **`60`** blocks (saves **`40` blocks**!)."),
    ("NAT (Sorted Block I/Os)", "Binary search on `1,024` ordered data blocks: **`⌈log₂(1024)⌉ + 1`** (or `log₂(1024) = 10`, watch `⌈log₂(b)⌉` convention in prompt!) vs Linear scan avg `512` blocks, worst `1,024` blocks!"),
    ("MCQ (`R > B` Edge Case)", "If a single record `R` is **larger than block size `B`** (e.g., `R=5000, B=4096`), **unspanned organization is IMPOSSIBLE** — you MUST use spanned (or overflow pointers)!"),
    ("NAT (Block Header Overhead)", "If each `4096 B` block reserves a `16 B` header + `8 B` footer: usable `= 4072 B`, `Bfr = ⌊4072/100⌋ = 40` (always subtract overhead FIRST!).")
], [
    "Always **`floor`** for `Bfr` (partial record doesn't fit!) and **`ceil`** for `#blocks` (last partial block still needs a full block!).",
    "Heap (unordered) file: insert `O(1)` (last block), search `O(b)`!",
    "Remember: disk I/O counts **blocks**, NOT records!"
], ["Did I `floor` Bfr and `ceil` #blocks?", "Did I subtract block header overhead first?"]),

"dbms-indexing": E([
    ("NAT (B+ Internal Order `p`)", "Block `B=1024 B`, key `K=12 B`, block ptr `P_b=8 B`, rec ptr `P_r=10 B`. Internal node fits `p·P_b + (p−1)·K ≤ B ⇒ 20p ≤ 1036 ⇒` **`p = 51`**! (NO record ptr `P_r` in internal B+ nodes!)"),
    ("NAT (B+ Leaf Capacity & Leaves)", "Same sizes: Leaf fits `L·(K+P_r) + P_b ≤ B ⇒ 22L ≤ 1016 ⇒ L = 46` entries (`P_b` for sibling link!). Note: **sparse** primary index has `1` entry per **block**; **dense** secondary has `1` entry per **record**!"),
    ("NAT (Multi-level Index Blocks)", "100,000 records, `100` index entries/block: L1 `= ⌈100000/100⌉ = 1000`, L2 `= 10`, L3 `= 1` → total search cost = **`3` index + `1` data = `4` I/Os**!"),
    ("MCQ (B-Tree vs B+ Tree)", "**B-Tree:** data pointers in ALL nodes (faster rare root hit, smaller fan-out, terrible range scan!). **B+ Tree:** ALL data pointers in **linked leaves** (higher fan-out, shallower height, blazing `BETWEEN` range scans!)."),
    ("NAT (Min/Max Keys at Level)", "B+ internal node of order `p=51`: min children = `⌈51/2⌉ = 26` (keys `25`); max children = `51` (keys `50`). Root can have as few as `2` children (`1` key)!")
], [
    "Trap #1: Don't include **`P_r` (record pointer)** inside B+ **internal** node equation!",
    "Trap #2: Don't forget the **`1` sibling block pointer `P_b`** inside B+ **leaf** node equation!",
    "Max `1` primary/clustering index per table (data physically ordered once!); unlimited secondary indexes (always **dense**!)."
], ["Internal B+ = `p·P_b + (p−1)·K ≤ B` (no `P_r`!)?", "Leaf B+ = `L·(K+P_r) + P_b ≤ B` (has sibling `P_b`!)?"]),

"dbms-datatypes": E([
    ("MCQ (NOIR Classification)", "`Pin code / Jersey #` = **Nominal** (labels, don't average!); `Star rating / Likert` = **Ordinal**; `°C / Calendar year` = **Interval** (no true zero — `20°C` is NOT `2×` hotter than `10°C`!); `Weight / Salary / Kelvin` = **Ratio**!"),
    ("MCQ (Valid Aggregate / Test)", "Nominal: `Mode, χ²`; Ordinal: `Median, Spearman, Mann-Whitney`; Interval: `Mean, SD, t-test` (**NO ratios!**); Ratio: **ALL** incl. geometric mean & CV (`σ/μ`)!"),
    ("MCQ (Symmetric vs Asymmetric Binary)", "`Gender` (M/F equally important) = **symmetric** binary (Simple Matching); `Disease` / `Market basket item` (rare 1s!) = **asymmetric** binary (**Jaccard** ignores `0-0` matches!)."),
    ("MCQ (SQL Types)", "`CHAR(10)` fixed-length space-padded; `VARCHAR(10)` variable-length (saves space); `DECIMAL(p, s)` exact base-10 money (`p` total digits, `s` after decimal — never use `FLOAT` for currency!)."),
    ("MCQ (Temperature Scale Shift)", "Converting `0°C → 32°F` proves Celsius/Fahrenheit have arbitrary zeros (`Interval`), whereas `0 K` is absolute zero energy (`Ratio`)!")
], [
    "Ratio test: `'Is X twice as much as Y meaningful?'` — `20 kg = 2 × 10 kg` ✓ (Ratio); `2020 = 2 × 1010` ✗ (Interval!).",
    "In **SQL**, `DECIMAL(5, 2)` holds up to **`999.99`** (NOT `99999.99`!).",
    "Coefficient of Variation (`σ/μ`) is **only meaningful on Ratio scales**."
], ["Did I test whether `0` means 'true absence' (Ratio)?", "Never use `FLOAT` for exact financial decimals!"]),

"dbms-normalization": E([
    ("NAT (Min-Max Custom Range)", "Scale `x=30` from `[10, 50]` to **`[−1, +1]`**: `−1 + ((30−10)/(50−10))×(1−(−1)) = −1 + 0.5×2 =` **`0.00`**!"),
    ("NAT (z-score Distractor — 2024 Q.27)", "Data `{10, 20, 30}` (`μ=20`, pop `σ=√(200/3)≈8.165`, sample `s=10`): `z(30)` pop `= 1.225`, sample `= 1.000`! (Read pop vs sample carefully!)"),
    ("NAT (Decimal Scaling)", "Max `|x| = 985`: smallest `j` with `max/|10^j| < 1` is **`j = 3`** → `985 → 0.985` (for `1000`, need `j = 4 → 0.100` because **strictly `< 1`**!)."),
    ("MSQ (Model Sensitivity)", "**Must scale:** k-NN, SVM, k-Means, PCA, Ridge/Lasso, Neural Nets / GD! **Scale-invariant:** Decision Trees, Random Forest, XGBoost, Naive Bayes!"),
    ("MCQ (Data Leakage Trap)", "ALWAYS `.fit(X_train)` scaler **only on the training fold**, then `.transform(X_val/X_test)` using train `μ, σ` — fitting on full dataset leaks test distribution!")
], [
    "Min-Max to `[0, 1]` crushes inliers together when a single extreme outlier exists — use **z-score** or **RobustScaler (IQR)** instead!",
    "After z-score scaling, mean = **`0`**, variance = **`1`**, and Pearson correlation `r` stays **100% unchanged**!",
    "For `decimal scaling`, `100` needs `j = 3` (`0.1`), NOT `j = 2` (`1.0 ≮ 1`!)."
], ["Did I check custom target range `[new_min, new_max]`?", "Did I fit scaler on TRAIN only?"]),

"dbms-disc-samp-comp": E([
    ("NAT (Equal-Width vs Equal-Depth Bins)", "Sorted `[2, 4, 5, 10, 12, 20]` into `k=2` bins: **Equal-Width** (`w=(20−2)/2=9`) → `[2..11]` (`4` items), `[11..20]` (`2` items); **Equal-Depth** (`3` items each!) → `[2,4,5]` and `[10,12,20]`!"),
    ("MCQ (Sampling Strategy)", "Imbalanced fraud (`0.5%` positive): **Stratified** preserves exact class ratio; **Cluster** picks entire groups (cheaper field survey); **Systematic** picks every `k`-th item (fails on periodic data!)."),
    ("MCQ (Lossless vs Lossy)", "**Lossless:** Huffman, RLE, LZW, arithmetic coding (exact bit-for-bit recovery!). **Lossy:** PCA truncation, Wavelet/DCT (JPEG), k-Means quantization!"),
    ("MCQ (Supervised Discretization)", "Entropy-based binning & ChiMerge use **class label `Y`** (**supervised**); Equal-Width & Equal-Depth ignore labels (**unsupervised**)!"),
    ("NAT (Bin-Smoothing Mean/Median)", "Bin `[2, 4, 15]`: smoothing by mean → `[7, 7, 7]`; by median → `[4, 4, 4]`; by boundaries → `[2, 2, 15]` (closest boundary!).")
], [
    "Equal-Width is distorted badly by outliers (empty middle bins!); Equal-Depth stays balanced yet splits identical values awkwardly.",
    "Wavelet transform (DWT) keeps multi-resolution frequency info; PCA keeps orthogonal max-variance directions.",
    "In **Reservoir Sampling**, each of `n` streaming items lands in a sample of size `k` with exact probability **`k / n`**!"
], ["Did I distinguish equal-WIDTH vs equal-DEPTH?", "Did I check if discretization uses labels (supervised)?"]),

"dbms-dw-schema": E([
    ("MCQ (Fact vs Dimension Attrs)", "**Fact table:** numeric additive measures (`sales_amt, qty`) + **foreign keys** to dimensions (huge rows, narrow cols!). **Dimension table:** descriptive text hierarchies (`city, state, category`, fewer rows, wide!)."),
    ("MCQ (Star vs Snowflake vs Galaxy)", "**Star:** denormalized dimensions (fast joins, redundant text). **Snowflake:** normalized dimensions (less space, extra joins!). **Fact Constellation (Galaxy):** **multiple Fact tables** sharing conformed dimensions!"),
    ("MSQ (OLTP vs OLAP Traits)", "**OLTP:** current data, tiny read/write txns, normalized `3NF/BCNF`, thousands of users. **OLAP:** historical (`5–10 yrs`), complex read-heavy aggregates, denormalized Star/Snowflake, analysts!"),
    ("MCQ (Slowly Changing Dim / Degenerate)", "**SCD Type 1:** overwrite old value; **Type 2:** add new row with `start/end` dates + `is_current` (preserves history!); **Degenerate Dim:** ID stored directly in Fact table (e.g., `invoice_no`) with no dim table!"),
    ("MCQ (Factless Fact Table)", "Event-tracking table (e.g., student attendance: `date_id, student_id, course_id`) with **ZERO numeric measures** — counts occurrences!")
], [
    "Remember: **Star** beats Snowflake for **query speed** (fewer joins); **Snowflake** beats Star for **storage / update consistency**!",
    "Conformed dimensions (shared across Sales & Inventory facts) enable drill-across queries in Galaxy schemas.",
    "Fact-table granularity = lowest level of detail stored (e.g., 1 row per receipt line-item)."
], ["Does the query mention **multiple fact tables** (= Galaxy)?", "Did I distinguish SCD Type 1 (overwrite) vs Type 2 (new version row)?"]),

"dbms-olap": E([
    ("NAT (Hierarchy Cuboid Count)", "3 dimensions with hierarchy levels `L₁=3, L₂=2, L₃=4` (excluding `ALL`): total cuboids `= (L₁+1)(L₂+1)(L₃+1) = 4×3×5 =` **`60`**! (If flat `n` dims, `2ⁿ`!)"),
    ("NAT (CUBE vs Full/Partial ROLLUP)", "For `3` cols `(A,B,C)`: `CUBE(A,B,C)` → **`2³ = 8`** groupings; `ROLLUP(A,B,C)` → **`3+1 = 4`** groupings (`ABC, AB, A, ()`). Partial `A, ROLLUP(B,C)` → **`3`** groupings (`ABC, AB, A` — NO grand total `()`!)!"),
    ("MCQ (Dist / Alg / Holistic)", "**Distributive:** `SUM, COUNT, MIN, MAX` (combine sub-aggregates directly!). **Algebraic:** `AVG, STDDEV` (bounded summary: `(sum, count)`!). **Holistic:** **`MEDIAN, MODE, RANK, DISTINCT COUNT`** (cannot merge bounded summaries — need raw data!)!"),
    ("MCQ (OLAP Operation Naming)", "**Roll-up:** climb up (`city → country`); **Drill-down:** descend (`year → quarter → month`); **Slice:** fix **1** dimension (`year=2026`); **Dice:** range on **2+** dimensions; **Pivot:** rotate axes!"),
    ("NAT (`GROUPING SETS` Count)", "`GROUPING SETS ((A,B), (B), ())` outputs exact **`3`** grouping levels (explicit list — no implicit extras!).")
], [
    "Trap: **Partial `ROLLUP(B,C)`** with fixed `A` drops the grand total `()` — 2026 Q.45 exact style!",
    "Always add **`+1`** for `ALL` on every dimension when counting cuboids with hierarchies: **`∏(Lᵢ + 1)`**!",
    "`AVG` is **Algebraic** (NOT distributive — average of group averages fails on unequal group sizes!)."
], ["Did I add `+1` (for `ALL`) to each hierarchy level count?", "Did I remember `AVG` = Algebraic and `MEDIAN` = Holistic?"]),
}

def dump(code, data):
    path = OUT / f"{code.lower()}.js"
    js = "window.GATE_ATLAS_EXTRA = window.GATE_ATLAS_EXTRA || {}; Object.assign(window.GATE_ATLAS_EXTRA, " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ");\n"
    path.write_text(js, encoding="utf-8")
    print(f"  {code}: {len(data)} topics | {sum(len(v['varExamples']) for v in data.values())} varExamples | {path.stat().st_size/1024:.1f} KB")

assert len(PDSA) == 15 and len(DBMS) == 14
dump("PDSA", PDSA)
dump("DBMS", DBMS)
print("PART 2 DONE: 29 topics!")
