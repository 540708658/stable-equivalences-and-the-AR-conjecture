# Finitistic dimensions and the stable Auslander–Reiten conjecture

[Research notes](../README.md) · [Additional sources](../index/Further-sources.md) · [Dates and versions](../Sources.md)

The records in Bohan Xing’s StAR-1 and StAR-3 archives and in the December 28 collection pose three different questions. In the first, one checks stable equivalences between a restricted class of algebras. In the second, one compares two dimensions of a single algebra. In the third, one starts with a particular algebra and constructs a pair of trivial extensions. All the reductions below are preliminary.

Fix an algebraically closed field $k$. Write $s(A)$ for the number of isomorphism classes of nonprojective simple modules and $n(A)$ for the number of all simple classes. StAR denotes the assertion that every additive stable equivalence of finite-dimensional $k$-algebras preserves $s$. Write $\operatorname{findim}$ for the supremum of finite projective dimensions among finitely generated modules and $\operatorname{Findim}$ for the corresponding supremum among arbitrary modules. We use left modules unless the side is specified.

## Restricting the two algebras

The [December 18 construction](../records/资料/Stable-AR-Codex/src/CROSS/StAR-single-marker-2026-12-18.md#L9-L29) starts with a stable equivalence of Morita type between nonzero self-injective algebras $A,B$ without semisimple blocks. Two successive additions of vertices give connected basic algebras $G_A,G_B$ stably equivalent of Morita type. Neither algebra has a projective simple, and

- $s(G_A)=n(A)+2$ and $s(G_B)=n(B)+2$,
- both the little and the big finitistic dimensions on **each side** of each algebra are **one**,
- on each side there is just one isomorphism class of indecomposable projectives which are not injective.

Thus the difference in the counts is unchanged. Given the [reduction to the self-injective Morita-type case](../records/资料/Stable-AR-Codex/src/LOCAL/LOCAL-74d66058cb.md) in the project, the global conjecture would follow from the count for these pairs alone. In particular, a theorem covering all pairs with finite big finitistic dimensions would suffice. The construction gives a much smaller test class. See also the [final difference formula](../records/资料/Stable-AR-Codex/src/CROSS/StAR-single-marker-2026-12-18.md#L174-L178) and the [quasi-hereditary reduction](quasi-hereditary.md) for a different choice of pairs.

## Comparing two dimensions of one algebra

For the class [$\mathcal V$](class-V.md) defined by relative orthogonality and filtrations, the [December 14 record, IN14–15](../records/Xing/StAR-1/outputs/AR-realization.tex#L428-L463) and the [first page of StAR-joint](../records/Xing/StAR-3/outputs/StAR-joint.tex#L16-L33) give the following proposed equivalences over the fixed field.

1. StAR holds.
2. Every $A\in\mathcal V$ satisfies $\operatorname{findim} A=\operatorname{Findim} A$.
3. There is no $A\in\mathcal V$ with $(\operatorname{findim} A,\operatorname{Findim} A)=(2,3)$.

In (2) one may impose the additional restriction $\operatorname{Findim} A<\infty$. In one direction the records use self-injectivity of every member of the class. In the converse direction they transport a fixed example with values $(2,3)$ into the class under the hypothesis that the stable count fails. The restriction to $\mathcal V$ matters.

For ordinary Gorenstein symmetry, [IN15](../records/Xing/StAR-1/outputs/AR-realization.tex#L452-L469) gives a different logical statement. Its restriction to $\mathcal V$ is equivalent in that argument to the disjunction of StAR and unrestricted Gorenstein symmetry. Dropping the second alternative requires a separate input on the failure of unrestricted symmetry over the field in question.

## The class with prescribed dominant dimension

Fix any integer $d\geq 3$. In [AR-ideal, p. 18](../records/Xing/StAR-3/history/outputs/AR-ideal.tex#L479-L491), $\mathcal V_d$ has dominant dimension exactly $d$. The bound on the size of the relative family is $r+1$, where $r$ counts indecomposable projective-injective classes. For $\mathcal V$ it is $r$.

[Theorem T, p. 22](../records/Xing/StAR-3/history/outputs/AR-ideal.tex#L553-L564) proposes that each of the following statements is equivalent to StAR, with the same fixed $d$.

- Every $A\in\mathcal V_d$ has $\operatorname{Findim} A=d$.
- Every $A\in\mathcal V_d$ has $\operatorname{findim} A=d$.
- For every such $A$, the $d$th cosyzygy of the quotient map $A\to A/\operatorname{rad}A$ vanishes in the category modulo injectives.

See [BR38–40](../records/Xing/StAR-1/outputs/AR-bridge.tex#L1073-L1094) for the relation with the equality of the two dimensions, and [the distinction between the two converse arguments](../records/Xing/StAR-3/history/outputs/AR-ideal.tex#L636-L645). The [later paper on two exceptional vertices](../records/资料/Stable-AR-Codex/src/SYN/AR-Vd.tex) states its extra realization assumption explicitly.

## A comparison for a particular pair

In [Theorem N](../records/Xing/StAR-1/AR-Gorenstein-N-L.tex#L54), let $B$ be basic. Assume that there is a contravariantly finite thick subcategory of finitely generated left modules containing all those of finite projective dimension and contained in the class whose minimal injective resolutions have terms of finite projective dimension. Let $e$ be the sum of the primitive idempotents $e_i$ for which $D(e_iB)$ has finite projective dimension. Put $T(C)=C\ltimes DC$.

The record constructs a stable equivalence of Morita type between $T(B)$ and $T(eBe)$. For this pair, equality of the counts is equivalent to the generalized Nakayama conjecture for left $B$-modules and to finiteness of the **right little** finitistic dimension of $B$. The [H and K sections](../records/Xing/StAR-1/AR-Gorenstein-H-K.tex) give supporting arguments. This comparison concerns the stated pair. It does not assert an unrestricted equivalence between the two conjectures.

For another formulation with only one algebra as input, see [RG1](../records/Xing/StAR-1/outputs/AR-realization.tex#L3056-L3076) and [RG15](../records/Xing/StAR-1/outputs/AR-realization.tex#L3386-L3410). RG15 tests an extension condition on algebras of finite global dimension. It does not ask whether every stable equivalence between such algebras preserves the count.
