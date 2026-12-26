# Making a specified list of sleepers

Use the notation of [the walk estimates](paths.md). Work in a finite domain $D$ with killing. The input consists of active particles and can be random, independent of all stacks. At each fixed small $p$ suppose

* $D$ contains the ball $B_{10p^{-4}}$ about zero,
* when all sites of that ball are designated for holding, the probability of filling the entire ball is at least $1-\exp(-p^{-4})$.

An input initially occupying the ball satisfies the second condition automatically. The supercritical Poisson inputs used in [the density comparison](../applications.md#2-a-comparison-from-below-for-the-fixation-threshold) also satisfy it for all sufficiently large bulk distances at each fixed $p$. The same filling bound holds for simultaneous holding on any subset of the ball. Releasing some of the sites simply allows further legal moves.

For a finite set $F$ of held sites write $\nu_F$ for the law after all activity other than the retained units has stabilized. This records the sleepers off $F$ and which held sites filled. Holding means that each visited member retains one active and routes any surplus with company. Holding several sites first and then releasing a subset gives the law for the remaining held set, by legality and the abelian property. At a held site we can use just a stack of uniform jump directions indexed by surplus departures. Equivalently a legal holding order uses original stacks and skips ineffective sleeps with company. When a site is released the unused instructions are fresh.

Two consequences of [the insertion inequality (1)](../trials.md#1-adding-one-particle) and [the holding comparison (14)](../applications.md#2-a-comparison-from-below-for-the-fixation-threshold) will be useful.

* For every $w\notin F$,
  $$
  \Pr_{\nu_F}(w\text{ occupied})\le pg. \tag{18}
  $$
  Indeed hold $F\cup\{w\}$ first, then release $w$ with sleep disabled there, keeping $F$ held. The expected number of departures from $w$ in this continuation is at most $G_D(w,w)$ by (14). Restore ordinary sleep by the [singleton trials](../trials.md#2-holding-a-site-until-the-end) at $w$, sending out any surplus while retaining a singleton there until all other activity outside $F$ has ceased. If $w$ did not fill, the continuation is empty. The trial bound gives (18).
* After obtaining the state of law $\nu_F$, insert an extra active at $w\in F$ and continue with $F$ still held. For $v\in F$ distinct from $w$ the expected number of arrivals at $v$ during the continuation is at most $G_D(w,v)$. Indeed insertion before the original holding stabilization gives the same total counts as insertion afterwards, by abelianness. Inequality (1) passes to holding by the argument for (14). Sum the resulting expected departure bounds against the transition probabilities into $v$. Both estimates are unconditional over the initial stabilization.

## 1. Short loops

Take $0\in F\subset B_{p^{-4}}$ and distinct $y_1,\ldots,y_k$ in $B_{p^{-4}}\setminus F$, with $k$ fixed. Require distances between different $y_i$ greater than $2m$ for $m=\lfloor p^{-1/8}\rfloor$. There is no separation requirement from $F$. Put $Y=\{y_1,\ldots,y_k\}$ and $E=F\cup Y$. A portion of the law $\nu_F$ has the following properties, with $\gamma=1/10$.

1. Its total probability is at least $(pg)^k(1-C_k p^\gamma)$.
2. On this portion all members of $F$ filled and every member of $Y$ holds a sleeper.
3. Its marginal off $E$ is dominated as a measure by $(pg)^k$ times the corresponding marginal of $\nu_E$ restricted to all of $E$ filled.

To construct this portion first hold $E$. Require all of $E$ filled and no exterior sleeper within distance $m$ of $Y$. By (18) the cost in probability is at most $\exp(-p^{-4})+C_k p m^4$. Restore the particles at the $y_i$ one by one. For each, require a walk of at most $m$ jumps returning to its own starting point, with no sleep attempt during the jumps and a final successful sleep at that point. More explicitly, on a loop of $j$ jumps require $j$ consecutive jump instructions and then a sleep, allowing $j=0$. Even at held sites use an independent dummy coin to charge the same factor $q$ per jump, continuing to route a surplus on any dummy failure but then discarding this history from the portion. No loop on a successful history wakes any sleeper. Disjoint loop neighborhoods and fresh instructions give the same conditional factor per site,

$$
p\sum_{j=0}^{m}q^j P^j(0,0)=pg\left(1-O(m^{-1}+pm)\right),
$$

using the free point estimate. This proves the three claims. Different choices of the list may use different constructions of portions of the same law.

## 2. A path through other sleepers

Give every exterior site its own independent stopped walk, started there, with the stopping rule of $H$ and with killing on exit from $D$. These paths are independent of the initial holding history. For distinct $w\notin F$ and $v\in F$ let $A_F(w,v)$ be the event that $w$ is occupied and one can reach $v$ by a finite sequence of these paths. The first path is that of $w$, and each new starting point must be an occupied exterior site visited by the previous path. One can always require starting points to be distinct. For $w\in B_{p^{-4}}\setminus F$ and $0\in F\subset B_{p^{-4}}$ we have

$$
\Pr_{\nu_F}(A_F(w,v))\le C p\big(p^\gamma+G(w,v)\big).
\tag{19}
$$

Indeed by (18) and the short loop construction with $Y=\{w\}$, the probability of occupation at $w$ outside the constructed portion is at most $C p^{1+\gamma}$. On the portion use domination by $pg$ times the exterior law with $F\cup\{w\}$ held and filled. Keep the independent path at $w$.

In this last system insert an extra particle at $w$ while still holding $F\cup\{w\}$. It can follow the path at $w$ up to the first stopping coin or killing, even if a stop with company is ineffective. Each initially sleeping particle, once woken, can likewise follow its assigned path through its first attempted sleep or killing. At held sites an arrival can continue as a surplus because the retained unit is already present. Dummy coins there may end the counted portion of a path. Uncounted activity uses further fresh random variables. These paths can all be realized in the ordinary adaptive dynamics, since the instruction requested for each next step is independent of the past. Thus a route witnessing $A_F(w,v)$ forces at least one actual arrival at $v$, even when a sleeper on the route woke earlier than required. The unconditional insertion estimate above bounds the probability of such an arrival together with complete filling by $G_D(w,v)$. This proves (19).
