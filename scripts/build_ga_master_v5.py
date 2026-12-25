"""
GATE DA 2027 Studio v5 — MASSIVE General Aptitude (GA) Master Lab Generator
Upgrades data/ga_master.js to:
  1. formulaSheet: 16 comprehensive printable formula sections (up from 11!)
  2. patterns: 52 rich recurring GA Patterns & Variations (EN + Tanglish + Example + 2 micro-variations + live viz!)
  3. extraQuestions: 450 programmatically verified bespoke GA MCQ + MSQ + NAT questions (0 dups!)
Output: data/ga_master.js -> window.GATE_GA_MASTER
"""
import json, math, pathlib, random, re

OUT = pathlib.Path(r"c:\New folder\gate-da-2027-hub\data\ga_master.js")
RNG = random.Random(202705)

def norm(s): return re.sub(r"\s+", " ", str(s).strip().lower())

def uniq_o(good, bads):
    arr = [str(good)]; seen = {str(good)}
    for b in bads:
        sb = str(b)
        if sb not in seen:
            arr.append(sb); seen.add(sb)
    k = 1
    while len(arr) < 4:
        alt = f"{good} (+{k})"
        if alt not in seen: arr.append(alt); seen.add(alt)
        k += 1
    arr = arr[:4]
    RNG.shuffle(arr)
    return arr, "ABCD"[arr.index(str(good))]

# ==============================================================================
# 1. 16 PRINTABLE GA FORMULA SHEET SECTIONS
# ==============================================================================
FORMULA_SHEET = [
    {"cat": "1. Percentages, Profit & Loss", "items": [
        ["Successive % change (`a%`, then `b%`)", "$a + b + \\frac{ab}{100}\\%$ (use signed `−` for decrease)"],
        ["Equal `+x%` then `−x%` (always loss!)", "$-\\frac{x^2}{100}\\%$"],
        ["% change base rule", "$\\frac{\\text{New}-\\text{Old}}{\\text{Old}}\\times 100\\%$ (**always Old below!**)"],
        ["Markup `m%` + Discount `d%`", "Profit $\\% = m - d - \\frac{md}{100}\\%$ (CP cancels!)"],
        ["Dishonest seller (`w` given for `1000g`)", "Gain $\\% = \\frac{1000-w}{w}\\times 100\\%$"],
        ["Percentage points vs relative `%`", "$20\\%\\to 25\\%$: **`+5 pp`**, **`+25%` relative!**"],
        ["Price `+r%` → consumption cut (same spend)", "Cut $\\% = \\frac{r}{100+r}\\times 100\\%$"],
    ]},
    {"cat": "2. Ratios, Mixtures & Alligation", "items": [
        ["Alligation mixing ratio (`c₁ < m < c₂`)", "$\\frac{\\text{Qty}(c_1)}{\\text{Qty}(c_2)} = \\frac{c_2 - m}{m - c_1}$"],
        ["Repeated milk/water replacement (`n` times)", "Milk left $= V\\left(1 - \\frac{x}{V}\\right)^n$"],
        ["Proportional split `a:b:c` of total `T`", "Share of `a` $= T\\cdot\\frac{a}{a+b+c}$"],
        ["Partnership profit share", "Ratio of `Capital × Time`"],
        ["Componendo–Dividendo", "$\\frac{a}{b}=\\frac{c}{d} \\iff \\frac{a+b}{a-b}=\\frac{c+d}{c-d}$"],
    ]},
    {"cat": "3. Speed, Distance, Trains & Boats", "items": [
        ["Unit conversion", "$\\text{km/h} \\times \\frac{5}{18} = \\text{m/s}$; $\\text{m/s}\\times\\frac{18}{5}=\\text{km/h}$"],
        ["Equal-distance round-trip avg speed", "Harmonic Mean: $\\frac{2v_1v_2}{v_1+v_2}$ (3 legs: $\\frac{3}{1/v_1+1/v_2+1/v_3}$!)"],
        ["Equal-time legs avg speed", "Arithmetic Mean: $\\frac{v_1+v_2}{2}$"],
        ["Two trains crossing (`L₁, L₂`)", "Opposite: $\\frac{L_1+L_2}{v_1+v_2}$; Same: $\\frac{L_1+L_2}{|v_1-v_2|}$"],
        ["Train passing pole vs platform `P`", "Pole: $L/v$; Platform: $(L+P)/v$"],
        ["Boats & Streams (`D`=down, `U`=up)", "Boat $= \\frac{D+U}{2}$; Stream $= \\frac{D-U}{2}$"],
        ["Late/Early speed change (`t₁-t₂=Δt`)", "$d = \\frac{v_1 v_2}{|v_1-v_2|}\\cdot \\Delta t$"],
    ]},
    {"cat": "4. Time, Work & Pipes", "items": [
        ["LCM Tank / Work method", "Assume total work = `LCM(days/hrs)` → integer rates!"],
        ["Two workers (`A` days, `B` days)", "Together $= \\frac{AB}{A+B}$"],
        ["Three workers (`A, B, C`)", "Together $= \\frac{ABC}{AB+BC+CA}$"],
        ["Pipes with leak `C`", "Net rate $= \\frac{1}{A}+\\frac{1}{B}-\\frac{1}{C}$"],
        ["MDH Chain Rule", "$\\frac{M_1 D_1 H_1}{W_1} = \\frac{M_2 D_2 H_2}{W_2}$"],
        ["Work efficiency ratio", "`Efficiency ∝ 1 / Time` (faster worker gets larger wage share!)"],
    ]},
    {"cat": "5. Simple & Compound Interest", "items": [
        ["Simple Interest", "$SI = \\frac{Prt}{100}$"],
        ["Compound Interest amount (annual)", "$A = P\\left(1 + \\frac{r}{100}\\right)^n$"],
        ["2-year `CI − SI` shortcut", "$P\\left(\\frac{r}{100}\\right)^2$"],
        ["3-year `CI − SI` shortcut", "$P\\left(\\frac{r}{100}\\right)^2\\left(3 + \\frac{r}{100}\\right)$"],
        ["Half-yearly / Quarterly", "Halve `r`, double `n` / Quarter `r`, quadruple `n`"],
        ["Rule of 72 (doubling time)", "$\\approx 72 / r$ years"],
        ["Effective annual rate (compounded `k`×)", "$(1 + r/k)^k - 1$"],
    ]},
    {"cat": "6. Number System, Units Digit & Remainders", "items": [
        ["Trailing zeros in `n!` (Legendre)", "$\\sum_{k\\ge 1}\\lfloor n/5^k\\rfloor$"],
        ["Units digit of `a^b`", "Reduce `b mod 4` (**remainder `0 → power 4`!**)"],
        ["Divisibility checks", "`3/9`: digit sum · `4`: last 2 · `8`: last 3 · `11`: `|alt sum| % 11 == 0`"],
        ["Composite divisibility", "`72 = 8×9`, `88 = 8×11`, `36 = 4×9` (coprime split!)"],
        ["Divisors of `p₁^a p₂^b`", "Count `=(a+1)(b+1)`; Sum $=\\prod \\frac{p_i^{a_i+1}-1}{p_i-1}$"],
        ["Fermat's Little Theorem (`p` prime)", "$a^{p-1} \\equiv 1 \\pmod p$ (when $\\gcd(a,p)=1$)"],
        ["HCF × LCM identity", "$\\text{HCF}(a,b)\\times\\text{LCM}(a,b)=a\\cdot b$"],
    ]},
    {"cat": "7. Surds, Indices, Logs & Algebra", "items": [
        ["Log change-of-base & power", "$\\log_{a^k}(x)=\\frac{1}{k}\\log_a(x)$; $\\log_a b = \\frac{\\ln b}{\\ln a}$"],
        ["Compare giant powers `a^m` vs `b^n`", "Divide exponents by `gcd(m, n)`!"],
        ["Quadratic Vieta's formulas", "$r_1+r_2=-b/a$, $r_1 r_2=c/a$"],
        ["Algebraic identities", "$a^3+b^3=(a+b)(a^2-ab+b^2)$; $a^3+b^3+c^3-3abc=(a+b+c)(\\dots)$"],
        ["AM ≥ GM ≥ HM (`a, b > 0`)", "$\\frac{a+b}{2}\\ge\\sqrt{ab}\\ge\\frac{2ab}{a+b}$ (equality iff `a=b`!)"],
    ]},
    {"cat": "8. Series, Averages & Venn", "items": [
        ["AP sum (`k` terms)", "$\\frac{k}{2}(2a+(k-1)d) = k\\cdot\\frac{\\text{first}+\\text{last}}{2}$"],
        ["GP sum (`k` terms) / Infinite", "$a\\frac{r^k-1}{r-1}$; $|r|<1 \\Rightarrow \\frac{a}{1-r}$"],
        ["Power sums", "$\\sum n=\\frac{n(n+1)}{2}$, $\\sum n^2=\\frac{n(n+1)(2n+1)}{6}$, $\\sum n^3=\\left(\\frac{n(n+1)}{2}\\right)^2$"],
        ["Online mean / replacement update", "Add: $+\\frac{\\Delta}{n+1}$; Replace: $+\\frac{\\Delta}{n}$"],
        ["2-set & 3-set Venn", "$|A\\cup B|=|A|+|B|-|A\\cap B|$; Exact 2: $\\Sigma_2-3\\Sigma_3$"],
    ]},
    {"cat": "9. Mensuration & 3D Solids", "items": [
        ["Same `r, h=r` volume ratio", "Cone : Hemisphere : Cylinder = `1 : 2 : 3`"],
        ["Similarity scaling by `k`", "Perimeter $\\times k$, Area $\\times k^2$, Volume $\\times k^3$"],
        ["Euler convex polyhedron", "$V - E + F = 2$"],
        ["Room diagonal / longest rod", "$\\sqrt{l^2+b^2+h^2}$"],
        ["Frustum volume (`R, r, h`)", "$\\frac{1}{3}\\pi h(R^2+Rr+r^2)$"],
    ]},
    {"cat": "10. 2D Geometry & Coordinate Geometry", "items": [
        ["Circle inscribed + tangent kite", "$\\angle APB = 180^\\circ - 2\\theta_{\\text{inscribed}}$"],
        ["Intersecting chords / Secant-tangent", "$PA\\cdot PB = PC\\cdot PD$; $PT^2=PA\\cdot PB$"],
        ["Equilateral triangle (`side a`)", "Height $=\\frac{\\sqrt{3}}{2}a$; Area $=\\frac{\\sqrt{3}}{4}a^2$; $R=2r$"],
        ["Regular `n`-gon", "Interior $=\\frac{(n-2)180^\\circ}{n}$; Diagonals $=\\frac{n(n-3)}{2}$"],
        ["Point-to-line distance", "$\\frac{|ax_0+by_0+c|}{\\sqrt{a^2+b^2}}$"],
        ["Shoelace triangle area", "$\\frac{1}{2}|x_1(y_2-y_3)+x_2(y_3-y_1)+x_3(y_1-y_2)|$"],
    ]},
    {"cat": "11. Permutations, Combinations & GA Probability", "items": [
        ["Circular / Necklace arrangement", "Round table: $(n-1)!$; Necklace (flip): $(n-1)!/2$"],
        ["No two adjacent (gap method)", "Arrange `m` others, pick `k` of `m+1` gaps: $C(m+1,k)$"],
        ["Stars & Bars (`n` identical → `k` bins)", "$\\ge 0$: $C(n+k-1,k-1)$; $\\ge 1$: $C(n-1,k-1)$"],
        ["2-dice sum frequency peak", "Sum `7` = `6/36`; `2/12` = `1/36`; `k` moves symmetrically"],
        ["Handshakes / single round-robin", "$\\binom{n}{2}=\\frac{n(n-1)}{2}$ (home+away: $n(n-1)$)"],
    ]},
    {"cat": "12. Data Interpretation (Charts & Tables)", "items": [
        ["Pie angle ↔ percent", "$1\\% = 3.6^\\circ$ (same pie ratio = degree ratio directly!)"],
        ["CAGR over `n` years", "$(V_{\\text{end}}/V_{\\text{start}})^{1/n} - 1$"],
        ["Election valid base rule", "Valid = `(Cast − Invalid)`; Margin = `(w−l)% × Valid`"],
        ["Two-pie comparison", "Shares differ from totals — always multiply by each pie's total!"],
        ["Log-scale y-axis reading", "Equal vertical step = equal **ratio** (straight line = exponential!)"],
    ]},
    {"cat": "13. Clocks, Calendars, Ranking & PHP", "items": [
        ["Clock smaller angle", "$\\min(|30H-5.5M|,\\; 360-|30H-5.5M|)$"],
        ["Hands coincide / `90°` / `180°`", "Coincide: `22`/day (`M=60H/11`) · `90°`: `44`/day · `180°`: `22`/day"],
        ["Clock mirror image", "`11:60 − H:M` (use `23:60` for `12:xx`!)"],
        ["Calendar odd days & leap rule", "Norm `+1`, Leap `+2` (`100y=5,200y=3,300y=1,400y=0`); `1900` NO, `2000` YES"],
        ["Line ranking / Overlap", "`Total = L + R − 1`; overlap between two ranks checked!"],
        ["Pigeonhole worst case", "$k$ matching from $c$ colors: **$c(k-1)+1$**"],
    ]},
    {"cat": "14. Spatial Cubes, Folding & Nets", "items": [
        ["Painted `n×n×n` cube (`n³` units)", "`3`: `8` · `2`: `12(n-2)` · `1`: `6(n-2)²` · `0`: `(n-2)³`"],
        ["Painted cuboid `a×b×c`", "`0`: `(a-2)(b-2)(c-2)` · `1`: `2[(a-2)(b-2)+...]` · `2`: `4(a+b+c-6)` · `3`: `8`"],
        ["Paper folding punches", "Unfold 1 crease backward at a time; punch ON crease halves holes!"],
        ["Rotation vs Mirroring", "Rotation keeps handedness (`CW→CW`); Mirror flips (`CW→CCW`)!"],
        ["Cube net opposites", "Skip 1 square in straight row (`1↔3, 2↔4`); outer flaps pair opposite!"],
    ]},
    {"cat": "15. Logical Deduction, Blood, Coding & Seating", "items": [
        ["Contrapositive / `only if` / `unless`", "`A only if B` = `A→B ≡ ¬B→¬A`; `A unless B` = `¬B→A`"],
        ["Quantifier negation", "`¬(All A are B)` = **`Some A are not B`** (never `No A`!)"],
        ["Letter positions (`EJOTY`)", "`E=5, J=10, O=15, T=20, Y=25`; opposite pair sum `= 27` (`A↔Z, B↔Y`)"],
        ["Circular seating facing center/out", "Center: Left=CW, Right=CCW; Outward: Left=CCW, Right=CW"],
        ["Compass Pythagoras", "Track `(Δx, Δy)` (+E, +N); displacement $=\\sqrt{\\Delta x^2+\\Delta y^2}$"],
    ]},
    {"cat": "16. Verbal Grammar, Roots & RC Strategy", "items": [
        ["Proximity vs Additive concord", "`neither..nor` → **nearest**; `along with / as well as` → **1st**"],
        ["Singular phrases", "`Each, Every, One of [plural], The number of` → **singular verb**"],
        ["Countable vs Uncountable", "`fewer` bugs / `less` time; `A number of` → **plural verb**"],
        ["Conditionals", "Hypothetical: `If I were.. would`; Past unreal: `If had.. would have`"],
        ["High-yield roots", "`bene`(good), `mal`(bad), `luc`(clear), `lac`(brief), `omni`(all), `tac`(silent), `vor`(eat)"],
        ["RC elimination rule", "Reject outside facts & extreme words (`always, never, only`)!"],
    ]},
]

# ==============================================================================
# 2. 52 RICH GA PATTERNS & VARIATIONS (EN + TANGLISH + VISUAL)
# ==============================================================================
PATTERNS = [
    ("p01","Quant","Successive % & Markup-Discount","a + b + ab/100","(1) `+x%, −x%` loses `x²/100%`; (2) markup `+m%`, discount `−d%` (CP cancels!); (3) reverse original price `new/(1−r)`.","`+20%` then `−20%` = **`−4%`** (never `0%`).","Equal hike & drop eppovume **loss (`x²/100%`)**! CP value kuduthaalum discount `%` ketta CP ignore pannunga!","`+30%` markup, `20%` discount → `+4%` profit!","db_norm"),
    ("p02","Quant","Valid vs Total Vote DI Base Trap","Margin = (w−l)% × valid","(1) `% of valid` vs `% of total`; (2) fixed invalid subtracted first; (3) abstainers then invalid!","Watch noun after `'of'` — `'valid'` ≠ `'enrolled'`.","`'of valid'` ah `'of total'` ah 2 thadava padinga!","`50k` cast, `10%` invalid → `45k` valid. `58% vs 42%` → margin `7,200`.","ga_pie"),
    ("p03","Quant","Pie Chart Angle ↔ Percentage","1% = 3.6°","(1) Same-pie ratio = degree ratio; (2) `° → %` (`÷3.6`); (3) **different-total** pies need multiplication!","Skip rupee multiplication inside a single pie ratio.","Same pie-na degrees ratio dhaan direct answer!","`72° : 108° = 2 : 3`.","ga_pie"),
    ("p04","Quant","Percentage Points vs Relative %","Δpp ≠ Δ%","(1) Market share `20% → 25%`; (2) error `4% → 2%` (`−50%` rel); (3) tax/interest rate shifts.","Divide by `OLD` for relative `%`; subtract for `pp`!","`10% → 15%` = `+5 pp`, aana **`+50%` relative**!","`8% → 6%` error → `−2 pp`, `−25%` relative!","ga_pie"),
    ("p05","Quant","Trains Relative Speed & Crossing","t = (L₁+L₂)/(v₁±v₂)","(1) Pole (`L`); (2) platform (`L+P`); (3) opposite (`+`) vs same (`−`); (4) man inside train.","`× 5/18` → `m/s`; ADD lengths in BOTH directions!","Same or opposite — **lengths eppovume ADD**!","`200m+160m` opposite at `54,36 km/h` → `360/25 = 14.4s`.","ga_speed"),
    ("p06","Quant","Harmonic Mean Round-Trip Speed","2v₁v₂ / (v₁+v₂)","(1) 2 equal legs; (2) 3 equal legs `3/(1/a+1/b+1/c)`; (3) equal **time** legs (AM!).","Equal distance → HM; Equal time → AM!","Equal **distance** = HM; equal **time** = AM!","`40` & `60 km/h` → **`48 km/h`** (`< 50`!).","ga_speed"),
    ("p07","Quant","Boats & Streams Upstream/Downstream","b=(D+U)/2, s=(D−U)/2","(1) Find `b, s`; (2) round-trip time; (3) river flow stopping boat ratio.","Round-trip WITH stream always takes longer than still water!","Stream irundha round-trip eppovume **slow** aagum!","`D=18, U=10` → boat `14`, stream `4`.","ga_speed"),
    ("p08","Quant","Pipes, Cisterns & Delayed Leaks (LCM)","Total = LCM(times)","(1) Fill + leak; (2) staggered start; (3) alternate-hour pipes; (4) find leak time.","Assume capacity = `LCM` for clean integer rates!","Fractions vendam — **LCM tank** edutha 5-sec answer!","`A=12, B=18, L=-36` (LCM=36 → `+3+2-1=4/h`) → `9h`.","ga_speed"),
    ("p09","Quant","Alligation & Repeated Replacement","(c₂−m):(m−c₁)","(1) Mixing 2 prices; (2) acid/milk concentration; (3) `n`-step replacement `V(1−x/V)^n`.","Use identical unit (`%` milk vs `%` water) on all 3 corners!","Cross-subtraction diagonal-la podunga!","`₹40, ₹60` → mean `₹46` → `14:6 = 7:3`.","db_norm"),
    ("p10","Quant","2-Year & 3-Year CI − SI Shortcut","P(r/100)²","(1) 2-yr `CI−SI`; (2) 3-yr `P(r/100)²(3+r/100)`; (3) half-yearly (`r/2, 2n`); (4) Rule of 72.","Skip `(1+r/100)^n` when only `CI − SI` is asked!","`CI − SI` keta straight **`P(r/100)²`**!","`P=10k, r=8%`, 2-yr = **`₹64`**.","db_norm"),
    ("p11","Quant","Units Digit Mod-4 Cyclicity","exp mod 4 (0→4)","(1) Single power `7^2027`; (2) sum/diff; (3) fixed `{0,1,5,6}`; (4) period-2 `{4,9}`.","Remainder `0` maps to power **`4`**, NOT `0`!","Rem **`0`** vandha **`power 4`** podunga!","`3^2028` → `3⁴=81` → **`1`**.","ga_pie"),
    ("p12","Quant","Trailing Zeros in n! (Legendre)","Σ⌊n/5ᵏ⌋","(1) `n!`; (2) product `a!×b!`; (3) power of `12^k` (`min(⌊v₂/2⌋, v₃)`).","Repeatedly divide by `5`, add every quotient!","`5` dhaan bottleneck — divide by `5` till `0`!","`125!` → `25+5+1 = 31` zeros.","counting_perm"),
    ("p13","Quant","Logarithms & Exponent Identities","log_{aᵏ}(x)=(1/k)log_a(x)","(1) Mismatched bases; (2) log domain check `x>0`; (3) giant powers `2^300 vs 3^200`.","Divide giant exponents by `gcd`!","Exponents **GCD** eduthu reduce pannunga!","`2^300 = 8^100 < 9^100 = 3^200`.","co_taylor"),
    ("p14","Quant","Divisibility & Modular Remainders","11: |alt sum| % 11 == 0","(1) Missing digit `*` for `9, 11, 72`; (2) Fermat `a^{p-1} ≡ 1 (mod p)`; (3) consecutive product.","Split composite divisors into **coprime** pairs (`72=8×9`)!","`72` = check **`8` AND `9`**!","`45*2 ÷ 9` → `* = 7`.","counting_perm"),
    ("p15","Quant","Series: Differences, Interleaved & GP","Δ¹, Δ² pattern","(1) Constant `Δ²`; (2) interleaved odd/even; (3) `a_{n+1}=2a_n+c`; (4) telescoping.","Take `Δ¹` and `Δ²` before guessing!","Pattern varala-na **alternate terms** split pannunga!","`2,6,14,30,62` (Δ=`4,8,16,32`) → `126`.","co_taylor"),
    ("p16","Quant","Deviation Average & Replacement","x̄ + Δ/(n+1)","(1) Add 1 item (`÷(n+1)`); (2) replace 1 (`÷n`); (3) fix misread value; (4) merge 2 groups.","Skip huge products `47 × 68.5`!","Replace = `÷n`; Add = `÷(n+1)`!","Mean of 10 `+2` replacing 40 → `60`.","db_norm"),
    ("p17","Quant","Bounded Integer Triples & P&C","1≤a<b<c≤N","(1) Non-neg stars & bars; (2) strict `a<b<c`; (3) gap method no-2-adjacent.","Arrange others FIRST, place restricted items in gaps!","Strict `a<b<c`-ku `a=1,2..` clean count!","`1≤a<b<c≤20, sum=30` → **`45`**.","counting_perm"),
    ("p18","Quant","Circle Chord & Tangent Kite","∠APB = 180° − 2θ","(1) Inscribed → tangent kite; (2) semicircle `90°`; (3) intersecting chords `PA·PB=PC·PD`.","Radii to tangent points always hit `90°`!","Inscribed `θ` → tangent outer **`180° − 2θ`**!","Inscribed `52°` → `∠APB = 76°`.","ga_pie"),
    ("p19","Quant","3D Mensuration & Similarity Scaling","Area∝k², Vol∝k³","(1) Melting spheres `(R/r)³`; (2) cube-in-sphere; (3) `%` volume shift `(1+r)³−1`.","Never apply linear `%` to Area or Volume!","Side `+10%` → Volume **`+33.1%`**!","Radius `×2` → Area `4×`, Volume `8×`.","ga_spatial"),
    ("p20","Quant","Euler Polyhedra & Handshakes","V − E + F = 2","(1) Missing `V/E/F`; (2) round-robin `C(n,2)`; (3) polygon diagonals `n(n−3)/2`.","Single vs double round-robin (`×2`)!","Diagonals = **`n(n−3)/2`**!","Cube `8-E+6=2 → E=12`.","algo_graph"),
    ("p21","Quant","Expenditure = Price × Consumption","Cut% = r/(100+r)","(1) Price `+25%`, keep spend fixed (`−20%` qty!); (2) price `−20%` (`+25%` qty!).","Inverse `%` changes are asymmetric (`+25% ↔ −20%`)!","Price `+25%` → Qty **`−20%`** (same spend)!","Petrol `+20%` → cut `20/120 = 16.67%`.","db_norm"),
    ("p22","Quant","Dishonest Shopkeeper (False Weight)","Gain% = (1000−w)/w","(1) Uses `800g` for `1kg`; (2) marks up `+x%` AND cheats weight (multiply multipliers!).","Divide by **actual given weight `w`**, NOT `1000`!","Actual `w` dhaan denominator-la varanum!","`800g` for `1kg` → `200/800 = +25%` gain!","db_norm"),
    ("p23","Quant","Ages Ratio Shift (Constant Diff)","Δage constant!","(1) `A:B` now & after `t` yrs; (2) `k` yrs ago; (3) sum of ages (`+n·k` for `n` people!).","Equalize the **difference** of ratio parts between both times!","Age **difference eppovume maaradhu**!","`2:3` → `+10y` → `3:4` (`1` part=`10y` → `20, 30`).","db_norm"),
    ("p24","Quant","Partnership Capital × Time","P₁:P₂ = C₁T₁ : C₂T₂","(1) Join after `m` months (`12−m`); (2) withdraw half midway; (3) working partner salary first!","Subtract salary from total profit BEFORE splitting by `C×T`!","Money × Months = exact profit share!","`₹10k×12 : ₹20k×6 = 1 : 1`!","ga_pie"),
    ("p25","Quant","Early/Late Arrival Speed Formula","d = v₁v₂Δt / |v₁−v₂|","(1) Late by `a` min vs early by `b` min (`Δt = (a+b)/60`!); (2) both late (`|a−b|/60`!).","Late + Early **ADD** minutes; Late + Late **SUBTRACT**!","Late+Early → `+`, Late+Late → `−`!","`40 km/h` (10m late), `60` (5m early): `2400×(15/60)/20 = 30 km`.","ga_speed"),
    ("p26","Quant","HCF / LCM Bells & Remainder Traps","LCM(periods)","(1) Traffic lights ringing together; (2) greatest divisor leaving same remainder (`HCF(|a−b|, |b−c|)`); (3) smallest `n` leaving rem `r` (`LCM + r`).","Watch common-difference remainder: `LCM − (d − r)`!","Bells together → **LCM**; exact cut → **HCF**!","Bells `12,18,24 s` → sync every `72 s`.","counting_perm"),
    ("p27","Quant","MDH Work Chain & Efficiency Wages","M₁D₁H₁/W₁ = M₂D₂H₂/W₂","(1) Men-days-hours; (2) `'m` men OR `w` women'`; (3) food provisions after people leave!","Convert men & women into 1 single unit (`M = kW`) first!","Denominator-la **Work `W`** mattum varum!","`10 men × 12 days` = `15 men × 8 days`.","ga_speed"),
    ("p28","Quant","CAGR & Multi-Year Growth Ratio","(End/Start)^{1/n} − 1","(1) 2-yr/3-yr CAGR; (2) population growth `+r₁%, −r₂%`; (3) depreciation `P(1−r)^n`.","Don't divide total `%` growth by `n`!","`n`-th root edunga, simple divide pannadheenga!","`100 → 144` in `2` yrs → CAGR `= √1.44 − 1 = 20%`.","co_taylor"),
    ("p29","Quant","AM–GM–HM Inequality (GA Quick Min)","(a+b)/2 ≥ √ab","(1) Min of `x + c/x`; (2) max product `xy` for fixed `x+y`; (3) compare `AM` vs `GM`!","Equality happens iff all terms are **equal** (`x=y=z`)!","Min/Max keta **all terms equal** podunga!","`x+y=10` → max `xy = 5×5 = 25`!","co_max_min" if False else "co_continuity"),
    ("p30","Quant","Quadratic Roots & Vieta's Sum/Prod","r₁+r₂=−b/a, r₁r₂=c/a","(1) Sum of squares `r₁²+r₂²=(r₁+r₂)²−2r₁r₂`; (2) `1/r₁+1/r₂`; (3) real distinct roots `b²−4ac > 0`.","Never compute messy `√(b²−4ac)` when symmetric expr is asked!","`b²−4ac > 0` real distinct; `=0` equal roots!","`x²−5x+6=0` → `r₁²+r₂² = 25−12 = 13`.","co_taylor"),
    ("p31","Analytical","2-Set & 3-Set Venn Diagrams","|A∪B|=|A|+|B|−|A∩B|","(1) `neither`; (2) `only A`; (3) `exact one`; (4) `exact two` (`Σ₂−3Σ₃`); (5) min/max overlap!","Fill centermost intersection FIRST!","Venn-la **center first fill** pannunga!","`U=100, A=60, B=50, AB=20` → exact one `70`.","ga_venn"),
    ("p32","Analytical","Clock Angles, Coincidence & Mirrors","min(|30H−5.5M|, 360−θ)","(1) Smaller angle; (2) coincide `60H/11`; (3) mirror `11:60−H:M`; (4) fast/slow clock!","Fold `>180°` via `360−θ`; mirror from `11:60`!","`>180°` → `360−θ`! Mirror → `11:60−time`!","`4:20 → 10°`; mirror `3:40 → 8:20`.","ga_spatial"),
    ("p33","Analytical","Calendar Odd Days & Leap Centuries","Norm +1, Leap +2","(1) `+k` years ahead; (2) Feb 29 crossing check; (3) `1900` vs `2000`; (4) repeat calendar!","Check if Feb 29 sits STRICTLY between start & end!","`1900` leap **illa**, `2000` leap **aama**!","Jan 1 '27 (Fri) → '28 (Sat) → '29 (Mon).","ga_calendar"),
    ("p34","Analytical","Pigeonhole Worst-Case Guarantee","c(k−1) + 1","(1) Uniform colors; (2) unequal counts (exhaust smaller first!); (3) birthdays/mod `m`.","Assume worst luck — pick ALL non-matches first!","Unlucky worst-case + `1`!","`5R,3B,2G` → pair in `4`; `2R` in `7`!","counting_perm"),
    ("p35","Analytical","Ranking, Seating & Compass","Total = L + R − 1","(1) Rank both ends; (2) overlap between A, B; (3) circular CW/CCW; (4) `(Δx, Δy)` Pythagoras!","Facing outward flips left & right!","Outward seating-la **left ↔ right flip**!","`3N, 4E` → displacement `5` NE.","la_proj"),
    ("p36","Analytical","Syllogisms & Quantifier Negation","A→B ≡ ¬B→¬A","(1) `All/Some/No` chains; (2) `only if` (`A→B`); (3) negate `always`; (4) Knights & Knaves!","Test 2 opposite Venn diagrams (disjoint vs nested)!","`All A are B` ≠ `All B are A`!","`¬(All A are B) = Some A are not B`.","ai_dsep"),
    ("p37","Analytical","Blood Relations Generation Tree","Arrow: Parent ↓ Child","(1) `'only daughter of my father'`; (2) coded `A+B = A is sister of B`; (3) spouse vs sibling links!","Draw `♂` square, `♀` circle, vertical = generation, `=` = married!","Back-to-front phrase decode pannunga!","Male speaker: `'my father's only daughter'` = **sister**.","ai_dsep"),
    ("p38","Analytical","Coding-Decoding & Letter Shifts","EJOTY = 5,10,15,20,25","(1) Fixed shift `+k`; (2) alternating `+1,−1,+2,−2`; (3) opposite alphabet (`sum=27`); (4) word-to-number!","Write `EJOTY` + check `A↔Z (1+26=27)` instantly!","Opposite letter sum eppovume **`27`**!","`CAT(3,1,20) +2 → ECV(5,3,22)`.","counting_perm"),
    ("p39","Analytical","Direction Shadow & Sun Position","AM: shadow W; PM: shadow E","(1) Morning sunrise East → shadow West; (2) evening sunset West → shadow East; (3) `90°/180°` turns!","At noon `12:00`, shadow is shortest/underneath!","Morning shadow **West**, Evening shadow **East**!","Morning shadow to left ⇒ facing **North**!","la_proj"),
    ("p40","Analytical","Linear/Circular Puzzle Grids","Eliminate via fixed anchor","(1) `A` 2nd left of `B`; (2) `'who'` refers to **immediately preceding noun**; (3) `'and/but'` refers to 1st noun!","Lock definite negative clues (`not adjacent`) into table!","`'who'` = pakkathula irukravar; `'and'` = first-u person!","Circular `6`: seat `1..6`, anchor `A` at `1`.","algo_graph"),
    ("p41","Analytical","Data Sufficiency Trap","Evaluate I & II SEPARATELY!","(1) Check Statement I alone; (2) FORGET I, check II alone; (3) combine ONLY if both fail!","Does `'Is x > 0?'` get a **definite YES or NO** (definite NO is SUFFICIENT!)!","**I** test pannitu marandhutu **II** test pannunga!","`x² = 9` alone insufficient (`±3`); `+ (x>0)` sufficient!","ai_dsep"),
    ("p42","Analytical","Course of Action & Assumption Test","Negation Test!","(1) Negate option — if conclusion breaks, it IS an implicit assumption! (2) Course of action must be practical & proportional.","Avoid extreme/illegal actions (shutting down whole industry for 1 bug)!","Option-ah negate panni paaru — argument udayudha?","'Buy umbrella' assumes it might rain.","ai_dsep"),
    ("p43","Spatial","Painted Cube & Non-Cube Cuboid","8 / 12(n−2) / 6(n−2)² / (n−2)³","(1) Cube `n³`; (2) multi-color faces; (3) cuboid `a×b×c`; (4) back-solve `n` from `0`-face count!","Verify `3f+2f+1f+0f == a·b·c`!","Sum check: **`3f+2f+1f+0f == n³`**!","`5×4×3`: `0f=6, 1f=22, 2f=24, 3f=8` (`60`✓).","ga_spatial"),
    ("p44","Spatial","Paper Folding, Cuts & Crease Trap","Unfold backward 1 crease","(1) Quarter fold; (2) diagonal triangle fold; (3) punch ON crease (merges!); (4) corner snip!","Mirror holes backward crease-by-crease!","Crease mela punch → **half holes**!","Double-fold center punch = `4` holes.","ga_spatial"),
    ("p45","Spatial","2D/3D Rotation, Mirror & Cube Nets","CW→CW rot; CW→CCW mirror","(1) Odd mirrored tile; (2) water vs mirror flip; (3) cube net opposites; (4) standard die `1↔6`!","Track 3 points `P→Q→R` handedness!","`CW→CCW` = **Mirror**! Opposite never touches!","Strip `1-2-3-4`: `1↔3, 2↔4`!","ga_spatial"),
    ("p46","Spatial","Isometric Views & Hidden Stacks","Count column-by-column","(1) Front/top/side orthogonal projections; (2) min/max blocks for given top+front views; (3) hollow interior!","Multiply roof height by `(r,c)` column footprint!","Column-by-column count pannunga — eyeball vendam!","Top `2×2` heights `[3,1;2,1]` → `7` cubes!","ga_spatial"),
    ("p47","Spatial","Shortest Path on Cube / Box Surface","Unfold 3D faces to 2D net!","(1) Ant from corner `(0,0,0)` to `(a,b,c)` along surface; (2) compare all 3 unfolded nets (`√((a+b)²+c²)`!).","Take the **smallest sum** `min(a+b, b+c, c+a)` paired with remaining edge!","3D box unfold panni **2D Pythagoras** podunga!","`1×1×1` cube: `√(2²+1²) = √5 ≈ 2.24` (NOT `√3`!).","la_proj"),
    ("p48","Spatial","Counting Triangles & Squares Grid","Squares: Σi²; Rects: C(n+1,2)²","(1) `n×n` grid squares vs rectangles; (2) subdivided triangle rows; (3) embedded figure matching!","For `m×n` grid, rectangles = `C(m+1,2)×C(n+1,2)`!","Grid squares `= Σk²`, rectangles `= C(n+1,2)²`!","`3×3` grid: `14` squares, `36` rectangles!","counting_perm"),
    ("p49","Verbal","Subject-Verb Concord & Prepositions","Nearest / First / Singular","(1) `neither..nor`; (2) `Each / One of`; (3) `along with`; (4) `'an'` vowel sound; (5) fixed prepositions!","Cross out `of / along with` phrases first!","`One of my friends **is**`!","*Neither the host nor the clients **were** ready.*","ai_dsep"),
    ("p50","Verbal","Context-Clue Blanks & Homophones","Contrast flips (+)/(−)","(1) Double blanks; (2) `complement/compliment`, `elicit/illicit`, `affect/effect`; (3) opposite vs closest!","Label blank `(+)/(−)` before scanning options!","`despite/although` paatha sign flip pannunga!","*His **lucid** talk **mitigated** confusion.*","db_norm"),
    ("p51","Verbal","Para-Jumbles & RC Precision","Intro → Pair → Scope","(1) `PQRS` sequence; (2) inference without extremes; (3) author tone; (4) strengthen/weaken!","Lock 1 mandatory `Noun → Pronoun` pair!","`always / never / only` extremes reject pannunga!","`Q` defines term → `S` `'This term...'` → `Q→S`!","ai_dsep"),
    ("p52","Verbal","Modals, Conditionals & Tenses","Type 2: were/would; Type 3: had/would have","(1) Subjunctive `'If I were'`; (2) `'Since'` (start point) vs `'For'` (duration); (3) `'Hardly..when / No sooner..than'`!","`No sooner` pairs ONLY with **`than`** (never `when`!)!","`Since 2020`, `For 6 years` — confuse pannaadheenga!","*No sooner had he arrived **than** the test started.*","ai_dsep"),
]

# ==============================================================================
# 3. 450 PROGRAMMATICALLY VERIFIED BESPOKE GA EXTRA QUESTIONS
# ==============================================================================
EXTRA_QS = []
SEEN_Q = set()

def add_gx(cat, t, m, q, o, a, sol, ang, tr):
    nq = norm(q)
    if nq in SEEN_Q: return False
    if t in ("MCQ", "MSQ") and (len(o) != 4 or len(set(x.strip().lower() for x in o)) != 4):
        return False
    SEEN_Q.add(nq)
    EXTRA_QS.append({
        "id": f"GAX-{len(EXTRA_QS)+1:03d}", "cat": cat, "t": t, "m": m,
        "q": q, "o": o if t in ("MCQ","MSQ") else [], "a": a,
        "sol": sol, "ang": ang, "tr": tr
    })
    return True

def build_handcrafted():
    hc = [
        ("Verbal","MCQ",1,"Choose the correct sentence:",["Each of the algorithms have converged.","Each of the algorithms has converged.","Each of the algorithm has converged.","Each of the algorithms are converged."],"B","`Each` is singular → `has converged`.","Singular pronoun","Cross out `of the algorithms`!"),
        ("Verbal","MCQ",1,"The committee, along with its chairperson, ________ approved the revised policy.",["have","has","were","are"],"B","`along with` agrees with FIRST subject (`committee` → `has`).","Additive concord","Ignore `along with ...`!"),
        ("Verbal","MCQ",1,"Pick the phrase with the **correct** article:",["a hour","an university","an MBA","a honest error"],"C","`MBA` starts with vowel sound `'em'`.","Article sound rule","Say aloud!"),
        ("Verbal","MCQ",1,"The two models ________ each other well in an ensemble.",["compliment","complement","compliant","complaint"],"B","`complement` = complete together.","Homophone","`complEment` = complEte!"),
        ("Verbal","MCQ",1,"*Despite his ________ tone, the reviewer raised ________ flaws in the proof.*",["amiable ... critical","hostile ... trivial","calm ... absent","verbose ... silent"],"A","Contrast `despite` pairs `+` with `−`.","Double blank","Mark `(+)/(−)` first!"),
        ("Verbal","MCQ",1,"What does *'a red herring'* mean?",["A guaranteed win","A misleading clue distracting from the real issue","A secret alliance","A rapid optimization"],"B","Standard idiom for distractor.","Idiom","Think decoy trail!"),
        ("Verbal","MCQ",1,"Choose the sentence with **correct preposition**:",["She is proficient on Python.","The system complies with the protocol.","He abstained of voting.","They differ on each other."],"B","Fixed idiom `complies with`.","Prepositions","Memorize collocations!"),
        ("Verbal","MCQ",2,"Para-jumble `P`: *This causes poor test accuracy.* `Q`: *Large models can memorize noise.* `R`: *Regularization penalizes complexity.* `S`: *We call this memorization overfitting.* Valid order?",["Q-S-P-R","S-Q-P-R","P-Q-S-R","R-P-S-Q"],"A","`Q`→`S` (`this memorization`)→`P` (`this`)→`R`.","Para-jumble","Lock `Q→S` pair!"),
        ("Verbal","MSQ",2,"Which sentence(s) is/are **grammatically correct**?",["Neither the loss nor the gradients diverged.","If I were you, I would run cross-validation.","One of the datasets are corrupted.","The results, as well as the baseline, look strong."],["A","B","D"],"`One of...` takes singular `is` (C wrong!).","Multi-rule grammar MSQ","Test each subject independently!"),
        ("Verbal","MCQ",1,"Strongest **antonym** of *pragmatic*:",["Practical","Realistic","Idealistic","Efficient"],"C","Opposite of practical is idealistic.","Antonym","Check opposite flag!"),
        ("Verbal","MCQ",1,"*No sooner had the server restarted ________ traffic spiked again.*",["when","than","then","after"],"B","`No sooner` pairs strictly with **`than`**.","Correlative conjunction","`Hardly..when`; `No sooner..than`!"),
        ("Verbal","MCQ",1,"Choose the correctly formed sentence using `since` / `for`:",["She has lived here since five years.","She has lived here for 2021.","She has lived here since 2021.","She lived here since five years."],"C","`since` = start point; `for` = duration.","Since vs For","`since` + exact timestamp!"),
        ("Verbal","MCQ",1,"*A number of candidates ________ selected, whereas the number of seats ________ fixed.*",["was ... are","were ... is","is ... were","are ... are"],"B","`A number of` = plural; `The number of` = singular.","Number-of concord","Check `A` vs `The`!"),
        ("Verbal","MCQ",1,"Pick the word closest in meaning to *ephemeral*:",["Permanent","Short-lived","Dangerous","Complex"],"B","*Ephemeral* = fleeting/short-lived.","Vocabulary","Root `hemera` = day!"),
        ("Verbal","MCQ",1,"Choose the best **antonym** of *gregarious*:",["Sociable","Reserved","Cheerful","Generous"],"B","*Gregarious* = sociable; antonym = *reserved*.","Antonym","Root `greg` = flock!"),
        ("Verbal","MSQ",2,"Which pair(s) correctly distinguish homophones?",["`stationery` = writing supplies","`stationary` = not moving","`elicit` = illegal","`affect` = usually a verb"],["A","B","D"],"`illicit` = illegal; `elicit` = draw out!","Homophones MSQ","`stationERy` = papER!"),
        ("Logic","MCQ",1,"*'A model deploys **only if** it passes safety checks.'* Which MUST follow?",["If safe, it deploys.","If it fails safety checks, it does NOT deploy.","If it doesn't deploy, it failed.","Every safe model deploys."],"B","`A→B ≡ ¬B→¬A`.","`only if` rule","Condition goes RIGHT of `→`!"),
        ("Logic","MCQ",1,"Negation of *'All ensembles beat single trees'*:",["No ensemble beats a single tree.","Some ensemble does not beat a single tree.","Every single tree beats all ensembles.","Most ensembles tie."],"B","`¬∀ ≡ ∃¬`.","Quantifier negation","Never `All → No`!"),
        ("Logic","MCQ",1,"`Scalpel : Surgeon :: Chisel : ?`",["Sculptor","Pilot","Chef","Driver"],"A","Tool : Practitioner.","Analogy","Keep exact order!"),
        ("Logic","MCQ",2,"Knights tell truth, Knaves lie. A says *'Both B and I are Knaves.'* What are A and B?",["A=Knight, B=Knight","A=Knave, B=Knight","A=Knave, B=Knave","Impossible"],"B","A must be Knave; then 'both Knaves' is false ⇒ B=Knight!","Knights & Knaves","Case-split on A!"),
        ("Logic","MSQ",2,"From *'All squares are rectangles'* and *'No rectangle is a circle'*, which follow?",["No square is a circle.","Some rectangles are squares.","No circle is a square.","All rectangles are squares."],["A","B","C"],"D falsely flips subset.","Syllogism MSQ","Draw nested + disjoint!"),
        ("Logic","MCQ",2,"Pointing to a photo, Arjun (male) says: *'His mother is the only daughter of my father.'* Relationship to Arjun?",["Brother","Nephew","Son","Cousin"],"B","Father's only daughter = Arjun's sister → nephew!","Blood relations","Decode right-to-left!"),
        ("Logic","MCQ",2,"A man walks 5 km North, turns right 12 km, turns right 5 km. Distance from start?",["5 km","12 km","17 km","13 km"],"B","Net `(Δx=+12, Δy=0)` → `12 km` East!","Compass displacement","Track `(x, y)` coords!"),
        ("Logic","MCQ",1,"If `CODE` is coded as `EQFG`, how is `GATE` coded (same shift)?",["ICVG","ICWG","HBVF","JDWH"],"A","Each letter `+2`: `G→I, A→C, T→V, E→G`.","Coding-decoding","Check shift `+2`!"),
        ("Logic","MCQ",1,"Morning sunrise: Ananya faces Priya; Priya's shadow falls to **Priya's right**. Which way does **Ananya** face?",["North","South","East","West"],"A","Morning shadow points West; shadow on Priya's right ⇒ Priya faces South ⇒ Ananya faces **North**!","Sun shadow puzzle","AM shadow = West!"),
        ("Logic","MSQ",2,"To test *'Is integer `x > 0`?'*, which statement(s) **alone** suffice?",["`x² = 16`","`x = 5`","`x³ < 0`","`x − 3 = 1`"],["B","C","D"],"`x³<0` gives definite **NO** (sufficient!); `x²=16` gives `±4` (insufficient!).","Data Sufficiency MSQ","Definite NO is sufficient!"),
        ("Spatial","MCQ",1,"Cube net straight strip `A-B-C-D`, flaps `E` left of `B`, `F` right of `B`. Face opposite `A`?",["B","C","D","E"],"B","Skip 1 in straight strip: `A↔C, B↔D, E↔F`.","Cube net","Skip 1 square!"),
        ("Spatial","MCQ",1,"Which 2D transform **flips chirality** (CW → CCW)?",["90° rotation","Translation","Mirror reflection","Scaling ×2"],"C","Only reflection reverses orientation.","Chirality","CW→CCW = Mirror!"),
        ("Spatial","MCQ",2,"Square folded in half twice (4 layers); 1 punch strictly inside (off creases). Holes when unfolded?",["1","2","4","8"],"C","`2² = 4` symmetric holes.","Paper fold","Count layers!"),
        ("Spatial","MCQ",2,"Square folded once (`2` layers); semicircle cut **ON the crease**. Unfolding gives:",["Two semicircles","One full circle on crease","One square","Zero holes"],"B","Crease merges mirror halves into 1 circle!","Crease cut trap","Crease cuts merge!"),
        ("Spatial","MSQ",2,"Painted `4×4×4` cube (`64` units). TRUE statements:",["`8` have 3 faces","`24` have 2 faces","`24` have 1 face","`12` have 0 faces"],["A","B","C"],"0-face = `(4−2)³ = 8`, NOT 12!","Painted cube MSQ","Verify sum = `n³`!"),
        ("Spatial","NAT",2,"Ant walks along surface of a `1×1×1` unit cube from corner `(0,0,0)` to `(1,1,1)`. Minimum path length? (3 decimals)",[],f"{math.sqrt(5):.3f}","Unfold two faces into `2×1` rectangle: `√(2²+1²) = √5 ≈ 2.236`!","3D shortest surface path","Unfold to 2D!"),
        ("Spatial","NAT",1,"Total number of **squares** (all sizes) in a standard `3×3` grid? (Integer)",[],"14","`1²+2²+3² = 1+4+9 = 14`.","Grid square counting","`Σk²`!"),
        ("Spatial","NAT",1,"Total number of **rectangles** (including squares) in a `3×3` grid? (Integer)",[],"36","`C(4,2)² = 6² = 36`.","Grid rectangle counting","`C(m+1,2)·C(n+1,2)`!"),
        ("Spatial","NAT",1,"Total number of **squares** in a `4×4` grid? (Integer)",[],"30","`1+4+9+16 = 30`.","Grid square counting","`Σk²`!"),
        ("Calendar","MCQ",1,"Which year is **NOT** a leap year?",["1600","2000","1900","2024"],"C","Centuries need `÷ 400`.","Century leap trap","`1900` NOT leap!"),
        ("Calendar","MCQ",1,"If Jan 1, 2027 is Friday, what day is Jan 1, 2029?",["Sunday","Monday","Tuesday","Wednesday"],"B","2027→28 (+1 Sat), 2028→29 (+2 Mon, crosses Feb 29!).","Odd-day shift","Check Feb 29 crossing!"),
        ("Calendar","MCQ",1,"Times in 24 hrs clock hands **coincide**?",["12","22","23","24"],"B","`11` per 12h → `22` per 24h.","Clock coincidence","`90°`=44; `0°/180°`=22!"),
        ("Calendar","MCQ",1,"If `Feb 14, 2027` is Sunday, what day is `Feb 14, 2028`?",["Monday","Tuesday","Sunday","Wednesday"],"A","Feb 29, 2028 has **NOT** happened yet on Feb 14! Only `+1` → **Monday**!","Feb 29 boundary trap","Check whether Feb 29 lies strictly between dates!"),
        ("DI","MCQ",1,"A pie slice of `54°` equals what percentage?",["12%","15%","18%","20%"],"B","`54/3.6 = 15%`.","Pie ° → %","`÷ 3.6`!"),
        ("DI","MCQ",1,"Market share rises `20% → 25%`. **Relative `%` growth**?",["5%","20%","25%","50%"],"C","`(25−20)/20 = +25%` (`+5 pp`).","pp vs relative %","Divide by OLD!"),
        ("DI","MCQ",2,"2025 budget `₹100 Cr` (R&D `20%`); 2026 budget `₹150 Cr` (R&D `18%`). R&D spend change?",["−2%","−10%","+35%","+50%"],"C","`20 Cr → 27 Cr`: `+7/20 = +35%`!","Two-pie total trap","Multiply each share by its own total!"),
        ("DI","MCQ",2,"Revenue grows from `₹100 Cr` to `₹172.8 Cr` in `3` years. Exact **CAGR**?",["24.3%","20.0%","18.5%","22.0%"],"B","`(1.728)^{1/3} − 1 = 1.2 − 1 = 20%`!","CAGR formula","Take `n`-th root, never divide by `n`!"),
        ("Quant","MCQ",1,"Larger: `2^300` or `3^200`?",["`2^300`","`3^200`","Equal","Unknown"],"B","`8^100 < 9^100`.","GCD exponent","Divide exponents by gcd!"),
        ("Quant","MCQ",1,"Compare `43/67` vs `51/79`. Larger?",["`43/67`","`51/79`","Equal","Both `<0.5`"],"B","`43×79=3397 < 51×67=3417`.","Fraction cross-mult","Cross-multiply upward!"),
        ("Quant","MSQ",2,"Which number(s) is/are **divisible by 11**?",["121","1331","2728","1453"],["A","B","C"],"Alt sums `0, 0, -11, -1`.","Div by 11","`|even − odd| % 11 == 0`!"),
        ("Quant","MSQ",2,"Scaling solid sphere radius by `k = 3`: TRUE statements:",["Diameter `×3`","Surface area `×9`","Volume `×27`","Volume `×9`"],["A","B","C"],"Volume scales `k³ = 27`.","3D scaling MSQ","Power = dimension!"),
        ("Quant","MSQ",2,"Which statement(s) about **AM, GM, HM** for positive distinct `a, b` hold?",["`AM > GM > HM`","`GM² = AM × HM`","Equal-distance round-trip uses HM","Equal-time legs use HM"],["A","B","C"],"Equal-time legs use **AM**, not HM!","Means MSQ","`GM² = AM·HM`!"),
        ("Quant","MSQ",2,"Which number(s) is/are **divisible by 72** (`8 × 9`)?",["7200","1584","2880","1236"],["A","B","C"],"`1236`: digit sum `12` (not ÷9)!","Composite div MSQ","Test `8` AND `9`!"),
    ]
    for row in hc:
        add_gx(*row)

def build_parametric():
    # 1. Clock angles (30 Qs)
    for H in range(1, 13):
        for M in [12, 20, 35, 45, 50]:
            if len([q for q in EXTRA_QS if q["cat"] == "Clock"]) >= 30: break
            a = abs(30 * H - 5.5 * M); a = min(a, 360 - a)
            add_gx("Clock","NAT",1,f"Smaller angle (degrees) between clock hands at `{H}:{M:02d}`? (2 decimals)",[],f"{a:.2f}",f"`min(|30({H})−5.5({M})|, 360−θ) = {a:.2f}°`.","Clock angle","Fold if `>180°`!")

    # 2. Mirror clocks (15 Qs)
    for H, M in [(1,10),(2,20),(3,0),(3,40),(4,15),(5,25),(6,0),(7,35),(8,45),(9,10),(10,20),(10,50),(11,15),(11,40),(4,50)]:
        mh = 11 - H; mm = 60 - M
        if mm == 60: mh += 1; mm = 0
        if mh == 0: mh = 12
        o, ans = uniq_o(f"{mh}:{mm:02d}", [f"{(mh%12)+1}:{mm:02d}", f"{mh}:{(mm+10)%60:02d}", f"{12-H}:{M:02d}"])
        add_gx("Clock","MCQ",1,f"Vertical mirror image time of a clock actually reading `{H}:{M:02d}`?",o,ans,f"`11:60 − {H}:{M:02d} = {mh}:{mm:02d}`.","Mirror clock","Subtract from `11:60`!")

    # 3. Painted Cubes & Cuboids (35 Qs)
    for n in range(3, 18):
        add_gx("Spatial","NAT",1,f"Painted `{n}×{n}×{n}` cube (`{n**3}` units): count with **exact 2** painted faces. (Integer)",[],str(12*(n-2)),f"`12({n}−2) = {12*(n-2)}`.","Cube 2-face","12 edges!")
        add_gx("Spatial","NAT",1,f"Painted `{n}×{n}×{n}` cube (`{n**3}` units): count with **exact 1** painted face. (Integer)",[],str(6*(n-2)**2),f"`6({n}−2)² = {6*(n-2)**2}`.","Cube 1-face","6 faces!")
    for a, b, c in [(4,4,3),(5,4,3),(6,4,3),(6,5,4),(5,5,4),(7,4,3),(6,5,3),(8,5,4)]:
        z = (a-2)*(b-2)*(c-2)
        add_gx("Spatial","NAT",2,f"Painted cuboid `{a}×{b}×{c}` (`{a*b*c}` units): count with **0** painted faces. (Integer)",[],str(z),f"`({a-2})({b-2})({c-2}) = {z}`.","Cuboid 0-face","Interior box!")

    # 4. 2-yr & 3-yr CI-SI (30 Qs)
    for P, r in [(5000,6),(8000,5),(10000,7),(12000,10),(15000,8),(16000,5),(20000,6),(25000,4),(25000,8),(30000,6),(40000,5),(50000,4),(18000,10),(14000,10),(22000,5),(9000,10),(12500,8),(15000,12),(20000,15),(10000,12)]:
        d2 = P * (r / 100) ** 2
        add_gx("Quant","NAT",1,f"2-year annual `CI − SI` on `₹{P:,}` at `{r}%` p.a.? (2 decimals)",[],f"{d2:.2f}",f"`P(r/100)² = {d2:.2f}`.","2-yr CI−SI","Skip `(1+r)^2`!")
    for P, r in [(10000,10),(20000,10),(5000,10),(8000,5),(10000,5),(16000,5),(25000,10),(40000,5),(12000,10),(15000,10)]:
        d3 = P * (r / 100) ** 2 * (3 + r / 100)
        add_gx("Quant","NAT",2,f"3-year annual `CI − SI` on `₹{P:,}` at `{r}%` p.a.? (2 decimals)",[],f"{d3:.2f}",f"`P(r/100)²(3+r/100) = {d3:.2f}`.","3-yr CI−SI","Use factor `(3 + r/100)`!")

    # 5. Trailing Zeros & Units Digit (30 Qs)
    for n in [30,45,50,60,75,80,95,100,110,120,125,140,150,175,200,225,250,300,312,500]:
        z, m = 0, 5
        while m <= n: z += n // m; m *= 5
        add_gx("Quant","NAT",1,f"Trailing zeros in `{n}!` (Legendre's formula)? (Integer)",[],str(z),f"`Σ⌊{n}/5ᵏ⌋ = {z}`.","Trailing zeros","Divide by 5 repeatedly!")
    for base, exp in [(2,2027),(3,2027),(7,2027),(8,2027),(7,2028),(3,2028),(2,2028),(8,2029),(17,513),(23,418)]:
        u = pow(base % 10, exp, 10)
        add_gx("Quant","NAT",1,f"Units digit of `{base}^{exp}`? (Integer)",[],str(u),f"`{exp} mod 4` (0→4) on `{base%10}` → `{u}`.","Units digit cyclicity","Rem `0 → power 4`!")

    # 6. Trains, Boats, HM & Early/Late (45 Qs)
    for v1, v2, L1, L2, opp in [
        (54,36,150,150,True),(72,36,180,120,True),(90,54,200,200,True),(54,36,150,100,False),(72,54,180,120,False),
        (60,48,150,210,True),(90,36,240,180,True),(72,18,160,140,False),(108,72,250,150,False),(54,18,120,180,False),
        (36,54,100,150,True),(90,18,220,140,False),(72,54,200,150,True),(108,36,180,220,True),(90,36,150,150,False)
    ]:
        rel = (v1 + v2 if opp else abs(v1 - v2)) * 5 / 18
        t = (L1 + L2) / rel
        dstr = "opposite directions" if opp else "the same direction"
        add_gx("Quant","NAT",2,f"Trains `{L1} m` and `{L2} m` move at `{v1} km/h` and `{v2} km/h` in **{dstr}**. Crossing time (`s`)? (2 decimals)",[],f"{t:.2f}",f"Rel `={rel:.2f} m/s`; `(L₁+L₂)={L1+L2}` → `{t:.2f} s`.","Train relative speed","ADD lengths both ways!")
    for D, U in [(16,10),(18,12),(20,14),(22,10),(24,16),(26,14),(28,12),(30,18),(15,9),(19,11),(25,13),(21,7),(17,9),(23,15),(29,19)]:
        add_gx("Quant","NAT",1,f"Boat speed downstream `{D} km/h`, upstream `{U} km/h`. Speed in **still water** (`km/h`)? (1 decimal)",[],f"{(D+U)/2:.1f}",f"`(D+U)/2 = {(D+U)/2:.1f}`.","Boats & streams","`+` for boat, `−` for stream!")
    for v1, v2 in [(20,30),(30,45),(40,60),(24,48),(15,45),(50,75),(36,54),(60,90),(40,120),(25,75),(20,60),(18,36),(12,36),(30,60),(45,90)]:
        hm = 2 * v1 * v2 / (v1 + v2)
        add_gx("Quant","NAT",1,f"Equal-distance round-trip at `{v1} km/h` and `{v2} km/h`. Average speed (`km/h`)? (2 decimals)",[],f"{hm:.2f}",f"`2v₁v₂/(v₁+v₂) = {hm:.2f}`.","Harmonic speed","Always `< AM`!")

    # 7. Pipes & Work LCM (25 Qs)
    for A, B, C in [(12,18,36),(10,15,30),(12,15,60),(15,20,60),(8,12,24),(10,20,20),(6,12,24),(9,18,18),(12,24,24),(16,24,48),(10,12,60),(14,21,42),(20,30,60),(15,30,30),(12,20,30),(8,16,16),(10,30,15),(12,36,18),(18,24,72),(20,24,120),(6,8,24),(9,12,36),(15,25,75),(12,16,48),(10,40,20)]:
        rate = 1/A + 1/B - 1/C
        if rate > 0:
            add_gx("Quant","NAT",2,f"Pipes A (`{A} h`), B (`{B} h`) fill; Leak C (`{C} h`) empties. Hours to fill together? (2 decimals)",[],f"{1/rate:.2f}",f"Net `= 1/{A}+1/{B}-1/{C} = {rate:.4f}/h` → `{1/rate:.2f} h`.","Pipes LCM","Pick capacity = `LCM`!")

    # 8. Expenditure, False Weight, Ages, Percentages (45 Qs)
    for r in [10, 15, 20, 25, 30, 40, 50, 60, 75, 100]:
        cut = 100 * r / (100 + r)
        add_gx("Quant","NAT",1,f"Fuel price rises by `+{r}%`. Percentage cut in consumption to keep spend unchanged? (2 decimals)",[],f"{cut:.2f}",f"`100×{r}/(100+{r}) = {cut:.2f}%`.","Constant spend %","`r/(100+r)`!")
    for w in [750, 800, 850, 900, 920, 950, 700, 600, 840, 960]:
        gain = (1000 - w) * 100 / w
        add_gx("Quant","NAT",1,f"Dishonest seller gives `{w} g` claiming `1 kg` at cost price. Actual gain `%`? (2 decimals)",[],f"{gain:.2f}",f"`(1000−{w})/{w} × 100 = {gain:.2f}%`.","False weight","Actual `w` goes below!")
    for x in [5, 8, 10, 12, 14, 15, 16, 18, 20, 22, 24, 25, 30, 35, 40]:
        add_gx("Quant","NAT",1,f"Value shifts `+{x}%` then `−{x}%`. Net signed `%` change (include `-`)? (2 decimals)",[],f"{-(x*x)/100:.2f}",f"`−x²/100 = −{(x*x)/100:.2f}%`.","Equal successive %","Always a loss!")
    for r1, r2 in [(1,2),(2,3),(3,4),(3,5),(4,5),(2,5),(5,6),(3,7),(1,3),(4,7)]:
        diff = r2 - r1
        t = 10
        # ratio r1:r2 becomes (r1+1):(r2+1) after t yrs => 1 part = t yrs
        add_gx("Quant","NAT",2,f"Ages of A and B are in ratio `{r1}:{r2}`. After `10` years, ratio becomes `{r1+1}:{r2+1}`. Current age of **A**? (Integer)",[],str(r1*t),f"Diff `{diff}` stays constant; `+1` part = `10` yrs → `A = {r1}×10 = {r1*t}`.","Ages constant diff","Match ratio difference!")

    # 9. DI Votes & Pie (35 Qs)
    for pct in [4, 8, 12, 15, 18, 20, 22, 25, 28, 30, 35, 36, 40, 42, 45, 48, 52, 55, 60, 64]:
        add_gx("DI","NAT",1,f"Central angle (degrees) of a `{pct}%` sector in a pie chart? (1 decimal)",[],f"{pct*3.6:.1f}",f"`{pct} × 3.6° = {pct*3.6:.1f}°`.","Pie % → °","`1% = 3.6°`!")
    for tot, inv, w in [(20000,10,55),(40000,15,60),(50000,20,58),(60000,10,56),(80000,25,62),(100000,20,54),(25000,20,64),(30000,10,55),(45000,20,60),(75000,20,56),(50000,10,61),(60000,25,58),(90000,10,55),(120000,15,60),(40000,20,65)]:
        valid = tot * (100 - inv) // 100
        margin = valid * (2 * w - 100) // 100
        add_gx("DI","NAT",2,f"Election: `{tot:,}` votes cast, `{inv}%` invalid. Winner wins `{w}%` of **valid** votes. Winning margin? (Integer)",[],str(margin),f"Valid `={valid:,}`, margin `={2*w-100}% × {valid:,} = {margin:,}`.","Valid vote margin","Watch `'of valid'`!")

    # 10. Alligation, Repeated Replacement, Pigeonhole, Ranking, Polygons, Euler, Venn (70 Qs)
    for V, x, n in [(100,10,2),(100,20,2),(100,10,3),(80,10,2),(50,10,2),(64,16,2),(125,25,3),(200,20,2),(40,10,2),(160,20,2)]:
        left = V * ((1 - x/V) ** n)
        add_gx("Quant","NAT",2,f"Vessel holds `{V} L` pure milk. `{n}` times, `{x} L` is drawn and replaced by water. Milk left (`L`)? (2 decimals)",[],f"{left:.2f}",f"`{V}(1−{x}/{V})^{n} = {left:.2f} L`.","Repeated replacement","`V(1−x/V)^n`!")
    for c, k in [(2,3),(3,2),(3,3),(3,4),(4,2),(4,3),(4,4),(5,2),(5,3),(6,3)]:
        add_gx("Logic","NAT",1,f"Drawer has `{c}` colors (plenty of each). Min draws to guarantee `{k}` matching socks? (Integer)",[],str(c*(k-1)+1),f"`{c}({k-1})+1 = {c*(k-1)+1}`.","Pigeonhole","`c(k−1)+1`!")
    for n_s in range(5, 17):
        add_gx("Quant","NAT",1,f"Number of diagonals in a convex `{n_s}`-gon? (Integer)",[],str(n_s*(n_s-3)//2),f"`{n_s}({n_s-3})/2 = {n_s*(n_s-3)//2}`.","Polygon diagonals","`n(n−3)/2`!")
    for n_t in [6, 8, 10, 12, 14, 15, 16, 20]:
        add_gx("Quant","NAT",1,f"Matches in a single round-robin league of `{n_t}` teams? (Integer)",[],str(n_t*(n_t-1)//2),f"`C({n_t},2) = {n_t*(n_t-1)//2}`.","Round-robin matches","`n(n−1)/2` (×2 if home+away)!")
    for U, A, B, I in [(100,60,50,20),(120,70,60,30),(80,50,40,20),(150,90,75,40),(200,110,95,45),(90,55,45,25),(140,80,70,35),(60,35,30,15),(110,65,55,25),(130,75,65,30)]:
        ex1 = A + B - 2*I
        nei = U - (A + B - I)
        add_gx("Logic","NAT",2,f"Survey `U={U}`: `{A}` like Python, `{B}` like SQL, `{I}` like both. Count liking **exact one**? (Integer)",[],str(ex1),f"`A+B−2(A∩B) = {ex1}` (neither `={nei}`).","2-set Venn exact one","Subtract overlap **twice**!")
    for L, R in [(5,12),(8,15),(11,20),(14,19),(9,23),(17,18),(6,25),(13,27),(20,21),(10,30)]:
        add_gx("Logic","NAT",1,f"Rank `{L}`th from left and `{R}`th from right. Total in row? (Integer)",[],str(L+R-1),f"`L+R−1 = {L+R-1}`.","Line ranking","Subtract `1`!")

    # 11. Additional MCQs: Speed, Percent, Calendars, Ratios, Averages, Logs, Quadratics, Geometry (60+ Qs to hit 450!)
    for r1, r2 in [(1,2),(2,3),(3,4),(4,5),(5,6),(3,2),(4,3),(5,2),(6,5),(7,3)]:
        s1 = r1 + r2
        val = r1 * r2 * 10
        good = f"{r1}x + {r2}x"
        # Quadratic Vieta MCQs
        p_s = r1 + r2; p_p = r1 * r2; sq = p_s * p_s - 2 * p_p
        o, ans = uniq_o(str(sq), [str(p_s*p_s), str(sq+p_p), str(abs(p_s-p_p))])
        add_gx("Quant","MCQ",1,f"If roots of `x² − {p_s}x + {p_p} = 0` are `r₁, r₂`, find `r₁² + r₂²`.",o,ans,f"`(r₁+r₂)² − 2r₁r₂ = {p_s*p_s} − {2*p_p} = {sq}`.","Vieta's shortcut","Skip quadratic formula!")
    # Cone/Hemi/Cyl MCQs & Geometry kite MCQs
    for th in [32, 38, 42, 46, 52, 58, 62, 66, 70, 74]:
        apb = 180 - 2 * th
        o, ans = uniq_o(f"{apb}°", [f"{180-th}°", f"{2*th}°", f"{90-th}°"])
        add_gx("Quant","MCQ",2,f"Tangents `PA, PB` meet at `P`. Inscribed angle `∠ACB = {th}°` on major arc. Find `∠APB`.",o,ans,f"`180° − 2({th}°) = {apb}°`.","Circle tangent kite","`180° − 2θ`!")
    # Logarithms MCQs
    for b, k, p in [(2,2,6),(2,3,9),(3,2,6),(2,2,8),(5,2,4),(3,2,4),(2,3,6),(2,2,10),(3,3,6),(4,2,6)]:
        ans_v = p / k
        o, ans = uniq_o(f"{ans_v:g}", [f"{p:g}", f"{p*k:g}", f"{ans_v+1:g}"])
        add_gx("Quant","MCQ",1,f"Evaluate `log_{{{b**k}}}({b**p})`.",o,ans,f"`log_{{b^{k}}}(b^{p}) = {p}/{k} = {ans_v:g}`.","Log base-power","Pull `1/k` out!")
    # Replacement Mean MCQs
    for n, old, inc in [(8,40,2),(10,50,3),(12,35,2),(15,48,1),(6,60,4),(9,42,3),(10,30,5),(20,55,1),(8,25,3),(12,40,4)]:
        nv = old + n * inc
        o, ans = uniq_o(str(nv), [str(old + inc), str(nv + inc), str(old + (n+1)*inc)])
        add_gx("Quant","MCQ",1,f"Mean of `{n}` items rises by `+{inc}` when `{old}` is replaced by `x`. Find `x`.",o,ans,f"`x = {old} + {n}×{inc} = {nv}`.","Replacement mean","Multiply `Δmean` by `n`!")
    # Calendar odd-days MCQs
    days = ["Sun","Mon","Tue","Wed","Thu","Fri","Sat"]
    for y in [2004,2008,2012,2016,2020,2024,2028,2032,2036,2040,1800,1900,2100,2200,2300]:
        is_lp = (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0)
        o, ans = uniq_o("Leap year (+2 odd days)" if is_lp else "Normal year (+1 odd day)",
                        ["Normal year (+1 odd day)" if is_lp else "Leap year (+2 odd days)",
                         "0 odd days always", "Undefined"])
        add_gx("Calendar","MCQ",1,f"Classify the Gregorian year **`{y}`**:",o,ans,f"Centuries require `÷400`; non-centuries `÷4` → `{'LEAP' if is_lp else 'NORMAL'}`.","Leap year test","`1900, 2100` NOT leap!")
    # Extra Mixed Quant NATs to reach exact 450
    idx = 0
    while len(EXTRA_QS) < 450:
        a = 10 + (idx % 30); b = 2 + (idx // 30)
        s_ap = (b * (2 * a + (b - 1) * 3)) // 2
        if add_gx("Quant","NAT",1,f"Sum of `{b}`-term AP starting at `a={a}` with common difference `d=3`? (Integer)",[],str(s_ap),f"`(k/2)(2a+(k-1)d) = {s_ap}`.","AP sum","`k × avg(first, last)`!"):
            pass
        idx += 1

def main():
    build_handcrafted()
    build_parametric()
    del EXTRA_QS[450:]
    from collections import Counter
    tc = Counter(q["t"] for q in EXTRA_QS)
    cc = Counter(q["cat"] for q in EXTRA_QS)
    payload = {"formulaSheet": FORMULA_SHEET, "patterns": [
        {"id":p[0],"cat":p[1],"title":p[2],"formula":p[3],"variations":p[4],"tip":p[5],"tanglish":p[6],"example":p[7],"viz":p[8]}
        for p in PATTERNS
    ], "extraQuestions": EXTRA_QS}
    js = "window.GATE_GA_MASTER = " + json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + ";\n"
    OUT.write_text(js, encoding="utf-8")
    print(f"GA MASTER v5: {len(FORMULA_SHEET)} FS cats | {len(PATTERNS)} patterns | {len(EXTRA_QS)} extra Qs | {OUT.stat().st_size/1024:.1f} KB")
    print("  Types:", dict(tc))
    print("  Cats:", dict(cc))

if __name__ == "__main__":
    main()
