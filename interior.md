# Local saturation up to a shrinking relative boundary layer

We use [PC-7376, Theorem A and its comparison argument](https://github.com/JD-AI-Research-Labs/physics-commons-pc7376/tree/e2555a49a7338e61acbddc24ea86884b544ca346). That result already implies the qualitative answer at every fixed fraction of the limiting radius. We give first a short argument for the original question, then quantitative estimates allowing the fractional distance from the edge to tend to zero. The earlier small-sleep expansions do not require these additional inputs.

Use the symmetric walk and notation of the [overview](README.md), $d\ge2$ and $\lambda$ fixed positive and finite. Let $\omega_d$ be the volume of the Euclidean unit ball, $B_r=\{x\in\mathbb Z^d:|x|<r\}$ and
$$
     R=(N/(\rho\omega_d))^{1/d},\qquad
     w(R)=\begin{cases}
              R^{1/2+\epsilon}, &d=2,\\
              \log R,&d\ge3
           \end{cases}
           \quad(0<\epsilon<1/2).
$$
Write $\pi_D$ for the stationary law in the finite region $D$ with killing at exit, and $\pi$ for the infinite wired limit. We use the following inputs from [ARW-Critical](https://github.com/nitromannitol/ARW-Critical/tree/ba9ff0c6878d8b4bc0741859bd93dfb69c22888a), **AI-generated text, unverified**, as indicated in the [collection's guidance](https://nitromannitol.github.io/ai-mathematics.html).

* (M) [Input and domain comparison, Theorem 1.1 and Corollary 1.2](https://github.com/nitromannitol/ARW-Critical/blob/ba9ff0c6878d8b4bc0741859bd93dfb69c22888a/results/02-wired-limit/monotonicity.tex). The law of terminal occupations from an all-active input is stochastically increasing in the input and host. The law from one active per site is stationary. It dominates the output from any all-active input in the host, since extras over one per site can first be sent to the sink leaving one active on each site. Thus by exhaustion the point-source output is dominated by $\pi$.
* (W) [Wired density theorem](https://github.com/nitromannitol/ARW-Critical/blob/ba9ff0c6878d8b4bc0741859bd93dfb69c22888a/results/01-density-conjecture/tuning.tex). The marginal of $\pi$ is Bernoulli of mean $\rho$, the fixation threshold. This also follows from (M) and convergence of the stationary mean density in growing cubes. Indeed the infinite mean bounds the cube averages above, and all sites away from a fixed boundary strip dominate the center of the corresponding smaller cube. Send the smaller side to infinity.
* (A) [Annulus theorem, Theorem 1.1](https://github.com/nitromannitol/ARW-Critical/blob/ba9ff0c6878d8b4bc0741859bd93dfb69c22888a/supplementary/point-source/annulus.tex). At any prescribed power $p>0$, the probability that a site of $B_{R-C_p w(R)}$ is missed by the point-source activity is at most $R^{-p}$, even for the union of the misses.

## 1. A direct answer with just (M) and (W)

With $N$ particles at zero, park the first particle at each site and route each further particle until it first finds a vacancy or exits a large finite host. Keep all parked particles active. Every jump in this stage has company, and the unused instructions are fresh afterwards. With probability tending to one the parked sites include a ball of radius $c_d N^{1/d}$, for some constant $c_d>0$ depending only on dimension.

Here is a short check. Kill at the radius $r=(N/\omega_d)^{1/d}$ for this stage. In a larger host one may hold particles at the first exit of $B_r$ instead. For each $y\in B_{r/2}$ the expected visits by the $N$ independent walks run to exit exceed those of independent walks from every possible parked site by at least $c r^2$. This is precisely [the Green comparison (4) of PC-7376](https://github.com/JD-AI-Research-Labs/physics-commons-pc7376/blob/e2555a49a7338e61acbddc24ea86884b544ca346/visits.md). For hit counts divide both means by the diagonal Green value at $y$, at most $Cr$. The second mean is bounded by $C r^2$ before division. If $y$ stays vacant all independent walks hitting it must do so on continuations from parked sites. These continuations are fresh and can be supplemented at unused sites. Separate Chernoff bounds for the two hit counts now give error at most $Ce^{-cr}$ per site, since the mean gap is at least a constant times the larger mean. Sum over the sites.

On success the subsequent terminal law on the ball dominates its wired law by (M). This passes to the infinite lattice by finite-pile fixation and exhaustion as in [PC-7376](https://github.com/JD-AI-Research-Labs/physics-commons-pc7376/blob/e2555a49a7338e61acbddc24ea86884b544ca346/comparison.md). At every point in the concentric ball of half the covered radius the lower bound is at least the central occupation probability in a ball of half that radius, up to the vanishing error. By (W) this tends to $\rho$, also the uniform upper bound. This proves the requested convergence, with for example $c_d=\omega_d^{-1/d}/5$ as the constant in the question.

## 2. Trading additions near the center for additions near the edge

Let $p>0$. There exist $c>0$ and $C_p$ such that, for $C_p w(R)\le h\le R/2$ and large $N$, for **every** $D\subset B_{R-h}$ with $|D|\le c h^d$ and every increasing event $E$ on $D$,
$$
            \pi_D(E)-R^{-p}\le \Pr(S_N|_D\in E)\le\pi(E).         \tag{I1}
$$
In particular $D$ can be a whole ball of radius comparable to the depth $h$. The error is uniform over the events.

Reserve $M=\lfloor c_1 h R^{d-1}\rfloor$ of the $N$ particles with $c_1$ sufficiently small that the limiting radius for the other $N-M$ is at least $R-h/8$. The activity of those other particles visits every site of $B_{R-h/2}$ except on an event of probability $O(R^{-A})$ by (A), for any fixed large $A$ by increasing $C_p$. Work first with killing in an arbitrarily large host containing $B_{2R}$. For fixed $N$ enlarge the host sufficiently that the same estimate holds, with at most doubled error, by finite-pile fixation. This order of limits suffices.

Keep any subset of the reserve particles at arbitrary prescribed starting sites in the host, all active. For the resulting base input let $D_y$ denote the increase in probability of $E$ caused by one more active at $y$. Then $0\le D_y\le1$ by (M). Throughout $B_{R-h/2}$,
$$
                         |D_y-(PD)_y|\le C R^{-A}
$$
with $P$ simple walk. This follows from [the delayed-arrival comparison (7)](https://github.com/JD-AI-Research-Labs/physics-commons-pc7376/blob/e2555a49a7338e61acbddc24ea86884b544ca346/comparison.md) and monotonicity of activity under additions. On the first visit to $y$ the extra particle can jump immediately with company. Its destination gives the comparison with the average over neighbors.

We claim uniformly for $y\in B_{R-h}$ that
$$
       D_y\le C (R/h)^{d-1}\big(D_0+C R^{2-A}\big).                \tag{I2}
$$
Replace $D$ on $B_{R-h/2}$ by the nonnegative harmonic extension $H$ of its exterior values. The maximum error is $O(R^{2-A})$ by the mean exit time bound. For $|y|\le R/4$ use the interior Harnack inequality. Otherwise let the walk from zero exit the ball of integer radius $\lfloor |y|\rfloor$. At least $c h^{d-1}$ of its possible exit points lie within distance $h/8$ of $y$. Indeed take the coordinate of largest modulus and vary the other $d-1$ integer coordinates within $c_d h$ of those of $y$, with $c_d$ sufficiently small. Along each such line take the first point outside the sphere on the indicated side. The chosen coordinate varies by $O_d(c_d h+1)$ there by the sphere equation. Each of these exit points has probability at least $cR^{1-d}$ by [Lawler and Limic, Lemma 6.3.7](https://www.math.uchicago.edu/~lawler/srwbook.pdf#page=130) for the spherical walk ball. The covariance-normalized norm there differs by a constant factor for simple walk. If needed, take the nearest allowed radius in that convention, a bounded change. Harnack in a ball of radius $h/3$ at $y$ bounds $H$ at those points below by $cH(y)$. Averaging proves (I2).

Choose $q=c_2(h/R)^{d-1}$ so that $qD_y\le D_0+C R^{2-A}$ throughout the target region. Replace the $M$ particles at zero one at a time by an active at a target with probability $q$, and by nothing otherwise. Choose the next still unfilled point of $D$ as target until all have been supplied, then discard any remaining particles. These choices depend only on independent trial outcomes, never on the stabilization. At each step condition on the past outcomes and use (I2) with the other particles present. The probability of $E$ can increase by at most $C R^{2-A}$ per replacement. After the replacements all targets have been supplied except with probability at most $\exp(-c_3h^d)$ by the binomial bound, since $Mq\ge c_4h^d$ and the constant in $|D|\le c h^d$ can be taken below $c_4/2$. When all are supplied, (M) bounds the probability below by $\pi_D(E)$. Take $A>p+d+3$ and exhaust the hosts to obtain (I1).

## 3. Uniform rates for moving sites and growing samples

For $x$ at depth $h=R-|x|\ge C_p w(R)$ take a lattice cube about $x$ of side $c\min(h,R/2)$ and apply (I1) at half the capped depth. Adjust the depth constant once for this halving. We obtain
$$
 0\le\rho-\Pr(S_N(x)=1)\le C
       \begin{cases}
         h^{-1/2+\epsilon},&d=2,\\
         h^{-1}\log(2h),&d=3,\\
         h^{-1},&d\ge4 .
       \end{cases}                                                 \tag{I3}
$$
Here we use the following further inputs at the same pinned revision.

* In the plane use [the finite-domain density estimate in the first theorem of plane](https://github.com/nitromannitol/ARW-Critical/blob/ba9ff0c6878d8b4bc0741859bd93dfb69c22888a/supplementary/stationary-state/plane.tex), choosing its small exponent with twice that value at most $\epsilon$.
* For $d\ge3$ use [the network trace comparison of volume, §2](https://github.com/nitromannitol/ARW-Critical/blob/ba9ff0c6878d8b4bc0741859bd93dfb69c22888a/supplementary/stationary-state/volume.tex). For a cube of side $l$ the summed mean deficit relative to $\rho$ is at most the sum of free minus killed Green diagonals. Indeed compare a tiling by disjoint cubes to the rejoined network by the trace inequality and increase the number of tiles, as in [the three-dimensional argument of trace](https://github.com/nitromannitol/ARW-Critical/blob/ba9ff0c6878d8b4bc0741859bd93dfb69c22888a/supplementary/stationary-state/trace.tex). Each diagonal difference is at most $C r^{2-d}$ at distance $r$ from the exterior by the strong Markov property. Summing by boundary layers and dividing by volume gives $C\log(2l)/l$ for $d=3$ and $C/l$ for $d\ge4$. For a central site translate a smaller cube of half the side so that a site of smallest deficit lies there, then use domain monotonicity.

Finally for **any** collection of test sites satisfying the depth restriction, the total variation distance of their occupation pattern from the wired law is bounded by the sum of the right sides in (I3). Use the ordered coupling below $\pi$. The sites need neither be close to one another nor form a connected set.
