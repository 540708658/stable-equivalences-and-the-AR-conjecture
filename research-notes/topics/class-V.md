# A self-injectivity criterion for the class $\mathcal V$

[Research notes](../README.md) · [Earlier work](../Earlier-work.md) · [Source inventory](../manifest.tsv)

**Bohan Xing’s records.** The title page of [AR-realization](../records/Xing/StAR-1/outputs/AR-realization.tex#L83) is dated 14 December 2026. See [IN12](../records/Xing/StAR-1/outputs/AR-realization.tex#L380-L397) for the module conditions. The [note dated 16 December, §4](../records/资料/Stable-AR-Codex/src/LOCAL/LOCAL-74d66058cb.md) explicitly uses the notation $\mathcal V$ and gives the argument in both directions.

### The proposed equivalence

Fix an algebraically closed field $k$. The stable Auslander–Reiten conjecture for **additive** stable equivalences of finite-dimensional $k$-algebras is reduced in these records to the assertion that every algebra in $\mathcal V$ is self-injective. No assumption of $k$-linearity on the equivalence is made in §4.

### Which class is meant

Use finite-dimensional left modules, as in the source. Let $R$ be a connected basic nonsemisimple finite-dimensional $k$-algebra. Write $\mathcal P$ for the projective-injective modules and $[\mathcal P]$ for the ideal of maps factoring through them. Let $J(X)$ be the projective part of the injective envelope of $X$, up to isomorphism. In the formulation of IN12 there are modules $X_1,\ldots,X_m$ and a common projective-injective module $Q$, possibly zero, such that

1. $\dim_k\big(\operatorname{Hom}_R(X_i,X_j)/[\mathcal P](X_i,X_j)\big)=\delta_{ij}$.
2. For every simple module $S$ there is a projective-injective $Q_S$ such that $S\oplus Q_S$ has a finite filtration with factors among the $X_i$.
3. $J(X_i)\cong Q\oplus I(i)$, where the $I(i)$ are pairwise nonisomorphic indecomposable projective-injective modules.

The quotient in (1) uses **projective-injective** modules. Section 4 of the December 16 note replaces (3) by a bound on the size of the family, allowing projective-injective summands to be added to its members.

### Related versions

The [TR, IN and X sections of AR-Gorenstein](../records/Xing/StAR-1/AR-Gorenstein-extract.tex) preserve the original numbering and source ranges. This extract is for reading alongside [AR-realization](../records/Xing/StAR-1/outputs/AR-realization.tex). Further discussions appear in [Wild 01](../records/资料/Wild-AR-20261229/01-相对正交滤过族逐个删去投射内射项与自入射角.md) · [Wild 05](../records/资料/Wild-AR-20261229/05-合作者的拟遗传与V归约在wild型中能使用到哪一步.md). The class with a dominant dimension parameter in [AR-Vd](../records/资料/Stable-AR-Codex/src/SYN/AR-Vd.tex) has different hypotheses. Its bounds should be read with that version.
