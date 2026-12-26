# A compulsory logarithmic loss in dimension three

Keep the hypotheses of [the three-dimensional rate estimate](rate.md). We show uniformly that

$$
g\lambda-\Pr(S(0)=1)
\ \ge\
\left(\frac{27}{4\pi^2g}-o(1)\right)\lambda^2\log(1/\lambda).
\tag{36}
$$

This is a one-sided coefficient. Other generations can contribute additional losses.

## 1. Single sleepers with a returning main path

By (20), $\Pr(S(0)=1)\le p\,\mathbb E K\le pg-p\,\mathbb E J$. Fix $0<\delta<1/2$ and restrict to

$$
0<|y|\le p^{-1/2+\delta}.
$$

For each such $y$ use the event that the main path hits $y$ and subsequently returns to zero, while the path started at $y$ hits zero. Require a good list with $y$ as its only entry, as in [the priority construction](../four/chains.md#1-assigning-departures).

The three required hits, in their stated order on each path, have joint probability

$$
\frac{H_D(0,y)}{H_D(y,y)}
\left(\frac{H_D(y,0)}{H_D(0,0)}\right)^2
=(1+o(1))\left(\frac{G(y)}g\right)^3 .
$$

Indeed $G(y)\ge c/(1+|y|)$ by [the Stirling lower bound](../applications.md#1-moving-sites-in-the-point-source-aggregate), and the absolute kernel errors are $O(\sqrt p)$ by [the first walk comparison](cycles.md#1-geometric-segments) and the negligible killing error. Conditional on the hits, the terminal path contributes a geometric count of mean $H_D(0,0)=g+o(1)$ and bounded second moment. Each path has conditional expected length $O(\ell/p)$, by the exponential tail divided by the probability of the conditioning, which is at least a fixed power of $p$.

Take the portion in [(32)](rate.md#1-sampling-the-loops-first) of mass at least $pg(1-C\sqrt p)$ with a sleeper at $y$ and zero filled. Conditional on this portion and the three hits, the remaining good-list tests fail with probability $o(1)$ uniformly in $y$. In fact there is no condition 2 to impose. For condition 4, the expected length of excursions returning before first hitting $y$ is still $O(p^{-1/2})$ as in [the rate proof](rate.md#3-total-losses), since further conditioning on return after hitting $y$ does not change the path to its first hit. Thus encountering a prior sleeper costs $O(\sqrt p)$. For condition 3, discard the negligible conditional tails past $p^{-3}$, then use the exterior domination and (33) with $E=\{0,y\}$. The term $p^{3/2}$ costs $O(\sqrt p\,\ell)$ summing over visited sites. For either $v\in E$ sum $CpG(w-v)$ over distinct visited sites $w$ within $p^{-1/5}$ of $v$ at cost $O(p^{2/5})$ by counting sites. At larger distances each term is at most $C p^{6/5}$, giving $O(p^{1/5}\ell)$ in expectation. Weighting failures by the terminal count still costs $o(1)$ by Cauchy–Schwarz.

On success the terminal visits all have company by (21). Good-list events are disjoint, so multiplying and summing yields

$$
\mathbb E J\ge(1-o(1))\frac p g
 \sum_{0<|y|\le p^{-1/2+\delta}} G(y)^3 .
\tag{37}
$$

## 2. Computing the coefficient

For clarity the normalization of the three-dimensional lattice Green function follows from Fourier inversion. With $\phi(t)=(\cos t_1+\cos t_2+\cos t_3)/3$,

$$
G(y)=\int_{[-\pi,\pi]^3}\frac{e^{-it\cdot y}}{1-\phi(t)}\,\frac{dt}{(2\pi)^3}.
$$

One can first sum with factor $q^n$ at time $n$ and use integrability of the singularity at zero. Choose a smooth radial cutoff $\chi$ equal to one near zero and supported within $|t|<\pi$. Subtract $6\chi(|t|)/|t|^2$ from the multiplier. The remainder is bounded near zero with first derivatives $O(1/|t|)$ by Taylor expansion of $\phi$. Its Fourier coefficients are $o(1/|y|)$ by integration by parts in a coordinate with largest $|y_i|$ and the Riemann–Lebesgue lemma. The boundary at a deleted ball around zero costs a vanishing area times the bounded remainder.

Writing $r=|y|$, the subtracted part contributes

$$
\frac{3}{\pi^2 r}\int_0^\infty \frac{\sin(rt)}{t}\chi(t)\,dt
\sim \frac{3}{2\pi r}.
$$

Indeed one may replace the cutoff by $e^{-t}$ at cost $o(1)$ in the integral by the Riemann–Lebesgue lemma. The resulting integral equals $\arctan r$ by differentiation. Summing the cube over lattice sites up to distance $R$ gives

$$
\sum_{0<|y|\le R}G(y)^3
=\left(\frac{27}{2\pi^2}+o(1)\right)\log R .
$$

For the factor $4\pi$ in the sum of $|y|^{-3}$ compare with the integral over unit cubes. The gradient error at distance $r\ge2$ is $O(r^{-4})$ per cube, summable. Use (37) and let $\delta$ decrease to zero after $p\downarrow0$. This gives (36) since $p\sim\lambda$ and $p\le\lambda$.

## 3. Transfer to both quantities

The [point-source argument](../applications.md#1-moving-sites-in-the-point-source-aggregate) gives the two bounds (31), (36) at every moving interior site with the inner limit $N\to\infty$ taken first. The [supercritical comparison](../applications.md#2-a-comparison-from-below-for-the-fixation-threshold) transfers the lower bound on local density from (31) to the same lower bound on $\rho$. The [subcritical comparison](../applications.md#3-a-comparison-from-above) transfers the upper bound on local density from (36) to the same upper bound on $\rho$ via the normalized Green potential of the input with one active per site. The fixed-$p$ filling condition is automatic for this last input at sufficiently large bulk distances. Thus in dimension three,

$$
\left(\frac{27}{4\pi^2g}-o(1)\right)\lambda^2\log(1/\lambda)
\le g\lambda-\rho \le C\lambda^{5/3}.
$$
