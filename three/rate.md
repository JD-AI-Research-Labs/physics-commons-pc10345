# An error bound in dimension three

We use [the holding hypotheses](../four/witness.md), now on $\mathbb Z^3$. Under these hypotheses

$$
\Pr(S(0)=1)=g\lambda+O(\lambda^{5/3}).
\tag{31}
$$

The estimate applies in particular to the point-source and critical-density comparisons. The short-loop construction below refines the one in dimension four. We keep the [same definition of good lists and the same adaptive priority order](../four/chains.md#1-assigning-departures), in particular the trial identity (20) and company rule (21), which did not use the dimension.

## 1. Sampling the loops first

We strengthen [the short-loop witness](../four/witness.md#1-short-loops) as follows. Keep $F$ held with $0\in F$, and specify distinct $y_1,\ldots,y_k$ off $F$ with $k\le s=\lfloor p^{-1/3}\rfloor$. All specified and held sites are in $B_{p^{-4}}$. Let $Y=\{y_1,\ldots,y_k\}$ and $E=F\cup Y$. There is a portion of $\nu_F$ where $F$ filled and $Y$ consists of sleepers. Its exterior measure off $E$ is dominated by $(pg)^k$ times that of $\nu_E$ restricted to all of $E$ filled. Its mass is at least

$$
(pg)^k\left(1-C k\sqrt p-C\sum_{1\le i<j\le k}G(y_i-y_j)^2\right).
\tag{32}
$$

To see this hold $E$ and require complete filling there. For each of the $k$ restored particles use a loop with up to $p^{-3}$ jumps and a sleep, again charging dummy coins at any held site. Specify independent path choices before testing for any exterior encounters. In units of $pg$, a loop of length $j$ has mass $q^j P^j(0,0)/g$ with the usual conditional walk law. This measure has total mass between $1-C\sqrt p$ and one by [the geometric segment estimates](cycles.md#1-geometric-segments) and has length integral at most $C p^{-1/2}$ by the free point bound. No such loop can exit $D$.

Discard choices where a loop from $y_i$ visits another $y_j$. The lost mass in these units is at most $C G(y_i-y_j)^2$ for the ordered pair, since a free walk must hit the other point and subsequently contribute a return to $y_i$. Discard also loops meeting any exterior sleeper. This costs at most $C p$ times the sum of the length integrals and initial masses by [(18)](../four/witness.md) and independence, hence at most $C k\sqrt p$. These exclusions are union bounds in the product of the loop measures and the held background law. On success the loops execute the specified legal histories without changing the exterior. Including the negligible filling failure proves (32) and the domination.

The same improvement applies in [(19)](../four/witness.md#2-a-path-through-other-sleepers). For $w\in B_{p^{-4}}\setminus E$ we have

$$
\Pr_{\nu_E}\Big(\bigcup_{v\in E}A_E(w,v)\Big)
\le C p\left(\sqrt p+\sum_{v\in E}G(w-v)\right).
\tag{33}
$$

Use (32) just for the singleton $w$ off $E$, so the exceptional occupied mass is charged only once by (18). On the constructed portion use the insertion bound for each target $v\in E$ exactly as in the proof of (19).

## 2. Bookkeeping for a proposed list

Put $n=k+1$. Restrict attention to $1\le k\le s$ and to distinct nonzero $y_i$ in $B_{p^{-4}/4}$. Set $x_i=y_i$ for $1\le i<n$, $x_0=x_n=0$. Use (32) for $F=\{0\}$. For the designated path from $x_i$ require a hit of $x_{i+1}$, and weight the last designated path by its visit count $L_{x_{n-1}}$ at zero. These paths are independent given the holding history. If the portion had full mass $(pg)^k$, the expected weighted contribution of the required hits would be at least

$$
p^k H_D(x_0,x_1)\cdots H_D(x_{n-1},x_n),
\tag{34}
$$

since each hit denominator $H_D(x_j,x_j)$ is at most $g$ and the terminal factor with visits is exactly $H_D(x_{n-1},0)$. We subtract upper bounds for the mass deficit and all failed tests. For this purpose there is also a uniform upper bound by a constant times

$$
\frac1p\prod_{i=0}^{n-1}b(x_{i+1}-x_i).
\tag{35}
$$

Indeed $H_D(x_j,x_j)\ge g-C\sqrt p$ by [§1 and §2 of the cycle estimates](cycles.md). Each unweighted hit probability is therefore at most $(1+C\sqrt p)b(x_{i+1}-x_i)/(pg)$. The terminal weighting adds at most a factor $g$. Since $n\le s+1$, the product of all correction factors is bounded independently of $p$.

We record two rules for extra visits on one path. For an edge $x=x_i$ to $z=x_{i+1}$ and $w$ different from $z$, the following replacements of its factor $b(z-x)$ in (35) still give upper bounds up to a constant for weighted contributions restricted by the indicated extra visit.

* For a visit to $w\ne x$ before first hitting $z$, replace the factor by
  $b(w-x)b(z-w)/p$.
* For a visit to $w$ after first hitting $z$, multiply by $G(w-z)$, or by the sharper $C b(w-z)/p$.

In the first case bound the two ordered hits by $H_D(x,w) H_D(w,z)$ and use $H\le(1+Cp)B$. In the second apply the strong Markov property upon hitting $z$. If this is the terminal path, pre-hit restrictions still leave the conditional mean of its zero count at most $g$. For a post-hit test, starting from $z=0$, the expected zero count on the event of visiting $w$ is at most $2g$ times the probability of that event. Indeed the visits to zero before the first hit of $w$ can be summed by attaching to each such visit the probability of a future hit from zero. The visits after the hit have conditional expectation at most $g$. This proves both rules with terminal weighting.

The weighted contribution of designated paths of more than $p^{-3}$ jumps summed over the proposals is negligible to every power of $p$. Replace the corresponding hit factor by its exponential tail, using Cauchy–Schwarz and the bounded second moment of a free visit count if it is the terminal path. Sum the remaining open chain as in [the cycle estimates](cycles.md#2-estimates-on-cycles). We may therefore take every visited site to be in $B_{p^{-4}}$ in applying (33).

## 3. Total losses

All bounds below include the probability of the portion and the required hits, with terminal visit weighting as above. Sum over the stated range of $k$ and lists. When overestimating by (35) we may include repeated vertices and unrestricted locations in nonnegative sums. Use $\mathcal C_n$ and [(30)](cycles.md#2-estimates-on-cycles).

**Mass deficit.** The $k\sqrt p$ part of (32) costs at most $Cp\sum_{n\le s+1} n^{-1/2}=O(p\sqrt s)$. The sum of squares costs $O(p^{3/2}\ell s^{3/2})=O(p\ell)$, since it is absent at $n=2$. This uses the upper bound (35) for the full mass times the relative deficit, even where the lower bound (32) is negative.

**Additional visits among listed points, condition 2.** For a path edge $x$ to $z$ and a listed point $v\ne z$ (possibly $x$ or zero), a visit after the required hit costs an extra $G(z-v)$ up to constants. Summing over the edges and choices of $v$ costs $O(ps+p\ell)$ by (30). This covers also main returns after the first visit to $y_1$ when $k\ge2$.

For a visit to a third listed point $v\notin\{x,z\}$ before first hitting $z$ the replacement in §2 splits the cycle into two cycles with a common vertex $v$. Both lengths $a,n+1-a$ are at least two. The sum for these indices is bounded by

$$
\frac C{p^2} b_a(0)b_{n+1-a}(0)
 \le C p\, a^{-3/2}(n+1-a)^{-3/2}.
$$

Indeed the shared vertex is already on the original cycle. One of the cycles is anchored at the origin and the other is summed relative to its common vertex. For each edge the possible choices of $v$ have different $a$, taking $a$ to be the length on the side containing the edge from $x$ to $v$. Summing first over $a$, then over $n$ edges and finally over $n$, gives $O(p\sqrt s)$.

**Earlier returning main excursions, condition 4.** Given the hit of $y_1$, the expected total length of the main excursions returning before that hit is $O(p^{-1/2})$. Use the [same return-prefix argument](../four/chains.md#2-lower-bounds-from-a-fixed-number-of-generations) with the length-weighted return probabilities bounded by $C\sum_{j\ge1}j q^{j-1}(1+j)^{-3/2}$. The exterior domination in (32) and the marginal bound (18) therefore charge at most $C\sqrt p$ times (35), or $O(p)$ in total.

**Paths through the exterior, condition 3.** Use (33) at a visited exterior site $w$, independently of the designated paths under exterior domination. The alternative route in that test uses only paths with exterior starting points. Sum over the edges where $w$ could be visited, allowing overcount.

For visits before the required hit, the first rule of §2 inserts $w$ in the cycle as a new vertex and contributes the extra $1/p$. The factor $p$ in (33) cancels it. For each $n$ the $\sqrt p$ term therefore costs at most $C n\sqrt p\,\mathcal C_{n+1}[1]$. The remaining terms sum to at most

$$
C\,\mathcal C_{n+1}\left[\sum_{i\ne j}G(x_i-x_j)\right].
$$

Indeed the position of the inserted vertex ranges from index 1 to $n$ and the target ranges over the other indices. The combined sums over $n$ are $O(p\sqrt s+ps)$ by (30).

For visits after the hit at $z$, the sharper second rule contributes $C b(w-z)/p$ and again the $p$ cancels. Summing over $w$ gives a bound for each $n$ of

$$
 C n\sqrt p\,\mathcal C_n[1]+
 C\,\mathcal C_n\left[\sum_{i,j}(b*G)(x_i-x_j)\right],
$$

including the target $v=z$. This also sums to $O(p\sqrt s+ps)$.

## 4. Finishing the rate estimate

All losses are $O(p^{2/3})$. By (29), (34) and the restriction and killing estimates in [the cycle calculation](cycles.md#2-estimates-on-cycles), adding these good terminal counts to the main visits recovers at least $g-O(p^{2/3})$ in expectation. To be precise, let $V_*$ count all terminal visits on a good list of any length, zero if none. Good-list events are disjoint by [the priority argument](../four/chains.md#1-assigning-departures). We may use $V=\min(V_*,\lfloor p^{-1/4}\rfloor)$ in this lower bound, since for the portion and the required hits the conditional terminal count has a geometric tail with mean at most $g$ before the additional tests, and the total mass of those hit contributions is bounded by (35) summed over proposals.

With the notation (20) and (22), we have

$$
g-O(p^{2/3})\le\mathbb E(M+V)\le\mathbb E T\le g,
\qquad \mathbb E R=O(p^{2/3}),\qquad \mathbb E V=O(\sqrt p).
$$

For the last estimate use $\mathbb E M\ge g-C'\sqrt p$ from the geometric segment estimates and filling. By (21), the counted company visits arise only on lists of length one with an additional main return. Their expected number is $O(p\ell)$ by (18), the two hit probabilities and the post-hit rule at $n=2$ with the bound following (30). This estimate applies to all singletons in the bulk. For singletons outside $B_{p^{-4}/4}$ use the exponential path length bound and sum over those sites. Equivalently the main path visits at most its length plus one sites, must have length at least $p^{-4}/4$ to go there and each corresponding independent terminal count has mean at most $g$. Thus $\mathbb E J=O(p^{2/3})$.

Finally $\mathbb E V^2\le p^{-1/4}\mathbb E V=O(p^{1/4})$. Apply the [same trial truncation](../four/chains.md#3-exhausting-the-available-mean) to obtain

$$
\Pr(S(0)=1)=p\mathbb E K+O(p^2+p\,\mathbb E R)
= pg+O(p^{5/3}),
$$

which proves (31).
