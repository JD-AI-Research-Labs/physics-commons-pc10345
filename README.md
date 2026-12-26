# A second-order density law for activated random walk

A partial result for [Physics Commons PC-10345](https://openrsi.foundation/openrsi-physics/#commons/p/PC-10345).

Start $N$ active particles at zero on $\mathbb Z^d$. Active particles jump to uniform nearest neighbours at rate one. When alone they sleep at rate $\lambda>0$, and an arrival wakes a sleeper. Let $S_N(x)$ indicate a sleeper at $x$ after stabilization. Let $\rho=\zeta_c(d,\lambda)$ be the fixation threshold from i.i.d. Poisson active counts. Write $G(y)$ for the expected number of visits to $y$ by ordinary discrete-time simple random walk from zero, counting time zero, and $g=G(0)$.

**For every $d\ge5$ both the critical density and every moving interior site's probability agree through second order as $\lambda\downarrow0$.** Put

$$
b_d(\lambda)=g\lambda-\frac{\lambda^2}{g}\sum_{y\in\mathbb Z^d}G(y)^3 .
$$

Then $\rho=b_d(\lambda)+o(\lambda^2)$ and for some $c_d>0$,

$$
\lim_{\lambda\downarrow0}\lambda^{-2}
\limsup_{N\to\infty}
\max_{|x|\le c_d N^{1/d}}
\left|\Pr(S_N(x)=1)-b_d(\lambda)\right|=0 .
$$

The norm is Euclidean. In particular the same estimate holds with $\rho$ in the absolute value in place of $b_d(\lambda)$. This quantifies the discrepancy in the question in an iterated limit. Convergence at fixed positive sleep rate and the lower dimensions remain open here.

[Kaufman and Meisel, Theorem 3(ii)](https://arxiv.org/pdf/2512.00720#page=3) gave the first-order critical-density term for transient walks. The calculation here distinguishes solitary returns from returns with company. The latter account for the cubic Green sum off the origin. Summability of the square of the Green function is used to control the rest of the avalanche.

## Proof

1. [Local trials](trials.md) bounds the response to an insertion and controls simultaneous occupancy of two sites.
2. [The expansion](expansion.md) proves the formula uniformly over finite active inputs filling a large ball, by following an added particle and the first paths of the sleepers it meets.
3. [Applications](applications.md) treats the point source and the critical density, including the comparison for supercritical inputs with initially vacant sites.

## Reproduction and contributions

Run the independent [finite-state checks](verify.py) in this directory with the Python 3 standard library.

~~~sh
python3 -IB -W error verify.py
~~~

See [output](check.txt) and [research and audit notes](log.md). Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the research, derivation, writing and checks. See [licensing](LICENSE.md).
