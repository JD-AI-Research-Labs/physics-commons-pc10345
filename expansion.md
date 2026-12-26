# The second-order coefficient

For the symmetric walk in dimension $d\ge5$, write $G(z)$ for the expected number of visits to $z$ from zero, counting time zero, and $g=G(0)$. We use the notation and constructions of [local trials](trials.md). Write $p=\lambda/(1+\lambda)$, $q=1-p$.

Let $D$ be any finite domain containing $B_r$, the Euclidean lattice ball of radius $r$ at zero. Start with any finite configuration $\eta$ of active particles in $D$ containing at least one active at every site of $B_r$. Use the ordinary rate $\lambda$ throughout. We prove

$$
\lim_{p\downarrow0}\ \limsup_{r\to\infty}
\sup_{D,\eta}
\frac{1}{p^2}
\left|\Pr(S(0)=1)-pg
  +p^2\left(g(g-1)+\frac1g\sum_{y\ne0}G(y)^3\right)\right|=0 .
\tag{6}
$$

Throughout, errors of order $o(p^a)$ refer to this order of limits with division by $p^a$. The bounds are uniform over all the indicated domains and inputs. In particular we may first work on finitely many fixed sites and then take a summable tail.

## 1. First paths account for the departures

Hold one active at zero, delete it from the description and generate the stable background $\sigma$ with sleep disabled at zero as in [§2](trials.md#2-holding-a-site-until-the-end). Restore the held particle and keep zero disabled for counting. Use the distinguished path of that section, denoted by $W$, with $M$ visits to zero. Write $h=H^0_{D,p}(0,0)=\mathbb E M$ and let $K,J$ be the trial and company counts of this continuation.

Supply each initial sleeper at $y\ne0$ in $\sigma$ with its own independent first path $W_y$, using fresh steps until killing or its first attempted sleep away from zero. Let $L_y$ count visits to zero on it, and use such independent paths also as placeholders at the initially vacant sites. All these first paths and $W$ are mutually independent given the background, with laws independent of that background. This is simply the particle version of the legal schedule. Each requested move or sleep attempt uses a fresh independent instruction, and later attempts after a path ends use further fresh random variables. Pauses do not change path counts.

Put
$$
B_y=\mathbf1\{\sigma(y)=1,\ W\text{ visits }y\},\qquad
C=\sum_{y\ne0} B_y L_y,
$$
taking all contributions outside $D$ as zero. Each such sleeper is woken during the continuation, possibly before $W$ gets there, so all these visits really occur. Even if the first sleep attempt is ineffective we stop counting that particle's first path there. Thus

$$
K+J=M+C+R,\qquad R\ge0,\qquad K\ge M.
\tag{7}
$$

The residual $R$ includes every uncounted departure at zero. We claim

$$
\mathbb E R=o(p).
\tag{8}
$$

Indeed by (2), $\mathbb E(C+R)\le G_D(0,0)-h$. By decomposing an ordinary walk at the first successful stopping coin away from zero,

$$
G_D(0,0)-h
=p\sum_{y\ne0}H^0_{D,p}(0,y)\,G_D(y,0).
$$

A stop at $y\ne0$ loses exactly the future visits to zero. For each fixed $y$ both factors tend to $G(y)$ in the indicated limits and they are bounded by $G(y)$. The summable majorant follows from

$$
\sum_y G(y)^2=\sum_{n\ge0}(n+1)\Pr_0(X_n=0)<\infty
$$

by symmetry, convolution and the free point bound in [§3](trials.md#3-simultaneous-occupations). Here $X$ denotes the ordinary walk. On the other hand, for fixed $y\ne0$,

$$
\frac1p\mathbb E[B_y L_y]
=\frac{\Pr(\sigma(y)=1)}p
   \Pr(W\text{ visits }y)\ H^0_{D,p}(y,0)
\ \longrightarrow\ g\frac{G(y)}g G(y)=G(y)^2.
$$

The first factor uses (4) for the input with the retained unit deleted, and the hitting probability follows by the strong Markov property. Thus finite subsums already approach the whole available coefficient. This proves (8) and also gives

$$
\lim_{l\to\infty}\limsup_{p\downarrow0}\limsup_{r\to\infty}
 \sup_{D,\eta} p^{-1}\sum_{|y|>l}\mathbb E[B_yL_y]=0.
\tag{9}
$$

## 2. Which departures have company?

At a visit of $W$ to $y\ne0$ for the first time, mark $y$ if $W$ has another visit to zero later on its path. Denote the mark by $I_y$, zero if $y$ is unvisited. We prove

$$
\mathbb E\left|J-\sum_{y\ne0} B_y I_y L_y\right|=o(p).
\tag{10}
$$

Use a legal order which follows $W$ until a return to zero or its end. At a return, let all other activity finish while holding the distinguished particle there, sending out surplus at zero with company, and then continue $W$. If the distinguished path ends elsewhere, continue with the ordinary trial rule of retaining a singleton at zero whenever there is other activity. In particular no departure of $W$ has company.

One point needs care. A sleeper counted by $B_y$ may already have woken before $W$ gets to $y$. We first bound the probability of this for any fixed $y\ne0$. Let $F_y$ denote the event that the initially sleeping particle there is first woken by a path other than $W$ before $W$ visits $y$. The same first-path comparison as in §1 works for visits to $y$ in place of visits to zero, **counting arrivals only**. In detail the expected total arrivals to $y$ in the continuation are at most $G_D(0,y)$ by summing (1) against the transition probabilities into $y$. Taking just the arrivals of $W$ gives

$$
\Pr(F_y)\le G_D(0,y)-H^0_{D,p}(0,y).
$$

For the needed smaller bound, include also all arrivals on the $B_z$ first paths, counting only positive step indices there. Their contributions divided by $p$ tend for fixed $z\ne0$ to $G(z)(G(z-y)-\mathbf1_{\{z=y\}})$. The difference on the right, divided by $p$, has precisely the sum of these limits. Indeed at a stop at $z$ one loses the visits after that time, giving the summand $H^0_{D,p}(0,z)(G_D(z,y)-\mathbf1_{\{z=y\}})$, dominated by $G(z)G(z-y)$, summable by Cauchy–Schwarz. Thus the expected number of arrivals to $y$ outside $W$ and the counted first paths is $o(p)$.

The particle initially at $y$ cannot wake itself. For any fixed $z\ne0,y$, the probability of $\sigma(y)=1$ and $B_z=1$ is $o(p)$ by (5) for the punctured input. The contribution from $|z|>l$ to arrivals at $y$ on the counted first paths is uniformly negligible on the $p$ scale as $l\to\infty$, by the same summation. Consequently $\Pr(F_y)=o(p)$.

We can now check (10). Restrict first to $0<|y|\le l$ for fixed $l$. Exclude the following events.

* There is any residual departure at zero or any counted first-path departure there from $|y|>l$.
* Some $F_y$ occurs in the fixed set, or two sites of the fixed set are initially occupied in $\sigma$.

By (8), (9), (5) and the preceding paragraph, the probability of the excluded events divided by $p$ has upper limit tending to zero as $l\to\infty$. Off these events, the only possible departures at zero besides those of $W$ come from a single first path $W_y$ woken by $W$. If $I_y=1$, that path is processed while the distinguished particle is retained at the next return, so every visit of $W_y$ to zero has company. If $I_y=0$, the distinguished particle never returns, so this single other path has no company at zero. This proves equality there.

To justify discarding the excluded events in expectation, both quantities compared in (10) lie between zero and $C+R$ by (7). For any events $A$ with $\Pr(A)=o(p)$ we have $\mathbb E[(C+R)\mathbf1_A]=o(p)$. More generally this conclusion holds in successive limits if $\Pr(A)/p$ tends to zero in those limits. Indeed first discard $R$ and the part of $C$ outside any fixed large ball by (8)–(9). For each remaining $y$ use $\mathbb E B_y\le pg$ by (3) for sufficiently large $r$, independence of $L_y$ from $B_y$, and the geometric tail of $L_y$ dominated by the free visit count. Truncate these finitely many counts at a large fixed level and bound the rest of the expectation by a constant times $\Pr(A)$. The truncation ball here can be fixed independently of the exclusion radius $l$. This proves (10).

For fixed $y\ne0$ the additional factor in the limit for $\mathbb E[B_y I_y L_y]/p$ over that of $\mathbb E[B_yL_y]/p$ is the probability of a future return to zero from $y$ on $W$. By the strong Markov property this tends to $G(y)/g$. Using (9) gives

$$
\mathbb E J=\frac p g\sum_{y\ne0}G(y)^3+o(p).
\tag{11}
$$

## 3. Restoring sleep

By the matching bounds in §1, $\mathbb E(K+J)=g+o(p)$. Write $f(j)=1-q^j$. Since $0\le K-M\le C+R$,

$$
0\le p(K-M)-[f(K)-f(M)]\le p(C+R)\min(1,p K).
$$

The expectation of this upper bound is $o(p^2)$. In fact $K\le M+C+R$, the tail of $M$ is bounded by a fixed geometric tail, and $\Pr(C+R>\epsilon/p)=O(p^2/\epsilon)$ for fixed $\epsilon>0$. Hence $\Pr(pK>\epsilon)=o(p)$, so apply the truncation argument of §2 on this event and then let $\epsilon$ decrease to zero.

Because $M$ is geometric of mean $h\to g$, we have $\mathbb E f(M)=ph/(1+p(h-1))=ph-p^2g(g-1)+o(p^2)$. Thus by (3) and (11),

$$
\Pr(S(0)=1)=p\mathbb E K-p^2 g(g-1)+o(p^2),
$$

which proves (6). In terms of the physical rate $\lambda$ this is

$$
\Pr(S(0)=1)=\lambda g-\frac{\lambda^2}{g}\sum_y G(y)^3+o(\lambda^2).
\tag{12}
$$
