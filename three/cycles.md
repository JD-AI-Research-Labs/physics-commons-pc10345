# Summing many generations in dimension three

We keep [the stopped walks and matrices](../four/paths.md) but now take $d=3$. Write $\ell=\log(2/p)$ and $s=\lfloor p^{-1/3}\rfloor$. We need contributions through $s$ generations, including ones whose intermediate sites are very far from the origin. We sum errors before estimating them.

## 1. Geometric segments

Write $b(z)=pB(0,z)$ for the probability law of the endpoint of a simple walk stopped also at zero, with independent length of law $pq^j$ for $j\ge0$. Put $b_m=b^{*m}$, with $b_0=\delta_0$. As in [the walk estimates](../four/paths.md#1-sums-over-paths),

$$
 B\le H\le(1+C p)B,\qquad
 G(z)\le C(1+|z|)^{-1},\qquad
 0\le G(i,j)-B(i,j)\le C\sqrt p.
$$

Indeed the rank-one comparison is dimension independent for finite $g$. For the last two estimates use the same midpoint split and sum, now with the free point bound $C(1+n)^{-3/2}$. The last bound follows by weighting it by $\min(1,pn)$.

We will use

$$
 \|b_m\|_\infty\le C (p/m)^{3/2}\quad(m\ge2),\qquad
 \|b_m*G\|_\infty\le C \sqrt{p/m}\quad(m\ge1).
\tag{27}
$$

To see this condition on the total length $N$ of the $m$ segments. The point estimate gives respective bounds $C(1+N)^{-3/2}$ and $C(1+N)^{-1/2}$, the latter by summing future point estimates. For $a=3/2$ or $1/2$,

$$
\mathbb E(1+N)^{-a}
=\frac1{\Gamma(a)}\int_0^\infty
 t^{a-1} e^{-t}\left(1+\frac q p(1-e^{-t})\right)^{-m}\,dt.
$$

On $t\le1$ bound the power by $(1+c t/p)^{-m}$, giving $C_a p^a\Gamma(m-a)/\Gamma(m)\le C_a(p/m)^a$ for integers $m>a$ by the beta integral and Stirling's formula. On $t>1$ the power is at most $(C p)^m$, sufficient for small $p$. Also

$$
\sum_z b_m(z)G(z)^2\le C p\ell\qquad (m\ge1).
\tag{28}
$$

For $m=1$ use $b\le pG$, summing the cube up to distance $p^{-1/2}$ and using $G^2\le Cp$ beyond. For $m\ge2$ use (27) up to distance $\sqrt{m/p}$ and $G^2\le C p/m$ beyond, giving $O(p/m)$.

Let $a_k=p^k[H(QH)^k]_{0,0}$ as in [(16)](../four/paths.md#1-sums-over-paths), including all tuples with nonzero intermediate sites. The same decomposition at stops gives

$$
0\le g-H(0,0)-\sum_{k=1}^s a_k
\le (1+Cp)^{s+1}(b_{s+1}*G)(0)
=O(p^{2/3})
\tag{29}
$$

by (27). The number $s$ balances a large-generation tail of order $\sqrt{p/s}$ against the $O(ps)$ cost of extra contacts below.

## 2. Estimates on cycles

A cycle of $n$ edges has vertices $x_0=0,x_1,\ldots,x_{n-1},x_n=x_0$. For a nonnegative function $F$ of its vertices write

$$
\mathcal C_n[F]=\frac1p\sum_{x_1,\ldots,x_{n-1}\in\mathbb Z^3}
 F\prod_{i=0}^{n-1} b(x_{i+1}-x_i).
$$

Here repeated vertices are allowed. The sum of the terms of $a_{n-1}$ times $F$ is bounded above by $(1+Cp)^n\mathcal C_n[F]$, with the factor bounded for $2\le n\le s+2$. In particular

$$
\mathcal C_n[1]\le C\sqrt p\,n^{-3/2}\quad(n\ge2).
$$

For $n\ge3$ and two indices $i,j$ of circular distance $1\le m\le n/2$, convolution and symmetry give

$$
\mathcal C_n[F(x_i-x_j)]
=\frac1p\sum_z b_m(z)b_{n-m}(z)F(z)
\le C\sqrt p\,n^{-3/2}\sum_z b_m(z)F(z).
$$

Use (27)–(28). Summing over ordered pairs $0\le i,j<n$, we get

$$
\begin{aligned}
\mathcal C_n\left[\sum_{i\ne j}G(x_i-x_j)^2\right]
    &\le C p^{3/2}\ell\, n^{1/2}, && n\ge3,\\
\mathcal C_n\left[\sum_{i\ne j}G(x_i-x_j)\right]
    &\le C p, && n\ge3,\\
\mathcal C_n\left[\sum_{i,j}(b*G)(x_i-x_j)\right]
    &\le C p, && n\ge2.
\end{aligned}
\tag{30}
$$

For the last two estimates use $\sum_{m=1}^n m^{-1/2}\le C\sqrt n$, and for diagonal terms of the last use $\|b*G\|_\infty\le C\sqrt p$. This sup bound also covers $n=2$. For the middle estimate at $n=2$ use $p^{-1}\sum b(z)^2 G(z)\le\sum b(z)G(z)^2\le Cp\ell$.

Every equality constraint $x_i=x_j$ with $i\ne j$ costs at most a constant times the corresponding $G^2$ term. For $n=2$ the intermediate vertex in $a_1$ is already distinct from zero. Thus dropping all repetitions over $2\le n\le s+1$ loses at most $C p^{3/2}\ell s^{3/2}=O(p\ell)$.

We may restrict all vertices to $B_{p^{-4}/4}$ with a loss smaller than every power of $p$. Indeed a cycle leaving that ball has at least one edge with displacement at least $p^{-4}/(4n)$. Dropping the return constraint and using a union bound over the lengths of independent geometric segments gives the claim, even with the factor $1/p$. In this ball replacing full-space $H$ by its version $H_D=H^0_{D,p}$ killed on exiting $D\supset B_{10p^{-4}}$ has equally small total cost. For one edge the entrywise difference is at most $C g\exp(-c/p^2)$ by the length tail at $p^{-3}$, since at most every other step of the path can start at zero. In the product sum bound that factor by its supremum and sum the remaining open chain using $H\le(1+Cp)b/p$ entrywise, with $b$ interpreted as the translation-invariant kernel. Sum over the possible changed edges.
