# Finite weak simple-minded systems and representation dimension

[Research notes](../README.md) · [Earlier work](../Earlier-work.md) · [Source inventory](../manifest.tsv)

**Pengyun Chen’s records, 15 December 2026.** See the [matrix-space argument, especially §3](../records/资料/稳定AR猜想-用矩阵空间的秩统一估计两层扩张上的稳定Hom.md), the [original file, preserved byte for byte](../records/Weak-SMS-20261215.md.txt) and the [entry in the research log](../records/资料/December-15-weak-SMS.md). The original file retains the relative path to the working draft used that day. The reading copy links to the public paper.

### Statement in the record

Let $A$ be a finite-dimensional **self-injective** algebra over an algebraically closed field with $\operatorname{repdim} A\leq 3$. The note proposes that every **finite** weak simple-minded system for $A$ is a simple-minded system. This concerns generation. The argument does not give a common cardinality for all systems.

### Where to check the argument

Let $T$ be the direct sum of the members of the system. A generator-cogenerator $M$ with $\operatorname{gl.dim}\operatorname{End}_A(M)\leq 3$ gives a short exact sequence $0\to M_1\to M_0\to X\to 0$ with $M_i\in\operatorname{add} M$. Section 3 explains why the kernel belongs to $\operatorname{add} M$.

After rotation of the corresponding triangle, the two outside terms come from fixed finite lists. Sections 1–2 use ranks of matrix spaces to obtain the uniform estimate in (8) for the dimension of stable Hom from $X$ to $T$, with $X$ taken without projective summands. Compare the resulting bound for at least one member of the system with [Chen, Xing and Zhang, Theorem 3.4(2)](https://arxiv.org/pdf/2612.34085). The public paper supplies the generation criterion. The argument using representation dimension is recorded in the note.

### Related questions

The [adjacent-vertex criterion](../records/资料/稳定AR猜想-用AR相邻点的稳定Hom维数判定有限weak-SMS的生成性.md) concerns where the estimate needs to be checked. The notes on [quasi-simple modules](../records/资料/稳定AR猜想-用准单模判定可用分支与SMS的可能项数.md), [tame self-injective algebras](../records/资料/稳定AR猜想-tame自入射代数的有限weak-SMS.md) and [systems of Loewy length at most two](../records/资料/稳定AR猜想-任意自入射代数上Loewy长度至多二的有限weak-SMS.md) impose different conditions. The original note also explains why the estimate for modules of Loewy length at most two is a statement about the source of a map.
