# PDSA — Programming, Data Structures and Algorithms
> **Historical GATE DA Weightage (2024–2026):** 18.8% (20M → 14M → 14M)

Consistent #2 section combining Python semantics traps, step-by-step recursion/stack traces, sorting comparisons & swaps, binary heaps, and graph traversal/shortest-path theorems.

---

## 1. Python Traps: Mutability, Closures, Scoping & Recursion
**Tags:** `Python` · `Recursion` · `High-Yield`  |  **Linked Practice Subtopic:** `Programming in Python`

### Core Theory & Formulas
- **Mutable Default Arguments (2026 Q.16):** Evaluated **once** at `def` time, shared across all calls omitting that argument.
- **Shallow Copy vs Aliasing:** `[[1,2]]*3` duplicates **references**; `a.copy()` copies only the outer container.
- **Closures (2026 Q.50):** Each outer call creates an **independent** closure cell; loop lambdas bind `i` **late** (by reference) unless captured via `i=i`.
- **Numeric/Bool Quirks:** `True == 1` (same dict hash!), `-7 // 3 == -3` (floor toward $-\infty$), `a % b` takes sign of `b`, `and`/`or` return the deciding operand.
- **In-Place Methods:** `list.sort()`, `append()`, `extend()` return `None`.

### Worked Examples
- **Example 1 (2026 Q.39):** `mystery(n)` calling `mystery(n-1)+mystery(n-2)` with base `n<=0` makes $C(4)=15$ total stack activations ($C(n)=1+C(n-1)+C(n-2)$).
- **Example 2 (2026 Q.58):** Recursive adjacent-swap pass called `n` times executes exact **inversion count** swaps (on `[5,3,4,1,2]` → `8` swaps).
- **Example 3 (2025 Q.47):** Simultaneous tuple assignment `A, B, C = A-B, B-C, C-A` evaluates ALL RHS expressions before rebinding any variable.

### All Exam Angles (How IITs Twist This)
- **Exact stdout trace:** Trace mutable lists on paper as boxes + arrows (never copy-paste values mentally!).
- **Total calls vs return value:** Notice `mystery(4)` returns `8` but makes **`15`** calls — read what is asked!
- **`return` inside `finally`:** Overrides any pending `return` from `try`/`except`.

### Hidden Techniques & Speed Shortcuts
- **Bottom-up Recursion Table:** For `f(15, 10)` (2025 Q.63), list only visited arguments ascending (`0,1,3,7,15`) and fill values upward — zero lost frames!

### Look-Alike Terms Decoder
| Term A | Term B | Exact Difference / Trap |
| :--- | :--- | :--- |
| `A.append(B)` | `A.extend(B)` | `append` adds `B` as 1 nested item; `extend` unpacks `B` element-by-element (both return `None`) |
| `is` (identity) | `==` (equality) | `is` compares memory address; `==` compares value |
| Shallow copy (`a.copy()`) | Deep copy (`copy.deepcopy(a)`) | Shallow shares nested mutable objects; deep clones recursively |

---

## 2. Stacks, Queues, Linked Lists, Trees, Binary Heaps & Hashing
**Tags:** `Heaps Overdue` · `Trees` · `Hashing`  |  **Linked Practice Subtopic:** `Trees & Heaps`

### Core Theory & Formulas
- **Catalan Number $C_n = \frac{1}{n+1}\binom{2n}{n}$** (`1, 2, 5, 14, 42`): counts stack-sortable permutations, distinct BSTs on $n$ keys, full binary trees with $n$ internal nodes.
- **Binary Tree Extremes (height $H$, root at $0$):** $H+1 \le N \le 2^{H+1}-1$; $H \le I \le 2^H-1$; $L \le I+1$ (equality ONLY for full binary trees!).
- **Reconstruction:** General binary tree needs **Inorder + (Pre or Post)**. **Full** binary tree (0 or 2 children) ALSO works with **Pre + Post** (2024 Q.28). **BST** works with **Pre alone** (or Post alone).
- **1-Indexed Binary Min-Heap ($n$ elements):** Leaves occupy $\lfloor n/2\rfloor+1\dots n$; max sits at a leaf; 2nd smallest at idx $2$ or $3$ (3rd smallest can be at $2,3,4,5,6,$ or $7$!). `build_min_heap` = $\Theta(n)$; $n$ inserts = $\Theta(n\log n)$; delete-max = $\Theta(n)$.
- **Hashing ($\alpha = n/m$):** Chaining: unsucc $1+\alpha$, succ $1+\alpha/2$. Open addressing (uniform): unsucc/insert $\le \frac{1}{1-\alpha}$, succ $\le \frac{1}{\alpha}\ln\frac{1}{1-\alpha}$.

### Worked Examples
- **Example 1 (2025 Q.18):** Table size 10, `h(x)=3x mod 10`, linear probing wraps around with `+1 mod 10` — maintain an explicit slot table `0..9`.
- **Example 2 (2024 Q.32):** Deque sequence — draw `front → [...] ← back` after every single operation!
- **Example 3 (2025 Q.27):** Binary search on a **sorted linked list** takes $\Theta(n)$ (NO random access!), NOT $O(\log n)$.

### All Exam Angles (How IITs Twist This)
- **Position invariant MSQs:** '3rd smallest in min-heap MUST be in `[4..7]`' → FALSE (`[_,1,2,3,...]`).
- **Tombstone deletion:** Removing a key in open addressing requires `DELETED` sentinel, not `EMPTY`.
- **BST global invariant:** Going right at `20` forbids any value $\le 20$ anywhere deeper in that branch.

### Hidden Techniques & Speed Shortcuts
- **Two Extremes Test:** Verify every binary-tree inequality on (a) a skewed chain, and (b) a perfect binary tree!

### Look-Alike Terms Decoder
| Term A | Term B | Exact Difference / Trap |
| :--- | :--- | :--- |
| Primary clustering | Secondary clustering | Linear probing causes primary; Quadratic fixes primary but keeps secondary; Double hashing fixes both |
| Full (strict) binary tree | Complete binary tree | Full: every node has 0 or 2 children; Complete: every level filled left-to-right (array-backed heap!) |
| `build_heap` ($\Theta(n)$) | $n$ sequential inserts ($\Theta(n\log n)$) | Bottom-up sift-down beats top-down sift-up because most nodes sit near leaves! |

---

## 3. Searching, Sorting, Graphs, Traversals & Shortest Paths
**Tags:** `Sorting` · `Dijkstra/BF` · `DFS/DAG`  |  **Linked Practice Subtopic:** `Graph Theory & Algos`

### Core Theory & Formulas
- **Binary Search:** $F(n) = 1 + F(\lfloor n/2\rfloor) = \lfloor\log_2 n\rfloor + 1$ 3-way comparisons (e.g., $n=1000\to 10$, $n=2047\to 11$, $n=2048\to 12$).
- **Sorting Summary:**
  - **Stable (I-M-B):** Insertion ($O(n)$ best, $O(n^2)$ worst, swaps = **inversions**!), Merge ($\Theta(n\log n)$, $O(n)$ aux), Bubble (early-exit $O(n)$ best).
  - **Unstable (S-Q-H):** Selection ($\Theta(n^2)$ comps always, **$O(n)$ swaps**!), Quick (expected $O(n\log n)$, sorted/all-equal worst $\Theta(n^2)$ for 2-way Lomuto!), Heap ($O(n\log n)$ worst, in-place).
- **DFS & DAGs:** Undirected DFS has **tree & back** edges only. Directed has tree, back, forward, cross. **Cycle $\iff$ back edge.** Reverse of DFS finish times = topological sort.
- **Shortest Paths & MST:** Non-neg edges: Dijkstra $O((V+E)\log V)$. Negative edges (SSSP): Bellman–Ford $O(VE)$. APSP: Floyd–Warshall $\Theta(V^3)$. MST: Kruskal/Prim (distinct weights ⇒ unique MST, NOT shortest-path tree!).

### Worked Examples
- **Example 1 (2025 Q.65):** Directed graph `0 < j - i ≤ 2` with decreasing adjacency lists: DFS jumps `+2` to hit all even vertices `0,2,4,...,100` before backtracking to odds → **75** vertices after `50`!
- **Example 2 (2026 Q.49):** On `[1,2,3,5,4]`, unoptimized BS does `10` comps; Insertion Sort does **`5`** comps (comparing `4` with `5` AND `4` with `3` to stop!).
- **Example 3 (2026 Q.40):** Reachable from `v` in `G` $\iff$ can reach `v` in `G^R` (Kosaraju SCC theorem!).

### All Exam Angles (How IITs Twist This)
- **Negative-edge Dijkstra trap:** Closed-set Dijkstra finalizes a node too early when a negative edge arrives later.
- **Weight-shift trap:** Scaling all weights by $c>0$ preserves shortest paths; *adding* $+c$ penalizes high-hop paths!
- **Insertion sort swap-count reverse:** Given exact swaps, count inversions involving unknown `x`.

### Hidden Techniques & Speed Shortcuts
- **Adjacent-Swap Law:** Bubble Sort and Insertion Sort swaps **ALWAYS** equal the exact inversion count $\#\{(i,j): i<j,\; A[i]>A[j]\}$!

### Look-Alike Terms Decoder
| Term A | Term B | Exact Difference / Trap |
| :--- | :--- | :--- |
| MST (Prim/Kruskal) | Shortest-Path Tree (Dijkstra) | MST minimizes *sum of all edges*; SPT minimizes *root-to-each-node distance* |
| Zero-weight edge | Negative-weight edge | Dijkstra handles **zero** weights cleanly; only **strictly negative** weights break it! |
| `O(n log n)` Merge Sort | `O(n log n)` expected Quicksort | Merge guarantees worst-case & stability; Quick is in-place & cache-friendly |

---
