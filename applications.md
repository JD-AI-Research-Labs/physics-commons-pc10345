# Point source and critical density

Assume $d\ge5$. Put

$$
b_d(\lambda)=\lambda g-\frac{\lambda^2}{g}\sum_{y\in\mathbb Z^d}G(y)^3
$$

as in [the local expansion](expansion.md). We give the two transfers separately.

## 1. Moving sites in the point-source aggregate

Start with $N$ active particles at zero on the full lattice. First run internal diffusion limited aggregation, retaining one active on each newly visited site. All departures during this stage have company. Sleep attempts are therefore ineffective. As in [Hoffman, Richey and Son, §2.2](https://arxiv.org/pdf/2601.07816#page=5), the resulting set carries one active per site and the unused stacks are fresh.

For clarity, we include a short inner bound by the usual independent-walk continuation argument. For some sufficiently small $c_d>0$ the set contains the Euclidean lattice ball of radius $2 c_d N^{1/d}$ with probability tending to one. Indeed, give each particle an independent full walk and pause it on reaching a vacant site. Fix a proposed site $z$ in the ball. The expected number of visits to $z$ on these full paths is

$$
N G(z)\ge c N(1+|z|)^{2-d}.
$$

The lower bound follows by summing the point probabilities at times $n$ of matching parity between $(1+|z|)^2$ and $2(1+|z|)^2$. For large such $n$, at least $c n^{(d-1)/2}$ choices of the numbers of steps in the coordinates sum to $n$, have the required parities and differ from $n/d$ by at most $C_d\sqrt n$. Each choice has multinomial probability at least $c_d' n^{-(d-1)/2}$ and conditional probability at least $c_d' n^{-d/2}$ to attain $z$ by the independent coordinate signs, by Stirling's formula. Bounded distances can be absorbed in the constants.

The continuations from the $N$ occupied sites $A$ after the pauses are conditionally independent walks starting at distinct sites. Their mean total visits to $z$, including the starting points, are bounded by

$$
\sum_{y\in A}G(z-y)\le
\sum_{n\ge0}\min(1,C_d N(1+n)^{-d/2})\le C'_d N^{2/d}
$$

by the free point bound. Choose $c_d$ small enough that the first mean is at least four times this upper bound for all large $N$. Both counts are sums of independent variables, conditionally for the continuations. Each variable is zero or, conditional on a hit, geometric with mean $g$. Their upper and lower deviations past twice and half the common comparison scales have probabilities at most $C\exp(-cN^{2/d})$. Indeed for small $|s|$ any such variable $V$ satisfies $\log\mathbb E e^{sV}\le(s+C s^2)\mathbb E V$ by the geometric moment formula. Apply this at the separating threshold $2C'_d N^{2/d}$. If $z$ was not occupied the two counts must agree. A union bound proves the inner bound.

The remaining stabilization of the finite active set on the full lattice is almost surely finite. For instance, for fixed $N$ one may retain one particle at each occupied site and direct each excess along a shortest straight coordinate route to the first vacancy on its right, at most $N$ steps away. All departures have company. Requiring these arrows and then sleep at every remaining active singleton has probability bounded below by a positive constant depending on $N,d,\lambda$. This argument works from any intermediate state, including sleepers. In a finite box containing the support with margin $N+1$, this prescribed legal stabilization has no exits. Hence on the successful stack event the physical legal order also stabilizes without exits in boundedly many instructions if one requires no intervening sleep attempts along the routes. Restarting from the current state gives almost sure finiteness. The stack abelian property identifies the resulting law with the two-stage construction by passing through sufficiently large boxes.

For every $|x|\le c_d N^{1/d}$ the new active input therefore fills a ball about $x$ of radius tending to infinity on the same high-probability event. Apply (12) in growing killed boxes with $x$ translated to zero, then pass to the full lattice. The estimate is uniform over the input and domain, so with $N\to\infty$ first,

$$
\lim_{\lambda\downarrow0}\lambda^{-2}\limsup_{N\to\infty}
\max_{|x|\le c_d N^{1/d}}
\left|\Pr(S_N(x)=1)-b_d(\lambda)\right|=0 .
\tag{13}
$$

## 2. A comparison from below for the fixation threshold

We show that the same expansion applies at the Poisson fixation threshold $\rho=\zeta_c(d,\lambda)$. We use the fixation criterion and conservation of particle density for subcritical starts, as summarized in [Kaufman and Meisel, Lemma 6 and Proposition 1](https://arxiv.org/pdf/2512.00720#page=7). For the supercritical direction we use the filling argument of [Junge, Kaufman and Meisel, Lemmas 9–10](https://arxiv.org/pdf/2509.10616#page=6). We verify the comparison with the local expansion because the state at a filling time can include sleepers elsewhere.

For a finite set $A\subset D$ write $U^{\rm hold}$ for departures when one active is held at each visited site of $A$ and only surpluses there are moved. Write $U^{\rm free}$ for departures when sleep is disabled throughout $A$. All other sites obey their original rules, possibly also including previously designated holding sites. The initial input is all active, possibly zero on $A$. We have

$$
0\le \mathbb E(U^{\rm free}(z)-U^{\rm hold}(z))
\le\sum_{a\in A}G_D(a,z).
\tag{14}
$$

Indeed $U^{\rm free}$ has the law of $U^{\rm hold}$ with one extra active initially inserted at each site of $A$. Those extra particles can be held permanently, leaving the others free to move there. The holding rule for jump counts is the limit of ordinary sleep probabilities increasing to one on the held sites. To see the limit, use a jump whenever there is company, and a uniform coin at each singleton update. At probability one the singleton sleeps immediately, and each new arrival causes one surplus jump followed by another sleep if still alone. This is equivalent in jump counts to holding it. Stabilization is almost surely finite even with this rule, since one can force jumps towards the sink at non-held sites and route any surpluses at held sites, pausing other particles. For instance, use arrows along fixed shortest sink paths for a bounded number of jumps and require no sleeps at non-held sites. Each jump decreases total distance to killing. The same realization of a finite limiting history is obtained for all sufficiently close probabilities by using common uniforms. Jump counts are dominated in expectation with uniform integrability at fixed input and domain by the sum of independent walk lifetimes to killing. Thus (1) passes to the limit and gives (14). The actual completion from holding to disabled sleep has the nonnegative additional jump counts in this comparison. Indeed the holding stage is a legal prefix with these sleeps disabled, skipping ineffective attempts with company. The same holds for arrivals by summing against the jump probabilities.

Start now with independent Poisson active counts of mean $\zeta>\rho$ on a large cube. Every fixed finite set $A$ around a bulk site fills with probability tending to one under the holding rule. Indeed if some specified site in $A$ was never visited, requiring the other retained singletons to sleep immediately, of probability at least $p^{|A|}$, gives an ordinary stabilization with that site unvisited. This has vanishing probability by divergence of the ordinary odometer in the supercritical process. The convergence is uniform as distance to the boundary tends to infinity, by translation and monotonicity of the ordinary odometer in the domain. Holding fewer sites can only increase the set visited. These arguments are at fixed positive $\lambda$ and fixed finite $A$.

Here are the changes to the proof of (12) for this start. Use distance to the cube boundary in place of the filled radius in the inner limit.

* At zero, hold a singleton from the first visit if there is one. On no visit set all continuation counts to zero. This exceptional probability tends to zero in the inner limit. Instead of deleting an initially held particle, use (14) with $A=\{0\}$ for the whole continuation. This gives exactly the same upper bounds for departures and for arrivals as in §§1–2 of the local expansion.
* For the background $\sigma$, keep zero in holding mode. The occupancy at any other fixed $y$ satisfies the upper bound $pg$ and the lower bound in (4) multiplied by the probability of filling **both** zero and $y$ while holding them. Indeed apply (14) for the additional site $y$ with zero already held, then use the same geometric first path upon release of $y$. Passing the already filled, held zero simply forces a jump of a surplus, and a dummy stopping coin can be used there. The filling probability tends to one.
* For two further sites $y,z$, hold all three, and use (14) for the pair with zero already held. The proof of (5) applies with the event of incomplete filling discarded. Its probability vanishes in the inner limit. On complete filling, all visits to zero by the two first paths pass through it with company. Set $T_0=0$ on incomplete filling. In the first-path lower estimate for $\mathbb E T_0$, the extra loss is at most $4g$ times the probability of incomplete filling. The full estimate therefore remains $o(p)$ in the successive limits.
* In the first-path comparison condition on the holding history. All path lists can be sampled independently of this history. If zero was unvisited, omit the distinguished path and its contributions. For each fixed finite set in that argument this changes the bounds by an error vanishing in the inner limit, since visits have uniformly bounded conditional first moments. The upper bounds for total departures and arrivals follow directly from (14), so the summation of the tails is unchanged.

This proves (12) at every moving bulk site for the supercritical Poisson start, in the same order of limits. All errors after taking the inner limit have bounds independent of $\zeta>\rho$, since only filling required supercriticality. Averaging over the cube, the boundary layer of any fixed thickness costs a vanishing fraction. The mean final density is at most $\zeta$ by conservation before killing. We may in particular take $\zeta=\rho+\lambda^3$ at each fixed $\lambda$. This proves $\rho\ge b_d(\lambda)-o(\lambda^2)$.

## 3. A comparison from above

For an all-active input on a finite cube, expected mass balance gives

$$
\mathbb E (G_D S_\eta)(z)
=(G_D\eta)(z)-\mathbb E U_\eta(z)
$$

by symmetry of the walk. Thus (1) shows that the expected final Green potential is nondecreasing under extra insertions. Enlarge any input to have at least one active at every site. Its final law then equals the law from just one per site, since one may first legally route all surpluses to killing with company and fresh instructions remain. In particular for independent Poisson input of mean $\zeta<\rho$ the expected final Green potential is at most that from one active per site.

Take the cube $[-n,n]^d$, $z=0$, and divide by $\sum_y G_D(0,y)$, the mean time to exit. The normalized Green weight of every fixed boundary layer tends to zero. Indeed the denominator is at least $(n+1)^2$ by stopping squared distance minus time. After reaching a layer of width $l$ the remaining mean exit time is at most $C_d(l+1)(n+1)$ by projecting onto a nearest boundary coordinate and applying gambler's ruin to that lazy walk.

For the Poisson start the bulk occupation probability tends uniformly to $\zeta$ by subcritical fixation and conservation of mass. To see the uniformity, couple on common stacks. The local odometer is squeezed between that of any fixed contained ball and the finite almost sure infinite-volume count. As the ball grows they agree with probability tending to one. The final state is determined by the last instruction used there, or emptiness if unused. Thus the normalized potential tends to $\zeta$. For the input with one active per site, apply (12) directly to the bulk sites. Using $\zeta=\rho-\lambda^3$ when positive, or approaching $\rho$ from below at fixed $\lambda$, gives $\rho\le b_d(\lambda)+o(\lambda^2)$. Together with §2 this proves

$$
\zeta_c(d,\lambda)=\lambda g-\frac{\lambda^2}{g}\sum_y G(y)^3+o(\lambda^2)
\qquad(\lambda\downarrow0,\ d\ge5).
\tag{15}
$$
