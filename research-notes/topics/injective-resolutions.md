# A left–right count in minimal injective resolutions

[Research notes](../README.md) · [Additional sources](../index/Further-sources.md) · [Dates and versions](../Sources.md)

The [December 16 manuscript AR-Bass, BN1](../records/Xing/StAR-1/outputs/AR-Bass.tex#L101-L134) asks whether a numerical comparison for a single algebra captures the stable Auslander–Reiten conjecture **of Morita type**. The algebra in this comparison has self-injective dimension at most one on each side.

### Statement in the manuscript

Let $\Lambda$ be a basic finite-dimensional algebra over an algebraically closed field. Assume that neither side has a projective simple. For $R=\Lambda,\Lambda^{\mathrm{op}}$ take the minimal injective resolution $0\to R\to I_R^0\to I_R^1\to0$ of the left regular module. Write $S_R,T_R$ for the socles of $I_R^0,I_R^1$, respectively, with repetitions removed. Write $b_j(R)$ for the number of **distinct isomorphism classes** of indecomposable summands of $I_R^j$.

Assume on both sides that $\operatorname{Ext}^1_R(S_R\oplus D\operatorname{Ext}^1_R(T_R,R),T_R)=0$, where $D$ is vector space duality. The proposed criterion is that every such $\Lambda$ satisfies

$b_0(\Lambda)=b_0(\Lambda^{\mathrm{op}})$.

Equivalently, one can compare $b_1$ on the two sides. Formula (BN2) asserts more. The set of differences $b_0(\Lambda)-b_0(\Lambda^{\mathrm{op}})$ is precisely the set of differences in the numbers of nonprojective simple classes obtained from stable equivalences of Morita type. Passing to the general additive conjecture uses the [separate reduction](../records/资料/Stable-AR-Codex/src/LOCAL/LOCAL-74d66058cb.md).

### Records to compare

The [short account, §1](../records/Xing/StAR-3/outputs/StAR-brief-2026-12-16.md#L7-L28) explains the triangular matrix construction under the complementary socle hypothesis. For the more general version see [the check of the middle vertices](../records/资料/Stable-AR-Codex/src/LOCAL/LOCAL-391bcc8590.md), [the follow-up on the intermediate corner](../records/资料/Stable-AR-Codex/src/LOCAL/LOCAL-5b22960fec.md) and the [review extract](../records/Xing/Review-December-16.md). The comparisons use the number of types in the resolution. Counting with multiplicities would change the assertion.
