# A guide to the two manuscripts

[Research notes](README.md) · [Earlier work](Earlier-work.md) · [Computations](Computations.md)

Both manuscripts concern finite-dimensional algebras over an algebraically closed field. Throughout this guide $s(A)$ counts isomorphism classes of nonprojective simple $A$-modules. The current manuscripts state the proposed results. Corrections in the review notes take precedence over the early calculations.

## 1. The Auslander–Reiten conjecture for stable equivalences of tame algebras

[PDF](../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf) · [Theorem 1.1 in TeX](../tex/1-Tame-AR.tex#L109) · [Proof guide](records/资料/Tame-AR-English-20261229/Proof-guide.md) · [Result and equation index](records/资料/Tame-AR-English-20261229/Result-index.md) · [Dependencies between sections](records/资料/Tame-AR-English-20261229/interfaces.md)

The proposed result is $s(A)=s(B)$ when $A$ is tame and the stable categories are equivalent as additive categories. Start with the statements on page 1, then read [the proof in §70](../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=273). For the more general statement involving the Frobenius part, see Theorem 1.2.

| Question | Records |
|---|---|
| How does the case analysis for self-injective algebras fit together? | [Original guide](records/资料/Tame-AR-Codex-2026-12-29/00_START_HERE.md), [proof outline](records/资料/Tame-AR-Codex-2026-12-29/01_PROOF.md), [T360](records/资料/Tame-AR-Codex-2026-12-29/tame/360-tame-selfinjective-synthesis.md) and the [T01–T373 index](index/Tame.md). |
| Which formulas changed? | Start with [U26, corrections and replacement arguments](records/资料/Tame-AR-独立核查-20261229/26-必要勘误与替换证明.md). Check the projection formulas in [T122](records/资料/Tame-AR-Codex-2026-12-29/tame/122-matrix-hearts.md) · [T368](records/资料/Tame-AR-Codex-2026-12-29/tame/368-audit-matrix-heart.md) against U26 and [U02](records/资料/Tame-AR-独立核查-20261229/02-根基赋度与投影订正.md). See also [T354](records/资料/Tame-AR-Codex-2026-12-29/tame/354-even-lift-sign.md) for the alternating case. |
| Where is the passage to an arbitrary additive equivalence? | [U20](records/资料/Tame-AR-独立核查-20261229/20-节点分离与Frobenius部分.md) · [U21](records/资料/Tame-AR-独立核查-20261229/21-普通加性等价的无节点归约.md) · [U22](records/资料/Tame-AR-独立核查-20261229/22-一般tame代数的两种推广.md) treat nodes, the Frobenius part and the scalar issue. Compare the hypotheses in [the earlier extension note](records/资料/Tame-AR-Codex-2026-12-29/03_EXTENSION.md). |
| Which branches, external inputs and tests need checking? | [U00](records/资料/Tame-AR-独立核查-20261229/00-独立核查与总判定.md) · [U23](records/资料/Tame-AR-独立核查-20261229/23-无刚性轨的穷尽与两类残差.md) · [U24](records/资料/Tame-AR-独立核查-20261229/24-非交换有限群覆盖与签名的接口.md) · [U25](records/资料/Tame-AR-独立核查-20261229/25-从形式网格到可同时使用的管口.md) · [U27](records/资料/Tame-AR-独立核查-20261229/27-反例测试与可复验说明.md) · [U28](records/资料/Tame-AR-独立核查-20261229/28-外部定理与使用范围.md) · [U29](records/资料/Tame-AR-独立核查-20261229/29-分支判定与版本索引.md). U29 gives the conclusions of the project review by branch. |

The T numbers here refer to the 29 December record. The earlier T series in the 28 December archive has its own numbering. U denotes the numbered review files. The original split TeX sources remain available because the historical indices give their filenames and line numbers.

## 2. Stable equivalences of Morita type and proper corners
### Matching simple modules for tame algebras

[PDF](../pdf/2%20-%20Stable%20equivalences%20of%20Morita%20type%20and%20proper%20corners%20-%20Matching%20simple%20modules%20for%20tame%20algebras.pdf) · [Theorem 1.7 in TeX](../tex/2-Morita-type-and-proper-corners.tex#L335) · [Review and revisions](records/资料/Tame-Structure-Review-20261231/复核与修订记录.md) · [Points for verification](records/01-复核要点.md) · [Thematic index](records/资料/Tame-AR-连通性-20261229/连通性证明索引.md)

Under the standing assumptions of the manuscript, the characterization first asks whether two algebras can be joined by a sequence of stable equivalences of Morita type, each matching at least one nonprojective simple. For an additive stable equivalence, the statement allows one additional full matching. To ask whether the composite is naturally isomorphic to a given functor, read the extra hypotheses of [the result on retaining matches](../tex/2-Morita-type-and-proper-corners.tex#L303).

| Part of the proof | Records |
|---|---|
| Realizing the images of simple modules | [N01](records/资料/Tame-AR-连通性-20261229/01-图与单模像的实现.md), [G0a03](records/资料/Tame-AR-连通性-20261229/G0a03-单模像的实现与一般评价的匹配条件.md) and [the earlier realization argument, §§1–3](records/资料/Stable-AR-Codex/src/LOCAL/LOCAL-74d66058cb.md). The latter uses left modules. Pass to opposite algebras for the right module convention. |
| Inputs from the counting manuscript | [N279](records/资料/Tame-AR-连通性-20261229/279-原稿中用到的结构和可略过的计数.md) lists structural inputs and dispensable counting steps. Follow the [225 E labels](index/E-labels.md) to the earlier proof and check [the assembly of the proof](../tex/2-Morita-type-and-proper-corners.tex#L22855) for dependence on the conclusion. |
| Finding a path between the algebras | [N260](records/资料/Tame-AR-连通性-20261229/260-连通性主命题与证明的共同部分.md) · [N261](records/资料/Tame-AR-连通性-20261229/261-非周期有单位的分支与模五比较.md) · [N262](records/资料/Tame-AR-连通性-20261229/262-正号轨的删去与整代数的匹配.md) · [N263](records/资料/Tame-AR-连通性-20261229/263-全周期部分的分支衔接.md). Begin with §5 of N260. See [N264](records/资料/Tame-AR-连通性-20261229/264-每一步可取何种稳定等价.md) · [N265](records/资料/Tame-AR-连通性-20261229/265-只在真角上作稳定自等价就够了.md) for choices of equivalences and operations on proper corners. |
| The biserial and tubular cases | [N60](records/资料/Tame-AR-连通性-20261229/60-从主管口到树的两个覆盖.md) · [N61](records/资料/Tame-AR-连通性-20261229/61-字符串端点和有限区域的无交叉配对.md) use the [cross-project statements](records/03-跨项目引理和外部文献.md). Compare [Chen, Xing and Zhang, Lemmas 6.1–6.3](https://arxiv.org/pdf/2612.34085). See [the two finite calculations](Computations.md) for [N82](records/资料/Tame-AR-连通性-20261229/82-非标量斜率作用下的管口匹配.md) · [N266](records/资料/Tame-AR-连通性-20261229/266-管状型的迹与管口交集复核.md). |
| Passing to the general case | [N271](records/资料/Tame-AR-连通性-20261229/271-以角上的环扩张构造全部匹配边.md) · [N272](records/资料/Tame-AR-连通性-20261229/272-匹配边保持的导出商与支撑子范畴.md) · [N273](records/资料/Tame-AR-连通性-20261229/273-一般代数的给定等价匹配哪些单模.md) · [N274](records/资料/Tame-AR-连通性-20261229/274-把自入射部分的整条路径补到一般代数.md) and the [note on a full matching](records/02-全匹配等价的讨论补记.md). |
| Retaining matches and describing the steps | [N285](records/资料/Tame-AR-连通性-20261229/285-取角时整代数多出的投射项.md) · [N286](records/资料/Tame-AR-连通性-20261229/286-一般代数的Morita型稳定等价由最小角补回.md) · [N287](records/资料/Tame-AR-连通性-20261229/287-任意加性稳定等价的不匹配单模所成的角.md) · [N288](records/资料/Tame-AR-连通性-20261229/288-保留全部已匹配单模并分解给定等价.md) · [N289](records/资料/Tame-AR-连通性-20261229/289-用有限维环的包含刻画整条路径.md) · [N290](records/资料/Tame-AR-连通性-20261229/290-只检验角上的全忠实性何时足够.md). The ring inclusions in N289 have additional conditions. |
| Limits for a prescribed functor | [N291](records/资料/Tame-AR-连通性-20261229/291-根基立方为零时的一次匹配与导出提升.md) · [N292](records/资料/Tame-AR-连通性-20261229/292-连通表示无限时给定等价仍可有整数障碍.md) and [the obstruction in the manuscript](../tex/2-Morita-type-and-proper-corners.tex#L1621). Existence of a path alone does not give a factorization of every functor. |

For an individual citation use the [index of all 292 N records and 28 supplementary records](index/Connectivity.md) or the [source index of manuscript 2](../tex/2-Morita-type-and-proper-corners.tex#L22981). The 240 N numbers printed as separate references are only part of the collection. Ranges and earlier versions are preserved.
