# Simple-minded systems, gradings and small local algebras

[Research notes](../README.md) · [Additional sources](../index/Further-sources.md) · [Dates and versions](../Sources.md)

These are three different ways to constrain the count. The first describes the members of each finite weak system. The second compares the Nakayama permutations on two sides of an additive stable equivalence. The third imposes a condition on a single local algebra.

## A common syzygy for all members

Let $A$ be a finite-dimensional basic nonsemisimple self-injective algebra, $J=\operatorname{rad}A$ and $I=\operatorname{soc}A$.

- **Local case over an arbitrary field.** If $A$ is local and $J/I$ splits as a direct sum of two nonzero two-sided ideals of $A/I$, the [December 16 argument](../records/资料/Stable-AR-Codex/src/LOCAL/LOCAL-89d60ab410.md) gives every finite weak simple-minded system in the form $\{\Omega^m(A/J)\}$, $m\in\mathbb Z$. Every additively stably equivalent partner then has one nonprojective simple class.
- **Several simples over an algebraically closed field.** Suppose the Nakayama permutation acts transitively on the simple classes. The same splitting of $J/I$, or the alternative condition $\operatorname{ann}(J^2)\not\subseteq J^2$, yields the proposed description $\{\Omega^m S_1,\ldots,\Omega^m S_n\}$ for every finite weak system. The **same** integer $m$ works for every member. See the [argument for complete systems](../records/资料/Stable-AR-Codex/src/LOCAL/LOCAL-7bbc7d39cc.md), the [extension to finite weak systems, §4](../records/资料/Stable-AR-Codex/src/LOCAL/LOCAL-5677e737be.md) and the [December 17 comparison](../records/资料/Stable-AR-Codex/src/CROSS/StAR-sync-2026-12-17.md#L23-L38).

## Two self-injective algebras with radical fourth power zero

Let $A,B$ be finite-dimensional basic connected nonsemisimple self-injective algebras over the same algebraically closed field. Assume their stable categories are equivalent as additive categories. If both radicals have fourth power zero, the [December 17 record](../records/资料/Stable-AR-Codex/src/LOCAL/LOCAL-27327b25d1.md) gives the **same cycle type of the Nakayama permutations**. In particular the numbers of simples agree.

More generally the first condition can be replaced by a positive grading of $A/\operatorname{soc}A$, with the vertices in degree zero and the radical in strictly positive degrees. For the stated special case, the radical of this quotient has cube zero and admits such a grading. Check the [comparison of composition vectors](../records/资料/Stable-AR-Codex/src/LOCAL/LOCAL-58079d19a8.md), the [radical test](../records/资料/Stable-AR-Codex/src/LOCAL/LOCAL-3244c87332.md) and the [check of the two realizations](../records/资料/Stable-AR-Codex/src/LOCAL/LOCAL-87032470f9.md). The [companion statement on two gradings](../records/资料/Stable-AR-Codex/src/LOCAL/LOCAL-e448ff3215.md) allows a nonnegative grading of $A$ with $A_0$ of finite global dimension and a positive grading of $B/\operatorname{soc}B$.

There are separate variants for [a local partner](../records/资料/Stable-AR-Codex/src/LOCAL/LOCAL-409d8a0200.md) and [a finite abelian cover of a quantum complete intersection](../records/资料/Stable-AR-Codex/src/LOCAL/LOCAL-2424d4ef63.md). The local partner need not itself carry the positive grading. In the covering result, the other socle quotient still has a grading hypothesis.

## One local algebra

Over an algebraically closed field of arbitrary characteristic, the [December 26 record](../records/资料/稳定AR猜想-局部对称代数的十一维界.md) gives the count of one for every complete SMS of a nonsemisimple basic **local symmetric** algebra $A$ of dimension at most 11. The argument uses no restriction on the stable partner of the kind imposed in the preceding two-sided result. It does not state the same dimension bound for all local self-injective algebras.

Two conditions in that note are independent of total dimension. Put $h_i=\dim_k J^i/J^{i+1}$.

- $J^5=0\ne J^4$ and $h_2=h_3=3$.
- $h_2\leq3$, $h_3\leq2$ and $h_4\leq1$.

The file marks the proof as awaiting review. For related results see the [one-sided commutative case with radical fourth power zero](../records/资料/稳定AR猜想-交换局部自入射端且根基四次方为零.md), [the older local arguments](../records/Local-and-graded-notes.md) and the [first-order trace calculation](../records/First-order-traces.md). The commutative case uses a $k$-linear stable equivalence.
