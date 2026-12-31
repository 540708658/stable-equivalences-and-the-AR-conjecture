# Hom-finiteness of singularity categories

[Research notes](../README.md) · [Additional sources](../index/Further-sources.md) · [Dates and versions](../Sources.md)

The records give a test involving a single simple module and a separate result on big finitistic dimension. The distinction between left and right modules is important here. All statements are reported as proposed in the source notes.

## A single simple module

Fix an algebraically closed field $k$ and write StAR for the stable count under arbitrary additive stable equivalences of finite-dimensional $k$-algebras. Use the [class $\mathcal V$](class-V.md). Put $q(R)=n(R)-r(R)$, where $n(R)$ counts simple classes and $r(R)$ counts indecomposable projective-injective classes.

The [December 17 note, §3](../records/资料/Stable-AR-Codex/src/CROSS/StAR-sync-2026-12-17.md#L40-L75) proposes the following assertion as an equivalent form of StAR, subject to the realization and reduction arguments in [the December 16 record, §§1–5](../records/资料/Stable-AR-Codex/src/LOCAL/LOCAL-74d66058cb.md).

> For every $R\in\mathcal V$ with $q(R)=1$ and both big finitistic dimensions zero, let $S$ be the top of the unique indecomposable noninjective projective **left** module, up to isomorphism. Then the endomorphism space of $S$ in the singularity category of finitely generated left $R$-modules is finite-dimensional over $k$.

The universal test can also ask, for each $R$, for some integer $j$ with finite-dimensional $\operatorname{Hom}(S,S[j])$ in that category. In the right module formulation one uses $DS$.

The quantifiers explain the argument. If StAR holds, all members of $\mathcal V$ are self-injective, so the test class with $q=1$ is empty. If the count fails, the construction in [§5.1](../records/资料/Stable-AR-Codex/src/LOCAL/LOCAL-74d66058cb.md#L116-L125) produces an example with $\Omega S\cong S\oplus U$, where $U$ has infinite projective dimension. Iteration gives arbitrarily many nonzero orthogonal idempotents in the singular endomorphism ring. The same example has infinite-dimensional $\operatorname{Hom}(S,S[j])$ for every $j$.

The [December 18 note on syzygies](../records/资料/Stable-AR-Codex/src/CROSS/StAR-late-syzygies-2026-12-18.md#L5-L34) gives a further proposed test. On $\mathcal V$ with $q\leq1$ and both big finitistic dimensions zero, it asks that the left Igusa–Todorov $\phi$-dimension be finite.

## From the whole category to the smaller test

- In [AR-acyclic, AK29–31](../records/Xing/StAR-1/outputs/AR-acyclic.tex#L812-L868), the first line of (AK24) includes **both** Hom-finiteness and a Serre autoequivalence for the right singularity category. The proof of the converse already produces a failure of Hom-finiteness. Together with self-injectivity in the forward direction, this also gives the universal Hom-finiteness test alone.
- The [December 16 summary, §2](../records/Xing/StAR-3/outputs/StAR-brief-2026-12-16.md#L30-L51) uses the endomorphisms of the **right** semisimple quotient $R/\operatorname{rad}R$ for $q(R)\leq3$ and both big finitistic dimensions at most one.
- The December 17 formulation above isolates one simple and reduces both dimension bounds to zero.

## A separate implication for Artin algebras

The [December 15 short note](../records/Xing/StAR-3/outputs/Hom-finite-Findim.tex#L18-L45) concerns an Artin algebra $A$ over a commutative Artin ring. If the singularity category of finitely generated **right** modules is Hom-finite, meaning that its Hom spaces have finite length over the base ring, then the big **right** finitistic dimension of $A$ is finite. The assertion bounds the finite projective dimensions of arbitrary right modules. The proof tracks representatives in degree $-1$ and vanishing in degree zero. See [the argument for infinite multiplicities](../records/Xing/StAR-3/outputs/Hom-finite-Findim.tex#L82-L108).

For a finite-dimensional algebra over a field, [§7](../records/Xing/StAR-3/outputs/Hom-finite-Findim.tex#L109-L134) assumes in addition that the left regular module has finite injective dimension. With this extra hypothesis, the record makes the following five conditions equivalent.

1. The right regular module has finite injective dimension.
2. The little right finitistic dimension is finite.
3. The right singularity category is Hom-finite.
4. For $U=A/\operatorname{rad} A$, some integer $j$ gives a finite-dimensional singular morphism space from $U$ to $U[j]$.
5. The big right finitistic dimension is finite.

See [AR-diagonal](../records/Xing/StAR-1/outputs/AR-diagonal.tex) and the [December 16 review extract](../records/Xing/Review-December-16.md). The latter discusses why the converse to the first implication fails without extra hypotheses. Compare also the [restricted finitistic dimension conjectures](finitistic-dimensions.md).
