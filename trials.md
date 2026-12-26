# Local trials and an insertion bound

Work on a finite set $D\subset\mathbb Z^d$ with nearest-neighbour simple random walk killed on leaving $D$. Write $G_D$ for its Green matrix counting the initial visit. For $d\ge3$ let $G(z)$ be the full-space Green function from zero, and $g=G(0)$. Let $p=\lambda/(1+\lambda)$ and $q=1-p$. A jump occurs at rate one and sleep at rate $\lambda$ when alone. We also allow sleep to be disabled on a specified set. Start with any deterministic configuration $\eta$ consisting entirely of active particles. Write $S$ for the final field of sleeper indicators, $U$ for the counts of actual jumps.

## 1. Adding one particle

For all $y,z\in D$,

$$
0\le \mathbb E[U_{\eta+\delta_y}(z)-U_\eta(z)]\le G_D(y,z).
\tag{1}
$$

Here is a short proof, also applicable with disabled sites. Use independent instruction stacks of jumps or sleep attempts, allowing ineffective sleeps with company. Legal topplings give the same output in any stabilizing order. An acceptable order may also wake a sleeper forcibly for a toppling, and if it stabilizes then its instruction counts bound all legal counts from above. See [Rolla, Lemmas 2.1 and 2.4](https://arxiv.org/pdf/1906.05037#page=13). These statements hold for deterministic instructions, hence also for the modified sleep rates. Finite stabilization follows by the positive probability of routing all particles to killing by finitely many jumps and no sleep attempts, uniformly at bounded mass in a finite domain. Future instructions remain fresh after each adaptive finite exploration.

One may first stabilize $\eta$ and then add at $y$, since advancing an arrival commutes with every toppling legal before the arrival. This gives the lower bound. For the upper bound write the middle expression as $f(y)$ with $z$ fixed. From $\eta+\delta_y$ force a first jump at $y$, passing over any sleeps. This is acceptable and leaves the original particles at $y$ unchanged because they were active. The new problem has a fresh extra particle at the random destination or none upon killing. Since the number of jumps is nondecreasing in the instruction prefix length,

$$
f(y)\le\mathbf1_{\{y=z\}}+\sum_{w\in D}P_D(y,w)f(w).
$$

Iterate to killing to get (1). When $\eta(y)\ge1$ this first jump is legal and equality holds in the recursion. Finiteness of expectations follows also by giving each label an independent walk to killing and pausing it when asleep.

## 2. Holding a site until the end

Use the weak and strong stabilizations of [Kaufman and Meisel, §§4–6](https://arxiv.org/pdf/2512.00720#page=8) and the [deletion of the retained particle in Kuang, PC-10347 §1](https://github.com/fykuang02/PC-10347/blob/v1/README.md). Suppose $x$ initially has at least one active and is allowed to sleep. Hold one there while stabilizing elsewhere, sending out any surplus at $x$ with company. Delete this held unit from the description. The other particles then stabilize from $\eta-\delta_x$ with sleep disabled also at $x$, since passing over sleep attempts there simply gives fresh uniform jump directions. Denote the resulting stable background off $x$ by $\sigma$.

In the modified process still suppressing sleep at $x$, restore the held active at $x$. Retain a singleton there whenever some other activity exists, sending out any surplus. Call a departure at $x$ a trial if it is made when the only active particle anywhere is the singleton at $x$. Let $K$ count trials and $J$ count departures with company at $x$ in this continuation. There are no other departures at $x$. In particular $K\ge1$. By (1),

$$
\mathbb E(K+J)\le G_D(x,x).
\tag{2}
$$

The original process can be coupled by accepting each trial independently with probability $p$ and sleeping then, which terminates the entire system. If all trials fail the site is empty. Hence

$$
\Pr(S(x)=1)=\mathbb E(1-q^K)\le p g
\qquad(d\ge3).
\tag{3}
$$

The comparison will be used also for other initial occupied sites with $x$ disabled.

For later use put $H_p(i,j)$ equal to the expected number of visits to $j$ of a walk from $i$ on the full lattice that stops before each step with probability $p$ **except** at zero. At other sites this counts the visit even if the walk stops there. Use independent stopping coins. With killing on exit from $D$ and the exceptional site translated to $x$, denote the analogous matrix by $H_{D,p}^x$. In particular $H^x_{D,p}(x,x)\le g$.

We may follow the restored particle away from $x$ until its first attempted sleep at any other site, even if ineffective, or until killing. Any newly woken particles can wait. Whenever this distinguished particle returns to $x$, retain it while all remaining activity is processed with its help as a permanent companion there. When that activity ends the distinguished particle makes a trial departure. Thus it can follow its own independent walk with these pauses. Even at another disabled site we may insert a null stopping coin for this description, ending the distinguished portion and leaving the particle active. The number $M$ of its visits to $x$ before this portion ends counts trial departures, including the first. It is geometric on the positive integers with mean $H_{D,p}^x(x,x)$. Consequently, for $d\ge3$,

$$
\frac{p H_{D,p}^x(x,x)}{1+p(H_{D,p}^x(x,x)-1)}
\le \Pr(S(x)=1)\le p g.
\tag{4}
$$

When $p\downarrow0$ and the distance of $x$ from the boundary tends to infinity, $H_{D,p}^x(x,x)\to g$ by considering any fixed number of steps. Thus the probability in (4) is $pg+o(p)$ uniformly in the surrounding active input and additional disabled sites.

## 3. Simultaneous occupations

Here is a small-probability estimate needed for handling two different woken particles. If $y,z$ are distinct initially occupied sites allowed to sleep, then as $p\downarrow0$,

$$
\Pr(S(y)=S(z)=1)=o(p)
\qquad(d\ge3),
\tag{5}
$$

uniformly over the input, domain and additional disabled sites.

Indeed hold one at both sites and stabilize everything else as in §2. In an auxiliary continuation release the two particles with sleep disabled at both. Let $T$ count their combined sites' departures in this continuation, including departures there by any other particles. By applying (1) twice to the modified system,

$$
\mathbb E T \le \sum_{i,j\in\{y,z\}}G_D(i,j).
$$

On the other hand $T$ counts at least the visits of the two released particles to $\{y,z\}$ on their independent first paths through their first attempted sleep away from the pair or killing. One may again use dummy attempts elsewhere if needed. Let $T_0$ count these visits. Then $\mathbb E(T-T_0)=o(1)$ uniformly, since the free paths' visits after time $l$ are bounded in expectation by $4\sum_{n>l} C_d n^{-d/2}$ and on the first $l$ steps the chance of a stopping coin is at most $lp$ per path. The point bound follows by Fourier inversion of $(d^{-1}\sum_j\cos t_j)^n$, using quadratic decay about the two points of absolute value one. Also $T_0$ has a uniform second moment, since the visits to each single site by a free walk have a geometric tail by transience.

Couple the actual continuation by placing independent sleep runs before successive jumps at $y,z$. The indicator of a nonempty run has probability $p$. At either site the number of different such bits examined, including any terminal successful sleep, is at most the site's total input, counting its restored unit and all arrivals. This follows by advancing arrivals, or because each bit after the first requires another jump followed by an occupied site. The total inputs are bounded by those in the disabled continuation. Indeed replacing sleeps by nulls only increases the active state in the order empty, sleeper, one active, two active and so on. The legal sequence with sleeps remains legal when the corresponding instructions are replaced by nulls, and can be completed using longer prefixes. Hence the number of jumps into each site is bounded by the disabled count. Each of the two sites finishes empty when disabled and so its total input then equals its jump count.

Condition on the entire disabled continuation, run without looking at the extra bits. Occupying both sites requires at least two distinct nonempty runs among at most $T$ positions. Its conditional probability is at most $\min(1,p^2 T^2)$. This is $o(p)$ in expectation, since

$$
\min(1,p^2 T^2)\le 2p^2 T_0^2+2p(T-T_0).
$$

This proves (5).
