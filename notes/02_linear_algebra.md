# LA — Linear Algebra
> **Historical GATE DA Weightage (2024–2026):** 11.8% (10M → 12M → 8M)

MSQ-heavy conceptual section where algebraic identities (Matrix Determinant Lemma, trace=rank for idempotents, Rayleigh–Ritz, Jordan–Wielandt, Eckart–Young) crush brute-force arithmetic.

---

## 1. Vector Spaces, Subspaces, Independence & Four Fundamental Subspaces
**Tags:** `Subspaces` · `Rank-Nullity` · `Basis`  |  **Linked Practice Subtopic:** `Vector Spaces & Subspaces`

### Core Theory & Formulas
- **Subspace Test** ($W \subseteq V$): (1) $0 \in W$, (2) closed under $u+v$, (3) closed under $cu$ ($\forall c\in\mathbb{R}$).
- **Intersection / Sum:** $W_1\cap W_2$ and $W_1+W_2$ are ALWAYS subspaces; $W_1\cup W_2$ is NOT (unless one contains the other). **Grassmann:** $\dim(W_1+W_2)=\dim W_1+\dim W_2-\dim(W_1\cap W_2)$.
- **Four Fundamental Subspaces** for $A\in\mathbb{R}^{m\times n}$ of rank $r$: $\dim\text{col}(A)=\dim\text{row}(A)=r$, $\dim N(A)=n-r$, $\dim N(A^T)=m-r$.
- **Rank Inequalities:** $\text{rank}(AB) \le \min(r_A, r_B)$; **Sylvester:** $\text{rank}(AB) \ge r_A + r_B - k$ (for $A_{m\times k}B_{k\times n}$); $\text{rank}(A^T A)=\text{rank}(AA^T)=\text{rank}(A)$.

### Worked Examples
- **Example 1 (2024 Q.47 cone trap):** $\{\alpha^2 u + \beta^2 v\}$ contains $0$ and is closed under addition, yet fails scalar multiplication by $-1$ → NOT a subspace!
- **Example 2 (Subspace–Sphere, 2026 Q.22):** Any 2D subspace of $\mathbb{R}^3$ passes through the origin, slicing $x^T x \le 16$ into a disk of full radius $4$ → area $16\pi$.
- **Example 3 (Singular matrix space):** $\{A : \det A = 0\}$ fails addition: $\text{diag}(1,0)+\text{diag}(0,1)=I_2$ is invertible!

### All Exam Angles (How IITs Twist This)
- **MSQ closure elimination:** Test `0`, negation (`-v`), and sum of two basis-like elements.
- **Minimum intersection dim:** Plug $\dim(W_1+W_2) \le \dim V$ into Grassmann's formula.
- **Nilpotent rank cap:** $A^2=0 \implies \text{col}(A)\subseteq N(A) \implies r \le \lfloor n/2 \rfloor$.

### Hidden Techniques & Speed Shortcuts
- **Subspace Dimension Cheatsheet:** Symmetric $n\times n$: $n(n+1)/2$. Skew-symmetric: $n(n-1)/2$. Trace-0: $n^2-1$.

### Look-Alike Terms Decoder
| Term A | Term B | Exact Difference / Trap |
| :--- | :--- | :--- |
| Linearly Independent | Orthogonal / Orthonormal | Orthonormal $\implies$ Orthogonal $\implies$ LI; reverses are ALL false |
| Span | Basis | Basis = minimal spanning set = maximal LI set |
| Column space $\text{col}(A)$ | Row space $\text{row}(A)$ | Equal *dimension* ($r$), live in DIFFERENT ambient spaces ($\mathbb{R}^m$ vs $\mathbb{R}^n$)! |

---

## 2. Special Matrices, Projections, Block Matrices & Quadratic Forms
**Tags:** `Projection` · `Schur` · `Determinant Lemma`  |  **Linked Practice Subtopic:** `Projection Matrices`

### Core Theory & Formulas
- **Idempotent ($P^2=P$):** Eigenvalues $\in\{0,1\}$, diagonalizable, **$\text{rank}(P)=\text{trace}(P)$**. Orthogonal projection ALSO satisfies $P^T = P$.
- **Centering Matrix (2026 Q.52, Q.65):** $C = I_n - \frac{1}{n}\mathbf{1}\mathbf{1}^T$ — symmetric, idempotent, rank $n-1$, null space $\text{span}(\mathbf{1})$, eigenvalues $1^{(n-1)}, 0^{(1)}$.
- **Orthogonal ($Q^T Q = I$):** Preserves norms $\|Qx\|=\|x\|$, $\det Q=\pm 1$, eigenvalues have $|\lambda|=1$ (may be **complex**, e.g. $e^{\pm i\theta}$!).
- **Matrix Determinant Lemma:** $\det(I + uv^T) = 1 + v^T u$; $\text{trace}(I + uv^T) = n + v^T u$.
- **Block / Schur Complement:** $\det\begin{bmatrix}A&B\\C&D\end{bmatrix} = \det(A)\det(D - CA^{-1}B)$ (when $A$ invertible). Symmetric block is PD $\iff A\succ 0$ and $D - B^T A^{-1} B \succ 0$.
- **Quadratic Forms ($x^T A x$, symmetrized):** PD $\iff$ all leading principal minors $>0$ (Sylvester's criterion) $\iff$ all $\lambda_i > 0$. **Rayleigh Quotient:** $\lambda_{\min} \le \frac{x^T Ax}{x^T x} \le \lambda_{\max}$.

### Worked Examples
- **Example 1 (Matrix Determinant Lemma):** $M = I_4 - \frac{2}{3}uv^T$ with $v^T u=3$. $\det(M)=1-2=-1$, $\text{tr}(M)=4-2=2$, and $M^2=I_4$ (oblique reflection!).
- **Example 2 (Tripotent, 2025 Q.37):** $A^3=A \implies \text{rank}(A)=\text{rank}(A^2)$ because $A = A\cdot A^2$ squeezes rank from both sides.
- **Example 3 (Gram Matrix, 2025 Q.38):** $G = X^T X \succeq 0$ always; invertible $\iff$ columns of $X$ are linearly independent.

### All Exam Angles (How IITs Twist This)
- **Counterexample MSQ:** $90^\circ$ rotation breaks 'orthogonal matrices have real $\pm 1$ eigenvalues'; zero matrix breaks 'even skew-symmetric is invertible'.
- **Halving off-diagonals:** $2x_1^2 + 6x_1x_2 + 5x_2^2 \to A = [[2,3],[3,5]]$, NOT $[[2,6],[6,5]]$!
- **Subspace projection distance:** $\|b - Pb\|_2^2$ computed cleanly using orthogonal basis.

### Hidden Techniques & Speed Shortcuts
- **Equal Row Sums $= c$:** $A\mathbf{1} = c\mathbf{1} \implies \lambda = c$ immediately!
- **Factor Matrix Polynomials:** $\det(M^2 + 12M) = \det(M)\det(M + 12I) = 0$ if $M$ is singular (2024 Q.35)!

### Look-Alike Terms Decoder
| Term A | Term B | Exact Difference / Trap |
| :--- | :--- | :--- |
| Idempotent ($P^2=P$) | Orthogonal Projection ($P^2=P=P^T$) | Idempotent can be oblique (asymmetric); orthogonal projection forces symmetry |
| Involutory ($M^2=I$) | Orthogonal ($M^T M = I$) | Involutory need not preserve lengths; orthogonal need not satisfy $M^2=I$ |
| Defective matrix | Singular matrix | Defective = GM < AM (not diagonalizable); Singular = $\lambda = 0$ exists |

---

## 3. Linear Systems, LU/Cholesky & SVD (Eckart–Young)
**Tags:** `SVD` · `LU/Cholesky` · `Overdue 2027`  |  **Linked Practice Subtopic:** `SVD & Low-Rank Approx`

### Core Theory & Formulas
- **Systems $Ax=b$:** Inconsistent if $\text{rank}(A)<\text{rank}([A|b])$; Unique if equal to $n$; $\infty$ if equal and $<n$. Uniqueness ($\text{nullity}=0$) depends on $A$ alone — NOT $b$!
- **Costs:** GE / LU $= \frac{2}{3}n^3 = \Theta(n^3)$; Cholesky ($A=LL^T$, needs **SPD**) $= \frac{1}{3}n^3$; Triangular forward/back-substitution $= n^2 = \Theta(n^2)$ ($n$ divisions).
- **LU Existence:** Without pivoting ($A=LU$) $\iff$ all leading principal minors nonzero. With pivoting ($PA=LU$): every invertible matrix.
- **SVD ($A = U\Sigma V^T \in \mathbb{R}^{m\times n}$):** $\sigma_1 \ge \dots \ge \sigma_r > 0$. $\|A\|_2 = \sigma_1$, $\|A\|_F = \sqrt{\sum \sigma_i^2}$, $\kappa_2(A) = \sigma_1/\sigma_r$ (for full-rank square $A$). **Eckart–Young:** Best rank-$k$ approx $A_k = \sum_{i=1}^k \sigma_i u_i v_i^T$ achieves $\|A-A_k\|_F = \sqrt{\sum_{i>k}\sigma_i^2}$ and $\|A-A_k\|_2 = \sigma_{k+1}$.

### Worked Examples
- **Example 1 (Rank-1 SVD, 2024 Q.61):** $M = uu^T$, $u=[1,2,3,4,5]^T \implies \sigma_1 = \|u\|^2 = 55$, others $0$.
- **Example 2 (Low-rank error):** $A\in\mathbb{R}^{4\times 3}$ with $\sigma=(5,3,0)$. Best rank-1 error: $\|A-A_1\|_F = 3$, $\|A-A_1\|_2 = 3$.
- **Example 3 (2024 Q.48):** Can $M\in\mathbb{R}^{2\times 3}$ have a unique solution? NO — $\text{nullity}(M) \ge 3-2 = 1$.

### All Exam Angles (How IITs Twist This)
- **Consistent/Unique MSQ across shapes:** Wide ($m<n$) → never unique; Tall ($m>n$) → can be unique OR inconsistent.
- **Condition number trap:** Forming $X^T X$ squares condition number: $\kappa(X^T X) = \kappa(X)^2$!
- **Cholesky vs LU precondition:** Symmetric alone (e.g., $-I$) fails Cholesky — must be SPD!

### Hidden Techniques & Speed Shortcuts
- **Symmetric PSD Shortcut:** For $A = A^T \succeq 0$, singular values **equal** eigenvalues! (For indefinite symmetric, $\sigma_i = |\lambda_i|$.)

### Look-Alike Terms Decoder
| Term A | Term B | Exact Difference / Trap |
| :--- | :--- | :--- |
| Eigenvalues $\lambda_i$ | Singular values $\sigma_i$ | $\sigma_i \ge 0$ always (even for rectangular/complex-eigen matrices!) |
| LU ($PA=LU$) | Cholesky ($A=LL^T$) | Cholesky needs symmetric **PD** and cuts flops in half |
| Full SVD | Thin (Economy) SVD | Thin drops zero-singular-value extra columns of $U$ (or $V$) to save memory |

---
