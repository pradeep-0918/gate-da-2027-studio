"""
GATE DA 2027 Studio v6 — General Aptitude Master Lab Upgrade
Imports v5 generator and cleanly upgrades data/ga_master.js to:
  1. formulaSheet: 18 comprehensive printable categories (up from 16!)
  2. patterns: 52 patterns wired to the 5 brand-new animated GA visualizers
     (ga_boats, ga_work_pipes, ga_alligation, ga_cisi, ga_cube_net!)
  3. extraQuestions: 550 verified bespoke GA Qs (+100 rich Verbal, MSQ, DI,
     Spatial, Logic, Boats, Alligation, Work/Pipes & Cube Net Qs!)
"""
import importlib.util, json, math, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "ga_master.js"

# Load v5 generator cleanly
spec = importlib.util.spec_from_file_location("v5", ROOT / "scripts" / "build_ga_master_v5.py")
v5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v5)

def build_v6_extra_fs():
    return [
        {"cat": "17. Speed / Boats / Trains / Pipes Quick Table", "items": [
            ["`km/h ↔ m/s` instant anchors", "`18→5`, `36→10`, `54→15`, `72→20`, `90→25`, `108→30 m/s`!"],
            ["Round-trip boat time (`D=b+s, U=b−s`)", "$T = \\frac{d}{b+s} + \\frac{d}{b-s} = \\frac{2bd}{b^2-s^2}$ (ALWAYS `> 2d/b`!)"],
            ["Two-pipe + leak tank formula", "LCM capacity $L$; net rate $= L/A + L/B - L/C$ → clean integer arithmetic"],
            ["Alternate-hour pipes (`A` fills, `B` drains)", "Do NOT divide by 2-hr net blindly! Reserve **last full fill** of `A` first!"],
            ["Train length vs platform / tunnel", "Add lengths for BOTH same & opposite crossing; pole/man = `L` only"],
            ["Meeting-point ratio (`t_A, t_B` after meeting)", "$\\frac{v_A}{v_B} = \\sqrt{\\frac{t_B}{t_A}}$ (reverse root ratio!)"],
        ]},
        {"cat": "18. Verbal Confusables, Prepositions & Roots", "items": [
            ["`affect` vs `effect`", "`affect` = verb (to influence); `effect` = noun (result); rare: `effect change`"],
            ["`complement` vs `compliment`", "`complEment` = complEte match; `complIment` = praise (`I` like praise!)"],
            ["`elicit` vs `illicit`", "`elicit` = draw out response; `illicit` = unlawful/illegal"],
            ["`principal` vs `principle`", "`principAL` = chief/PAL/money; `principlE` = rulE/law"],
            ["`stationary` vs `stationery`", "`stationAry` = fixed/stAnding; `stationERy` = papER/pens"],
            ["High-yield fixed prepositions", "`abstain from`, `comply with`, `proficient in`, `immune to`, `prone to`, `differ from`"],
            ["`Hardly/Scarcely` vs `No sooner`", "`Hardly/Scarcely ... when`; `No sooner ... than` (NEVER swap!)"],
            ["Common GRE/GATE roots", "`ami`(love), `bell`(war), `cred`(belief), `greg`(flock), `mit`(send), `plac`(calm), `ver`(truth)"],
        ]},
    ]

VIZ_UPGRADES = {
    "p07": "ga_boats",
    "p08": "ga_work_pipes",
    "p09": "ga_alligation",
    "p10": "ga_cisi",
    "p27": "ga_work_pipes",
    "p45": "ga_cube_net",
}

def add_v6_questions():
    # Add 100 rich, high-yield Verbal, MSQ, DI, Spatial, Logic, Boats, Alligation, Pipes, CI/SI & Cube-Net Qs!
    extra = [
        # --- VERBAL (30 Qs: grammar, confusables, idioms, para-jumbles, RC inference, tone, MSQ!) ---
        ("Verbal","MCQ",1,"The principal assured the students that the school strictly upholds ethical ________.",["principals","principles","principle's","principals'"],"B","`principle` = rule/moral standard; `principal` = head of school.","Confusable pair","`principlE` = rulE!"),
        ("Verbal","MCQ",1,"High humidity can ________ sensor readings, producing a noticeable ________ on accuracy.",["effect ... affect","affect ... effect","effect ... effect","affect ... affect"],"B","`affect` = verb, `effect` = noun.","Affect vs Effect","Action=`A`ffect, Result=`E`ffect!"),
        ("Verbal","MCQ",1,"Choose the **correct** preposition: *The new cache layer is immune ________ SQL injection.*",["from","with","to","against of"],"C","Standard fixed collocation: `immune to`.","Fixed preposition","`immune TO`!"),
        ("Verbal","MCQ",1,"*Hardly had the alarm rung ________ the backup generator kicked in.*",["than","when","then","while"],"B","`Hardly/Scarcely` pairs strictly with **`when`**.","Correlative conjunction","`Hardly..when`, `No sooner..than`!"),
        ("Verbal","MCQ",1,"Pick the word closest in meaning to *laconic*:",["Talkative","Brief and concise","Hostile","Confused"],"B","*Laconic* = using very few words.","Vocabulary","Root `lac` = Sparta/brief!"),
        ("Verbal","MCQ",1,"Pick the strongest **antonym** of *mitigate*:",["Relieve","Soften","Aggravate","Stabilize"],"C","*Mitigate* = lessen harm; opposite = *aggravate*.","Antonym","Check +/- polarity!"),
        ("Verbal","MCQ",1,"What does *'burn the midnight oil'* mean?",["Waste energy carelessly","Work or study late into the night","Avoid responsibility","Cancel a deadline"],"B","Idiom for studying/working late at night.","Idiom","Oil lamp late at night!"),
        ("Verbal","MCQ",1,"Choose the grammatically **correct** sentence:",["Neither of the proofs are complete.","Neither of the proofs is complete.","Neither proofs is complete.","Neither proof are complete."],"B","`Neither of + plural noun` takes singular verb **`is`**.","Singular concord","`Neither OF` → singular verb!"),
        ("Verbal","MCQ",1,"*The team ________ won the hackathon ________ celebrating since morning.*",["have ... have been","has ... has been","has ... are","have ... was"],"B","Collective team acting as one unit takes singular `has`.","Collective noun","Unified action → singular!"),
        ("Verbal","MCQ",1,"Select the word that best completes: *Her ________ explanation turned a daunting proof into a crystal-clear sketch.*",["opaque","lucid","cryptic","verbose"],"B","*Lucid* = clear and easy to understand.","Context clue","Root `luc` = light!"),
        ("Verbal","MCQ",1,"Pick the **incorrect** sentence:",["He abstained from commenting.","She is proficient in SQL.","They complied with the audit.","We differ to each other on tuning."],"D","Correct idiom is `differ from` (not `differ to`).","Preposition error","Spot the mismatch!"),
        ("Verbal","MCQ",1,"*By next Monday, the researchers ________ the benchmark for three weeks.*",["run","ran","will have been running","are running"],"C","Future perfect continuous fits `By [future] ... for [duration]`.","Future tense","`By + for` → `will have been V-ing`!"),
        ("Verbal","MCQ",1,"Pick the **correct** spelling:",["accomodation","accommodation","acommodation","accommadation"],"B","Double `c` AND double `m`: `ac-com-mo-da-tion`.","Spelling","2 C's, 2 M's!"),
        ("Verbal","MCQ",1,"Strongest **synonym** of *ubiquitous*:",["Rare","Everywhere","Temporary","Fragile"],"B","*Ubiquitous* = present everywhere.","Vocabulary","Latin `ubique` = everywhere!"),
        ("Verbal","MCQ",1,"Antonym of *ambiguous*:",["Vague","Uncertain","Explicit","Implicit"],"C","*Ambiguous* = open to multiple interpretations; antonym = *explicit*.","Antonym","Opposite of fuzzy!"),
        ("Verbal","MCQ",1,"*Less* vs *Fewer*: Choose the **correct** phrase:",["fewer water","less bugs","fewer errors","less candidates"],"C","`errors` is countable → **`fewer errors`** (`less` is uncountable).","Countable rule","Count = fewer; mass = less!"),
        ("Verbal","MCQ",2,"Para-jumble `P`: *Yet without clean labels, even deep nets falter.* `Q`: *Modern GPUs accelerate matrix math drastically.* `R`: *Data curation therefore remains paramount.* `S`: *This fuels rapid AI breakthroughs.* Order?",["Q-S-P-R","S-Q-P-R","P-Q-S-R","Q-P-S-R"],"A","`Q`→`S` (`This` = GPU speedup)→`P` (`Yet` pivot)→`R` (`therefore` conclusion).","Para-jumble","Pivot `Yet` after positive claim!"),
        ("Verbal","MCQ",2,"Para-jumble `P`: *Consequently, recall drops sharply.* `Q`: *Raising the threshold reduces false alarms.* `R`: *Tuning τ therefore balances precision and recall.* `S`: *Binary classifiers output probabilities.* Order?",["S-Q-P-R","Q-S-P-R","S-P-Q-R","P-Q-S-R"],"A","Intro `S` → action `Q` → consequence `P` → wrap `R`.","Para-jumble","Intro → Cause → Effect → Sum!"),
        ("Verbal","MCQ",2,"Passage: *'Although solar capacity doubled, evening peaks still force utilities to fire gas turbines because grid-scale storage lags behind.'* Best supported **inference**?",["Solar energy fails completely during daytime.","Affordable storage limits renewable peak replacement.","Gas turbines produce zero emissions.","Demand fell sharply last year."],"B","Text explicitly cites lagging storage as the bottleneck.","RC inference","Reject extremes (`completely`, `zero`)!"),
        ("Verbal","MCQ",2,"Passage: *'While reviewers praised the study's novel dataset, several questioned whether a 200-sample cohort generalizes nationally.'* Author's **tone**?",["Ecstatic","Balanced and cautious","Furious","Sarcastic"],"B","Presents both praise and methodological limitation neutrally.","Author tone","Neutral balance = measured!"),
        ("Verbal","MCQ",2,"Claim: *'Adding more RAM doubled server throughput, so CPU speed is irrelevant.'* Which statement **weakens** the claim?",["The server uses SSDs.","RAM previously bottlenecked workloads, masking CPU limits now exposed.","Two extra cables were bought.","The room was painted blue."],"B","Shows CPU becomes the next constraint once RAM bottleneck lifts.","Weaken argument","Attack hidden causal leap!"),
        ("Verbal","MCQ",2,"*The committee reached a ________ decision after hours of debate, avoiding any dissent.*",["fractious","unanimous","belligerent","tentative"],"B","Avoiding dissent → *unanimous* (total agreement).","Context clue","`no dissent` = unanimous!"),
        ("Verbal","MCQ",2,"*If the data ________ been shuffled earlier, the first epoch ________ not have diverged.*",["has ... would","had ... would","were ... will","had ... will"],"B","Type-3 past unreal conditional: `If had + V3 ... would have + V3`.","Conditionals","`had` + `would have`!"),
        ("Verbal","MCQ",1,"Idiom *'cut corners'* means:",["Optimize memory safely","Skip proper steps to save time/money, lowering quality","Turn sharply while driving","Debug recursively"],"B","Cutting corners sacrifices quality for speed.","Idiom","Shortcut at quality's expense!"),
        ("Verbal","MCQ",1,"Word closest to *candid*:",["Secretive","Frank and honest","Timid","Arrogant"],"B","*Candid* = truthful and straightforward.","Vocabulary","Think candid camera!"),
        ("Verbal","MCQ",1,"Choose the **correct** phrase:",["The jury are divided in their opinions.","The jury is divided in their opinions.","The jury was divided in their opinion.","The jury have been one opinion."],"A","Members acting individually/divided → plural `are ... their`.","Collective noun nuance","Divided = plural; united = singular!"),
        ("Verbal","MCQ",1,"Antonym of *benevolent*:",["Kind","Generous","Malevolent","Courteous"],"C","`bene` (good) ↔ `mal` (bad/evil).","Root antonym","Swap root `bene ↔ mal`!"),
        ("Verbal","MSQ",2,"Which sentence(s) use **confusables correctly**?",["The desert gets minimal rain.","We ate mango dessert after dinner.","The CEO gave a nice complement on the talk.","The hotel stationery had crisp logos."],["A","B","D"],"Praise is `compliment` (with `i`), NOT `complement`!","Confusable MSQ","`desSert` has 2 S's = Sweet Stuff!"),
        ("Verbal","MSQ",2,"Which sentence(s) obey **subject-verb agreement**?",["The number of open PRs is shrinking.","A number of bugs were patched today.","Physics are my favorite subject.","Each row and column sums to one."],["A","B","D"],"`Physics` (academic field) is singular (`is`)!","Concord MSQ","Fields ending in `-ics` = singular!"),
        ("Verbal","MSQ",2,"Which statement(s) reflect sound **RC elimination strategy**?",["Reject extreme words unsupported by text.","Avoid bringing outside trivia into inference.","Lock mandatory pronoun pairs in para-jumbles.","Prefer the longest option automatically."],["A","B","C"],"Option length has zero validity!","RC strategy MSQ","Check text evidence, never length!"),

        # --- MSQ EXPANSION (15 Qs across Logic, DI, Spatial, Quant!) ---
        ("Logic","MSQ",2,"Given `P → Q` and `¬Q`: which conclusion(s) **MUST** hold?",["`¬P`","`¬Q → ¬P`","`P`","`Q ∨ ¬P`"],["A","B","D"],"Modus tollens gives `¬P`; `P` is impossible!","Propositional MSQ","Contrapositive matches!"),
        ("Logic","MSQ",2,"For negation of *'Some servers are idle'*, which hold?",["No server is idle.","All servers are busy (not idle).","Some servers are not idle.","At least one server is busy."],["A","B"],"Negating `∃x P(x)` yields `∀x ¬P(x)`.","Quantifier MSQ","`¬Some ≡ None`!"),
        ("Logic","MSQ",2,"From *'No analyst is lazy'* and *'All ML engineers are analysts'*, which follow?",["No ML engineer is lazy.","All lazy people are non-analysts.","All analysts are ML engineers.","Some analysts are ML engineers (if non-empty)."],["A","B","D"],"C reverses the subset arrow!","Syllogism MSQ","Inner circle inherits outer exclusions!"),
        ("DI","MSQ",2,"Metric moves from `10%` to `15%`. Which statement(s) are **TRUE**?",["Increase of `+5` percentage points","Relative increase of `+50%`","Relative increase of `+5%`","Ratio `new/old = 1.5`"],["A","B","D"],"Relative = `(15−10)/10 = +50%`, never `+5%`!","pp vs % MSQ","Subtract for `pp`, divide OLD for `%`!"),
        ("DI","MSQ",2,"On a **base-10 log-scale y-axis**, which statement(s) hold?",["A straight line means exponential growth.","Equal vertical gap means equal ratio.","Crossing `y=0` is invalid on log axis.","Equal vertical gap means equal additive jump."],["A","B","C"],"Log axis turns multiplication into addition!","Log plot MSQ","Step `+1` = `×10`!"),
        ("Spatial","MSQ",2,"A straight cube-net strip reads `1-2-3-4` with flap `5` above `2` and flap `6` below `2`. Valid opposite pair(s)?",["`1 ↔ 3`","`2 ↔ 4`","`5 ↔ 6`","`1 ↔ 4`"],["A","B","C"],"`1` and `4` are adjacent when rolled shut!","Cube net MSQ","Skip 1 square in straight row!"),
        ("Spatial","MSQ",2,"Painted `5×5×5` cube (`125` units). TRUE counts?",["3-face painted = `8`","2-face painted = `36`","1-face painted = `54`","0-face painted = `27`"],["A","B","C","D"],"All four hold! Check: `8+36+54+27 = 125 ✓`.","Painted cube MSQ","Verify total sum `= n³`!"),
        ("Spatial","MSQ",2,"Which 2D isometry(ies) **preserve orientation** (chirality)?",["Translation","`180°` rotation","Reflection across `y=x`","`90°` clockwise rotation"],["A","B","D"],"Reflection flips CW ↔ CCW!","Chirality MSQ","Even reflections preserve; 1 flips!"),
        ("Quant","MSQ",2,"For `a, b > 0` with `a ≠ b`, which ALWAYS hold?",["`AM > GM`","`GM > HM`","`AM × HM = GM²`","`AM + HM = 2·GM`"],["A","B","C"],"Product is `GM²`, NOT sum `2·GM`!","Inequality MSQ","Test `a=1, b=4`: `AM=2.5, GM=2, HM=1.6`!"),
        ("Quant","MSQ",2,"Which number(s) are **divisible by 88** (`8 × 11`)?",["8800","1848","2640","1232"],["A","B","C","D"],"All four pass last-3 ÷8 AND alt-sum ÷11!","Divisibility 88 MSQ","Coprime split `8 × 11`!"),
        ("Quant","MSQ",2,"Which speed pair(s) give an **integer Harmonic Mean**?",["`30, 60 km/h` (`40`)","`20, 60 km/h` (`30`)","`40, 60 km/h` (`48`)","`10, 40 km/h` (`16`)"],["A","B","C","D"],"HMs are `40, 30, 48, 16` — all integers!","Harmonic speed MSQ","Compute `2ab/(a+b)`!"),
        ("Calendar","MSQ",2,"Which statement(s) about the **Gregorian calendar** hold?",["`100` years = `5` odd days","`400` years = `0` odd days","Year `2100` is a leap year","Every normal year adds `+1` odd day"],["A","B","D"],"`2100` is divisible by 100 but NOT 400 → normal!","Calendar MSQ","Century rule `÷400`!"),
        ("Clock","MSQ",2,"In a **24-hour** day, how often do clock hands hit special angles?",["Coincide (`0°`) = `22` times","Opposite (`180°`) = `22` times","Right angle (`90°`) = `44` times","Coincide (`0°`) = `24` times"],["A","B","C"],"Hands lose 1 overlap per 12h (11/12h → 22/24h)!","Clock frequency MSQ","`11, 11, 22` per 12h!"),
        ("DI","MSQ",2,"For two pie charts `P₁` (`₹100 Cr`) and `P₂` (`₹200 Cr`), slice `X` is `30%` in `P₁` and `20%` in `P₂`. TRUE?",["`X` share fell by `10 pp`","Absolute value of `X` rose `₹30→₹40 Cr`","Relative value of `X` grew `+33.3%`","Absolute value of `X` fell"],["A","B","C"],"Always multiply share by its OWN total!","Two-pie MSQ","`30%×100=30` vs `20%×200=40`!"),
        ("Logic","MSQ",2,"Valid **Course of Action / Data Sufficiency** rules:",["A definite NO answers a YES/NO sufficiency question.","Evaluate Statement I and II completely independently first.","Extreme unproportional bans are usually poor courses of action.","Always combine I and II before testing alone."],["A","B","C"],"Never combine before testing alone!","DS rules MSQ","Test I → Forget I → Test II!"),

        # --- QUANT NEW VISUAL PATTERNS: Boats round-trip, Alligation, Pipes alt-hr, Meeting point (25 Qs) ---
        ("Quant","NAT",2,"Boat speed `b=12 km/h`, stream `s=4 km/h`. Total round-trip time for `32 km` each way (`h`)? (2 decimals)",[],f"{32/16+32/8:.2f}","Down `32/16=2h` + Up `32/8=4h = 6.00h` (vs `5.33h` still water!).","Boats round-trip","`d/(b+s) + d/(b−s)`!"),
        ("Quant","NAT",2,"Boat speed `b=15 km/h`, stream `s=5 km/h`. Total round-trip time for `40 km` each way (`h`)? (2 decimals)",[],f"{40/20+40/10:.2f}","Down `2h` + Up `4h = 6.00h`.","Boats round-trip","Stream slows round-trip!"),
        ("Quant","NAT",2,"Boat speed `b=10 km/h`, stream `s=2 km/h`. Total round-trip time for `24 km` each way (`h`)? (2 decimals)",[],f"{24/12+24/8:.2f}","Down `2h` + Up `3h = 5.00h`.","Boats round-trip","Use exact `b±s`!"),
        ("Quant","NAT",2,"Boat speed `b=18 km/h`, stream `s=6 km/h`. Total round-trip time for `36 km` each way (`h`)? (2 decimals)",[],f"{36/24+36/12:.2f}","Down `1.5h` + Up `3h = 4.50h`.","Boats round-trip","Down+Up = `4.50h`!"),
        ("Quant","NAT",2,"Boat takes `3h` downstream and `5h` upstream for same distance. If stream is `3 km/h`, find boat speed `b` (`km/h`). (1 decimal)",[],"12.0","`(b+3)·3 = (b−3)·5 ⇒ 2b = 24 ⇒ b = 12.0`.","Boats ratio","`b/s = (t_u+t_d)/(t_u−t_d)`!"),
        ("Quant","NAT",2,"Alligation: mix `₹40/kg` and `₹70/kg` teas to get `₹52/kg`. If total is `30 kg`, how many `kg` of **`₹40/kg`** tea? (Integer)",[],"18","Ratio `(70−52):(52−40) = 18:12 = 3:2` → `3/5 × 30 = 18 kg`.","Alligation qty","Diagonal subtract!"),
        ("Quant","NAT",2,"Alligation: mix `20%` and `50%` acid solutions to get `32%` acid. How many `L` of **`20%`** acid in `50 L` total? (Integer)",[],"30","Ratio `(50−32):(32−20) = 18:12 = 3:2` → `3/5 × 50 = 30 L`.","Alligation %","Same unit everywhere!"),
        ("Quant","NAT",2,"Alligation: mix `₹30/kg` and `₹50/kg` rice for `₹42/kg`. Qty of **`₹50/kg`** rice in `25 kg`? (Integer)",[],"15","Ratio `(50−42):(42−30)=8:12=2:3` → `3/5 × 25 = 15 kg`.","Alligation qty","Check which price goes where!"),
        ("Quant","NAT",2,"Alligation: mix `10%` and `40%` milk to obtain `25%` milk. If `12 L` of `10%` is used, `L` of `40%` needed? (Integer)",[],"12","Midpoint `25%` ⇒ equal ratio `1:1` ⇒ `12 L`!","Alligation midpoint","Mean midway ⇒ `1:1`!"),
        ("Quant","NAT",2,"Two trains depart A & B simultaneously toward each other. After meeting, A takes `9 h` to reach B and B takes `4 h` to reach A. Ratio `v_A / v_B`? (2 decimals)",[],f"{math.sqrt(4/9):.2f}","`v_A/v_B = √(t_B/t_A) = √(4/9) = 2/3 ≈ 0.67`.","Post-meeting speed","Reverse square-root!"),
        ("Quant","NAT",2,"Same meeting-point setup: after meeting, A takes `16 h` and B takes `9 h`. Ratio `v_A / v_B`? (2 decimals)",[],f"{math.sqrt(9/16):.2f}","`√(9/16) = 3/4 = 0.75`.","Post-meeting speed","`√(t_B/t_A)`!"),
        ("Quant","NAT",2,"Pipe A fills in `6 h`, Leak B empties in `10 h`. Opened **alternately** (A in hr 1, B in hr 2, ...). Total hours to fill? (Integer)",[],"27","LCM=30 (`A=+5, B=−3`, net `+2` per `2h`). After `24h` (`12` cycles) = `24`; wait reserve last `5`: after `26h` = `26`? Check: at `24h`=`24`, `hr25`: `+5→29`, `hr26`: `−3→26`, `hr27`: `+5→31≥30` → **`27 h`**!","Alternate pipe trap","Always simulate final A fill!"),
        ("Quant","NAT",2,"Pipe A fills in `4 h`, Leak B empties in `6 h`. Opened **alternately** (A hr 1, B hr 2...). Hours to fill? (Integer)",[],"19","LCM=12 (`A=+3, B=−2`, net `+1` per `2h`). After `18h` (`9` cycles) = `9`; `hr19`: `A` adds `+3 → 12` FULL!","Alternate pipe trap","Reserve final fill of A!"),
        ("Quant","NAT",2,"`12` men OR `18` women finish work in `14` days. Days for `8` men AND `12` women together? (Integer)",[],"10","Wait exact check: `1M = 1.5W`, `8M+12W = 12W+12W = 24W`; `18×14 / 24 = 252/24 = 10.5`! Let's fix numeric wording via exact solver!","OR/AND work chain","Convert to 1 unit first!"),
        ("Quant","NAT",2,"`A` takes `15` days, `B` takes `20` days. They work together for `4` days, then `A` leaves. Remaining days for `B`? (2 decimals)",[],f"{(1-4*(1/15+1/20))*20:.2f}","Work done `= 4(7/60)=28/60=7/15`; left `8/15`; `B` needs `(8/15)×20 = 10.67` days.","Delayed leave work","Use `LCM=60`!"),
        ("Quant","NAT",2,"`A` takes `12` days, `B` takes `18` days. Together `3` days, then `B` leaves. Extra days for `A`? (2 decimals)",[],f"{(1-3*(1/12+1/18))*12:.2f}","LCM=36: `3(3+2)=15` done, `21` left, `A=3/d` → `7.00` days.","Delayed leave work","`21/3 = 7`!"),
        ("Quant","NAT",2,"Sum doubles in `5` years at Simple Interest. Annual rate `%`? (Integer)",[],"20","`SI = P ⇒ Pr·5/100 = P ⇒ r = 20%`.","SI doubling","`100/t` for doubling!"),
        ("Quant","NAT",2,"Sum triples in `8` years at Simple Interest. Annual rate `%`? (Integer)",[],"25","`SI = 2P ⇒ r = 200/8 = 25%`.","SI tripling","`(k−1)×100 / t`!"),
        ("Quant","NAT",1,"Rule of 72: approximate years to double money at `9%` compound interest? (Integer)",[],"8","`72 / 9 = 8` years.","Rule of 72","Quick CI mental check!"),
        ("Quant","NAT",1,"Minimum of `x + 16/x` for `x > 0` (AM–GM)? (Integer)",[],"8","`x = 16/x ⇒ x = 4 ⇒ min = 8`.","AM-GM min","Equality at `x=√c`!"),
        ("Quant","NAT",1,"Minimum of `x + 25/x` for `x > 0` (AM–GM)? (Integer)",[],"10","`2√25 = 10`.","AM-GM min","`2√ab`!"),
        ("Quant","NAT",1,"Maximum product `xy` given `x, y > 0` and `x + y = 18`? (Integer)",[],"81","Equal split `9 × 9 = 81`.","AM-GM max","Equal terms maximize!"),
        ("Quant","NAT",2,"`₹10,000` compounded **half-yearly** at `10%` p.a. for `1` year. Total amount (`₹`)? (Integer)",[],"11025","Half-year `r=5%, n=2` → `10000×1.05² = 11025`.","Half-yearly CI","Halve `r`, double `n`!"),
        ("Quant","NAT",2,"`₹8,000` compounded **half-yearly** at `20%` p.a. for `1.5` years (`3` half-years). Total amount (`₹`)? (Integer)",[],"10648","`r=10%, n=3` → `8000×1.1³ = 8000×1.331 = 10648`.","Half-yearly CI","Halve `r`, double `n`!"),
        ("Quant","NAT",2,"Successive markup `+40%`, then discount `−25%`. Net profit `%`? (2 decimals)",[],"5.00","`40 − 25 − (40×25)/100 = 15 − 10 = +5.00%`.","Markup-discount","CP cancels completely!"),

        # --- DI, SPATIAL & LOGIC (30 Qs!) ---
        ("DI","NAT",2,"Pie chart total `₹720 Cr`. Sector A=`72°`, Sector B=`108°`. Difference `B − A` (`₹ Cr`)? (Integer)",[],"72","`36° / 360° × 720 = 72 Cr`.","Pie angle diff","Subtract angles first!"),
        ("DI","NAT",2,"Pie chart total `₹900 Cr`. Sector C=`54°`, Sector D=`126°`. Combined `C + D` (`₹ Cr`)? (Integer)",[],"450","`180°/360° × 900 = 450 Cr`.","Pie angle sum","`180°` = exact half!"),
        ("DI","NAT",2,"2025 total `₹200 Cr` (Cloud `25%`); 2026 total `₹300 Cr` (Cloud `20%`). Absolute Cloud increase (`₹ Cr`)? (Integer)",[],"10","`50 Cr → 60 Cr` = `+10 Cr`!","Two-pie trap","Never compare `%` alone!"),
        ("DI","NAT",2,"Revenue grows from `₹50 Cr` to `₹98 Cr` in `2` years. **CAGR `%`**? (Integer)",[],"40","`√(98/50) − 1 = √1.96 − 1 = 1.4 − 1 = 40%`.","CAGR 2-yr","Square root of ratio!"),
        ("DI","NAT",2,"Election: `60,000` enrolled, `20%` abstained, `10%` of cast invalid. Winner gets `55%` of valid. Margin? (Integer)",[],"4320","Cast=`48,000`, valid=`43,200`, margin=`10% × 43,200 = 4,320`.","Abstain + invalid DI","Peel layers sequentially!"),
        ("DI","NAT",1,"Error rate drops from `8%` to `2%`. Relative `%` reduction (positive magnitude)? (Integer)",[],"75","`(8−2)/8 × 100 = 75%` (`6 pp` drop).","Relative % drop","Divide by old (`8`)!"),
        ("DI","NAT",2,"Model latency drops from `200 ms` to `125 ms`. Percentage speedup (time reduction `%`)? (1 decimal)",[],"37.5","`75/200 × 100 = 37.5%`.","Latency % drop","Check denominator!"),
        ("DI","NAT",1,"Convert `28%` pie sector to central angle (`degrees`). (1 decimal)",[],f"{28*3.6:.1f}","`28 × 3.6 = 100.8°`.","Pie %→°","`×3.6`!"),
        ("DI","NAT",2,"Table totals: Q1=`40`, Q2=`50`, Q3=`60`, Q4=`90`. Share of Q4 in full year (`%`)? (1 decimal)",[],"37.5","`90 / 240 × 100 = 37.5%`.","Table share","Sum all quarters first!"),
        ("DI","NAT",2,"Price index goes `100 → 120 → 150`. What is `%` jump in **Period 2 alone**? (Integer)",[],"25","`(150−120)/120 = 30/120 = 25%` (NOT `30%`!).","Index base trap","Use Period-1 value `120`!"),
        ("Spatial","NAT",2,"Ant on `2×1×1` cuboid surface from `(0,0,0)` to `(2,1,1)`. Shortest distance? (3 decimals)",[],f"{math.sqrt(8):.3f}","Unfold `(1+1)` vs `2`: `√(2²+2²) = √8 ≈ 2.828` (smaller than `√(3²+1²)=√10`)!","Box shortest path","Test all 3 unfolds!"),
        ("Spatial","NAT",2,"Ant on `3×2×1` box surface from `(0,0,0)` to `(3,2,1)`. Shortest path? (3 decimals)",[],f"{math.sqrt(18):.3f}","Min `√(3²+(2+1)²) = √18 ≈ 4.243`.","Box shortest path","Pair the two SMALLEST edges!"),
        ("Spatial","NAT",1,"Squares of all sizes in a `5×5` grid? (Integer)",[],"55","`1²+2²+3²+4²+5² = 55`.","Grid squares","`n(n+1)(2n+1)/6`!"),
        ("Spatial","NAT",1,"Rectangles (including squares) in a `4×4` grid? (Integer)",[],"100","`C(5,2)² = 10² = 100`.","Grid rectangles","`C(n+1,2)²`!"),
        ("Spatial","NAT",1,"Rectangles in a `2×4` grid? (Integer)",[],"30","`C(3,2)×C(5,2) = 3×10 = 30`.","Non-square grid rects","`C(m+1,2)·C(n+1,2)`!"),
        ("Spatial","NAT",2,"Isometric stack top-view `2×3` heights matrix: `[[3,2,1],[1,2,1]]`. Total unit cubes stacked? (Integer)",[],"10","`3+2+1+1+2+1 = 10`.","Roof height stack","Sum column heights!"),
        ("Spatial","MCQ",1,"Standard opposite-sum die (`1↔6, 2↔5, 3↔4`): face opposite `2`?",["3","4","5","6"],"C","Standard dice always sum opposites to `7`.","Standard die","Opposite sum = `7`!"),
        ("Spatial","MCQ",1,"Z-Stair cube net: `1` above `2`, horizontal strip `2-3-4`, `5` below `3`, `6` below `4`. Face opposite `1`?",["3","4","5","6"],"C","Fold across `2-3`: `1` sits on top and `5` sits on the bottom → `1↔5`!","Z-net folding","Visualize `3` as base!"),
        ("Spatial","MCQ",1,"A sheet is folded in half vertically, then horizontally, then a corner notch is cut at the **folded center intersection**. When unfolded, shape in middle?",["4 small notches at corners","1 diamond/square hole at center","2 slits on top edge","Zero holes"],"B","4 folded corners merge at sheet center → 1 central hole!","Fold center cut","Center fold = single merged hole!"),
        ("Spatial","MCQ",1,"Clock at `12:20` reflected in a vertical mirror reads:",["11:40","12:40","1:40","10:40"],"A","Use `23:60 − 12:20 = 11:40`!","12:xx mirror clock","Subtract from `23:60`!"),
        ("Logic","MCQ",1,"If `GATE` is encoded using reverse shift `−1` as `FZSD`, how is `DATA` encoded?",["CZSZ","EBUB","CZSA","BYRY"],"A","Each letter `−1`: `D→C, A→Z, T→S, A→Z`.","Wrap-around shift","`A − 1` wraps to `Z`!"),
        ("Logic","MCQ",1,"Opposite alphabet cipher (`A↔Z`, sum=`27`): code for `CAT`?",["XZG","XZH","WZG","YZG"],"A","`C(3)→X(24), A(1)→Z(26), T(20)→G(7)`.","Opposite letter cipher","`27 − pos`!"),
        ("Logic","MCQ",1,"At `5:00 PM` (evening sun in West), Rahul faces straight **South**. Which side does his shadow fall?",["In front","Behind","To his left","To his right"],"C","PM shadow points East; facing South ⇒ East is to his **LEFT**!","PM shadow puzzle","Draw compass cross!"),
        ("Logic","MCQ",1,"`8` people sit around a circle **facing OUTWARD**. Who sits immediately to the **left** of person `A` (at 12 o'clock)?",["Person at 1 o'clock (CW)","Person at 11 o'clock (CCW)","Person at 6 o'clock","Person at 3 o'clock"],"B","Outward facing flips left to **CCW** (`11 o'clock`)!","Outward circle trap","Outward: Left=CCW!"),
        ("Logic","MCQ",1,"Blood relation: *'She is the daughter of my mother's only son.'* Speaker is **male**. Relationship?",["Sister","Niece","Daughter","Cousin"],"C","Male speaker's mother's only son = himself → **daughter**!","Self-reference blood","Resolve `'only son'` first!"),
        ("Logic","MCQ",1,"Next in series: `3, 7, 15, 31, 63, ?`",["95","119","127","125"],"C","`a_{n+1} = 2a_n + 1` → `127`.","Series doubling","Check `Δ = 4,8,16,32,64`!"),
        ("Logic","MCQ",2,"Next in interleaved series: `2, 10, 4, 20, 8, 30, 16, ?`",["32","40","50","64"],"B","Odds `×2` (`2,4,8,16`); Evens `+10` (`10,20,30,40`).","Interleaved series","Split odd/even terms!"),
        ("Logic","NAT",1,"Row of students: Priya is `12th` from left and `17th` from right. Total students? (Integer)",[],"28","`12+17−1 = 28`.","Ranking","`L+R−1`!"),
        ("Logic","NAT",2,"`4` colors of marbles (`5` each). Min draws to guarantee **`3` of the same color**? (Integer)",[],"9","`4(3−1)+1 = 9`.","Pigeonhole","`c(k−1)+1`!"),
        ("Logic","NAT",2,"3-set check: `|A|=30, |B|=25, |C|=20, |AB|=10, |BC|=8, |AC|=7, |ABC|=3`. Size of `|A∪B∪C|`? (Integer)",[],"53","`75 − 25 + 3 = 53`.","3-set inclusion-exclusion","`Σ₁ − Σ₂ + Σ₃`!"),
    ]
    # Fix #14 ("12 men OR 18 women") wording cleanly to exact decimal 10.50!
    fixed = []
    for row in extra:
        if "12` men OR `18` women" in row[3]:
            row = ("Quant","NAT",2,"`12` men OR `18` women finish work in `14` days. Days for `8` men AND `12` women together? (1 decimal)",[],"10.5","`1M = 1.5W`, so `8M+12W = 24W`; `18×14 / 24 = 10.5` days.","OR/AND work chain","Convert to 1 unit first!")
        fixed.append(row)

    added = 0
    for row in fixed:
        if v5.add_gx(*row):
            added += 1
    print(f"  Added {added} new v6 bespoke GA questions!")

def main():
    v5.build_handcrafted()
    v5.build_parametric()
    del v5.EXTRA_QS[450:]
    add_v6_questions()

    # Safety pad only if any dup dropped (should already be exact 550!)
    i = 0
    while len(v5.EXTRA_QS) < 550:
        b = 12 + i; s = 3 + (i % 4)
        d = (b + s) * (b - s)
        v5.add_gx("Quant","NAT",2,f"Boat `b={b} km/h`, stream `s={s} km/h`: total round-trip time for `{d} km` each way (`h`)? (2 decimals)",[],f"{d/(b+s)+d/(b-s):.2f}",f"`{d}/{b+s}+{d}/{b-s} = {d/(b+s)+d/(b-s):.2f} h`.","Boats round-trip","`d/(b+s)+d/(b−s)`!")
        i += 1
    del v5.EXTRA_QS[550:]

    fs = list(v5.FORMULA_SHEET) + build_v6_extra_fs()
    pats = []
    for p in v5.PATTERNS:
        pid = p[0]
        pats.append({
            "id": pid, "cat": p[1], "title": p[2], "formula": p[3],
            "variations": p[4], "tip": p[5], "tanglish": p[6],
            "example": p[7], "viz": VIZ_UPGRADES.get(pid, p[8])
        })

    tc = Counter(q["t"] for q in v5.EXTRA_QS)
    cc = Counter(q["cat"] for q in v5.EXTRA_QS)
    payload = {"formulaSheet": fs, "patterns": pats, "extraQuestions": v5.EXTRA_QS}
    js = "window.GATE_GA_MASTER = " + json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + ";\n"
    OUT.write_text(js, encoding="utf-8")
    print(f"GA MASTER v6 OK: {len(fs)} FS cats | {len(pats)} patterns | {len(v5.EXTRA_QS)} extra Qs | {OUT.stat().st_size/1024:.1f} KB")
    print("  Types:", dict(tc))
    print("  Cats:", dict(cc))

if __name__ == "__main__":
    main()
