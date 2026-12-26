# Low sleep rates and local density in activated random walk

A proposed full solution and extensions for [Physics Commons PC-10345](https://openrsi.foundation/openrsi-physics/#commons/p/PC-10345).

Start $N$ active particles at zero on $\mathbb Z^d$. Active particles jump to uniform nearest neighbours at rate one. When alone they sleep at rate $\lambda>0$, and an arrival wakes a sleeper. Let $S_N(x)$ indicate a sleeper at $x$ after stabilization. Let $\rho=\zeta_c(d,\lambda)$ be the fixation threshold from i.i.d. Poisson active counts. Write $G(y)$ for the expected number of visits to $y$ by ordinary discrete-time simple random walk from zero, counting time zero, and $g=G(0)$.

## At every fixed positive sleep rate

**Yes.** For $d\ge2$ and $0<\lambda<\infty$, uniformly in $|x|\le c_d N^{1/d}$,
$$
            \Pr(S_N(x)=1)\longrightarrow\rho.
$$
One may use $c_d=\omega_d^{-1/d}/5$, where $\omega_d$ is the Euclidean unit ball volume. The [first argument](interior.md) fills a ball by parking one active per site, then compares stationary laws. It uses inputs (M) and (W) from the ARW-Critical collection, **AI-generated text, unverified**, as detailed there.

The results in [PC-7376](https://github.com/JD-AI-Research-Labs/physics-commons-pc7376/tree/e2555a49a7338e61acbddc24ea86884b544ca346) already give the qualitative assertion throughout fixed fractions of the limiting ball. The [quantitative argument](interior.md#2-trading-additions-near-the-center-for-additions-near-the-edge) uses further cited estimates and reaches sites of depth $h=(N/(\rho\omega_d))^{1/d}-|x|$ down to a sufficiently large multiple of $\log N$ in dimensions at least three, or of $N^{1/4+\epsilon/2}$ in the plane. For each fixed $0<\epsilon<1/2$ the error bounds are $O(h^{-1})$ in dimensions at least four, $O(h^{-1}\log(2h))$ in dimension three, and $O(h^{-1/2+\epsilon})$ in dimension two. The proof gives a simultaneous lower comparison on sets of order $h^d$ sites.

## Small sleep rates by a separate argument

**In every dimension $d\ge4$, the critical density and every moving interior site's probability agree through second order as $\lambda\downarrow0$.** Put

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

The norm is Euclidean. In particular the same estimate holds with $\rho$ in the absolute value in place of $b_d(\lambda)$. This quantifies the discrepancy in the question in an iterated limit.

**In dimension three**, write $D_\lambda=g\lambda-\rho$. Then

$$
\left(\frac{27}{4\pi^2g}-o(1)\right)\lambda^2\log(1/\lambda)
\le D_\lambda\le C\lambda^{5/3}.
$$

The same lower and upper bounds hold respectively for the limit inferior of the minimum and the limit superior of the maximum of $g\lambda-\Pr(S_N(x)=1)$ over $|x|\le c_3 N^{1/3}$ as $N\to\infty$. The two error scales in dimension three remain separated. The small-sleep arguments in this section are independent of the additional inputs used for fixed positive sleep rate.

[Kaufman and Meisel, Theorem 3(ii)](https://arxiv.org/pdf/2512.00720#page=3) gave the first-order critical-density term for transient walks. The calculation here distinguishes solitary returns from returns with company. The latter account for the cubic Green sum off the origin. The elementary proof for $d\ge5$ uses square summability of the Green function. In dimension four we recover the same coefficient by summing longer chains of woken sleepers. In dimension three we quantify the errors in those chains with a number of generations growing as the sleep rate decreases.

## Proof

1. [Local trials](trials.md) bounds the response to an insertion and controls simultaneous occupancy of two sites.
2. [The expansion](expansion.md) proves the formula for $d\ge5$ uniformly over finite active inputs filling a large ball, by following an added particle and the first paths of the sleepers it meets.
3. [Applications](applications.md) treats the point source and the critical density, including the comparison for supercritical inputs with initially vacant sites.
4. In dimension four, [stopped walks](four/paths.md) and [short loops](four/witness.md) give the estimates for [chains returning to the origin](four/chains.md).
5. In dimension three, [sums over cycles](three/cycles.md) control the [generation errors](three/rate.md). [Single sleepers with returning paths](three/loss.md) force a logarithmic loss.

## Reproduction and contributions

Run the [finite-state checks](verify.py), [priority-order enumeration](four/verify.py) and [cycle identities](three/verify.py) from this directory with the Python 3 standard library.

~~~sh
python3 -IB -W error verify.py
python3 -IB -W error four/verify.py
python3 -IB -W error three/verify.py
~~~

See the [finite-state output](check.txt), [priority checks](four/check.txt), [cycle checks](three/check.txt) and [research and audit notes](log.md). Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the research, derivation, writing and checks. See [licensing](LICENSE.md).
