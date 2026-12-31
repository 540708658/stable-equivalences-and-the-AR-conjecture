# Research notes on stable equivalences of tame algebras

Pengyun Chen and Bohan Xing

This collection accompanies two preliminary manuscripts. The research notes include earlier versions, corrections and computational checks. The arguments have been examined with Codex and still await human verification. A verdict recorded during one of the checks describes that stage of the project.

## Checking the manuscripts

Begin with the [guide to the two proofs](Manuscripts.md). It lists the corrections to the earlier counting argument and the places where the structure theorem uses that argument.

| Manuscript | Text | Research records |
|---|---|---|
| 1. *The Auslander–Reiten conjecture for stable equivalences of tame algebras* | [PDF](../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf) · [TeX](../tex/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.tex) | [Proof guide](records/资料/Tame-AR-English-20261229/Proof-guide.md) · [T01–T373](index/Tame.md) · [Corrections](records/资料/Tame-AR-独立核查-20261229/26-必要勘误与替换证明.md) |
| 2. *Stable equivalences of Morita type and proper corners* — *Matching simple modules for tame algebras* | [PDF](../pdf/2%20-%20Stable%20equivalences%20of%20Morita%20type%20and%20proper%20corners%20-%20Matching%20simple%20modules%20for%20tame%20algebras.pdf) · [TeX](../tex/2%20-%20Stable%20equivalences%20of%20Morita%20type%20and%20proper%20corners%20-%20Matching%20simple%20modules%20for%20tame%20algebras.tex) | [Review](records/资料/Tame-Structure-Review-20261231/复核与修订记录.md) · [N01–N292 and supplements](index/Connectivity.md) · [225 references to manuscript 1](index/E-labels.md) |

The [computational guide](Computations.md) gives the commands and outputs for the two calculations of mouth intersections. For the earlier approaches to the problem, see [the history of the arguments](Earlier-work.md) and the [background index](index/Background.md).

## Related questions

The first four entries document other questions considered during the project. Each gives the hypotheses, the proposed conclusion and the corresponding original records. They are separate from the two main results announced in the manuscripts.

| Question | Original records |
|---|---|
| [The monomial socle quotient case](topics/monomial-socle.md) | [Note 119](records/资料/Wild-AR-20261229/119-去单底商为任意单项式代数的稳定AR计数.md) · [Check of 118–119](records/资料/Wild-AR-20261229/子智能体复核-118-119-分次Nakayama平移与一重轨道代数.md) · [Supporting arguments](index/Monomial-support.md) |
| [Finite weak simple-minded systems and representation dimension](topics/representation-dimension.md) | [Matrix-space estimate, §3](records/资料/稳定AR猜想-用矩阵空间的秩统一估计两层扩张上的稳定Hom.md) · [December 15 log](records/资料/December-15-weak-SMS.md) |
| [Reduction to a left strongly quasi-hereditary algebra](topics/quasi-hereditary.md) | [QH-tilting, §69](records/Xing/StAR-2/history/papers/QH-tilting.tex#L1804-L1824) · [Distinct quotient reduction](records/Xing/StAR-2/history/papers/QH-reduction.tex) |
| [A self-injectivity criterion for the class $\mathcal V$](topics/class-V.md) | [AR-realization, IN12](records/Xing/StAR-1/outputs/AR-realization.tex#L380-L397) · [December 16 note, §4](records/资料/Stable-AR-Codex/src/LOCAL/LOCAL-74d66058cb.md) |

### Further reductions and examples

These entries document additional work from the same project. The hypotheses on the field, the two algebras and the kind of equivalence are given in each guide.

| Topic | Main question or result in the records |
|---|---|
| [Finitistic dimensions](topics/finitistic-dimensions.md) | Testing the conjecture on pairs with both finitistic dimensions one on each side. Comparing the two dimensions for algebras satisfying orthogonality and filtration conditions. |
| [Singularity categories](topics/singularity-categories.md) | A test on the singular endomorphisms of one simple module. A separate implication from Hom-finiteness to finite big finitistic dimension. |
| [Minimal injective resolutions](topics/injective-resolutions.md) | Comparing the types of summands in the first terms on the left and right of one algebra. |
| [Trivial extensions and three vertices](topics/trivial-extensions.md) | The three-vertex inequality, shared terminal vertices and the reduction for positive gradings. See the [numbered arguments](index/Trivial-extensions.md). |
| [Central quotients and complete intersections](topics/central-quotients.md) | The count for an arbitrary algebra tensored with a nontrivial commutative local complete intersection, and lifting under the Morita-type hypothesis. |
| [Simple systems and gradings](topics/gradings-and-simple-systems.md) | Common syzygies, the Nakayama permutation for radical fourth power zero, and the local symmetric case through dimension 11. |

The [additional source index](index/Further-sources.md) lists the dated drafts, excerpts and checks. These are proposed results. Verification of one step does not certify the remaining arguments.

## Using the collection

The guides are in English. Most of the original notes are in Chinese. The [source and version guide](Sources.md) explains the dates, excerpts and earlier archives. Use the [file inventory](manifest.tsv) to trace an individual file, or the [checksum list](SHA256SUMS.txt) to check a copy of the collection. Keep the sibling PDF and TeX directories in place when reading offline.
