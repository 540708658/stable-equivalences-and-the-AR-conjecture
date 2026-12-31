# Central quotients and complete intersection factors

[Research notes](../README.md) · [Additional sources](../index/Further-sources.md) · [Dates and versions](../Sources.md)

Throughout this page $k$ is algebraically closed of arbitrary characteristic. Write $n(D)$ for the number of simple classes and $s(D)$ for the number of nonprojective simple classes. The ordinary stable equivalences in the two counting statements below are $k$-linear, as in the project drafts.

## Tensoring an arbitrary algebra with a complete intersection

Let $D$ be any nonzero finite-dimensional $k$-algebra and let $E$ be a finite-dimensional commutative local complete intersection of length at least two. The [December 26 note on central complete intersections](../records/资料/稳定AR猜想-中心完全交扩张与一般纤维的固定单模.md) proposes

> If $B$ is stably equivalent to $D\otimes_k E$, then $s(B)=n(D)$. If $D$ is self-injective, every complete simple-minded system for $D\otimes_k E$ has $n(D)$ members.

The tensor product is the special case in which the coefficients of the relations are unchanged. In the more general form, for connected $D$ put $Z=Z(D)$. Take a minimal presentation of $E$ by a regular sequence $f_1,\ldots,f_e$ in $k[[x_1,\ldots,x_e]]$. Lift the coefficients to $Z$ so that the lifted equations reduce to the original ones modulo the radical of $Z$. Section 1 states the count for the central extension obtained by tensoring $D$ over $Z$ with this lifted quotient. The argument treats blocks separately.

- For one variable see the [monic central relation](../records/资料/稳定AR猜想-中心首一关系扩张的对端结构和完整SMS的项数.md). The polynomial is monic of degree at least two, and all its lower coefficients belong to $Z(D)\cap\operatorname{rad}D$.
- For several variables see the [deformation argument](../records/资料/稳定AR猜想-中心完全交扩张与一般纤维的固定单模.md#L20). Section 6 gives the reduction for an arbitrary base. The [earlier symmetric argument](../records/稳定AR猜想-研究记录-2026-11-21.md) and [notes on lifting and decomposition matrices](../records/Deformation-and-triples.md) explain the origins of the method.

## A quotient by one central non-zero-divisor

The [later argument, §§4–5](../records/资料/稳定AR猜想-全支撑时的单向计数与单条中心正则关系.md#L49) concerns a unital $k$-algebra $\Gamma$ and a non-zero-divisor $f\in\operatorname{rad}(Z(\Gamma))^2$. Assume that $\Gamma$ is complete and separated for the $f\Gamma$-adic topology and that $A=\Gamma/f\Gamma$ is finite-dimensional. The proposed conclusion is $s(A)=s(B)$ whenever $B$ is stably equivalent to $A$. The quotient $A$ need not be self-injective.

In the self-injective case the note also counts complete systems. The [earlier proof](../records/资料/稳定AR猜想-一条中心正则关系的无不动点形变与计数.md) had extra conditions on the generic fibre or the decomposition map. Read the [first check](../records/资料/稳定AR猜想-固定矩阵块赋值一与一般纤维半单性复核-综合.md) and the [check of the additional argument](../records/资料/稳定AR猜想-单条中心正则关系去掉整满条件复核-综合.md) with §§4–5. The latter accepts the earlier realization and bimodule comparison as inputs.

## Stronger conclusions under extra hypotheses

1. For $E$ alone, the [December 15 manuscript](../records/资料/稳定AR猜想-任意特征交换局部完全交上的完整SMS与Morita型稳定等价.md) proposes that every finite complete system is a singleton $\{\Omega^j k\}$. It also describes a given stable equivalence of Morita type up to a syzygy shift. See the [original file](../records/Local-complete-intersection-original.md.txt) and the [check of §§6–7](../records/资料/稳定AR猜想-任意特征交换局部完全交的对端与稳定中心复核-SMS.md). The assertion in positive characteristic concerns complete systems.
2. For self-injective $D,D'$ and fixed $E$ as above, [§4 of the tensor product note](../records/资料/稳定AR猜想-完全交张量积的完整SMS与给定稳定等价的导出提升.md#L50) proposes that $D\otimes_k E$ and $D'\otimes_k E$ are stably equivalent of Morita type if and only if $D$ and $D'$ are derived equivalent.
3. For arbitrary $D,D'$, [§5](../records/资料/稳定AR猜想-完全交张量积的完整SMS与给定稳定等价的导出提升.md#L77) replaces derived equivalence of the bases by iterated almost $\nu$-stable derived equivalence. Its statement about lifting a particular functor assumes Morita type and a target without semisimple blocks. For an arbitrary additive equivalence, information about the simple images alone does not recover that functor.

The [bounded-complex argument](../records/资料/稳定AR猜想-完全交张量积上的稳定砖与底代数的有界复形.md), the [description of the other algebra](../records/资料/稳定AR猜想-完全交张量因子的对端代数及其中心关系.md) and the [review of §§1–6](../records/资料/稳定AR猜想-完全交张量积上稳定砖的有界复形复核-综合.md) are included. The [December 26 progress entry](../records/Tensor-review-scope.md) distinguishes the parts of this argument checked at the time from §7 and the later lifting argument.

## Earlier truncated polynomial case

Bohan Xing’s StAR-3 files treat $E=k[t]/(t^\ell)$ with $\ell\geq2$. [AR-additive, Theorem 1](../records/Xing/StAR-3/history/outputs/AR-additive.tex#L66-L84) allows an arbitrary additive equivalence for the count, with no scalar-linearity assumption. The lifting and cancellation results have their own hypotheses in [AR-trunc](../records/Xing/StAR-3/history/outputs/AR-trunc.tex) and [AR-descent, Theorem U](../records/Xing/StAR-3/history/outputs/AR-descent.tex#L61-L78). These files and the later complete intersection argument are kept separately.
