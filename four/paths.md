# Estimates in dimension four

This supplement uses [the local trial construction](../trials.md) and [the extension to holding sites that start empty](../applications.md#2-a-comparison-from-below-for-the-fixation-threshold). We work in dimension four, with $p=\lambda/(1+\lambda)$, $q=1-p$ and $0<p<1/2$. Simple random walk has transition matrix $P$, and $G(u,v)=G(v-u)$ denotes its Green matrix, with $g=G(0)$. Write

$$
H(i,j)=H_p(i,j),\qquad B=(I-qP)^{-1}
$$

for the walk stopped before each step with probability $p$ except at zero, and the same walk stopped also at zero. The visit just before a stop is counted. Put $Q(i,i)=\mathbf1_{\{i\ne0\}}$ and $Q(i,j)=0$ off the diagonal. We will apply these estimates at small $p$ with $r=p^{-1/2}$ and $\ell=\log(2/p)$.

## 1. Sums over paths

The elementary bounds below have constants independent of $p$.

* $B\le H\le (1+Cp) B$ entrywise. Indeed
  $H=B+p B(\cdot,0)(P H)(0,\cdot)$, and
  $(P H)(0,\cdot)=(P B)(0,\cdot)/(1-p(P B)(0,0))\le C B(0,\cdot)$
  for small $p$. Also $B(i,0) B(0,j)\le B(0,0)B(i,j)$ by considering paths that hit zero.
* $G(z)\le C(1+|z|)^{-2}$ and $0\le g-B(0,0)\le Cp\ell$. For the first bound combine the free point estimate $C(1+n)^{-2}$ in [the trial proof](../trials.md#3-simultaneous-occupations) with the exponential displacement bound $C\exp(-c|z|^2/n)$ from the coordinate moment generating functions. Split at the midpoint. One half has displacement at least $|z|/2$, and the other supplies the point bound, reversing their roles as necessary. Sum the resulting product bound over $n$. For the second use $1-q^n\le\min(1,pn)$.
* The expected length of a stopped path is $O(1/p)$, with an exponential tail on this scale, since at least every other vertex differs from zero. For any fixed $\beta>0$ and $A<\infty$ we have $B(i,j)\ge c_{\beta,A}p$ when $|i-j|\le A r$. Indeed sum over times in $[\beta/p,2\beta/p]$ of suitable parity, using the Stirling argument in [the point-source proof](../applications.md#1-moving-sites-in-the-point-source-aggregate). The same proof gives a lower bound $c(1+|i-j|)^{-2}$ at distances up to $r$, using times of order $(1+|i-j|)^2$.
* For $|z|\le r\ell^2$, the probability $b_z$ of hitting $z$ from zero on the stopped path is at least $\exp(-C\ell^2)$ for small $p$. To see this, for distances above $r$ join zero to $z$ by $O(\ell^2)$ segments of length at most $r$. On every segment except the last, reach a ball of radius $r/10$ at its far end in $\lceil1/p\rceil$ steps without stopping, with probability bounded below by a positive constant by the same Stirling bound on the parity sublattice. On the last segment use $B(i,z)/B(z,z)\ge cp$. Consequently the conditional mean length given a hit is at most $C\ell^2/p$ by integrating the exponential tail divided by $b_z$. This bound applies also to the paths between sites at distance at most any fixed multiple of $r$.

For $k\ge1$ define the nonnegative weight

$$
a_k=p^k[H(QH)^k]_{0,0}
=\sum_{y_1,\ldots,y_k\ne0}
p^k H(0,y_1)H(y_1,y_2)\cdots H(y_k,0).
$$

The leading term $a_1$ is $O(p\ell)$, since $[B^2]_{0,0}=\sum_{n\ge0}(n+1)q^n P^n(0,0)\le C\ell$. We claim for every fixed $K\ge1$,

$$
0\le g-H(0,0)-\sum_{k=1}^K a_k,\qquad
\limsup_{p\downarrow0}\frac{g-H(0,0)-\sum_{k=1}^K a_k}p\le C/K .
\tag{16}
$$

Indeed $G(\cdot,0)=H(\cdot,0)+pH QG(\cdot,0)$ by counting visits after the first stop. The remainder is at most

$$
(1+Cp)^{K+1}p^{K+1}[B^{K+1}G]_{0,0}
\le (1+Cp)^{K+1}C p^{K+1}
\sum_{n\ge0}\binom{K+n}{K}\frac{q^n}{n+1}.
$$

Here $\sum_{j\ge0}P^{n+j}(0,0)\le C/(1+n)$. The last sum equals $\int_0^1(1-qs)^{-K-1}\,ds=(p^{-K}-1)/(qK)$, proving (16).

## 2. Restricting the intermediate sites

For $k=1$ restrict $|y_1|\le r\ell^2$. The lost weight is $o(p)$ by summing $B(0,y)B(y,0)$ outside this ball. Indeed $B(0,y)\le C p/\ell^4$ there by the Green bound. Use this factor on one copy and $\sum_y B(0,y)=1/p$ on the other to get the claimed $o(p)$ directly.

For each fixed $k\ge2$ restrict the $k+1$ points $0,y_1,\ldots,y_k$ to have pairwise distances between $\epsilon r$ and $A r$, with fixed $0<\epsilon<1<A$. Then

$$
\lim_{A\to\infty}\lim_{\epsilon\downarrow0}\limsup_{p\downarrow0}
p^{-1}\cdot(\text{weight lost from }a_k)=0 .
\tag{17}
$$

Here is a verification. Dominate $H$ by $(1+Cp)B$. After division by $p$ the unrestricted sum for $B$ becomes $p^{-2}$ times the probability of returning to zero after $k+1$ independent walk segments, each of independent length with mass function $p q^n$ on $n\ge0$. Use the bound $C(1+n)^{-2}$ on the return probability given total length $n$.

The contribution from total length below $\delta/p$ is at most $C_k p^{k-1}\sum_{n\le\delta/p}(1+n)^{k-2}$ by counting compositions. Its upper limit is at most $C_k\delta^{k-1}$. On lengths at least $\delta/p$, the contribution from any individual length outside $[\beta/p,D/p]$ is at most $C_k\delta^{-2}(\beta+p+e^{-D})$. Fix these auxiliary cutoffs to make both errors arbitrarily small. For the remaining choices of lengths, any difference between two of the indicated points is the displacement of one nonempty group of segments. Under return the complementary nonempty group must have the opposite displacement. Each group has point probabilities at most $C_\beta p^2$ by its length. Hence the contribution from differences shorter than $\epsilon r$ is at most $C_{\beta,k}(\epsilon+\sqrt p)^4$ by summing over sites. For differences longer than $A r$, use the point bound on one group and the second moment bound $C_{D,k}/A^2$ on the other. Sum over the finitely many pairs to prove (17).
