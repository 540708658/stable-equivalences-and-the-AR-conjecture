# Stable Equivalences and the Auslander–Reiten Conjecture

This repository contains the preliminary results of a joint research project by Pengyun Chen and Bohan Xing on stable equivalences of finite-dimensional algebras, carried out with the assistance of AI.

## Main results

Throughout, we consider finite-dimensional algebras over an algebraically closed field.

### 1. The Auslander–Reiten conjecture for tame algebras

We give a proposed proof of the stable Auslander–Reiten conjecture for tame algebras.

**Theorem.** Let $A$ and $B$ be finite-dimensional algebras. Suppose that $A$ is tame and that the stable module categories of $A$ and $B$ are equivalent as additive categories. Then $A$ and $B$ have the same number of isomorphism classes of nonprojective simple modules.

The stable equivalence need not be $k$-linear. More generally, it suffices to assume that the Frobenius part of $A$ is tame, representation-finite or zero.

**Manuscript [1]**  
*The Auslander–Reiten conjecture for stable equivalences of tame algebras*

[PDF](pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf) · [LaTeX source](tex/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.tex) · [Research notes](research-notes/index/Tame.md)

### 2. A structure theorem for stable equivalences of tame algebras

We also give a proposed proof of a structure theorem for stable equivalences of tame algebras, from which the stable Auslander–Reiten conjecture for tame algebras follows as a corollary.

In particular, we obtain the following characterization.

**Theorem.** Let $A$ and $B$ be basic finite-dimensional algebras without semisimple direct summands. Suppose that $A$ is tame. Then the following conditions are equivalent.

1. $A$ and $B$ are stably equivalent of Morita type.
2. $A$ and $B$ can be connected by a finite sequence of stable equivalences of Morita type, each sending at least one nonprojective simple module to a simple module.
3. One can pass from $A$ to $B$ by a finite sequence of explicit constructions involving stable self-equivalences of Morita type of proper corners, which we call *proper corner steps*.

For arbitrary additive stable equivalences, it suffices to allow at most one additional stable equivalence inducing a bijection between the isomorphism classes of nonprojective simple modules.

Suppose that a given stable equivalence $F$ from $A$ to $B$ sends at least one nonprojective simple module to a simple module. Then the sequence of proper corner steps, together with the additional stable equivalence if necessary, can be chosen so that its composite is naturally isomorphic to $F$. Moreover, every nonprojective simple module sent to a simple module by $F$ remains simple at each intermediate stage.

If $F$ is of Morita type, no additional stable equivalence is needed. More precisely, given any minimal bimodule $M$ inducing $F$, the steps can be chosen so that the tensor product of the corresponding bimodules is isomorphic to $M\oplus P$, where $P$ is a projective $A\text{-}B$-bimodule.

Without the assumption that $F$ sends at least one nonprojective simple module to a simple module, such a factorization of $F$ need not exist.

**Manuscript [2]**  
*Stable equivalences of Morita type and proper corners* — *Matching simple modules for tame algebras*

[PDF](pdf/2%20-%20Stable%20equivalences%20of%20Morita%20type%20and%20proper%20corners%20-%20Matching%20simple%20modules%20for%20tame%20algebras.pdf) · [LaTeX source](tex/2%20-%20Stable%20equivalences%20of%20Morita%20type%20and%20proper%20corners%20-%20Matching%20simple%20modules%20for%20tame%20algebras.tex) · [Research notes](research-notes/index/Connectivity.md)

## Status of the proofs

**The arguments in both manuscripts have been checked several times by GPT-6.3 Astra through Codex, but have not yet been verified by human mathematicians.** We therefore regard the results presented here as preliminary and subject to further verification.

The manuscripts have been compiled into PDF files to make them reasonably readable. However, we have not yet undertaken a systematic revision of the exposition to make the mathematical arguments easier to follow.

We have also made available in this repository all the [research notes](research-notes/README.md) needed to examine the proofs, together with the relevant [computational materials](research-notes/Computations.md), for anyone interested in verifying the arguments.

## Individual statements

Further information about the course of our investigations and our respective interactions with AI can be found in our individual statements.

- [Statement by Pengyun Chen](Statement-Chen.md)
- [Statement by Bohan Xing](Statement-Xing.md)

## Further plans and invitation for discussion

We intend to examine the arguments carefully and prepare a systematic account of these results under the supervision of Yuming Liu, together with members of his research group who have a long-standing interest in this conjecture. We hope to complete this work in 2027, post it on arXiv and submit it for publication. It remains unclear at this stage how many papers will emerge from these investigations.

In their present form, the two manuscripts together run to nearly 700 pages. A careful human verification of the arguments and a systematic revision of the exposition will therefore take considerable time. For this reason, and in view of the remarkably rapid progress of AI-assisted mathematical research and the increasing possibility of independent researchers arriving at closely related results, we have decided to make these preliminary results public. We sincerely welcome discussions, comments and corrections from anyone interested in this problem, and would be particularly grateful to hear from researchers pursuing related directions. We hope that communicating our progress at this early stage will help avoid unnecessary duplication of substantial efforts and encourage further collaboration.

## Contact information

Pengyun Chen — [pychen@mail.bnu.edu.cn](mailto:pychen@mail.bnu.edu.cn)  
Bohan Xing — [bhxing@mail.bnu.edu.cn](mailto:bhxing@mail.bnu.edu.cn)

School of Mathematical Sciences  
Laboratory of Mathematics and Complex Systems  
Beijing Normal University  
Beijing 100875, P. R. China
