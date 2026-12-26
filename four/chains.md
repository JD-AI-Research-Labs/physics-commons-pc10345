# Chains returning to zero

Assume the setup of [the short loop construction](witness.md). Our aim is the same local expansion as [(12)](../expansion.md#3-restoring-sleep) in dimension four. We count visits supplied by finitely many generations of sleepers and bound the remaining visits using [(16)](paths.md#1-sums-over-paths). The number of generations used for the lower bound is sent to infinity after taking the small-$p$ limit.

## 1. Assigning departures

Hold zero first. Write $\sigma$ for the exterior sleepers with law from $\nu_{\{0\}}$. Release the retained active with sleep still disabled at zero. Let $K$ count departures there when the departing particle is the only active particle anywhere, and $J$ count departures with company at zero. We always retain a singleton at zero as long as there is other activity. Write $T=K+J$. If zero did not fill, take all counts to be zero. By [the trial argument](../trials.md#2-holding-a-site-until-the-end) and [the extension (14)](../applications.md#2-a-comparison-from-below-for-the-fixation-threshold),

$$
\mathbb E T\le g,\qquad
\Pr(S(0)=1)=\mathbb E(1-q^K).
\tag{20}
$$

Assign to the retained active and all initial sleepers mutually independent first paths $W_0,W_y$ with the law used in [(19)](witness.md#2-a-path-through-other-sleepers), independent of the holding history. A first path ends upon killing or at the first sleep attempt off zero, effective or otherwise. Sample placeholder paths also for vacant sites. Call the path of the retained active the main path, and let $M$ count its visits to zero, including the initial one, when zero filled. On that event $M$ is geometric of mean $h=H^0_{D,p}(0,0)$ and is bounded in tail by the free count. Let $L_y$ count visits to zero on $W_y$ for $y\ne0$.

Use the following legal, adaptive order.

* Follow the main path until it ends or returns to zero, letting other particles wait. At a return, process all other activity with the main particle retained at zero. Then continue the main path. It loses its special role when its first path ends.
* A sleeper from the initial background first woken by the main path or by a priority path is given priority until its first path ends. Whenever processing other activity, first run priority paths if possible. In case of company at zero retain the main particle if still on its main path, next prefer a priority particle, and choose a surplus to move. A singleton at zero waits for all other activity. Resolve all remaining ties by fixed rules. After a first path ends its label has no priority, even if it stays active or wakes again.

All first paths of awakened sleepers are realized even if interrupted, by finite stabilization. For this order the random variables used at each step are fresh, as in [the first path comparison](../expansion.md#1-first-paths-account-for-the-departures). Every main departure at zero contributes to $K$.

Consider the directed graph with source zero, other vertices the initially occupied sites off zero, and an arrow from $u$ to each other nonzero vertex visited by $W_u$. For any distinct nonzero $y_1,\ldots,y_k$ in $D$ write $y_0=0$ and $E=\{0,y_1,\ldots,y_k\}$. Call the list good when all the following hold.

1. Zero filled and each $y_i$, $1\le i\le k$, initially holds a sleeper in $\sigma$. Each $W_{y_i}$ visits $y_{i+1}$ for $0\le i<k$, and $W_{y_k}$ visits zero.
2. Within the listed nonzero sites each path from $E$ visits only its own site, if nonzero, and its prescribed successor, if nonzero. No $W_{y_i}$ for $1\le i<k$ visits zero. For $k\ge2$ the main path has no return to zero after first visiting $y_1$.
3. No path from $E$ visits an initially occupied exterior site $w\notin E$ from which a sequence through exterior sleepers reaches any $v\in E$. This has the meaning of $A_E(w,v)$ in (19), evaluated on the actual exterior configuration and independent paths.
4. In all excursions of the main path that return to zero strictly before its first visit to $y_1$, it encounters no initially occupied exterior site.

These good-list events are disjoint over all lists and lengths. Indeed among reachable vertices different from zero only $y_k$ has a first path visiting zero, and the displayed chain is its only simple route from the source. A route leaving the list cannot come back to it or reach zero by condition 3. Within the list use condition 2.

On a good list, all $L_{y_k}$ visits are actual departures with known type. They contribute to $J$ exactly in the case

$$
k=1\quad\text{and the main path returns to zero after first visiting }y_1.
\tag{21}
$$

Otherwise all of them contribute to $K$. Here are details accounting for possible other activity. Up to the main stretch containing the first visit to $y_1$, no other particles have been woken, by conditions 2 and 4. During this stretch all newly woken sleepers wait. Thus $y_1$ acquires priority. Each priority label is graph-reachable. Until the last listed sleeper is woken there is always a priority predecessor still able to move once the main stretch has ended. In fact no earlier listed first path other than the main path can reach zero, and the next sleeper can only be first woken along its prescribed incoming arrow while these paths have priority. No other priority label can visit zero before the terminal one. Thus by induction no activity lacking priority is needed or processed before the last sleeper acquires priority. In case (21) this last path is processed while the main particle is retained, with company at every zero visit. Otherwise the main path has ended, and only the terminal priority label can reach zero among priority labels. At each visit this label will be retained until all others are stable, even if other activity produces additional arrivals at zero. Its own departures there are therefore solitary.

## 2. Lower bounds from a fixed number of generations

Let $V$ be the contribution $\min(L_{y_k},\lfloor p^{-1/4}\rfloor)$ on the unique good list, zero if none. We have

$$
T=M+V+R,\qquad R\ge0.
\tag{22}
$$

Fix $k$. Use precisely the restrictions on $y_1,\ldots,y_k$ from [the walk estimates, §2](paths.md#2-restricting-the-intermediate-sites), with fixed $\epsilon,A$ for $k\ge2$. For each such list we claim

$$
\mathbb E[V\,\mathbf1_{\{\text{list good}\}}]
\ \ge\ (1-O(p^{1/50}))\,
p^k H(0,y_1)\cdots H(y_k,0).
\tag{23}
$$

Constants can depend on $k,\epsilon,A$. We spell out the uniformity needed for $k=1$ since the total weight at that length can be of order $p\log(1/p)$.

First condition each of the $k+1$ designated paths on hitting its required target, the last target being zero. These paths are still independent of the background and of all exterior paths. Write $H_D=H^0_{D,p}$. The hit probabilities are $H_D(i,j)/H_D(j,j)$ for the corresponding successive pairs $i,j$. The conditional terminal count has geometric law of mean $h$, hence bounded second moment and exponentially small truncation loss. At all required pairs $H_D(i,j)=(1-o(p^a))H(i,j)$ for any fixed $a>0$. Indeed the paths start well inside $B_{p^{-4}}$, the tail at $p^{-3}$ steps is at most $C\exp(-c/p^2)$, and after exit at most $g$ additional visits are expected. The full hit probabilities are at least $\exp(-C\ell^2)$ by [§1](paths.md#1-sums-over-paths), including the terminal pair by the same estimate using $B$ and symmetry. The conditional mean lengths are bounded by $C\ell^2/p$. The tails past $p^{-3}$ are still exponentially small.

Now take the portion constructed in [the short loop argument](witness.md#1-short-loops) for $F=\{0\}$ and $Y=\{y_1,\ldots,y_k\}$. This is allowed even for $k=1$ and $y_1$ close to zero. It has probability at least $(pg)^k(1-O(p^{1/10}))$. Within it we bound the conditional probabilities of failure of conditions 2–4 under the required hits. For the exterior we may use the law of $\nu_E$ at cost of a bounded factor, by the domination in that construction.

* For $k\ge2$ the probability that a designated path visits a third listed point is $O(p)$, since in either order the two hits cost at most $C p^2$ before conditioning, by the Green bound at distances at least $\epsilon r$. The required hit has probability at least $c p$. A main return after reaching $y_1$ also costs $O(p)$ by the strong Markov property. For $k=1$ there is no restriction in condition 2.
* The expected total length of the returning main excursions before the first hit of $y_1$, conditional on this hit, is $O(\ell)$ uniformly. For a first return of length $n$ the probability is bounded by $C q^{n-1}(1+n)^{-2}$. Its length-weighted sum is $O(\ell)$, and the total return probability is bounded away from one by transience. For a prefix of successive returns avoiding $y_1$, the probability of a subsequent hit from zero cancels the conditioning denominator. Sum the expected lengths of the successive last excursions of such prefixes, using the geometric bound for the previous ones. Thus (18) bounds failures of condition 4 by $O(p\ell)$.
* For condition 3 discard the negligible path tails above, so all visited sites are in $B_{p^{-4}}$. At each distinct exterior site $w$ visited by a designated path and for each $v\in E$, use (19). The terms $C p^{1+1/10}$ cost $O(p^{1/10}\ell^2)$ by the conditional length bounds. For the terms $C p G(w,v)$ split at distance $p^{-1/8}$ from $v$. The near sites cost $O(p^{1/2})$ by counting distinct sites. At the far sites $G(w,v)\le C p^{1/4}$, giving $O(p^{1/4}\ell^2)$ in expectation. This use of (19) only involves paths with exterior starting points, independent of the designated paths.

The failure probability is therefore $O(p^{1/10}\ell^2)$. Weighting by the terminal count costs at most its square root times a bounded factor, by Cauchy–Schwarz. Multiply the resulting lower bound for the capped count by the probability of the portion and by all the hit probabilities. The terminal mean $h$ cancels the last denominator, and the others are at most $g$. This proves (23).

## 3. Exhausting the available mean

By (20), (22) and the probability of filling at zero,

$$
\mathbb E(V+R)\le g-H(0,0)+o(p)=O(p\ell).
$$

For each fixed $m_0\ge1$ sum (23) over the restricted lists of lengths $1,\ldots,m_0$. The total loss from its relative error is $O(p^{1+1/50}\ell)=o(p)$ by (16). Take $p\downarrow0$, then remove the restrictions as in (17). By (16) and disjointness,

$$
\limsup_{p\downarrow0}p^{-1}\big(g-\mathbb E(M+V)\big)\le C'/m_0 .
$$

Since $m_0$ is arbitrary and $M+V\le T$, this proves

$$
\mathbb E T=g+o(p),\qquad \mathbb E R=o(p).
\tag{24}
$$

To compute $\mathbb E J$ we need only count $V$ in case (21), up to the error (24). For any $y\ne0$ its contribution at $y_1=y$ divided by $p$ has upper bound

$$
g\,\Pr(W_0\text{ hits } y)\,
   \Pr(W_y\text{ hits }0)\,H_D(y,0)
\le \frac{G(y)^3}{g}.
$$

Indeed use (18) for the initial sleeper, the strong Markov property for the subsequent main return and independence for the terminal visit count. Each of the two hit probabilities is bounded by the free hitting probability. For each fixed $y$ the bound is asymptotically attained. In the proof of (23) include the extra indicator of a main return after the hit. It is independent of the terminal count under the required hits, with probability tending to $G(y)/g$. Dropping the same failures still costs $o(1)$ in conditional expectation, and the walk kernels converge to the free Green values. Since $\sum_y G(y)^3<\infty$ in dimension four,

$$
\mathbb E J=\frac p g\sum_{y\ne0}G(y)^3+o(p).
\tag{25}
$$

Finally let $f(j)=1-q^j$. The bounds $K\ge M$ and $0\le K-M\le V+R$ imply

$$
0\le p(K-M)-[f(K)-f(M)]\le p^2 V(M+V)+p R.
$$

For the first $\min(V,K-M)$ new trials use $1-q^j\le pj$, and for any rest use $1-q^j\le1$. The upper bound has expectation $o(p^2)$ since $\mathbb E V^2\le p^{-1/4}\mathbb E V=o(1)$ and $M$ has bounded second moment. By the geometric formula on filling and $h\to g$,

$$
\mathbb E f(M)=p\mathbb E M-p^2g(g-1)+o(p^2).
$$

Combining (20), (24) and (25), then using $p=\lambda/(1+\lambda)$, gives

$$
\Pr(S(0)=1)= pg-p^2\left(g(g-1)+\frac1g\sum_{y\ne0}G(y)^3\right)+o(p^2)
= \lambda g-\frac{\lambda^2}{g}\sum_y G(y)^3+o(\lambda^2).
\tag{26}
$$

This is uniform under the two hypotheses of [the short loop construction](witness.md). At fixed $p$ both apply eventually to all the filled-ball inputs of [(6)](../expansion.md), and also to the supercritical bulk comparisons for each fixed $\zeta>\rho$. Thus the [point-source transfer](../applications.md#1-moving-sites-in-the-point-source-aggregate) and the two [critical density comparisons](../applications.md#2-a-comparison-from-below-for-the-fixation-threshold) apply exactly as before using (26). The inner-bound estimates and exit-time argument there require only $d>2$. This gives [(13) and (15)](../applications.md) also for $d=4$.
