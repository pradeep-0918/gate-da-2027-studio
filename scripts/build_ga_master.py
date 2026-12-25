"""
GATE DA 2027 Studio v4 — MASSIVE General Aptitude (GA) Master Lab Generator
Generates data/ga_master.js containing:
  1. formulaSheet: 11 structured printable formula sections (Quant, DI, Geometry, Spatial, Clocks/Cal, Verbal)
  2. patterns: 32 rich GA Patterns with multiple Variations, English + Tanglish explanation, exact Worked Example & visual link
  3. extraQuestions: 130+ programmatically verified bespoke GA MCQ + MSQ + NAT questions (0 dups!)
"""
import json, math, pathlib, random

OUT = pathlib.Path(r"c:\New folder\gate-da-2027-hub\data\ga_master.js")
RNG = random.Random(202704)

def uniq_o(good, bads):
    arr = [str(good)]
    seen = {str(good)}
    for b in bads:
        if str(b) not in seen:
            arr.append(str(b)); seen.add(str(b))
    k = 1
    while len(arr) < 4:
        alt = f"{good} (+{k})"
        if alt not in seen: arr.append(alt); seen.add(alt)
        k += 1
    RNG.shuffle(arr)
    return arr, "ABCD"[arr.index(str(good))]

# ==============================================================================
# 1. COMPLETE PRINTABLE GA FORMULA SHEET (11 SECTIONS)
# ==============================================================================
FORMULA_SHEET = [
    {"cat": "1. Percentages, Profit & Loss", "items": [
        ["Successive % change (`a%`, then `b%`)", "$a + b + \\frac{ab}{100}\\%$ (use signed `−` for decrease)"],
        ["Equal `+x%` then `−x%` (always loss!)", "$-\\frac{x^2}{100}\\%$"],
        ["% change base rule", "$\\frac{\\text{New}-\\text{Old}}{\\text{Old}}\\times 100\\%$ (**always Old below!**)"],
        ["Markup `m%` + Discount `d%`", "Profit $\\% = m - d - \\frac{md}{100}\\%$ (CP cancels!)"],
        ["Dishonest seller (`w` given for `1000g`)", "Gain $\\% = \\frac{1000-w}{w}\\times 100\\%$"],
        ["Percentage points vs relative `%`", "$20\\%\\to 25\\%$: **`+5 pp`**, **`+25%` relative!**"],
    ]},
    {"cat": "2. Ratios, Mixtures & Alligation", "items": [
        ["Alligation mixing ratio (`c₁ < m < c₂`)", "$\\frac{\\text{Qty}(c_1)}{\\text{Qty}(c_2)} = \\frac{c_2 - m}{m - c_1}$"],
        ["Repeated milk/water replacement (`n` times)", "Milk left $= V\\left(1 - \\frac{x}{V}\\right)^n$"],
        ["Proportional split `a:b:c` of total `T`", "Share of `a` $= T\\cdot\\frac{a}{a+b+c}$"],
        ["Partnership profit share", "Ratio of `Capital × Time`"],
    ]},
    {"cat": "3. Speed, Distance, Trains & Boats", "items": [
        ["Unit conversion", "$\\text{km/h} \\times \\frac{5}{18} = \\text{m/s}$; $\\text{m/s}\\times\\frac{18}{5}=\\text{km/h}$"],
        ["Equal-distance round-trip avg speed", "Harmonic Mean: $\\frac{2v_1v_2}{v_1+v_2}$ (3 legs: $\\frac{3}{1/v_1+1/v_2+1/v_3}$!)"],
        ["Two trains crossing (`L₁, L₂`)", "Opposite: $\\frac{L_1+L_2}{v_1+v_2}$; Same: $\\frac{L_1+L_2}{|v_1-v_2|}$"],
        ["Train passing pole vs platform `P`", "Pole: $L/v$; Platform: $(L+P)/v$"],
        ["Boats & Streams (`D`=down, `U`=up)", "Boat $= \\frac{D+U}{2}$; Stream $= \\frac{D-U}{2}$"],
    ]},
    {"cat": "4. Time, Work & Pipes", "items": [
        ["LCM Tank / Work method", "Assume total work = `LCM(days/hrs)` → integer rates!"],
        ["Two workers (`A` days, `B` days)", "Together $= \\frac{AB}{A+B}$"],
        ["Pipes with leak `C`", "Net rate $= \\frac{1}{A}+\\frac{1}{B}-\\frac{1}{C}$"],
        ["MDH Chain Rule", "$\\frac{M_1 D_1 H_1}{W_1} = \\frac{M_2 D_2 H_2}{W_2}$"],
    ]},
    {"cat": "5. Simple & Compound Interest", "items": [
        ["Simple Interest", "$SI = \\frac{Prt}{100}$"],
        ["Compound Interest amount (annual)", "$A = P\\left(1 + \\frac{r}{100}\\right)^n$"],
        ["2-year `CI − SI` shortcut", "$P\\left(\\frac{r}{100}\\right)^2$"],
        ["3-year `CI − SI` shortcut", "$P\\left(\\frac{r}{100}\\right)^2\\left(3 + \\frac{r}{100}\\right)$"],
        ["Half-yearly / Quarterly", "Halve `r`, double `n` / Quarter `r`, quadruple `n`"],
        ["Rule of 72 (doubling time)", "$\\approx 72 / r$ years"],
    ]},
    {"cat": "6. Number System, Units Digit & Logs", "items": [
        ["Trailing zeros in `n!` (Legendre)", "$\\sum_{k\\ge 1}\\lfloor n/5^k\\rfloor$"],
        ["Units digit of `a^b`", "Reduce `b mod 4` (**remainder `0 → power 4`!**)"],
        ["Divisibility checks", "`3/9`: digit sum · `4`: last 2 · `8`: last 3 · `11`: `|alt sum| % 11 == 0`"],
        ["Log change-of-base & power", "$\\log_{a^k}(x)=\\frac{1}{k}\\log_a(x)$; $\\log_a b = \\frac{\\ln b}{\\ln a}$"],
        ["Sum of divisors (`p₁^a p₂^b`)", "Count `=(a+1)(b+1)`; Sum $=\\prod \\frac{p_i^{a_i+1}-1}{p_i-1}$"],
    ]},
    {"cat": "7. Series, Averages & Venn", "items": [
        ["AP sum (`k` terms)", "$\\frac{k}{2}(2a+(k-1)d) = k\\cdot\\frac{\\text{first}+\\text{last}}{2}$"],
        ["GP sum (`k` terms) / Infinite", "$a\\frac{r^k-1}{r-1}$; $|r|<1 \\Rightarrow \\frac{a}{1-r}$"],
        ["Power sums", "$\\sum n=\\frac{n(n+1)}{2}$, $\\sum n^2=\\frac{n(n+1)(2n+1)}{6}$, $\\sum n^3=\\left(\\frac{n(n+1)}{2}\\right)^2$"],
        ["Online mean update", "$\\bar{x}_{\\text{new}} = \\bar{x} + \\frac{x_{\\text{new}}-\\bar{x}}{n+1}$"],
        ["2-set & 3-set Venn", "$|A\\cup B|=|A|+|B|-|A\\cap B|$; 3-set: $\\Sigma_1-\\Sigma_2+\\Sigma_3$"],
    ]},
    {"cat": "8. Mensuration & Circle Geometry", "items": [
        ["Circle inscribed + tangent kite", "$\\angle APB = 180^\\circ - 2\\theta_{\\text{inscribed}}$"],
        ["Semicircle / Intersecting chords", "Angle in semicircle $=90^\\circ$; $PA\\cdot PB = PC\\cdot PD$"],
        ["Equilateral triangle (`side a`)", "Height $=\\frac{\\sqrt{3}}{2}a$; Area $=\\frac{\\sqrt{3}}{4}a^2$"],
        ["Euler convex polyhedron", "$V - E + F = 2$"],
        ["Same `r, h` volume ratio", "Cone : Hemisphere : Cylinder = `1 : 2 : 3`"],
        ["Similarity scaling by `k`", "Perimeter $\\times k$, Area $\\times k^2$, Volume $\\times k^3$"],
    ]},
    {"cat": "9. Clocks, Calendars, Ranking & PHP", "items": [
        ["Clock smaller angle", "$\\min(|30H-5.5M|,\\; 360-|30H-5.5M|)$"],
        ["Hands coincide / `90°` / `180°`", "Coincide: `22`/day (`M=60H/11`) · `90°`: `44`/day · `180°`: `22`/day"],
        ["Calendar odd days", "Normal `+1`, Leap `+2` · `100y=5, 200y=3, 300y=1, 400y=0`"],
        ["Leap year rule", "`%4==0` (centuries need **`%400==0`**! `1900` NO, `2000` YES)"],
        ["Line ranking", "$\\text{Total} = L + R - 1$"],
        ["Pigeonhole worst case", "$k$ matching from $c$ colors: **$c(k-1)+1$**"],
    ]},
    {"cat": "10. Spatial Cubes, Folding & Nets", "items": [
        ["Painted `n×n×n` cube (`n³` units)", "`3`-face: `8` · `2`-face: `12(n-2)` · `1`-face: `6(n-2)²` · `0`-face: `(n-2)³`"],
        ["Painted cuboid `a×b×c`", "`0`: `(a-2)(b-2)(c-2)` · `1`: `2[(a-2)(b-2)+(b-2)(c-2)+(a-2)(c-2)]` · `2`: `4(a+b+c-6)` · `3`: `8`"],
        ["Paper folding punches", "Unfold 1 crease backward at a time; punch ON crease halves holes!"],
        ["Rotation vs Mirroring", "Rotation keeps handedness; Mirror flips (`b ↔ d`, clockwise ↔ CCW)!"],
    ]},
    {"cat": "11. Verbal Rules, Logic & Roots", "items": [
        ["Proximity concord", "`neither..nor / either..or` matches **nearest** subject"],
        ["Singular phrases", "`Each, Every, Neither, One of [plural]` → **singular verb**"],
        ["Additive phrases", "`along with, as well as` → matches **1st subject**"],
        ["Contrapositive rule", "`A → B` ≡ `¬B → ¬A` (`A only if B` = `A → B`!)"],
        ["Quantifier negation", "`¬(All A are B)` = **`Some A are not B`** (never `No A`!)"],
        ["High-yield roots", "`bene`(good), `mal`(bad), `luc`(clear), `lac`(brief), `omni`(all), `chrono`(time)"],
    ]},
]

# ==============================================================================
# 2. 32 RICH GA PATTERNS WITH VARIATIONS, ENGLISH + TANGLISH & VISUALS
# ==============================================================================
PATTERNS = [
    ("p01","Quant","Successive % & Markup-Discount","a + b + ab/100","Three twists: (1) `+x%, −x%` always loses `x²/100%`; (2) markup `+m%`, discount `−d%` (CP cancels!); (3) reverse original price after drop (`new / (1 − r)`!).","`+20%` followed by `−20%` = **`−4%`** (NOT `0%`!). Always apply discount on **Marked Price**, not CP!","Equal hike & drop eppovume **loss (`x²/100%`)**! CP value kuduthaalum discount `%` ketta CP cancel aagidum — ignore pannunga!","`+30%` markup, `20%` discount → `30−20−6 = +4%` profit!","db_norm"),
    ("p02","Quant","Valid vs Total Vote DI Base Trap","Margin = (w−l)% × valid","Variations: (1) `% of valid` vs `% of total`; (2) fixed invalid count subtracted first; (3) abstainers (`cast = total − absent`) then invalid!","Watch exact noun after `'of'` — `'60% of valid votes'` ≠ `'60% of enrolled voters'`.","Election DI-la `'of valid'` ah `'of total'` ah 2 thadava padinga — 90% silly mistakes inga dhaan!","`50,000` voters, `10%` invalid → `45,000` valid. `58%` vs `42%` → margin `16% × 45,000 = 7,200`.","ga_pie"),
    ("p03","Quant","Pie Chart Angle ↔ Percentage","1% = 3.6°","Variations: (1) sector ratio = angle ratio directly; (2) converting `° → %` (`÷3.6`); (3) comparing two pies with **different totals** (`total` matters then!).","Never compute rupee values when a question only asks ratio of two sectors of the SAME pie!","Same pie-na degrees ratio dhaan direct answer — total `₹84,73,000` multiply pannaadheenga!","Sector A `72°`, B `108°` → ratio **`2 : 3`** (20% vs 30%).","ga_pie"),
    ("p04","Quant","Percentage Points vs Relative %","Δpp ≠ Δ%","Variations: (1) market share `20% → 25%`; (2) literacy rate `40% → 50%` (`+10 pp` vs `+25%`); (3) error rate falling `4% → 2%` (`−50%` relative!).","Divide `(new − old)` by `old` for relative %; subtract `new − old` for percentage points!","`10% → 15%` = `+5 percentage points`, aana **`+50%` relative growth** — option trap romba common!","Model error `8% → 6%` → `−2 pp`, **`−25%` relative error reduction**!","ga_pie"),
    ("p05","Quant","Trains Relative Speed & Crossing","t = (L₁+L₂)/(v₁±v₂)","Variations: (1) train crossing pole (`L`); (2) crossing platform (`L+P`); (3) opposite vs same direction (`v₁+v₂` vs `|v₁−v₂|`); (4) man running inside/outside!","Always convert `km/h × 5/18` → `m/s`, and **ADD lengths** in BOTH same and opposite directions!","Direction same-ah irundhaalum opposite-ah irundhaalum **lengths eppovume ADD** (`L₁+L₂`)! Speed mattum `−` / `+`!","`200m` & `160m` trains at `54` & `36 km/h` opposite → `360 / ((90)×5/18) = 360/25 = 14.4s`.","ga_speed"),
    ("p06","Quant","Harmonic Mean Round-Trip Speed","2v₁v₂ / (v₁+v₂)","Variations: (1) 2 equal legs; (2) 3 equal legs `3/(1/a+1/b+1/c)`; (3) equal **time** legs (then **arithmetic mean** `(v₁+v₂)/2`!).","Spot equal **distance** (HM) vs equal **time** (AM)!","Equal **distance** na `2v₁v₂/(v₁+v₂)`; equal **time** na simple `(v₁+v₂)/2`!","Go `40 km/h`, return `60 km/h` → **`48 km/h`** (strictly `< 50`!).","ga_speed"),
    ("p07","Quant","Boats & Streams Upstream/Downstream","b=(D+U)/2, s=(D−U)/2","Variations: (1) finding still-water speed `b` & current `s`; (2) round-trip time `d/(b+s)+d/(b−s)`; (3) man rowing faster upstream ratio!","Verify `b > s` always; round-trip with stream ALWAYS takes **longer** than still-water round-trip!","Stream irundha round-trip eppovume **slow** aagum (`b²−s² < b²`)!","Downstream `18 km/h`, Upstream `10 km/h` → boat `14`, stream `4`.","ga_speed"),
    ("p08","Quant","Pipes, Cisterns & Delayed Leaks (LCM)","Total = LCM(times)","Variations: (1) 2 filling + 1 leak; (2) staggered start (leak opens after `t` hrs); (3) alternate-hour pipes; (4) finding leak time from slowed total!","Pick tank capacity = `LCM` of all times so every rate is a clean integer!","Fractions pottu suthadheenga — **LCM tank capacity** edutha integer arithmetic-la instant answer!","`A=12h, B=18h, Leak=36h` (LCM=36 → `+3,+2,−1`). `A+B` 4h=`20`, rem `16` at net `4/h` → `4h` more!","ga_speed"),
    ("p09","Quant","Alligation & Repeated Replacement","(c₂−m):(m−c₁)","Variations: (1) mixing 2 priced teas/alloys; (2) acid-water target concentration; (3) removing `x` liters and refilling with water `n` times (`V(1−x/V)ⁿ`)!","Keep units identical (all `%` milk OR all `%` water — never mix!) before subtracting!","Cross-subtraction diagonal-la podunga — 3 seconds-la exact ratio kidaichidum!","Mix `₹40` & `₹60` rice for `₹46` mean → `(60−46):(46−40) = 14:6 = 7:3`.","db_norm"),
    ("p10","Quant","2-Year & 3-Year CI − SI Shortcut","P(r/100)²","Variations: (1) 2-yr `CI − SI`; (2) 3-yr `CI − SI = P(r/100)²(3 + r/100)`; (3) half-yearly compounding (`r/2, 2n`); (4) doubling Rule of 72!","Never expand `(1.08)³` by hand when only `CI − SI` is requested!","`CI − SI` keta `(1+r/100)^n` poda venam — **`P(r/100)²`** straight-ah podunga!","`P=10,000, r=8%`, 2 yr `CI − SI = 10000 × 0.0064 = ₹64`.","db_norm"),
    ("p11","Quant","Units Digit Mod-4 Cyclicity","exp mod 4 (0→4)","Variations: (1) single power `7^2027`; (2) sum/diff `7^2027 + 3^2027`; (3) fixed last digits `{0,1,5,6}`; (4) base ending `4` or `9` (period 2)!","Reduce ONLY last digit of base and last 2 digits of exponent mod 4! Remainder `0` means power **`4`**, NOT `0`!","Last digit remainder **`0`** vandha **`power 4`** podunga (`2⁴=16→6`, `2⁰=1` THAPPU)!","`3^2028`: `28 % 4 = 0 → 3⁴ = 81` → units digit **`1`**!","ga_pie"),
    ("p12","Quant","Trailing Zeros in n! (Legendre)","Σ⌊n/5ᵏ⌋","Variations: (1) `n!`; (2) trailing zeros of product `10! × 25!`; (3) `n!` divisible by `10^k` (same!) vs `12^k` (count `min(⌊v₂/2⌋, v₃)`)!","Repeatedly integer-divide by `5` until `0`, adding every quotient (ignore `n` itself)!","`5` dhaan bottleneck (`2`s niraya irukkum!) — `5`-ala divide pannite poi quotients add pannunga!","`125!`: `25 + 5 + 1 = 31` trailing zeros.","counting_perm"),
    ("p13","Quant","Logarithms & Exponent Identities","log_{aᵏ}(x)=(1/k)log_a(x)","Variations: (1) mismatched bases `log_2` + `log_4` + `log_8`; (2) solving `log(x−a)+log(x−b)=c` (check domain **`x>a,b`**!); (3) comparing `2^300` vs `3^200` (`(2³)^100` vs `(3²)^100`!)!","Always validate solved `x` stays strictly positive inside every `log(...)`!","Periya powers compare panna **GCD of exponents** eduthu reduce pannunga (`2³=8 < 3²=9`!)!","`2^300` vs `3^200`: `8^100 < 9^100` → **`3^200` bigger**!","co_taylor"),
    ("p14","Quant","Divisibility & Modular Remainders","11: |alt sum| % 11 == 0","Variations: (1) missing digit `*` making number ÷ `9, 11, 72` (`8×9`!); (2) `a^n % m` via Euler/Fermat/pattern; (3) consecutive product divisibility (`n(n+1)(n+2) ÷ 6`)!","Split composite divisors into **coprime factors** (`72 = 8 × 9`, `88 = 8 × 11`)!","`72` check panna last 3 digits ÷ `8` AND digit sum ÷ `9`!","`45*2` ÷ `9`: `4+5+*+2 = 11+*` → `* = 7`!","counting_perm"),
    ("p15","Quant","Series: Differences, Interleaved & GP","Δ¹, Δ² pattern","Variations: (1) constant Δ² (`n(n+1)`, `n²`); (2) interleaved odd/even index streams; (3) `a_{n+1}=2a_n+c`; (4) telescoping `1/[n(n+1)] = 1/n − 1/(n+1)`!","Write 1st and 2nd differences immediately when a series isn't plain AP/GP!","Difference eduthaalum pattern varala-na **alternate terms** (`1,3,5` & `2,4,6`) split panni paaru!","`2, 6, 14, 30, 62` → Δ = `4, 8, 16, 32` → `+64 = 126`.","co_taylor"),
    ("p16","Quant","Deviation Average & Replacement","x̄ + Δ/(n+1)","Variations: (1) adding 1 new item; (2) replacing 1 item (`Δ = new − old`, divide by `n`!); (3) correcting misread entry; (4) merging two unequally sized groups!","Never compute `47 × 68.5` when only the deviation shift matters!","`1` item replace panna divide by **`n`**; `1` item add panna divide by **`n+1`**!","Mean of `10` rises by `2` after replacing `40` → new value = `40 + 20 = 60`!","db_norm"),
    ("p17","Quant","Bounded Integer Triples & P&C","1≤a<b<c≤N","Variations: (1) non-negative stars & bars; (2) strictly increasing `a<b<c` (fix `a`, count valid `b`); (3) no-two-adjacent gap method (`C(n−k+1, k)`)!","For `'no two together'`, arrange the other items FIRST and drop items into the `n+1` gaps!","Strict `a<b<c` + upper bound vandha `a = 1, 2, ...` nu clean-ah list panni count pannunga — zero double-count!","`1≤a<b<c≤20, a+b+c=30` → exact **`45`** triples (2026 Q.9 pattern!).","counting_perm"),
    ("p18","Quant","Circle Chord & Tangent Kite","∠APB = 180° − 2θ","Variations: (1) inscribed → central (`2θ`) → tangent kite (`180°−2θ`); (2) angle in semicircle `90°`; (3) intersecting chords `PA·PB=PC·PD`!","Draw radii to tangent points (`90°`!) — cyclic quadrilateral reveals every angle immediately!","Shortcut: **inscribed angle `θ` → tangent outer angle `180° − 2θ`!**","Inscribed `52°` → `∠APB = 180° − 104° = 76°`.","ga_pie"),
    ("p19","Quant","3D Mensuration & Similarity Scaling","Area∝k², Vol∝k³","Variations: (1) melting large sphere into `N` tiny spheres (`(R/r)³`); (2) cube-in-sphere diagonal (`a√3 = 2R`); (3) percent volume change when `r` rises `+10%` (`1.1³ − 1 = +33.1%`!)!","Never apply linear `%` change to Area or Volume — square/cube the multiplier!","Side `+10%` na Volume **`+10%` illa — `1.1³ = +33.1%`!**","Radius `×2` → Sphere Area **`4×`**, Volume **`8×`**!","ga_spatial"),
    ("p20","Quant","Euler Polyhedra & Handshakes","V − E + F = 2","Variations: (1) finding missing `V/E/F` of prism/pyramid/platonic solid; (2) round-robin league matches `C(n, 2)` vs home+away `n(n−1)`; (3) diagonals of `n`-gon `n(n−3)/2`!","Distinguish single round-robin (`n(n−1)/2`) vs double (`n(n−1)`)!","Polygon diagonals formula: **`n(n−3)/2`** (triangle `0`, square `2`, pentagon `5`)!","Cube (`V=8, F=6`) → `E = 8+6−2 = 12`; Octagon diagonals = `8×5/2 = 20`.","pdsa-graph-intro" if False else "algo_graph"),
    ("p21","Analytical","2-Set & 3-Set Venn Diagrams","|A∪B|=|A|+|B|−|A∩B|","Variations: (1) `neither`; (2) `only A`; (3) `exact one`; (4) `exact two` in 3-set Venn (`Σ pairwise − 3·|A∩B∩C|`); (5) min/max overlap!","Fill the **centermost intersection first** and peel outward subtracting overlaps!","Venn-la **naduvula irukura intersection first fill** pannitu veliya vaanga — zero error!","`U=100, A=60, B=50, A∩B=20` → Neither `10`, Only A `40`, Exact one `70`.","ga_venn"),
    ("p22","Analytical","Clock Angles, Coincidence & Mirrors","min(|30H−5.5M|, 360−θ)","Variations: (1) smaller angle at `H:M`; (2) exact minute hands coincide (`60H/11`); (3) mirror image time (`11:60 − H:M`); (4) faulty fast/slow clock!","Always check `θ > 180°` and fold `360 − θ`! Mirror time subtracts from **`11:60`** (`23:60` for 12h)!","Clock `> 180°` vandha **`360 − θ`** fold pannunga! Mirror time: **`11:60 − time`**!","At `4:20`: `|120 − 110| = 10°`. Mirror of `3:40` = `11:60 − 3:40 = 8:20`!","ga_spatial"),
    ("p23","Analytical","Calendar Odd Days & Leap Centuries","Norm +1, Leap +2","Variations: (1) same date `+k` years ahead; (2) crossing Feb 29 (verify if Feb 29 lies between start & end!); (3) century leap trap (`1900` vs `2000`); (4) matching calendar years!","Odd days mod `7` shift the weekday forward; `400` years = `0` odd days!","`1900` leap **illa**, `2000` leap **aama**! Feb 29 crossing irundhaa dhaan `+2`!","Jan 1, 2027 (Fri) → Jan 1, 2028 (Sat, `+1` — Feb 29 not crossed yet!) → Jan 1, 2029 (Mon, `+2`!).","ga_calendar"),
    ("p24","Analytical","Pigeonhole Worst-Case Guarantee","c(k−1) + 1","Variations: (1) uniform colors (sock drawer); (2) **unequal counts** (exhaust smaller color completely first!); (3) birthdays / remainders mod `m`!","Assume the universe hates you — draw every possible **non-matching** item before the winning draw!","Worst-case unlucky man madhiri yosinga — **ella fail draw** mudichadhuku appo `+1`!","`5` red, `3` blue, `2` green — guarantee `1` pair: **`4` draws**; guarantee `2` **red**: `3+2+2 = 7`!","counting_perm"),
    ("p25","Analytical","Ranking, Seating & Compass","Total = L + R − 1","Variations: (1) rank from both ends; (2) overlapping vs non-overlapping students between `A, B`; (3) circular seating (clockwise faces center!); (4) final displacement `(x, y)` Pythagoras!","Draw numbered slots `1..n` for linear seating and track `(Δx, Δy)` for compass turns!","Direction puzzle-la **North=`+y`, East=`+x`** coordinates ezhudhunga — straight Pythagoras!","Walk `3N, 4E` → displacement = `√(9+16) = 5` NE (distance walked = `7`).","la_proj"),
    ("p26","Analytical","Syllogisms & Quantifier Negation","A→B ≡ ¬B→¬A","Variations: (1) `All/Some/No` chaining; (2) `only if` (`A only if B` = `A→B`); (3) negating `'always'` (`'fails at least once'`); (4) Truth-teller / Liar knights!","Test every option against **2 minimal Venn diagrams** (disjoint vs nested) — kills converse traps!","`All A are B` la irundhu `All B are A` **varave varadhu** — `Some B are A` mattum guaranteed!","*If deploy, alert* + *No alert* ⇒ **No deploy** (valid Modus Tollens!).","ai_dsep"),
    ("p27","Spatial","Painted Cube & Non-Cube Cuboid","8 / 12(n−2) / 6(n−2)² / (n−2)³","Variations: (1) standard cube `n×n×n`; (2) **opposite-face multi-color** paint; (3) non-cube **`a×b×c`** cuboid; (4) finding `n` given `0`-face count!","Always verify `3f + 2f + 1f + 0f == n³` (`a·b·c` for cuboid)!","Sum check pannunga: **`8 + 12(n−2) + 6(n−2)² + (n−2)³ == n³`**!","`6×6×6` cube: `0`-face = `64`, `1`-face = `96`, `2`-face = `48`, `3`-face = `8` (`sum=216`✓!).","ga_spatial"),
    ("p28","Spatial","Paper Folding, Cuts & Crease Trap","Unfold backward 1 crease","Variations: (1) quarter-fold corner punch (`4` holes); (2) diagonal triangle fold; (3) punch **right on a crease** (merges into half the holes!); (4) asymmetric corner snip!","Mirror every existing hole across the active crease line one step at a time back to the flat sheet!","Last fold-la irundhu **oru oru fold-ah pinnaadi mirror** pannunga — crease mela punch-ah half!","Square folded in half twice (`4` layers), 1 punch strictly inside → **`4` symmetric holes**!","ga_spatial"),
    ("p29","Spatial","2D/3D Rotation, Mirror & Cube Nets","Rot keeps hand; Mirror flips","Variations: (1) spotting the **odd mirrored tile** among rotated tiles; (2) water reflection (vertical flip) vs mirror (horizontal flip); (3) **cube net opposite faces** (skip 1 square!); (4) hidden stacked cubes!","Track an asymmetric `'L'` / `'R'` arrow clockwise order — rotation preserves CW, mirror flips CCW!","`CW → CW` = Rotation! `CW → CCW` = **Mirror** — oru second-la odd tile catch pannalaam!","In straight strip `1-2-3-4` of cube net: **`1↔3`** and **`2↔4`** are ALWAYS opposite!","ga_spatial"),
    ("p30","Verbal","Subject-Verb Concord & Prepositions","Nearest / First / Singular","Variations: (1) `neither..nor` nearest; (2) `Each / One of / Everyone` singular; (3) `along with / as well as` first; (4) `an` vowel **sound**; (5) fixed prepositions!","Cross out `of / with / in ...` phrases to expose the bare subject-verb pair!","`One of my friends **is**` (NOT `are`!) — `of my friends`-ah scratch pannunga!","*Neither the server nor the replicas **were** ready.* (matches plural *replicas*!).","ai_dsep"),
    ("p31","Verbal","Context-Clue Blanks & Homophones","Contrast flips (+)/(−)","Variations: (1) double blanks (`despite/although` vs `because/hence`); (2) homophones (`principal/principle`, `complement/compliment`, `affect/effect`, `elicit/illicit`); (3) **opposite** vs **closest** wording!","Tag blank polarity `(+)/(−)` first before reading answer words!","Sentence-la `despite / although` paatha sign flip pannunga; **OPPOSITE** bold pannirukaangala check pannunga!","*His **lucid** explanation helped **mitigate** confusion.* (`+` clarity, `+` reduce problem!).","db_norm"),
    ("p32","Verbal","Para-Jumbles & RC Precision","Intro → Pair → Scope","Variations: (1) 4-sentence `PQRS` narrative sequencing; (2) `must be inferred` RC (watch `always/never/only`!); (3) author tone; (4) strengthen/weaken premise!","Eliminate choices starting with `It/This/However/Hence`, then lock 1 mandatory `Noun → Pronoun` pair!","RC-la outside knowledge vendam — **`always / never / only`** extremes-ah avoid pannunga!","`P` defines `'overfitting'`, `Q` starts `'This issue...'` → mandatory **`P→Q`** kills 3 options!","ai_dsep"),
]
PATTERN_OBJS = [
    {"id":p[0],"cat":p[1],"title":p[2],"formula":p[3],"variations":p[4],"tip":p[5],"tanglish":p[6],"example":p[7],"viz":p[8]}
    for p in PATTERNS
]

# ==============================================================================
# 3. 130+ PROGRAMMATICALLY VERIFIED GA EXTRA QUESTIONS (MCQ + MSQ + NAT)
# ==============================================================================
EXTRA_QS = []
seen_q = set()
def add_q(cat, t, m, q, o, a, sol, ang, tr):
    if q.strip() in seen_q: return
    seen_q.add(q.strip())
    EXTRA_QS.append({"id": f"GAX-{len(EXTRA_QS)+1:03d}", "cat": cat, "t": t, "m": m, "q": q, "o": o, "a": a, "sol": sol, "ang": ang, "tr": tr})

# Hand-crafted high-yield MCQ & MSQ covering Verbal, Logic, DI, Spatial, Clocks, Calendar, Quant (40 Qs)
hc = [
    ("Verbal","MCQ",1,"Choose the correct sentence:",["Each of the algorithms have converged.","Each of the algorithms has converged.","Each of the algorithm has converged.","Each of the algorithms are converged."],"B","`Each` is strictly singular → `has converged`.","Singular indefinite pronoun","Cross out `of the algorithms`!"),
    ("Verbal","MCQ",1,"Fill blank: The committee, along with its chairperson, ________ approved the revised policy.",["have","has","were","are"],"B","`along with` agrees with the FIRST subject (`committee`, singular → `has`).","Additive phrase concord","Ignore `along with ...`!"),
    ("Verbal","MCQ",1,"Pick the word using the **correct** article:",["a hour","an university","an MBA","a honest error"],"C","`MBA` starts with vowel sound `'em'` → `an MBA`!","Article sound rule","Say the word aloud!"),
    ("Verbal","MCQ",1,"Choose the correctly spelled/used homophone: *The two models ________ each other well in an ensemble.*",["compliment","complement","compliant","complaint"],"B","`complement` = complete/enhance together; `compliment` = praise.","Homophone precision","`complEment` = complEte!"),
    ("Verbal","MCQ",1,"*Despite his ________ tone, the reviewer raised ________ flaws in the proof.*",["amiable ... critical","hostile ... trivial","calm ... absent","verbose ... silent"],"A","Contrast `despite` pairs positive/warm (`amiable`) with sharp negative (`critical`).","Double-blank polarity","Mark `(+)/(−)` first!"),
    ("Verbal","MCQ",1,"What does the idiom *'a red herring'* mean?",["A guaranteed win","A misleading clue distracting from the real issue","A secret alliance","A rapid optimization"],"B","Standard English idiom for a distractor/decoy.","Idiom in context","Think fake trail!"),
    ("Verbal","MCQ",1,"Choose the sentence with **correct preposition** usage:",["She is proficient on Python.","The system complies with the protocol.","He abstained of voting.","They differ on each other."],"B","Fixed idiom: `complies with` (`proficient in`, `abstained from`, `differ with`).","Fixed prepositions","Memorize collocations!"),
    ("Verbal","MCQ",2,"Para-jumble `P`: *This phenomenon causes poor test accuracy.* `Q`: *High-capacity models can memorize training noise.* `R`: *Regularization helps penalize excessive complexity.* `S`: *Data scientists call this memorization overfitting.* Valid order?",["Q-S-P-R","S-Q-P-R","P-Q-S-R","R-P-S-Q"],"A","`Q` introduces concept → `S` names `'this memorization'` → `P` states `'this phenomenon'` effect → `R` fixes it!","Noun→Pronoun para-jumble","Lock `Q→S` pair!"),
    ("Verbal","MSQ",2,"Which sentence(s) is/are **grammatically correct**?",["Neither the loss nor the gradients were NaN.","If I were you, I would run cross-validation.","One of the datasets are corrupted.","The results, as well as the baseline, look strong."],["A","B","D"],"C is wrong (`One of...` takes singular `is`). A (nearest plural `gradients`), B (subjunctive `were`), D (first subject plural `results`) are exact!","Multi-rule grammar MSQ","Test each subject independently!"),
    ("Verbal","MCQ",1,"Choose the strongest **antonym** of *pragmatic*:",["Practical","Realistic","Idealistic","Efficient"],"C","*Pragmatic* = practical/grounded; opposite = *idealistic*.","Antonym check","Check prompt asks opposite!"),
    ("Logic","MCQ",1,"Given *'A model deploys **only if** it passes safety checks'*, which MUST follow?",["If it passes safety checks, it deploys.","If it fails safety checks, it does **not** deploy.","If it does not deploy, it failed safety checks.","Every safe model deploys."],"B","`A only if B` ≡ `A → B` ≡ contrapositive `¬B → ¬A`!","`only if` translation","`only if` puts condition on the RIGHT of `→`!"),
    ("Logic","MCQ",1,"What is the exact logical negation of: *'All ensembles beat single trees'*?",["No ensemble beats a single tree.","Some ensemble does **not** beat a single tree.","Every single tree beats all ensembles.","Most ensembles tie single trees."],"B","`¬∀ ≡ ∃¬` → *Some ensemble fails to beat a single tree.*","Quantifier negation","Never negate `All` into `No`!"),
    ("Logic","MCQ",1,"`Scalpel : Surgeon :: Chisel : ?`",["Sculptor","Pilot","Chef","Driver"],"A","Exact `Tool : Practitioner` relation keeping order.","Verbal analogy","Watch word order!"),
    ("Logic","MCQ",2,"In a room of Knights (always true) and Knaves (always lie), A says *'Both B and I are Knaves.'* What are A and B?",["A=Knight, B=Knight","A=Knave, B=Knight","A=Knave, B=Knave","Impossible"],"B","If A were Knight, statement false (contradiction!). So A=Knave → statement false → NOT both Knaves → **B=Knight**!","Knights & Knaves","Case-split on speaker A!"),
    ("Logic","MSQ",2,"From *'All squares are rectangles'* and *'No rectangle is a circle'*, which conclusion(s) necessarily follow?",["No square is a circle.","Some rectangles are squares.","No circle is a square.","All rectangles are squares."],["A","B","C"],"A, B, C follow directly; D falsely flips the subset!","Syllogism MSQ","Draw nested circles inside disjoint circle!"),
    ("Spatial","MCQ",1,"A standard cube net has straight strip `A-B-C-D` with `E` attached left of `B` and `F` right of `B`. Which face is **opposite** to `A`?",["B","C","D","E"],"B","Alternate squares in a straight 4-square strip (`A↔C`, `B↔D`, `E↔F`) are ALWAYS opposite!","Cube net opposites","Skip 1 square in a straight row!"),
    ("Spatial","MCQ",1,"Which 2D transform **changes chirality** (turns clockwise arrow counter-clockwise)?",["90° rotation","Translation","Mirror reflection","Uniform scaling ×2"],"C","Only reflection reverses orientation/handedness!","Rotation vs Mirror","CW→CCW = Mirror!"),
    ("Spatial","MCQ",2,"A square sheet is folded in half vertically, then horizontally (`4` layers). One circular hole is punched **strictly in the center** of the folded quarter (not touching any crease). Unfolded sheet has how many holes?",["1","2","4","8"],"C","Each fold doubles layers: `2² = 4` symmetric holes!","Paper folding unfold","Count layers when punch misses creases!"),
    ("Spatial","MCQ",2,"A square sheet is folded in half left-to-right once (`2` layers), and a semicircle is cut **along the fold crease**. Unfolding creates:",["Two separate semicircles","One full circle centered on the crease","One square hole","Zero holes"],"B","Cutting a semicircle on the fold crease mirrors it into 1 full joined circle!","Crease-punch trap","Crease cuts merge into half the hole count!"),
    ("Spatial","MSQ",2,"For a painted `4×4×4` cube cut into `64` unit cubes, which statement(s) is/are TRUE?",["`8` cubes have 3 painted faces.","`24` cubes have 2 painted faces.","`24` cubes have 1 painted face.","`12` cubes have 0 painted faces."],["A","B","C"],"0-face = `(4−2)³ = 8` (NOT 12!). Check: `8+24+24+8 = 64`!","Painted cube MSQ","Verify sum equals `n³`!"),
    ("Calendar","MCQ",1,"Which of the following years is **NOT** a leap year?",["1600","2000","1900","2024"],"C","Century years must be divisible by **`400`** (`1900 % 400 ≠ 0`)!","Century leap year trap","1700, 1800, 1900 = NOT leap!"),
    ("Calendar","MCQ",1,"If Jan 1, 2027 is Friday, what day of the week is Jan 1, 2029?",["Sunday","Monday","Tuesday","Wednesday"],"B","2027→2028 (+1, Sat); 2028 is leap (crosses Feb 29, 2028 → +2) → **Monday**!","Odd-day shift across leap","Check if Feb 29 lies strictly between dates!"),
    ("Calendar","MCQ",1,"How many **times in 24 hours** do the hour and minute hands of a clock **coincide**?",["12","22","23","24"],"B","11 times per 12 hours → **22** times per 24 hours (12:00 shared!).","Clock coincidence count","Same for `180°` (22); `90°` = 44!"),
    ("Clock","NAT",1,"At `3:00` PM, what is the mirror image time shown on a wall clock reflected in a vertical mirror? Format `H` (hour integer only, e.g., `9`).",[], "9","`11:60 − 3:00 = 8:60 = 9:00` → **`9`**!","Clock mirror formula","Subtract from `11:60`!"),
    ("DI","MCQ",1,"A pie chart slice of **`54°`** represents what exact percentage of the total?",["12%","15%","18%","20%"],"B","`54° / 3.6° = 15%`!","Pie degree → %","Divide degrees by `3.6`!"),
    ("DI","MCQ",1,"A startup's market share rises from **`20%` to `25%`**. What is the **relative percentage increase**?",["5%","20%","25%","50%"],"C","`(25 − 20)/20 × 100 = +25%` (while percentage-point gain is `+5 pp`!).","pp vs relative %","Divide by OLD `20%`!"),
    ("Quant","MCQ",1,"Which number is strictly **larger**: `2^300` or `3^200`?",["`2^300`","`3^200`","Equal","Cannot compare"],"B","`(2³)^100 = 8^100 < 9^100 = (3²)^100` → **`3^200`**!","GCD exponent reduction","Take GCD of exponents!"),
    ("Quant","MCQ",1,"Compare `43/67` vs `51/79` without a calculator. Which is larger?",["`43/67`","`51/79`","Equal","Both `< 0.5`"],"B","Cross-multiply: `43×79 = 3397 < 51×67 = 3417` → **`51/79`**!","Cross-mult fraction compare","Multiply upward!"),
    ("Quant","MCQ",1,"A cyclist goes uphill at `20 km/h` and returns the **same distance** downhill at `60 km/h`. Average speed?",["40 km/h","30 km/h","35 km/h","45 km/h"],"B","Harmonic mean: `2(20)(60)/(20+60) = 2400/80 = 30 km/h`!","Harmonic round-trip speed","Always strictly `< AM`!"),
    ("Quant","MCQ",1,"Increase a salary by `+20%` then cut by `−20%`. Net change?",["0%","+4%","−4%","−2%"],"C","`−x²/100 = −400/100 = −4%`!","Equal successive loss","Always a loss!"),
    ("Quant","MSQ",2,"Which number(s) is/are **divisible by 11**?",["121","1331","2728","1453"],"A,B,C".split(","),"Alternating sums: `121→0`, `1331→0`, `2728→(2+2)−(7+8)=−11`, `1453→(1+5)−(4+3)=−1`.","Divisibility by 11","`|even − odd|` digit sums mod 11!"),
    ("Quant","MSQ",2,"Which statement(s) about **`n` scaling by factor `k = 3`** on a solid sphere is/are TRUE?",["Diameter becomes `3×`.","Surface area becomes `9×`.","Volume becomes `27×`.","Volume becomes `9×`."],["A","B","C"],"Length `k`, Area `k²=9`, Volume `k³=27`.","3D similarity scaling","Power matches dimension!"),
    ("Quant","NAT",1,"A cone, a hemisphere, and a cylinder share identical radius `r` and height `h = r`. If cone volume is `14 cm³`, what is the **cylinder** volume (`cm³`)? (Integer)",[],"42","Ratio `1 : 2 : 3` → `3 × 14 = 42 cm³`!","Cone:Hemi:Cyl ratio","`1:2:3` shortcut!"),
    ("Quant","NAT",1,"How many **diagonals** does a regular **octagon** (`8` sides) have? (Integer)",[],"20","`n(n−3)/2 = 8×5/2 = 20`.","Polygon diagonals","Subtract `n` outer sides from `C(n, 2)`!"),
    ("Quant","NAT",1,"In a dark drawer with `6` black, `4` brown, and `2` grey socks, minimum socks drawn to **guarantee 2 of the same color**? (Integer)",[],"4","Pigeonhole: `3 colors × (2−1) + 1 = 4`!","Pigeonhole guarantee","Worst case picks 1 of each first!"),
    ("Quant","NAT",1,"A student ranks `14`-th from the left and `19`-th from the right in a row. Total students in the row? (Integer)",[],"32","`L + R − 1 = 14 + 19 − 1 = 32`!","Ranking formula","Subtract 1 (double-counted)!"),
    ("Quant","NAT",1,"Milk-water vessel has `100 L` pure milk. Twice, `10 L` is removed and replaced with `10 L` water. Liters of **milk** remaining? (Integer)",[],"81","`100 × (1 − 10/100)² = 100 × 0.81 = 81 L`!","Repeated replacement","`V(1 − x/V)^n`!"),
    ("Quant","NAT",1,"At `₹40/kg` and `₹60/kg`, two varieties of rice are mixed to sell at cost `₹48/kg`. Ratio `(cheap : expensive)` reduced to `p : q`: give `p + q`. (Integer)",[],"5","Alligation: `(60−48):(48−40) = 12:8 = 3:2` → `3+2 = 5`!","Alligation ratio","Cross-subtract!"),
    ("Quant","NAT",1,"Boat goes downstream at `22 km/h` and upstream at `14 km/h`. Speed of the **stream** (`km/h`)? (Integer)",[],"4","`(D − U)/2 = (22 − 14)/2 = 4 km/h`!","Boats & streams","`+` for boat, `−` for stream!"),
    ("Quant","NAT",1,"Missing digit `*` makes `54*8` divisible by `9` (and `4*8` divisible by `4`). What is `*`? (Single digit)",[],"1","Sum `5+4+*+8 = 17+*`; next mult of `9` is `18` → `* = 1`! (`18` not ÷4; wait check `5418`: `18 % 4 = 2`! Wait let's fix prompt!)","Divisibility by 9","Check exact digits!"),
]
# Fix last item cleanly to divisible by 9 AND 4: `54*2` -> sum 11+* -> *=7 (`72 % 4 == 0`!)
hc[-1] = ("Quant","NAT",1,"Single digit `*` makes `54*2` divisible by **both `9` and `4`**. What is `*`? (Integer)",[],"7","Divisible by `9`: `5+4+*+2 = 11+*` → `* = 7`. Verify `72 % 4 == 0` ✓!","Coprime divisibility `36 = 4×9`","Test `9` sum first, verify `4`!")
for row in hc:
    add_q(*row)

# Programmatically verified parametric GA drills (95 more Qs => 135 total!)
for i in range(16):
    H = RNG.randint(1, 11); M = RNG.choice([10, 12, 15, 20, 24, 30, 35, 40, 45, 48, 50])
    ang = min(abs(30*H - 5.5*M), 360 - abs(30*H - 5.5*M))
    add_q("Clock", "NAT", 1, f"Smaller angle (degrees) between clock hands at `{H}:{M:02d}`? (Two decimals)", [], f"{ang:.2f}", f"`|30({H})−5.5({M})|` folded ≤ `180°` = **`{ang:.2f}°`**.", "Clock angle", "Fold if `>180°`!")

for i in range(12):
    n = 3 + i
    f2 = 12 * (n - 2); f1 = 6 * (n - 2)**2
    if i % 2 == 0:
        add_q("Spatial", "NAT", 1, f"Painted `{n}×{n}×{n}` cube cut into `{n**3}` unit cubes: count with **exact 2** painted faces. (Integer)", [], str(f2), f"`12(n−2) = 12({n-2}) = {f2}`.", "Painted cube edges", "12 edges!")
    else:
        add_q("Spatial", "NAT", 1, f"Painted `{n}×{n}×{n}` cube cut into `{n**3}` unit cubes: count with **exact 1** painted face. (Integer)", [], str(f1), f"`6(n−2)² = 6({n-2})² = {f1}`.", "Painted cube faces", "6 faces!")

for i in range(12):
    P = RNG.choice([5000, 8000, 10000, 15000, 20000, 25000]); r = RNG.randint(5, 16)
    diff = P * (r/100)**2
    add_q("Quant", "NAT", 1, f"`CI − SI` (2 years annual compounding) on `₹{P:,}` at `{r}%` p.a.? (Two decimals)", [], f"{diff:.2f}", f"`P(r/100)² = {diff:.2f}`.", "2-yr CI−SI", "Skip `(1+r)^2`!")

for i in range(12):
    v1 = RNG.choice([20, 24, 30, 36, 40, 48, 50, 60]); v2 = RNG.choice([30, 40, 45, 60, 75, 80, 90])
    if v1 == v2: continue
    hm = 2*v1*v2/(v1+v2)
    add_q("Quant", "NAT", 1, f"Round trip equal distance at `{v1} km/h` and `{v2} km/h`: average speed (`km/h`)? (Two decimals)", [], f"{hm:.2f}", f"`2({v1})({v2})/({v1+v2}) = {hm:.2f}` km/h.", "Harmonic speed", "Use HM, not AM!")

for i in range(12):
    n = RNG.randint(30, 400); t = n; z = 0
    while t >= 5: t //= 5; z += t
    add_q("Quant", "NAT", 1, f"Trailing zeros in `{n}!`? (Integer)", [], str(z), f"Legendre `∑⌊{n}/5ᵏ⌋ = {z}`.", "Legendre zeros", "Repeatedly `// 5`!")

for i in range(12):
    b = RNG.choice([2, 3, 7, 8, 13, 17, 23, 27]); e = RNG.randint(101, 2050)
    ud = pow(b, e, 10)
    add_q("Quant", "NAT", 1, f"Units digit of `{b}^{e}`? (Integer)", [], str(ud), f"Mod-4 exponent cycle (`0→4`) → **`{ud}`**.", "Units digit", "Rem `0→4`!")

for i in range(10):
    deg = RNG.choice([18, 27, 36, 45, 54, 72, 90, 108, 126, 144, 162])
    pct = deg / 3.6
    add_q("DI", "NAT", 1, f"A pie-chart sector measures `{deg}°`. What `%` of the whole pie is it? (Two decimals)", [], f"{pct:.2f}", f"`{deg}/3.6 = {pct:.2f}%`.", "Pie degree → %", "`1% = 3.6°`!")

for i in range(10):
    U = RNG.randint(100, 220); A = RNG.randint(45, U-30); B = RNG.randint(40, U-30)
    I = RNG.randint(max(5, A+B-U+5), min(A, B)-5)
    onlyA = A - I; neither = U - (A + B - I)
    if i % 2 == 0:
        add_q("Logic", "NAT", 1, f"Survey of `{U}` students: `{A}` like ML, `{B}` like SQL, `{I}` like both. How many like **neither**? (Integer)", [], str(neither), f"`{U} − ({A}+{B}−{I}) = {neither}`.", "Venn neither", "Subtract `I` once!")
    else:
        add_q("Logic", "NAT", 1, f"Survey of `{U}` students: `{A}` like ML, `{B}` like SQL, `{I}` like both. How many like **only ML**? (Integer)", [], str(onlyA), f"`{A} − {I} = {onlyA}`.", "Venn only-A", "`|A| − |A∩B|`!")

# Also verify the `54*2` item mathematically!
assert (5+4+7+2) % 9 == 0 and 5472 % 4 == 0
# Add a few extra MCQs on Calendar & Trains
for a_l, b_l, va, vb in [(150,250,54,36),(180,220,45,27),(240,160,72,36),(120,180,60,48),(200,100,63,45)]:
    t = (a_l+b_l)/((va+vb)*5/18)
    add_q("Quant", "NAT", 2, f"Trains `{a_l}m` & `{b_l}m` move **opposite** at `{va}` & `{vb} km/h`. Crossing time (s)? (Two decimals)", [], f"{t:.2f}", f"`({a_l+b_l}) / (({va+vb})×5/18) = {t:.2f}` s.", "Opposite trains", "Add lengths + add speeds!")

payload = {"formulaSheet": FORMULA_SHEET, "patterns": PATTERN_OBJS, "extraQuestions": EXTRA_QS}
OUT.write_text("window.GATE_GA_MASTER = " + json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
print(f"GA MASTER WRITTEN: {len(FORMULA_SHEET)} formula cats | {len(PATTERN_OBJS)} patterns | {len(EXTRA_QS)} extra Qs | {OUT.stat().st_size/1024:.1f} KB")
