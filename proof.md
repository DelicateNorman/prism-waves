# Counting gravity waves in a prismatic tank

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. New question and partial results for review.

## 1. What the inclined walls contribute

At high frequencies the number of free oscillations of an ideal fluid in a tank is governed first by the area of the free surface. Can the next term, which is sensitive to the angle of the shore, be calculated by a single integral for every acute inclination, with an error of order the spectral parameter to the power $2/3$?

The vertical cross-section here is triangular. The depth vanishes at the two sloping ends. The free surface is a rectangle. This differs from a tank of constant depth over a triangular floor plan.

Mayrand, Senécal and St-Amant [1] construct edge and surface waves when the two slopes have angles $\pi/(2q)$ and $\pi/(2r)$ for integers $q,r$. They count the approximate waves and explicitly raise the difficulty of excluding extra eigenvalues. We reuse those waves, but **hold the spectral threshold fixed and count negative directions** of a planar Robin form. The number available can then be read off from a planar sloshing theorem of Levitin, Parnovski, Polterovich and Sher [2].

This gives a proof for review of the proposed estimate for the special angles, including the two-term law in [1, Conjecture 1.9] there. We do not need the stronger individual matching assertion of [1, Conjecture 1.11]. We give no proof of the proposed coefficient or remainder for general slopes.

\newpage

## 2. Exact question

Let $L,M>0$ and $0<\alpha,\beta<\pi/2$. In the $(x,y)$ plane let $\Sigma$ be the interior of the triangle below $S=[0,L]\times\{0\}$ with angles $\alpha$ at the left end and $\beta$ at the right. Set
$$
          \Omega=\Sigma\times(0,M),\qquad \Gamma=S\times(0,M).
$$
With outward normal derivative and natural weak boundary conditions take
$$
 \Delta U=0\ \text{in }\Omega,\qquad
 \partial_\nu U=\sigma U\ \text{on }\Gamma,\qquad
 \partial_\nu U=0\ \text{on the other faces}.
$$
These are linear gravity waves without capillarity: for gravitational acceleration $g$, $\omega^2=g\sigma$. Let $N(T)$ count $\sigma<T$ with multiplicity, **including zero** for positive $T$.

For an angle $\theta$ define $p=\pi/\theta$ and
$$
 C(\theta)=\frac1{2\pi}\int_0^\infty
            \frac{p\coth(pu)-\coth u}{\sinh u}\,du.                \tag{1}
$$
**Prove or disprove**, for each fixed tank as $T\to+\infty$,
$$
 N(T)=\frac{LM}{4\pi}T^2+
      \left[\frac{L}{2\pi}+\frac M\pi\big(C(\alpha)+C(\beta)\big)\right]T
      +O_{\Sigma,M}(T^{2/3}).                                    \tag{2}
$$

There is no uniformity request as angles degenerate. Either a different linear term or a rigorous violation of the stated remainder at a fixed geometry would disprove the claim. Only the sharp unsmoothed counting function is meant.

\newpage

## 3. The proposed angle function

Near zero the integrand in (1) tends to $(p^2-1)/3$, and at infinity it decays exponentially. It increases with $p$, since the derivative of $v\coth v$ is positive for $v>0$. For an integer $p$ the integral becomes
$$
                    C(\pi/p)=\frac14\sum_{j=1}^{p-1}
                                             \csc(j\pi/p).         \tag{3}
$$
Indeed, the Poisson kernel of the unit disk summed over the $p$th roots of unity, with radius $e^{-2u}$, gives
$$
 p\coth(pu)=\sum_{j=0}^{p-1}
               \frac{\sinh(2u)}{\cosh(2u)-\cos(2\pi j/p)} .
$$
The $j=0$ term is $\coth u$. For each other term divide by $\sinh u$ and set $v=\sinh u$. The integral is $\int_0^\infty (v^2+\sin^2(j\pi/p))^{-1}\,dv$.

In particular $C(\pi/2)=1/4$ by continuous extension and $C(\pi/4)=(1+2\sqrt2)/4$. The latter gives the exact second coefficient of [1, Thm 1.4] for two $45^\circ$ slopes.

The sum has a geometric interpretation. Reflecting a Neumann wedge of opening $\pi/p$ tiles the transverse plane. A source on one face a unit distance from the edge has nonlocal images at distances $2\sin(j\pi/p)$, each twice, so their three-dimensional Newton potentials sum to $C(\pi/p)/\pi$. This image check motivates (1). It is not a derivation of the sharp counting asymptotic. Even (3) alone does not uniquely select a continuation to other angles.

\newpage

## 4. The theorem for special angles

**Proposition.** Formula (2) holds if $\alpha=\pi/(2q)$ and $\beta=\pi/(2r)$ for integers $q,r\ge2$.

Let $A_T$ be the self-adjoint operator on $L^2(\Sigma)$ with form
$$
      a_T[u]=\int_\Sigma|\nabla u|^2-T\int_S|u|^2,\qquad
                                      u\in H^1(\Sigma).
$$
Its spectrum is discrete, bounded below, by the trace inequality and compact embedding. Write $n_-(B)$ for the number of strictly negative eigenvalues with multiplicity. Then
$$
 N(T)=\sum_{n\ge0} n_-(A_T+\lambda_n^2),\qquad
                  \lambda_n=\frac{n\pi}{M}.                      \tag{4}
$$
Indeed the negative index of the analogous form on $\Omega$ is the sloshing count. Splitting off the harmonic energy minimizer for each free trace leaves a nonnegative zero-trace summand, so this is the index of the free-surface Dirichlet-to-Neumann operator minus $T$. Expanding in normalized Neumann cosines in the extrusion variable diagonalizes the volume and trace terms and gives (4).

Likewise $n_-(A_T)$ alone is the **planar** sloshing count at $T$. No parameter $\lambda_n$ enters its calculation. Our strategy is to exhaust this number with approximate eigenvalues of $A_T$. Once all its negative eigenvalues are accounted for, the same list works simultaneously at every cutoff $-\lambda_n^2$.

The variable $T$ will first avoid small neighborhoods of the planar thresholds. Section 16 removes this restriction by monotonicity.

\newpage

## 5. How many negative levels must be found?

In [2, Thm 1.1, (1.4)–(1.5)] the planar eigenvalues $\mu_j$ are numbered from $\mu_1=0$. Our triangle is simply connected, Lipschitz, with walls straight near both endpoints. Interchanging the angles if necessary, that theorem gives
$$
           L\mu_j/\pi=j-\tfrac12-(q+r)/4+O(j^{-1}),
$$
because $\min(q,r)\ge2$. Set $X_T=LT/\pi+1/2+(q+r)/4$. For an initially restricted threshold
$$
                   \operatorname{dist}(X_T,\mathbb Z)\ge T^{-1/2},
                                                                  \tag{5}
$$
we therefore have $n_-(A_T)=\lfloor X_T\rfloor$ for all large $T$. It suffices to test the two consecutive indices bracketing $X_T$.

We seek exactly this many negative numbers using the corner fields of [1, §§3–4]. In particular the longitudinal wavenumber in a single corner construction is now a **continuous output** from fixing $T$, not a prescribed multiple of $\pi/M$. We give the reflection calculation below to keep track of its validity for that entire continuum.

For use with exponential trial functions, a pair $v=(v_x,v_y)$ denotes $\exp(v_x x+v_y y)$ and squared lengths of complex vectors use the bilinear dot product. The left wall has inward unit normal $(\sin\alpha,\cos\alpha)$. Two equal-amplitude exponents interchanged by reflection in this wall impose its Neumann condition. At the top the normal exponent must be $T$, or paired with its negative in the ratio required by the Robin condition.

\newpage

## 6. Localized levels and the threshold

For $0\le j<\lfloor q/2\rfloor$, put $\theta=(2j+1)\alpha$ and $\lambda=T/\sin\theta$. The left edge predicts a negative level
$$
                         -\lambda^2=-T^2\csc^2\theta .
$$
To see the wave, start with coefficient one on exponent
$(-\lambda\cos\alpha,\lambda\sin\alpha)$. For $i=1,\dots,j$ add both exponents
$$
 (-\lambda\cos((2i-1)\alpha),-\lambda\sin((2i-1)\alpha)),\quad
 (-\lambda\cos((2i+1)\alpha),\lambda\sin((2i+1)\alpha))
$$
with common coefficient $a_i$, where $a_0=1$ and
$$
 \frac{a_i}{a_{i-1}}=
 \frac{\sin((2i-1)\alpha)-\sin\theta}
      {\sin((2i-1)\alpha)+\sin\theta}.
$$
This is [1, (10)–(11)] in the fixed-$T$ variables. Each pair reflects at the wall; the initial exponent is tangent. Each pair of opposite vertical exponents satisfies the top condition by this ratio, and the last positive vertical component is $T$. All waves solve $\Delta u=\lambda^2 u$.

For odd $q$ also allow $j=(q-1)/2$, giving a terminal term $a_j e^{Ty}$ with nonzero coefficient. The case $j=0$ for a localized level is just the single tangent exponential. Repeat the construction at the right using $L-x,\beta,r$.

The terminal case at $\lambda=T$ is used only if **both** integers are odd. Normalize each terminal term to $e^{Ty}$, add the two corner fields and subtract one copy of $e^{Ty}$. This gives a single trial wave at level $-T^2$.

\newpage

## 7. A continuum of surface waves

Take $0<k<T$, $s=k/T$. At the left start with exponent $v_0=(-ik,T)$ of coefficient one. Reflect in the wall, then the top, and continue alternately, finishing after the $q$th wall reflection. Reflection in the wall preserves the coefficient. At the top, when reflecting an exponent of vertical component $b$ to one with component $-b$, multiply by $(b-T)/(b+T)$. This cancels the Robin defect.

Each wall/top pair rotates the exponent by $2\alpha$. Just before top reflection $j=1,\ldots,q-1$, with $\phi_j=j\pi/q$, the components are
$$
          -ik\cos\phi_j-T\sin\phi_j,\qquad
            b_j=ik\sin\phi_j-T\cos\phi_j.
$$
No denominator vanishes, even as $s\to0$. The last wall reflection gives $(ik,T)$. Thus every exponential solves $\Delta u=(T^2-k^2)u$, the wall condition is exact, and the two unpaired top exponents separately satisfy the top condition.

The final coefficient is
$$
 \begin{aligned}
 \gamma_q&=\prod_{j=1}^{q-1}
   \frac{-1-\cos\phi_j+i s\sin\phi_j}{1-\cos\phi_j+i s\sin\phi_j}\\
         &=(-1)^{q-1}\exp(-2i B_q(s)),\\
 B_q(s)&=\sum_{j=1}^{q-1}\arctan(s\cot(j\pi/(2q))).
 \end{aligned}
$$
For the second line, reverse the order of the numerator factors so that $1+\cos\phi_j$ becomes $1-\cos\phi_j$. This verifies the reflection phase of [1, (19), (23)] and controls every intermediate coefficient uniformly in $s$.

\newpage

## 8. Gluing and decay

The two traveling terms at the left can be normalized to
$$
 e^{Ty}\cos(kx-B_q(s))\quad(q\text{ odd}),\qquad
 e^{Ty}\sin(kx-B_q(s))\quad(q\text{ even}).
$$
The right has the same expressions with $L-x,r$. They agree up to sign when
$$
 H_T(k):=Lk-B_q(k/T)-B_r(k/T)=\pi(m-\kappa),                    \tag{6}
$$
where $\kappa=0$ for equal parity and $1/2$ for mixed parity, $m$ a positive integer. Set the two principal parts equal, add the corner solutions and subtract their common principal part once. This is the gluing of [1, (21)–(24)].

All remaining surface exponents at the left have absolute value bounded by
$$
              \exp\{-Tx(\sin\phi_j-|\cos\phi_j|\tan\alpha)\}.
$$
The rate in parentheses is positive since $2\alpha\le\phi_j\le\pi-2\alpha$. Similarly in §6 all nonterminal terms decay at least as $C e^{-cTx}$: for the negative vertical components the angle is at most $\pi/2-2\alpha$, and for positive components use $y\le0$. The analogous bounds use $L-x$ at the right. Differentiation costs at most a fixed multiple of $T$.

The opposite sloping segment is a fixed positive horizontal distance from the source endpoint. Hence each glued wave, and each individual localized wave from §6, has a wall normal derivative bounded by $C e^{-cT}$ on both sloping sides, after reducing $c$ if needed. It satisfies the interior equation and top condition exactly. The decay constants need not stay uniform as the angles change.

\newpage

## 9. Counting the trial levels at fixed $T$

For large $T$,
$$
 H_T'(k)=L+O(1/T),\quad H_T(0)=0,\quad
 H_T(T)=LT-\pi(q+r-2)/4.
$$
The last identity follows from $B_q(1)=\pi(q-1)/4$. Thus (6) has exactly one $k\in(0,T)$ for each
$$
 1\le m< LT/\pi-(q+r-2)/4+\kappa .
$$
The corresponding level is $k^2-T^2$. The positive roots are spaced by at least a positive constant and the first is bounded away from zero. Hence these levels are separated in squared units by at least a fixed positive number and lie at a fixed distance above $-T^2$.

There are
$$
 E=\lfloor q/2\rfloor+\lfloor r/2\rfloor+
                   \mathbf1_{q,r\ {\rm both\ odd}}
$$
other trial levels from §6, counted with multiplicity. For either choice of parity, $E+\kappa=(q+r)/2$. At thresholds (5) the upper endpoint for $m$ is nonintegral. So the total number of trial levels is exactly
$$
         E+\lfloor LT/\pi-(q+r-2)/4+\kappa\rfloor
                      =\lfloor X_T\rfloor=n_-(A_T).               \tag{7}
$$
The last surface root is at least $c T^{-1/2}$ below $T$ by (5) and the derivative bound. Its level is therefore at least $c'\sqrt T$ below zero.

Different localized values are separated by order $T^2$, except that one from each end can coincide. There can be no triple coincidence. We must still show that a coincident pair supplies two true levels and that wall errors control actual spectral distances.

\newpage

## 10. Preserving multiplicities

Every localized quasimode has $L^2(\Sigma)$ norm bounded below by $c/T$. Indeed in coordinates scaled by $T$ it is a fixed nonzero sum of distinct exponentials on the corner sector. Integrate over a fixed small open patch in the scaled sector. Opposite normalized localized modes have exponentially small overlap, by the two decay bounds in §8. Thus in a doublet the smallest Gram eigenvalue after normalization is at least $1/2$ for large $T$.

For a glued wave the principal part in a strip $-1/T<y<0$ away from the ends gives norm at least $c/\sqrt T$. For clarity, take $x\in[L/4,3L/4]$, so the entire strip belongs to the triangle for large $T$. The integral in $x$ of either squared trigonometric factor there is bounded below uniformly over $k\ge k_0>0$ and all phases. At large $k$ this follows by integration; on compact ranges use continuity and impossibility of vanishing identically. For the glued threshold wave the factor is one. The two corrections are exponentially small on this strip.

For a trial level $\zeta$ and any unit vector $u$ in its corresponding trial space, including a doublet, integration by parts and the trace theorem give
$$
 |a_T(u,v)-\zeta\langle u,v\rangle|\le C e^{-cT}\|v\|_{H^1(\Sigma)}.
                                                               \tag{8}
$$
Only the sloping wall errors remain. All polynomial normalization factors can be absorbed in a smaller exponential rate. Real or complex spaces give the same multiplicities for these real self-adjoint operators.

\newpage

## 11. Exhaustion by a spectral projection

Choose $D=C_0 T^2$ large enough that
$a_T[v]+D\|v\|_2^2\ge c\|v\|_{H^1}^2$ and $D>2|\zeta|+1$ for every trial level. For the first assertion use the trace estimate
$$
 \|v\|_{L^2(S)}^2\le C\left(\|v\|_2\|\nabla v\|_2+\|v\|_2^2\right)
$$
and Young's inequality. On a triangle the estimate follows directly by integrating the divergence of $|v|^2$ times the position vector measured from the bottom vertex. The sloping sides contribute zero.

Write $\rho_i$ for the eigenvalues of $A_T$ and $u_i$ for the coordinates in an orthonormal eigenbasis. Taking the dual form norm in (8) yields
$$
              \sum_i \frac{|\rho_i-\zeta|^2}{\rho_i+D}|u_i|^2
                                      \le C e^{-2cT}.
$$
Off $|\rho_i-\zeta|<\delta=e^{-cT/2}$ the weight is at least $\delta^2/(D+|\zeta|+\delta)$: use $\rho_i+D\le |\rho_i-\zeta|+|\zeta|+D$. Hence the projection onto that interval is injective on the trial space for large $T$. Otherwise a unit vector in the kernel would contradict the estimate.

The intervals are disjoint for distinct trial levels and strictly negative by §9. Their required dimensions add to (7). Thus all negative eigenvalues are in these intervals, with exactly the required multiplicities. No conclusion about the positive spectrum of $A_T$ is needed.

\newpage

## 12. Summing along the prism

Each localized level predicted at $-T^2\csc^2\theta$ contributes $MT\csc\theta/\pi+O(1)$ to (4), whether or not a longitudinal cutoff is particularly close. Use $\csc\theta=1$ for the single threshold level when present. Thus the contribution outside the surface family is
$$
 \frac{MT}{\pi}\left[D_q+D_r+\mathbf1_{q,r\ {\rm both\ odd}}\right]
 +O(1),\qquad D_q=\sum_{j=0}^{\lfloor q/2\rfloor-1}
                         \csc((2j+1)\alpha),                    \tag{9}
$$
with the corresponding right-hand definition.

Set $X=MT/\pi$ and for $0\le v\le X$ define
$$
 y(v)=\sqrt{1-(v/X)^2},\qquad
 f(v)=\frac{LT}{\pi}y(v)+\kappa-
                      \frac{B_q(y(v))+B_r(y(v))}{\pi}.
$$
At longitudinal index $n\le X$ the predicted surface condition is $m<f(n)$ by (6). No actual surface mode contributes for $n>X$, since even the smallest $k$ stays bounded away from zero. At $n\le X$ the actual count differs from $\lfloor f(n)\rfloor$ by at most
$$
              C\mathbf1_{\operatorname{dist}(f(n),\mathbb Z)
                                                   \le C e^{-c'T}}.
$$
Indeed a change requires $|k^2-(Ty(n))^2|\le\delta$ or equality at a cutoff. Since $k\ge k_0$, use the upper derivative bound of $H_T$ and spacing. Also $f(n)\ge0$ and $f(n)\le H_T(T)/\pi+\kappa$; there is no need for a root beyond the last one considered. This estimate allows strict counting even in the presence of ties.

\newpage

## 13. The curved lattice boundary

For each integer $b\ge1$ we use
$$
 \left|\sum_{0\le n\le X}\exp(2\pi i b f(n))\right|
             \le C\sqrt T\,(\sqrt b+1/\sqrt b).                  \tag{10}
$$
Here and below sums over longitudinal indices are over integers. Put $A(y)=B_q(y)+B_r(y)$, with bounded first two derivatives on the closed interval. Since $y''=-1/(X^2 y^3)$ and $(y')^2/|y''|\le1$, we have
$$
 f''=(LT-A')y''/\pi-A''(y')^2/\pi,\qquad
            -f''(v)\asymp T/(X^2 y(v)^3) .
$$
On a dyadic piece $d\le X-v\le 2d$, $d\ge1$, this is comparable to $\sqrt T\, d^{-3/2}$. The last interval of length one costs $O(1)$. Applying the second derivative test with $\Lambda=b\sqrt T\,d^{-3/2}$ gives $O(d\sqrt\Lambda+1/\sqrt\Lambda)$ on each piece. Both geometric sums are dominated by $d\asymp T$, proving (10).

For the test, if $|g''|\asymp\Lambda$ has constant sign on length at most $2d$, the claim is trivial for $\Lambda\ge1/16$. Otherwise partition by the monotone derivative. Delete where $g'$ is within $\sqrt\Lambda$ of an integer. This costs $O((d\Lambda+1)/\sqrt\Lambda)$ points by the lower derivative-change bound. On each of $O(d\Lambda+1)$ remaining intervals, the successive differences $g(n+1)-g(n)$ are monotone in one unit interval away from its ends by $\sqrt\Lambda$. Summation by parts using $(e^{2\pi i x}-1)^{-1}$ costs $O(1/\sqrt\Lambda)$ per interval by the variation of the cotangent. Interval endpoints are absorbed in the same estimate.

\newpage

## 14. No assumption of random fractional parts

Take $H=\lfloor T^{1/3}\rfloor$, and $S_b$ the sum in (10). Every arc of length at most $1/H$ on the period-one circle contains at most
$$
        C\left(T/H+H^{-1}\sum_{1\le b\le H}|S_b|\right)=O(T^{2/3})
$$
of the points $f(n)$ modulo one. Indeed center a Fejér kernel
$F_H(x)=H^{-1}(\sin(\pi Hx)/\sin(\pi x))^2$ on the arc. It is at least $cH$ there, with Fourier coefficients at most one supported in $|b|<H$. This controls all threshold exceptions in §12.

The sum of $\{f(n)\}-1/2$ is also $O(T^{2/3})$. To see this convolve the periodic function $s(x)=\{x\}-1/2$ with $J_H=F_H^2/\int F_H^2$. Its integral is zero before and after smoothing. The smoothed sum is bounded by
$$
               C\sum_{1\le b\le2H}|S_b|/b=O(T^{2/3})
$$
since the nonzero Fourier coefficients of $s$ are $O(1/|b|)$. To control the smoothing error, $J_H$ is even and bounded by $CH(1+H|x|)^{-4}$ on $[-1/2,1/2]$, using $\int F_H^2\asymp H$ from the Fourier coefficients. The linear part of $s$ cancels in the difference by evenness, leaving a pointwise error at most
$C(1+H\operatorname{dist}(x,\mathbb Z))^{-3}$, including at integers. Sum in shells of width $1/H$ using the arc bound.

It follows that the surface contribution in (4) is
$\sum_{0\le n\le X} f(n)-X/2+O(T^{2/3})$.

\newpage

## 15. Computing the surface count

For the main term one has
$$
 \sum_{n=0}^{\lfloor X\rfloor} y(n)=\frac{\pi X}{4}+\frac12+O(X^{-1/2}).
$$
Use the composite trapezoidal rule through $\lfloor X\rfloor-1$. The integrated absolute second derivative there is $O(X^{-1/2})$ by the endpoint derivative formula, and the remaining terms and integral are each $O(X^{-1/2})$. The phase functions are bounded and monotone, so sum-to-integral replacement for them costs $O(1)$.

Consequently §14 gives
$$
 \frac{LM}{4\pi}T^2+\frac{L}{2\pi}T+
 \frac{MT}{\pi}\left(\kappa-\frac12-I_q-I_r\right)+O(T^{2/3}),
$$
where
$$
 I_q=\frac1\pi\int_0^1 B_q(\sqrt{1-t^2})\,dt
     =\frac12\sum_{j=1}^{q-1}\tan(\pi/4-j\alpha/2).
$$
For the integral, differentiate $\int_0^1\arctan(c\sqrt{1-t^2})\,dt$ in $c$. Substitution $t=\sin u$ gives the derivative
$$
 \int_0^{\pi/2}\frac{\cos^2 u}{1+c^2\cos^2 u}\,du
 =\frac{\pi}{2c^2}\left(1-\frac1{\sqrt{1+c^2}}\right)
$$
by the tangent substitution. Integrating from zero gives $\frac{\pi}{2}(\sqrt{1+c^2}-1)/c$. Put $c=\cot(j\alpha)$ to obtain the formula.

This is the surface part of [1, Thm 1.6] with a quantitative error, now counted for the actual eigenvalues via the fixed-$T$ projection.

\newpage

## 16. Combining the waves and removing the restriction

Adding (9) to §15 and using
$$
 \kappa+\mathbf1_{q,r\ {\rm both\ odd}}
             =\tfrac12(\mathbf1_{q\ {\rm odd}}+\mathbf1_{r\ {\rm odd}})
$$
gives the coefficient per left end in units of $MT/\pi$:
$$
 D_q+\tfrac12\mathbf1_{q\ {\rm odd}}-\tfrac14-I_q .
$$
This is exactly $C(\alpha)$ of (3). Indeed put
$S_q=\sum_{j=1}^{q-1}\csc(j\alpha)$. Using
$\tan(\pi/4-j\alpha/2)=\sec(j\alpha)-\tan(j\alpha)$ and reversing indices,
$$
 2 I_q=S_q-\sum_{j=1}^{q-1}\cot(j\alpha).
$$
Pairing terms $j,q-j$ in the cotangent sum gives $2\csc(2j\alpha)$ per pair and an extra one for even $q$. Thus the sum is $2(S_q-D_q)+\mathbf1_{q\ {\rm even}}$. Substitution gives $1/4+S_q/2$, as asserted. The right end contributes identically with $r,\beta$.

This proves (2) at every sufficiently large $T$ satisfying (5). For an arbitrary large $T$, choose one threshold on either side satisfying (5) within $O(T^{-1/2})$. This is possible since $X_T$ is affine with fixed positive slope. By monotonicity the true count lies between their counts. The change of the quadratic and linear terms over this bracket is $O(T^{1/2})$, absorbed by the remainder.

This completes the proposition. No short interval free of three-dimensional eigenvalues has been assumed.

\newpage

## 17. Independent motivation at arbitrary angles

Here is a wedge calculation that does not interpolate the sequence of special angles by assumption. In an infinite three-dimensional wedge of opening $\theta$ with **both** faces Neumann, let $K_\theta(t)$ be the diagonal heat kernel on one face, at distance one from the edge. Use the boundary limit of the volume kernel for $\partial_t=\Delta$. Write $p=\pi/\theta$. Separation of variables gives, at $v=1/(2t)$,
$$
 K_\theta(t)=\frac{e^{-v}}{2\theta t\sqrt{4\pi t}}
                  \left[I_0(v)+2\sum_{j\ge1} I_{jp}(v)\right].
$$
Indeed the longitudinal factor is the one-dimensional Gaussian diagonal. The angular Neumann cosine modes have squared endpoint values $1/\theta$ and $2/\theta$. In each mode the regular radial heat kernel at radii $(1,1)$ with radial measure $r\,dr$ is
$$
 \int_0^\infty e^{-t z^2}J_{jp}(z)^2 z\,dz
                       =e^{-v}I_{jp}(v)/(2t)
$$
by the Hankel transform and [4, 10.22.67]. $I_\nu$ here denotes the modified Bessel function, unrelated to the phase integral in §15.

A regularized Green difference is obtained by integrating the difference of $K_\theta$ and the half-space kernel $K_\pi$ in time. With
$P_p(v)=p[I_0(v)+2\sum_{j\ge1} I_{jp}(v)]$, substitution gives the prefactor and integrand
$$
 \frac{1}{2\pi\sqrt{2\pi}}\,v^{-1/2}e^{-v}
                          [P_p(v)-P_1(v)]\,dv .
$$
We define the regularization and evaluate it next. This calculation is separate from the proof for special angles.

\newpage

## 18. A continuous formula for the wedge term

Replace $v^{-1/2}e^{-v}$ in §17 by
$$
          \pi^{-1/2}\int_{\cosh(2\epsilon)}^\infty
                            (s-1)^{-1/2}e^{-s v}\,ds
$$
for $\epsilon>0$, which increases to that weight as $\epsilon\downarrow0$. For $s=\cosh w>1$ one has
$$
         F(s)=\int_0^\infty e^{-sv} I_\nu(v)\,dv
                          =e^{-\nu w}/\sinh w\quad(\nu\ge0).
$$
For example, the Bessel equation integrated by parts gives
$(s^2-1)F''+3sF'+(1-\nu^2)F=0$. Then $F(\cosh w)\sinh w$ has second derivative equal to $\nu^2$ times itself. The leading behavior $F(s)\sim 2^{-\nu}s^{-1-\nu}$ at infinity from the Bessel series selects the displayed solution, including $\nu=0$.

For fixed cutoff one may integrate the positive series separately by Tonelli. The Laplace transform of $P_p$ is $p\coth(pw/2)/\sinh w$ by a geometric sum; the outer integrals converge. Subtract and set $s=\cosh(2u)$. The regularized difference is
$$
 \frac1{2\pi^2}\int_\epsilon^\infty
              \frac{p\coth(pu)-\coth u}{\sinh u}\,du
                  \longrightarrow C(\theta)/\pi .
$$
Thus the proposed contribution per unit edge length agrees with a local Neumann Green calculation at every angle. Neither a full-edge heat asymptotic for the mixed problem nor a sharp remainder follows just by this calculation. For example, the phase counting in §§12–14 used global information absent from the wedge.

\newpage

## 19. A coarse bound for every tank

For fixed free surface the eigenvalues are nondecreasing under enlargement of the fluid domain with Neumann walls: restricting the energy minimizer of a given free trace to the smaller domain cannot increase its energy. Use min-max on the trace space. Thus enlarging the fluid domain decreases the count.

Choose $q,r\ge2$ so that $\pi/(2q)\le\alpha$ and $\pi/(2r)\le\beta$. The corresponding triangle lies in $\Sigma$, by comparing the two bounding lines at each endpoint. Formula (2) for this smaller tank gives an upper bound on $N(T)$. For a lower bound take a deep rectangular box containing the tank. Its separated eigenvalues are $k\tanh(kd)$, with depth $d$ and
$$
 k=\pi\sqrt{(m/L)^2+(n/M)^2},\quad m,n\in\mathbb Z_{\ge0}.
$$
Thus even the count with $k<T$ is a lower bound. The quarter-ellipse calculation of §§13–15 with phase zero and the $m=0$ row included gives
$$
 N(T)\ge\frac{LM}{4\pi}T^2+\frac{L+M}{2\pi}T-O(T^{2/3}).
$$
In particular this comparison gives the area term with $O(T)$ error for all angles here. It cannot directly establish (2): the comparison slopes $\pi/(2q)$ are not dense. When both actual angles are at most $\pi/4$, one may improve the box bound by taking a containing triangle with the next larger special angles.

The simple image count for $\pi/p$ at odd integer $p$ is also insufficient. The terminating reflected **surface** field in §7 uses $p=2q$; its terminal exponent and decay estimates need a different argument outside this family.

\newpage

## 20. Independent numerical checks

In **ritz.py** we use real polynomials on a physical triangle with $L=M=1$. Write the bottom vertex as $(a,-d)$. On the square use
$$
       x=a(1-w)+ws,\quad y=d(w-1),\qquad 0<s,w<1.
$$
The Jacobian is $dw$ (depth times $w$). The basis with $i+j\le D$ is
$$
 \sqrt{(2i+1)(2i+2j+2)/d}\,
      P_i(2s-1)\, w^i P_j^{(0,2i+1)}(2w-1).
$$
Jacobi orthogonality makes its volume mass the identity. The code assembles the gradient form by product Gaussian quadrature, uses the exact polynomial traces at $w=1$, and compares negative Ritz values with the independent prediction of §§6–9.

At $T=35.7$ these are the observed counts at degrees $28,40,52$. Write $q=\pi/(2\alpha),r=\pi/(2\beta)$ also off the special grid.

| $(q,r)$ | Negative levels | Prism count | First two terms of (2) |
|:---|---:|---:|---:|
| $(2,2)$ | 12 | 130 | 128.86 |
| $(2,3)$ | 13 | 140 | 138.74 |
| $(3,3)$ | 13 | 150 | 148.63 |
| $(2,4)$ | 13 | 152 | 149.85 |
| $(3,4)$ | 13 | 161 | 159.74 |
| $(2.5,3.5)$ | 13 | 151 | 148.93 |

For the first five rows the largest absolute discrepancy of individual predicted and degree-52 negative levels was below $1.4\cdot10^{-5}$. These are floating-point diagnostics, not rigorous enclosures. The final row does not test the asymptotic rate.

\newpage

## 21. Sources and scope

[1] J. Mayrand, C. Senécal and S. St-Amant, [Asymptotics of sloshing eigenvalues for a triangular prism](https://doi.org/10.1017/S0305004121000712), Math. Proc. Cambridge Philos. Soc. **173** (2022), 539–571. Numbering here refers to [arXiv:2007.15160v1](https://arxiv.org/abs/2007.15160v1). See Theorems 1.4–1.8, Conjectures 1.9 and 1.11 and §5.2. The edge and surface families and their gluing in §§6–8 here are based on that work. Our additions include the fixed-threshold exhaustion, count remainder and explicit all-angle test (2).

[2] M. Levitin, L. Parnovski, I. Polterovich and D. A. Sher, [Sloshing, Steklov and corners: Asymptotics of sloshing eigenvalues](https://doi.org/10.1007/s11854-021-0188-x), [open version v5](https://arxiv.org/abs/1709.01891v5), Theorem 1.1. The planar enumeration with its absolute index is essential to §5.

[3] D. S. Grebenkov, M. Levitin and I. Polterovich, [Spectral properties of the Dirichlet-to-Neumann map for the Helmholtz equation](https://arxiv.org/abs/2604.11526v1), introduction and §8.1. Context on separation of variables and mixed boundary conditions.

[4] NIST Digital Library of Mathematical Functions, [§10.22](https://dlmf.nist.gov/10.22), in particular [10.22.67](https://dlmf.nist.gov/10.22.E67) and §10.22(v); [§10.25](https://dlmf.nist.gov/10.25) and [§10.40](https://dlmf.nist.gov/10.40) for modified Bessel functions.

The general-angle difficulty was already raised by [1]. We newly propose the specific integral and power remainder together. Our proof for the special family and numerical checks are offered for review. We do not claim that a finite collection of corner reflections suffices in other geometries.
