# Trivial extensions and the three-vertex count

[Research notes](../README.md) · [Additional sources](../index/Further-sources.md) · [Dates and versions](../Sources.md) · [Proofs and computations by number](../index/Trivial-extensions.md)

These are records of the investigation of wild algebras on 29–30 December 2026. Let $k$ be algebraically closed, let $T(C)=C\ltimes D_k C$ and use finite-dimensional basic algebras. Numbers on this page refer to the Wild series. The claims concern complete simple-minded systems (SMS).

## Three vertices

[Note 198, §1](../records/资料/Wild-AR-20261229/198-任意方阵铅笔及三顶点非负判别式的稳定AR计数.md) considers a directed algebra $C$ with vertices $1,2,3$ and diagonal corners $k$. The only possible nonzero off-diagonal corners are $1\to2$, $2\to3$ and $1\to3$, of dimensions $a,b,c$, respectively. The numbers refer to **whole corners**. In particular $c$ includes products through vertex 2, and multiplication between the first two spaces is arbitrary.

> If $a^2+b^2+c^2-abc\geq0$, every complete SMS for $T(C)$ has exactly three members. Any finite-dimensional algebra additively stably equivalent to $T(C)$ has three isomorphism classes of nonprojective simple modules.

This includes the case in which any one of the three dimensions is at most two. For example, at $a=2$ the expression becomes $4+(b-c)^2$. The first remaining ordered endpoint in the note is $(3,3,4)$, with value $-2$. It is outside the argument.

**How the notes fit together.** The [earlier reduction, §70](../records/Deformation-and-triples.md) and [note 147](../records/资料/Wild-AR-20261229/147-三顶点有向代数的判别式零和三阶铅笔整条轨道.md) use the change $c\mapsto ab-c$ in the indicated range. It preserves the expression and decreases the sum. The endpoint $(3,3,3)$ uses [note 146](../records/资料/Wild-AR-20261229/146-三顶点平凡扩张的三阶立方张量由一般Sklyanin型传回.md) and the [Sklyanin calculation](../records/资料/稳定AR猜想-非交换射影平面与三维Sklyanin代数的二次对偶.md). The other endpoints $(2,b,b)$ involve matrix pencils. [Note 197](../records/资料/Wild-AR-20261229/197-无限层的相邻配对与对角铅笔三项计数.md) treats the diagonal case used in §2 of 198. Note 198 removes the additional bound in 147 by deforming the two matrices and transferring the count. The proof uses the earlier realization and deformation results, including [note 144](../records/资料/Wild-AR-20261229/144-根基四次方为零的对称代数与循环三次型的分离.md).

[Note 203](../records/资料/Wild-AR-20261229/203-共享首角和末端的任意多方阵铅笔的完整计数.md) allows several disjoint initial pairs, each with a two-dimensional corner, and shared terminal vertices. For a given pair and terminal vertex, the two corners into that vertex must have the same dimension. The products may be arbitrary. See [204](../records/资料/Wild-AR-20261229/204-带外部代数的局部分离及首角两点相同的铅笔粘合.md) for the precise gluing hypotheses and [the December 30 assessment](../records/Wild-December-30.md) for the scope of the recorded checks.

## Reduction for positive gradings

[Note 121, §1](../records/资料/Wild-AR-20261229/121-正分次自入射计数与有向代数平凡扩张的等价及两层拟遗传端环.md) proposes the equivalence of the following two universal counting statements.

1. For every positively graded self-injective algebra, each complete SMS has as many members as there are simple modules in its nonsemisimple part.
2. For every finite-dimensional algebra $H$ whose quiver is acyclic, every complete SMS for $T(H)$ has $n(H)$ members, where $n(H)$ counts simple classes.

Here the vertices have degree zero and the radical has strictly positive degrees. Relations in $H$ are allowed. An ordering of the vertices grades $T(H)$ in one direction. For the converse, the argument normalizes the socle degrees using the Nakayama permutation and applies [the graded orbit construction in 118](../records/资料/Wild-AR-20261229/118-沿分次Nakayama平移取对称轨道代数并同时放大两种计数.md). It uses the project's Nakayama stability input for complete systems. The statements concern the two classes as a whole. The three-vertex result above covers only a part of (2).

See also the [original file of 121](../records/Wild-121-original.md.txt), [§§176–177 on gradings](../records/Graded-transfer.md), [§§184–185 on endomorphism rings](../records/Three-vertex-notes.md) and the [monomial quotient case](monomial-socle.md). The [early notebook, §§14 and 18–20](../records/Trivial-extensions-and-deformations.md) records the hereditary case and the application to an algebra with radical cube zero.

## A related obstruction to completion

The [earlier calculation in §144](../records/Three-vertex-notes.md) forced at least five members in a complete system containing a particular stable brick. The [three-vertex example in 138](../records/资料/Wild-AR-20261229/138-选中项至少九个与三点铅笔上指定稳定砖不能补全.md#L42-L54) uses the one-point extension of the Kronecker algebra by three regular simples from different homogeneous tubes. In its trivial extension the count is three. Consequently the specified bricks cannot occur in any complete SMS. The last paragraph of 138 distinguishes this example from the example with a loop in note 51.
