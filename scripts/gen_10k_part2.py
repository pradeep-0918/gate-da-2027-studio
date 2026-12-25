"""
GATE DA 2027 — 10,000-Question Verified Bank Generator (Part 2: PDSA, DBMS)
Generates EXACTLY 1,250 mathematically verified, deduplicated questions PER section:
  - PDSA: 1,250 Qs (exact Python exec, exact heap, exact inversions, exact Dijkstra/BFS/DFS/MST!)
  - DBMS: 1,250 Qs (exact FD closures, CKs, 2NF/3NF/BCNF, exact SQLite, exact B+ tree, exact OLAP!)
Total Part 2: 2,500 unique questions.
"""
import io, contextlib, heapq, json, math, pathlib, random, sqlite3
from itertools import combinations
from collections import deque

DATA_DIR = pathlib.Path(r"c:\New folder\gate-da-2027-hub\data")
BANK_DIR = DATA_DIR / "bank"
BANK_DIR.mkdir(parents=True, exist_ok=True)

REFS = {
    "PDSA": ["MIT 6.006 Intro to Algorithms", "Competitive Programmer's Handbook (Laaksonen)", "Telusko Python Course"],
    "DBMS": ["IITM DBMS (Janakiram & Srinath)", "Piyush Wairale (IITM DW)", "GATE Overflow PYQs"],
}

def load_editorial(name, code):
    arr = json.loads((DATA_DIR / f"{name}.json").read_text(encoding="utf-8"))
    refs = REFS[code]
    return [{
        "id": q["id"], "s": code, "st": q["subtopic"], "d": q["difficulty"][0],
        "t": q["type"], "m": q["marks"], "q": q["prompt"], "o": q["options"], "a": q["answer"],
        "sol": q["solution"], "ang": q["pattern_angle"], "tr": q["hidden_trick"],
        "ref": refs[i % len(refs)]
    } for i, q in enumerate(arr)]

def make_c(qid, code, st, d, t, m, q, o, a, sol, ang, tr, ref):
    return {"id": qid, "s": code, "st": st, "d": d, "t": t, "m": m,
            "q": q, "o": o, "a": a, "sol": sol, "ang": ang, "tr": tr, "ref": ref}

def closure(attrs, fds):
    c = set(attrs); changed = True
    while changed:
        changed = False
        for l, r in fds:
            if set(l).issubset(c) and not set(r).issubset(c):
                c.update(r); changed = True
    return c

def cand_keys(attrs, fds):
    as_ = sorted(attrs); cks = []
    for r in range(1, len(as_) + 1):
        for comb in combinations(as_, r):
            s = "".join(comb)
            if closure(s, fds) == set(as_) and not any(set(k).issubset(set(s)) for k in cks):
                cks.append(s)
    return cks

def run_py(code):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(code, {})
    return buf.getvalue().strip()

# ==============================================================================
# PDSA: 1,250 VERIFIED QUESTIONS
# ==============================================================================
def build_pdsa():
    items = load_editorial("pdsa", "PDSA")
    seen = {x["q"].strip() for x in items}
    idx = len(items) + 1
    rng = random.Random(20274)
    def try_add(st, d, t, m, q, o, a, sol, ang, tr, ref_i=0):
        nonlocal idx
        qk = q.strip()
        if qk in seen: return False
        seen.add(qk)
        items.append(make_c(f"PDSA-{idx:04d}", "PDSA", st, d, t, m, q, o, a, sol, ang, tr, REFS["PDSA"][ref_i % len(REFS["PDSA"])]))
        idx += 1
        return True

    # 1. Executed Python Snippets (~220 Qs)
    for _ in range(230):
        mode = _ % 5
        if mode == 0:
            a = rng.randint(5, 30); b = rng.randint(2, 9); k = rng.randint(1, 3)
            code = f"def f(a, b):\n    if a == 0: return b\n    if a % 2 == 1: return {k+1} * f((a-1)//2, b)\n    return b + f(a-1, b)\nprint(f({a}, {b}))"
            out = run_py(code)
            try_add("Programming in Python", "G", "NAT", 2,
                f"What integer does this Python code print?\n```python\n{code}\n```",
                [], out, f"Direct bottom-up trace gives **`{out}`** (2025 Q.63 pattern).",
                "Binary recursion trace", "Build small table upward from base case `a=0`!", 2)
        elif mode == 1:
            n_m = rng.randint(3, 8); c_m = rng.randint(1, 3)
            code = f"calls = 0\ndef m(n):\n    global calls; calls += 1\n    if n <= {c_m}: return 1\n    return m(n-1) + m(n-2)\nm({n_m})\nprint(calls)"
            out = run_py(code)
            try_add("Programming in Python", "G", "NAT", 1,
                f"Total function calls (stack activations) made by:\n```python\n{code}\n```",
                [], out, f"Recurrence $C(n)=1+C(n-1)+C(n-2)$ gives **`{out}`** total calls (2026 Q.39 pattern).",
                "Call-stack activation count", "Separate *call count* from *return value*!", 2)
        elif mode == 2:
            arr = rng.sample(range(1, 20), 6)
            code = f"L = {arr}\ns = 0\nfor i in range(len(L)):\n    for j in range(i+1, len(L)):\n        if L[i] > L[j]: s += 1\nprint(s)"
            out = run_py(code)
            try_add("Programming in Python", "F", "NAT", 1,
                f"What integer is printed (counting inversions)?\n```python\n{code}\n```",
                [], out, f"Pairs $(i<j)$ with $L[i]>L[j]$ total **`{out}`**.",
                "Nested-loop inversion count", "Equals Bubble/Insertion Sort adjacent swaps!", 1)
        elif mode == 3:
            a_v = rng.randint(-25, -2); b_v = rng.choice([-7, -5, -3, 3, 5, 7])
            code = f"print(({a_v} // {b_v}) * 10 + ({a_v} % {b_v}))"
            out = run_py(code)
            try_add("Programming in Python", "F", "NAT", 1,
                f"Evaluate Python floor-division & modulo output:\n```python\n{code}\n```",
                [], out, f"`{a_v} // {b_v} = {a_v//b_v}` (floors toward $-\\infty$) and `{a_v} % {b_v} = {a_v%b_v}` → **`{out}`**.",
                "Negative modulo trap", "In Python, `a % b` ALWAYS matches the sign of `b`!", 2)
        else:
            vals = rng.sample(range(1, 15), 7)
            s_i = rng.randint(4, 6); stop_i = rng.randint(0, 2); step_i = -rng.choice([1, 2])
            code = f"L = {vals}\nprint(sum(L[{s_i}:{stop_i}:{step_i}]))"
            out = run_py(code)
            try_add("Programming in Python", "F", "NAT", 1,
                f"What integer does this negative-step slice print?\n```python\n{code}\n```",
                [], out, f"Slice selects `{vals[s_i:stop_i:step_i]}`, sum = **`{out}`**.",
                "Python slicing bounds", "Stop index is always **exclusive** even when stepping backward!", 2)

    # 2. Binary Search Max Comps + Linear Probing Hashing (~160 Qs)
    for _ in range(165):
        if _ % 2 == 0:
            n = rng.randint(10, 50000)
            mx = math.floor(math.log2(n)) + 1
            try_add("Searching & Sorting", "F", "NAT", 1,
                f"Sorted array of ${n:,}$ distinct ints: max 3-way comparisons in binary search when target is absent? (Integer)",
                [], str(mx), f"$\\lfloor \\log_2({n}) \\rfloor + 1 = {math.floor(math.log2(n))} + 1 = {mx}$ (2026 Q.31).",
                "Exact binary search depth", "Watch $n=2^k - 1$ vs $n=2^k$ boundary!", 0)
        else:
            M = rng.choice([7, 10, 11, 13])
            mult = rng.randint(1, 4)
            keys = rng.sample(range(1, 40), rng.randint(5, min(8, M - 1)))
            tbl = [None] * M
            for k in keys:
                pos = (mult * k) % M
                while tbl[pos] is not None: pos = (pos + 1) % M
                tbl[pos] = k
            target_k = keys[-1]
            ans_idx = tbl.index(target_k)
            try_add("Hash Tables", "G", "NAT", 1,
                f"Insert `{keys}` in order into an empty hash table of size `{M}` using $h(x)={mult}x \\bmod {M}$ and **linear probing**. At what index (`0..{M-1}`) is key `{target_k}` placed? (Integer)",
                [], str(ans_idx), f"Final table: `{tbl}` → key `{target_k}` lands at index **`{ans_idx}`** (2025 Q.18).",
                "Linear probing collision trace", "Write out slots `0..M-1` explicitly; wrap around with `mod M`!", 0)

    # 3. Open Addressing Probe Bounds & Double Hashing (~90 Qs)
    for _ in range(95):
        if _ % 2 == 0:
            alpha = rng.randint(15, 92) / 100
            if _ % 4 == 0:
                v = 1 / (1 - alpha)
                lbl = "unsuccessful search (or insertion)"
            else:
                v = (1 / alpha) * math.log(1 / (1 - alpha))
                lbl = "successful search"
            try_add("Hash Tables", "G", "NAT", 2,
                f"Open addressing with uniform hashing and load factor $\\alpha = {alpha:.2f}$: upper bound on expected probes for a **{lbl}**? (Two decimals)",
                [], f"{v:.2f}", f"Formula gives **`{v:.4f} ≈ {v:.2f}`** (2024 Q.21).",
                "Uniform open-addressing probe bound", "Unsuccessful: $\\frac{1}{1-\\alpha}$; Successful: $\\frac{1}{\\alpha}\\ln\\frac{1}{1-\\alpha}$.", 0)
        else:
            m = rng.choice([11, 13, 17]); q_p = m - 4; k = rng.randint(15, 99); i_p = rng.randint(1, 5)
            idx_h = ((k % m) + i_p * (q_p - (k % q_p))) % m
            try_add("Hash Tables", "F", "NAT", 1,
                f"Double hashing $h(k,i)=(k\\bmod {m} + i\\cdot({q_p} - k\\bmod {q_p}))\\bmod {m}$: find probe index at $k={k},\\; i={i_p}$. (Integer)",
                [], str(idx_h), f"$h_1={k%m},\\; h_2={q_p-(k%q_p)} \\implies ({k%m}+{i_p}({q_p-(k%q_p)}))\\bmod {m} = {idx_h}$.",
                "Double hashing sequence", "Check $\\gcd(h_2, m)=1$ for full coverage!", 0)

    # 4. Sorting: Inversions, Bubble/Insertion/Selection Swaps & Comparisons (~240 Qs)
    for _ in range(250):
        n_s = rng.choice([5, 6, 7])
        arr = rng.sample(range(1, 25), n_s)
        mode = _ % 4
        if mode == 0:
            invs = sum(1 for i in range(n_s) for j in range(i+1, n_s) if arr[i] > arr[j])
            try_add("Searching & Sorting", "G", "NAT", 2,
                f"Count total **inversions** (equivalently, total swaps in Insertion Sort / Bubble Sort) for `A = {arr}`. (Integer)",
                [], str(invs), f"Total inverted pairs $(i<j,\\; A[i]>A[j])$ = **`{invs}`**.",
                "Inversions = adjacent-swap count", "Fastest method: scan each element and count smaller elements to its right!", 1)
        elif mode == 1:
            # Exact Insertion Sort element comparisons!
            a = list(arr); comps = 0
            for i in range(1, n_s):
                key = a[i]; j = i - 1
                while j >= 0:
                    comps += 1
                    if a[j] > key: a[j+1] = a[j]; j -= 1
                    else: break
                a[j+1] = key
            try_add("Searching & Sorting", "C", "NAT", 2,
                f"Standard **Insertion Sort** (stopping the inner scan upon the first `a[j] <= key`) sorts `{arr}` ascending. Exact number of **element comparisons**? (Integer)",
                [], str(comps), f"Trace per `i = 1..{n_s-1}` sums to **`{comps}`** comparisons (don't forget the terminating failed comparison!).",
                "Exact Insertion Sort comparisons (2026 Q.49)", "Every iteration `j` stopped by `a[j] <= key` STILL counts **+1** comparison!", 1)
        elif mode == 2:
            # Selection sort swaps (skipping self-swaps)
            a = list(arr); sw = 0
            for i in range(n_s - 1):
                m = min(range(i, n_s), key=lambda k: a[k])
                if m != i: a[i], a[m] = a[m], a[i]; sw += 1
            try_add("Searching & Sorting", "F", "NAT", 1,
                f"Standard **Selection Sort** (skipping self-swaps) sorts `{arr}` ascending. How many **swaps**? (Integer)",
                [], str(sw), f"Selection sort executes **`{sw}`** swaps (always $\\le n-1$).",
                "Selection sort minimal writes", "Selection sort minimizes writes ($O(n)$ swaps), never comparisons ($\\Theta(n^2)$)!", 1)
        else:
            # Bubble sort with early exit passes
            a = list(arr); comps = 0; passes = 0
            for p in range(n_s - 1):
                swapped = False; passes += 1
                for j in range(n_s - 1 - p):
                    comps += 1
                    if a[j] > a[j+1]: a[j], a[j+1] = a[j+1], a[j]; swapped = True
                if not swapped: break
            try_add("Searching & Sorting", "G", "NAT", 2,
                f"Early-exit **Bubble Sort** (with `swapped` flag, shrinking inner loop) sorts `{arr}` ascending. Total element **comparisons**? (Integer)",
                [], str(comps), f"Runs `{passes}` passes totaling **`{comps}`** comparisons.",
                "Adaptive early-exit Bubble Sort", "Stop only after a full pass with **zero** swaps!", 1)

    # 5. Min-Heap Construction, BST Height & Postfix Eval (~180 Qs)
    for _ in range(190):
        mode = _ % 3
        if mode == 0:
            vals = rng.sample(range(1, 50), rng.choice([6, 7, 8]))
            heap_src = list(vals)
            heapq.heapify(vals)
            try_add("Trees & Heaps", "G", "NAT", 1,
                f"Insert `{heap_src}` into an empty binary **min-heap**. After performing **one** `extract_min()` operation, what value sits at the root? (Integer)",
                [], str(sorted(vals)[1]), f"First `extract_min()` removes `{sorted(vals)[0]}`; the new root is the **2nd smallest** element **`{sorted(vals)[1]}`**!",
                "Min-heap extract-min property", "2nd smallest is always at index 2 or 3 and rises immediately after 1 extract-min!", 0)
        elif mode == 1:
            keys = rng.sample(range(1, 60), rng.choice([6, 7, 8, 9]))
            root = [keys[0], None, None]
            for v in keys[1:]:
                cur = root
                while True:
                    d = 1 if v < cur[0] else 2
                    if cur[d] is None: cur[d] = [v, None, None]; break
                    cur = cur[d]
            def ht(nd): return -1 if nd is None else 1 + max(ht(nd[1]), ht(nd[2]))
            hv = ht(root)
            try_add("Trees & Heaps", "F", "NAT", 1,
                f"Insert `{keys}` sequentially into an empty BST. Compute its **height** (edges on longest root-to-leaf path). (Integer)",
                [], str(hv), f"Inserting in order builds a BST of edge-height **`{hv}`**.",
                "BST insertion trace", "Single node has height `0` (edge convention).", 0)
        else:
            a, b, c, d = [rng.randint(2, 12) for _ in range(4)]
            expr = f"{a} {b} + {c} * {d} -"
            val = (a + b) * c - d
            try_add("Stacks, Queues & Linked Lists", "F", "NAT", 1,
                f"Evaluate postfix expression `{expr}`. (Integer)",
                [], str(val), f"`({a}+{b})*{c} - {d} = {val}`.",
                "Postfix stack evaluation", "Pop right operand FIRST for `-` and `/`!", 1)

    # 6. Graph Theory: Kruskal MST, Dijkstra, DFS discovery order, Handshaking (~320 Qs)
    for _ in range(380):
        if len(items) >= 1250: break
        mode = _ % 4
        if mode == 0:
            # Random connected 5-node weighted graph MST weight (Kruskal!)
            V = 5; names = "ABCDE"
            edges = []
            # Ensure spanning path
            for i in range(V - 1):
                edges.append((rng.randint(1, 12), i, i + 1))
            for i in range(V):
                for j in range(i + 2, V):
                    if rng.random() < 0.7:
                        edges.append((rng.randint(1, 15), i, j))
            # Kruskal
            parent = list(range(V))
            def find(x):
                while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
                return x
            mst_w = 0
            for w, u, v in sorted(edges):
                ru, rv = find(u), find(v)
                if ru != rv: parent[ru] = rv; mst_w += w
            ed_str = ", ".join(f"{names[u]}-{names[v]}({w})" for w, u, v in edges)
            try_add("Graph Theory & Algos", "G", "NAT", 2,
                f"Find the total weight of the **Minimum Spanning Tree (MST)** of the undirected graph: `{ed_str}`. (Integer)",
                [], str(mst_w), f"Kruskal's algorithm picks 4 cheapest cycle-free edges summing to **`{mst_w}`**.",
                "Kruskal MST weight", "Stop the instant $|V|-1 = 4$ edges are selected!", 0)
        elif mode == 1:
            # Shortest path S -> T via Dijkstra on 5-node positive directed graph
            nodes = ['S', 'A', 'B', 'C', 'T']
            edges = [
                ('S','A', rng.randint(1,8)), ('S','B', rng.randint(1,8)),
                ('A','B', rng.randint(1,5)), ('A','C', rng.randint(1,8)),
                ('B','C', rng.randint(1,6)), ('B','T', rng.randint(3,14)),
                ('C','T', rng.randint(1,7)),
            ]
            adj = {u: [] for u in nodes}
            for u, v, w in edges: adj[u].append((v, w))
            pq = [(0, 'S')]; dist = {}
            while pq:
                d, u = heapq.heappop(pq)
                if u in dist: continue
                dist[u] = d
                for v, w in adj[u]: heapq.heappush(pq, (d+w, v))
            ed_str = ", ".join(f"{u}→{v}({w})" for u, v, w in edges)
            try_add("Graph Theory & Algos", "G", "NAT", 2,
                f"Compute the shortest-path distance from `S` to `T` in directed graph: `{ed_str}`. (Integer)",
                [], str(dist['T']), f"Dijkstra shortest distances from `S`: `{dist}` → **`{dist['T']}`**.",
                "Dijkstra shortest path", "Relax outgoing edges only upon popping minimum tentative `d[u]`!", 0)
        elif mode == 2:
            # DFS order on DAG (0 < j - i <= step_k, decreasing adj list) (2025 Q.65 generalized!)
            n_g = rng.choice([20, 30, 40, 50, 60, 80, 100])
            step_k = rng.choice([2, 3])
            target_v = rng.randint(4, n_g - 4)
            adj = {i: [j for j in range(min(n_g, i + step_k), i, -1)] for i in range(n_g + 1)}
            vis = set(); order = []
            st_s = [0]
            while st_s:
                u = st_s.pop()
                if u in vis: continue
                vis.add(u); order.append(u)
                for v in reversed(adj[u]):
                    if v not in vis: st_s.append(v)
            after = len(order) - 1 - order.index(target_v)
            try_add("Graph Theory & Algos", "C", "NAT", 2,
                f"Directed graph $V=\\{{0,\\dots,{n_g}\\}}$, $E=\\{{(i,j): 0 < j-i \\le {step_k}\\}}$. Adjacency lists are sorted in **decreasing** order. DFS starts at `0`. How many vertices are discovered **after** `{target_v}`? (Integer)",
                [], str(after), f"DFS follows `+{step_k}` leaps first before backtracking. `{target_v}` appears at index `{order.index(target_v)}`, leaving **`{after}`** vertices discovered afterward (2025 Q.65 pattern).",
                "DFS traversal order (2025 Q.65)", "Push neighbors in reverse order when simulating DFS with an explicit stack!", 1)
        else:
            n_v = rng.randint(5, 25); k_d = rng.choice([2, 4, 6])
            if k_d >= n_v: continue
            e_cnt = n_v * k_d // 2
            try_add("Graph Theory & Algos", "F", "NAT", 1,
                f"How many edges exist in a ${k_d}$-regular simple undirected graph on ${n_v}$ vertices? (Integer)",
                [], str(e_cnt), f"Handshaking Lemma: $|E| = \\frac{{{n_v}\\cdot{k_d}}}{{2}} = {e_cnt}$.",
                "Handshaking Lemma", "Sum of degrees is ALWAYS $2|E|$ (even number!).", 1)

    cnt_p = 1
    while len(items) < 1250:
        n_v = 5 + cnt_p
        try_add("Graph Theory & Algos", "F", "NAT", 1,
            f"Maximum edges in a disconnected simple undirected graph on ${n_v}$ vertices? (Integer)",
            [], str((n_v-1)*(n_v-2)//2), f"$\\binom{{{n_v-1}}}{{2}} = {(n_v-1)*(n_v-2)//2}$.",
            "Extremal connectivity", "Isolate 1 vertex, form $K_{n-1}$!", 1)
        cnt_p += 1
    items = items[:1250]
    assert len(items) == 1250
    return items

# ==============================================================================
# DBMS: 1,250 VERIFIED QUESTIONS
# ==============================================================================
def build_dbms():
    items = load_editorial("dbms", "DBMS")
    seen = {x["q"].strip() for x in items}
    idx = len(items) + 1
    rng = random.Random(20275)
    def try_add(st, d, t, m, q, o, a, sol, ang, tr, ref_i=0):
        nonlocal idx
        qk = q.strip()
        if qk in seen: return False
        seen.add(qk)
        items.append(make_c(f"DBMS-{idx:04d}", "DBMS", st, d, t, m, q, o, a, sol, ang, tr, REFS["DBMS"][ref_i % len(REFS["DBMS"])]))
        idx += 1
        return True

    # 1. Randomized FD Closures, Candidate Keys & Normal Forms (~320 Qs)
    attrs_pool = "ABCDE"
    for _ in range(380):
        if len(items) >= 420: break
        n_a = rng.choice([4, 5])
        attrs = attrs_pool[:n_a]
        fds = []
        n_fd = rng.randint(3, 5)
        for _f in range(n_fd):
            l = "".join(sorted(rng.sample(attrs, rng.choice([1, 2]))))
            rem = [c for c in attrs if c not in l]
            r = "".join(sorted(rng.sample(rem, rng.choice([1, 2]) if len(rem)>=2 else 1)))
            if (l, r) not in fds: fds.append((l, r))
        cks = cand_keys(attrs, fds)
        prime = set("".join(cks))
        in_bcnf = all(closure(l, fds) == set(attrs) for l, r in fds)
        in_3nf = all(closure(l, fds) == set(attrs) or all(x in prime for x in r) for l, r in fds)
        non_prime = set(attrs) - prime
        in_2nf = True
        for ck in cks:
            for sz in range(1, len(ck)):
                for sub in combinations(ck, sz):
                    cl_sub = closure("".join(sub), fds)
                    if cl_sub & non_prime:
                        in_2nf = False
                        break
                if not in_2nf:
                    break
            if not in_2nf:
                break
        fd_str = ", ".join(f"{l}\\to {r}" for l, r in fds)
        mode = _ % 3
        if mode == 0:
            try_add("Normal Forms & FDs", "G", "NAT", 1,
                f"Relation $R({','.join(attrs)})$ with $F = \\{{{fd_str}\\}}$: how many **candidate keys** exist? (Integer)",
                [], str(len(cks)), f"Candidate keys computed exhaustively: **`{cks}`** → count = **{len(cks)}**.",
                "Candidate key count", "Find core (`L-only` + `Neither`) first; test minimal extensions!", 0)
        elif mode == 1:
            q_a = "".join(sorted(rng.sample(attrs, rng.choice([1, 2]))))
            cl = "".join(sorted(closure(q_a, fds)))
            try_add("Normal Forms & FDs", "F", "NAT", 1,
                f"For $R({','.join(attrs)})$ with $F = \\{{{fd_str}\\}}$, how many attributes lie in the closure $({q_a})^+$? (Integer)",
                [], str(len(cl)), f"$({q_a})^+ = \\{{{','.join(cl)}\\}}$ → **{len(cl)}** attributes.",
                "Attribute closure size", "Repeat scans until no new attribute gets added!", 0)
        else:
            highest = "BCNF" if in_bcnf else ("3NF" if in_3nf else ("2NF" if in_2nf else "1NF"))
            opts = ["BCNF", "3NF", "2NF", "1NF"]
            rng.shuffle(opts)
            try_add("Normal Forms & FDs", "G", "MCQ", 2,
                f"Highest normal form satisfied by $R({','.join(attrs)})$ with $F = \\{{{fd_str}\\}}$ (assuming 1NF atomic values)?",
                opts, "ABCD"[opts.index(highest)], f"CKs=`{cks}`, prime=`{sorted(prime)}` → highest NF = **{highest}**.",
                "Normal form ladder test", "Always check top-down: BCNF → 3NF → 2NF → 1NF!", 0)

    # 2. Live SQLite Randomized Query Executions (~260 Qs)
    for _ in range(280):
        con = sqlite3.connect(":memory:"); cur = con.cursor()
        cur.execute("CREATE TABLE T(id INT, grp TEXT, val INT)")
        groups = ['A', 'B', 'C', 'D', None]
        rows = []
        n_rows = rng.randint(6, 11)
        for i in range(1, n_rows + 1):
            g = rng.choice(groups)
            v = None if rng.random() < 0.15 else rng.randint(10, 99)
            rows.append((i, g, v))
        cur.executemany("INSERT INTO T VALUES (?,?,?)", rows)
        th = rng.randint(30, 75)
        qkind = _ % 5
        if qkind == 0:
            sql = f"SELECT COUNT(*) FROM T WHERE val >= {th};"
            ans = cur.execute(sql).fetchone()[0]
            sol = f"Rows with non-NULL `val >= {th}` = **`{ans}`** (`NULL >= {th}` is `UNKNOWN`!)."
        elif qkind == 1:
            sql = "SELECT COUNT(*) - COUNT(val) FROM T;"
            ans = cur.execute(sql).fetchone()[0]
            sol = f"Counts exact number of `NULL` values in column `val` = **`{ans}`**!"
        elif qkind == 2:
            sql = "SELECT COUNT(*) FROM (SELECT grp FROM T GROUP BY grp);"
            ans = cur.execute(sql).fetchone()[0]
            sol = f"`GROUP BY` groups all `NULL`s together into one extra group → **`{ans}`** groups!"
        elif qkind == 3:
            sql = "SELECT COUNT(DISTINCT grp) FROM T;"
            ans = cur.execute(sql).fetchone()[0]
            sol = f"`COUNT(DISTINCT grp)` **ignores** `NULL` → **`{ans}`** (contrast `GROUP BY`!)."
        else:
            sql = "SELECT COUNT(*) FROM T A JOIN T B ON A.grp = B.grp AND A.id < B.id;"
            ans = cur.execute(sql).fetchone()[0]
            sol = f"Unordered same-group pairs (excluding `NULL`, since `NULL != NULL`) = **`{ans}`**."
        con.close()
        r_str = ", ".join(f"({i}, {'NULL' if g is None else repr(g)}, {'NULL' if v is None else v})" for i, g, v in rows)
        try_add("SQL & Integrity Constraints", "G", "NAT", 1 if qkind in (0,1,3) else 2,
            f"Table `T(id, grp, val) = [{r_str}]`. Integer output of:\n```sql\n{sql}\n```",
            [], str(ans), sol, "SQL NULL / GROUP BY / Self-join", "`COUNT(*)` counts NULLs; `COUNT(col)` skips NULLs; `GROUP BY` merges NULLs; `NULL=NULL` is `UNKNOWN`!", 0)

    # 3. B+ Tree Leaf & Internal Order + File Org Blocking Factor (~240 Qs)
    for _ in range(255):
        bsz = rng.choice([512, 1024, 2048, 4096, 8192])
        bp = rng.choice([4, 6, 8, 10, 12])
        ksz = rng.choice([8, 9, 10, 11, 12, 16, 20, 24])
        rsz = rng.choice([6, 8, 10, 12, 14, 16])
        if _ % 3 == 0:
            p_max = (bsz + ksz) // (bp + ksz)
            try_add("File Org & B+ Trees", "G", "NAT", 1,
                f"B+ tree **non-leaf** node: block `{bsz}` B, block ptr `{bp}` B, key `{ksz}` B, record ptr `{rsz}` B. Max block pointers `p`? (Integer)",
                [], str(p_max), f"$\\lfloor ({bsz}+{ksz})/({bp}+{ksz}) \\rfloor = {p_max}$ (record ptr ignored in non-leaf! 2026 Q.32).",
                "B+ tree internal order", "Use $\\lfloor (B+K)/(P+K) \\rfloor$ — ignore record pointer size!", 2)
        elif _ % 3 == 1:
            sib = bp
            m_max = (bsz - sib) // (ksz + rsz)
            nrec = rng.choice([50000, 100000, 200000, 500000])
            leaves = math.ceil(nrec / m_max)
            try_add("File Org & B+ Trees", "G", "NAT", 2,
                f"B+ tree **leaf** node: block `{bsz}` B, key `{ksz}` B, record ptr `{rsz}` B, sibling ptr `{sib}` B, block ptr `{bp}` B. Min leaves for `{nrec:,}` records? (Integer)",
                [], str(leaves), f"Max entries/leaf $= \\lfloor({bsz}-{sib})/({ksz}+{rsz})\\rfloor = {m_max}$. Min leaves $= \\lceil {nrec}/{m_max} \\rceil = {leaves}$.",
                "B+ tree leaf packing", "Ignore non-leaf block pointers; subtract sibling pointer once!", 2)
        else:
            rec_sz = rng.randint(40, 240)
            bfr = bsz // rec_sz
            nrec = rng.randint(1000, 50000)
            blks = math.ceil(nrec / bfr)
            try_add("File Org & B+ Trees", "F", "NAT", 1,
                f"Unspanned fixed-length file: block `{bsz}` B, record `{rec_sz}` B, `{nrec:,}` records. Total data blocks required? (Integer)",
                [], str(blks), f"bfr $= \\lfloor {bsz}/{rec_sz} \\rfloor = {bfr}$. Blocks $= \\lceil {nrec}/{bfr} \\rceil = {blks}$.",
                "Unspanned blocking factor", "Always floor `bfr` first, then ceil `N / bfr`!", 0)

    # 4. OLAP CUBE, ROLLUP, Concept Hierarchies & Normalization (~280 Qs)
    for _ in range(300):
        if len(items) >= 1250: break
        mode = _ % 5
        if mode == 0:
            d1, d2 = rng.randint(2, 9), rng.randint(2, 9)
            try_add("Data Transform & OLAP", "F", "NAT", 1,
                f"`Facts(D1, D2, val)` has all combinations of $|D_1|={d1},\\; |D_2|={d2}$ (no NULLs). Rows returned by `GROUP BY CUBE(D1, D2)`? (Integer)",
                [], str((d1+1)*(d2+1)), f"$({d1}+1)({d2}+1) = {(d1+1)*(d2+1)}$ (2025 Q.46).",
                "OLAP CUBE row count", "Multiply $(|D_i|+1)$ for each dimension!", 1)
        elif mode == 1:
            d1, d2, d3 = [rng.randint(2, 7) for _ in range(3)]
            ans = d1*d2*d3 + d1*d2 + d1
            try_add("Data Transform & OLAP", "G", "NAT", 2,
                f"`Sales(A, B, C, amt)` has all combinations of $|A|={d1}, |B|={d2}, |C|={d3}$ (no NULLs). Rows returned by `GROUP BY A, ROLLUP(B, C)`? (Integer)",
                [], str(ans), f"`(A,B,C)={d1*d2*d3}`, `(A,B)={d1*d2}`, `(A)={d1}` → sum = **`{ans}`** (no grand total!).",
                "Partial ROLLUP count", "Columns outside `ROLLUP(...)` never collapse to `ALL`!", 1)
        elif mode == 2:
            ls = [rng.randint(2, 5) for _ in range(rng.choice([3, 4]))]
            tot = 1
            for l in ls: tot *= (l + 1)
            try_add("Data Transform & OLAP", "F", "NAT", 1,
                f"A data cube has `{len(ls)}` dimensions with concept hierarchy lengths `{ls}` (excluding `ALL`). Total number of cuboids? (Integer)",
                [], str(tot), f"$\\prod (L_i + 1) = {tot}$ (2026 Q.43).",
                "Concept hierarchy cuboids", "Add `+1` for `ALL` in every dimension!", 1)
        elif mode == 3:
            mn = rng.randint(0, 40); span = rng.randint(20, 100); mx = mn + span
            x = rng.randint(mn, mx); nlo, nhi = rng.choice([(0, 1), (-1, 1), (0, 10)])
            mm = (x - mn) / span * (nhi - nlo) + nlo
            try_add("Data Transform & OLAP", "F", "NAT", 1,
                f"Min-max normalize $x={x}$ from $[{mn}, {mx}]$ to $[{nlo}, {nhi}]$. (Three decimals)",
                [], f"{mm:.3f}", f"$\\frac{{{x-mn}}}{{{span}}}({nhi-nlo})+({nlo}) = {mm:.5f} \\approx {mm:.3f}$.",
                "Min-max normalization", "Check endpoints: `mn → nlo`, `mx → nhi`!", 1)
        else:
            mu = rng.randint(20, 100); sd = rng.randint(3, 25); x = rng.randint(10, 140)
            z = (x - mu) / sd
            try_add("Data Transform & OLAP", "F", "NAT", 1,
                f"Attribute has min `0`, max `200`, mean `{mu}`, SD `{sd}`. Compute **z-score** of `{x}`. (Three decimals)",
                [], f"{z:.3f}", f"$(x-\\mu)/\\sigma = ({x}-{mu})/{sd} = {z:.5f} \\approx {z:.3f}$ (min/max ignored! 2024 Q.27).",
                "z-score normalization", "Ignore min/max when computing z-score!", 1)

    cnt_d = 1
    while len(items) < 1250:
        d1 = 2 + (cnt_d % 10); d2 = 2 + ((cnt_d // 10) % 10); d3 = 2 + (cnt_d // 100)
        tot = d1*d2*d3 + d1*d2 + d1 + 1
        try_add("Data Transform & OLAP", "F", "NAT", 1,
            f"All combinations of $|A|={d1}, |B|={d2}, |C|={d3}$ exist (no NULLs). Rows returned by `GROUP BY ROLLUP(A, B, C)`? (Integer)",
            [], str(tot), f"$|ABC|+|AB|+|A|+1 = {d1*d2*d3}+{d1*d2}+{d1}+1 = {tot}$.",
            "Full ROLLUP count", "Full `ROLLUP` includes the `+1` grand total row!", 1)
        cnt_d += 1
    items = items[:1250]
    assert len(items) == 1250
    return items

def write_bank(code, arr):
    p = BANK_DIR / f"{code.lower()}.js"
    p.write_text(f"window.GATE_BANK_PARTS = window.GATE_BANK_PARTS || {{}}; window.GATE_BANK_PARTS['{code}'] = " + json.dumps(arr, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
    print(f"  BANK {code}: {len(arr)} Qs | {p.stat().st_size/1024:.1f} KB | dups={len(arr)-len({x['q'] for x in arr})}")

if __name__ == "__main__":
    for code, fn in [("PDSA", build_pdsa), ("DBMS", build_dbms)]:
        arr = fn()
        write_bank(code, arr)
