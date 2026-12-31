# Index to the manuscript

This index gives the locations of the statements, the ten proofs given separately and the labelled formulas in the edition of 29 December 2026. See also the [guide for checking the proof](Proof-guide.md).

The first column links to the page in the [PDF](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf). The next two columns give the source file with the line number and the line number in [Tame-AR.tex](Tame-AR.tex), respectively. The last column gives the LaTeX label. Theorem numbers and equation numbers are independent.

## Contents

- [Section 1 · Introduction](#sec-introduction)
- [Part I · The reduction to self-injective algebras](#part-1)
- [Part II · Stable categories, Cartan matrices and gradings](#part-2)
- [Part III · Tubes and their directions](#part-3)
- [Part IV · The orthogonal subcategory and the form on visible objects](#part-4)
- [Part V · The count in the presence of nonperiodic objects](#part-5)
- [Part VI · Periodic objects and rigid orbits](#part-6)
- [Part VII · Internal arrows and the multiplication on projectives](#part-7)
- [Part VIII · Cyclic coverings and the final tilts](#part-8)
- [Section 70 · Proofs of the main theorems](#sec-conclusion)

The [printed guide](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=274) follows the proof of the main results. The [references](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=278) follow the guide.

<a id="sec-introduction"></a>

### 1. Introduction

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 1, p. 1](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=1) | [introduction.tex](introduction.tex), 1 | 97 | `sec:introduction`
[Theorem 1.1, p. 1](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=1) | [introduction.tex](introduction.tex), 13 | 109 | `thm:main`
[Theorem 1.2, p. 1](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=1) | [introduction.tex](introduction.tex), 29 | 125 | `thm:si`

<a id="part-1"></a>

## Part I · The reduction to self-injective algebras

<a id="sec-nodes"></a>

### 2. Separation of nodes

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 2, p. 11](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=11) | [general/nodes.tex](general/nodes.tex), 1 | 235 | `sec:nodes`
[Lemma 2.1, p. 11](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=11) | [general/nodes.tex](general/nodes.tex), 46 | 280 | `f:inherit`
[Lemma 2.2, p. 12](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=12) | [general/nodes.tex](general/nodes.tex), 69 | 303 | `g:node`
[Proposition 2.3, p. 12](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=12) | [general/nodes.tex](general/nodes.tex), 95 | 329 | `g:separate`

<a id="sec-reduction"></a>

### 3. The reduction for additive equivalences

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 3, p. 13](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=13) | [general/defects.tex](general/defects.tex), 1 | 400 | `sec:reduction`
[Theorem 3.1, p. 13](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=13) | [general/defects.tex](general/defects.tex), 6 | 405 | `g:reduction`
[Lemma 3.2, p. 14](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=14) | [general/defects.tex](general/defects.tex), 57 | 456 | `g:defect`
[Lemma 3.3, p. 15](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=15) | [general/defects.tex](general/defects.tex), 100 | 499 | `g:match`
[Lemma 3.4, p. 15](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=15) | [general/defects.tex](general/defects.tex), 137 | 536 | `g:start`
[Lemma 3.5, p. 16](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=16) | [general/defects.tex](general/defects.tex), 180 | 579 | `g:next`
[Proof of Theorem 3.1, p. 16](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=16) | [general/defects.tex](general/defects.tex), 214 | 613 | `proof:g:reduction`
[Corollary 3.6, p. 17](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=17) | [general/defects.tex](general/defects.tex), 242 | 641 | `g:return`

<a id="part-2"></a>

## Part II · Stable categories, Cartan matrices and gradings

<a id="sec-stable"></a>

### 4. The additive stable category of a self-injective algebra

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 4, p. 18](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=18) | [foundation/stable.tex](foundation/stable.tex), 1 | 661 | `sec:stable`
[Proposition 4.1, p. 19](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=19) | [foundation/stable.tex](foundation/stable.tex), 57 | 717 | `f:stable`
[Lemma 4.2, p. 19](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=19) | [foundation/stable.tex](foundation/stable.tex), 103 | 763 | `f:type`

<a id="sec-cartans"></a>

### 5. Composition multiplicities in the stable category

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 5, p. 20](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=20) | [foundation/cartans.tex](foundation/cartans.tex), 1 | 782 | `sec:cartans`
[Definition 5.1, p. 20](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=20) | [foundation/cartans.tex](foundation/cartans.tex), 7 | 788 | `f:system`
[(5.1), p. 20](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=20) | [foundation/cartans.tex](foundation/cartans.tex), 25 | 806 | `f:pdual`
[(5.2), p. 20](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=20) | [foundation/cartans.tex](foundation/cartans.tex), 43 | 824 | `f:transpose`
[Proposition 5.2, p. 20](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=20) | [foundation/cartans.tex](foundation/cartans.tex), 47 | 828 | `f:cartan`
[(5.3), p. 20](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=20) | [foundation/cartans.tex](foundation/cartans.tex), 57 | 838 | `f:cperm`
[(5.4), p. 20](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=20) | [foundation/cartans.tex](foundation/cartans.tex), 59 | 840 | `f:shiftd`
[(5.5), p. 20](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=20) | [foundation/cartans.tex](foundation/cartans.tex), 60 | 841 | `f:projectivecolumn`
[(5.6), p. 21](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=21) | [foundation/cartans.tex](foundation/cartans.tex), 78 | 859 | `f:phidefect`
[(5.7), p. 21](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=21) | [foundation/cartans.tex](foundation/cartans.tex), 89 | 870 | `f:ddefect`
[(5.8), p. 21](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=21) | [foundation/cartans.tex](foundation/cartans.tex), 112 | 893 | `f:topdefect`
[(5.9), p. 21](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=21) | [foundation/cartans.tex](foundation/cartans.tex), 113 | 894 | `f:socdefect`
[Lemma 5.3, p. 21](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=21) | [foundation/cartans.tex](foundation/cartans.tex), 121 | 902 | `f:open`
[Proposition 5.4, p. 22](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=22) | [foundation/cartans.tex](foundation/cartans.tex), 136 | 917 | `f:socle`

<a id="sec-tilts"></a>

### 6. Tilting at a union of Nakayama orbits

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 6, p. 23](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=23) | [foundation/tilts.tex](foundation/tilts.tex), 1 | 982 | `sec:tilts`
[Lemma 6.1, p. 23](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=23) | [foundation/tilts.tex](foundation/tilts.tex), 6 | 987 | `f:twist`
[Proposition 6.2, p. 23](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=23) | [foundation/tilts.tex](foundation/tilts.tex), 41 | 1022 | `f:tilt`
[(6.1), p. 23](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=23) | [foundation/tilts.tex](foundation/tilts.tex), 44 | 1025 | `f:newsimples`
[(6.2), p. 25](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=25) | [foundation/tilts.tex](foundation/tilts.tex), 111 | 1092 | `f:folded`
[(6.3), p. 25](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=25) | [foundation/tilts.tex](foundation/tilts.tex), 115 | 1096 | `f:foldtilt`
[Proposition 6.3, p. 25](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=25) | [foundation/tilts.tex](foundation/tilts.tex), 122 | 1103 | `f:fold`
[Proposition 6.4, p. 26](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=26) | [foundation/tilts.tex](foundation/tilts.tex), 192 | 1173 | `f:pairing`

<a id="sec-positive"></a>

### 7. Positivity for a system of labels

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 7, p. 27](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=27) | [foundation/positive.tex](foundation/positive.tex), 1 | 1213 | `sec:positive`
[(7.1), p. 27](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=27) | [foundation/positive.tex](foundation/positive.tex), 9 | 1221 | `f:dimensionbound`
[Lemma 7.1, p. 27](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=27) | [foundation/positive.tex](foundation/positive.tex), 18 | 1230 | `f:parameters`
[(7.2), p. 28](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=28) | [foundation/positive.tex](foundation/positive.tex), 55 | 1267 | `f:pdefect`
[(7.3), p. 28](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=28) | [foundation/positive.tex](foundation/positive.tex), 61 | 1273 | `f:pplus`
[(7.4), p. 28](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=28) | [foundation/positive.tex](foundation/positive.tex), 62 | 1274 | `f:pminus`
[Lemma 7.2, p. 28](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=28) | [foundation/positive.tex](foundation/positive.tex), 65 | 1277 | `f:relativebounds`
[Proposition 7.3, p. 29](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=29) | [foundation/positive.tex](foundation/positive.tex), 112 | 1324 | `f:relative`
[(7.5), p. 29](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=29) | [foundation/positive.tex](foundation/positive.tex), 122 | 1334 | `f:feasible`
[(7.6), p. 30](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=30) | [foundation/positive.tex](foundation/positive.tex), 211 | 1423 | `f:errors`

<a id="sec-gradings"></a>

### 8. Lifting the labels to a covering

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 8, p. 31](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=31) | [foundation/gradings.tex](foundation/gradings.tex), 1 | 1490 | `sec:gradings`
[Lemma 8.1, p. 31](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=31) | [foundation/gradings.tex](foundation/gradings.tex), 9 | 1498 | `f:graded`
[(8.1), p. 31](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=31) | [foundation/gradings.tex](foundation/gradings.tex), 13 | 1502 | `f:forget`
[Lemma 8.2, p. 32](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=32) | [foundation/gradings.tex](foundation/gradings.tex), 59 | 1548 | `f:graded-count`
[(8.2), p. 32](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=32) | [foundation/gradings.tex](foundation/gradings.tex), 64 | 1553 | `f:sumlayers`
[(8.3), p. 32](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=32) | [foundation/gradings.tex](foundation/gradings.tex), 78 | 1567 | `f:actualsum`
[Lemma 8.3, p. 32](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=32) | [foundation/gradings.tex](foundation/gradings.tex), 88 | 1577 | `f:radicalsplit`
[(8.4), p. 32](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=32) | [foundation/gradings.tex](foundation/gradings.tex), 92 | 1581 | `f:radicalclass`
[Proposition 8.4, p. 33](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=33) | [foundation/gradings.tex](foundation/gradings.tex), 134 | 1623 | `f:lift`

<a id="sec-degree"></a>

### 9. A common nonzero socle degree

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 9, p. 35](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=35) | [foundation/signatures.tex](foundation/signatures.tex), 1 | 1712 | `sec:degree`
[Theorem 9.1, p. 35](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=35) | [foundation/signatures.tex](foundation/signatures.tex), 11 | 1722 | `f:degree`
[(9.1), p. 35](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=35) | [foundation/signatures.tex](foundation/signatures.tex), 58 | 1769 | `f:aligned`
[(9.2), p. 36](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=36) | [foundation/signatures.tex](foundation/signatures.tex), 95 | 1806 | `f:star`
[Proof of Theorem 9.1, p. 37](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=37) | [foundation/signatures.tex](foundation/signatures.tex), 146 | 1857 | `proof:f:degree`

<a id="sec-finite"></a>

### 10. Representation-finite blocks and corners

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 10, p. 37](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=37) | [foundation/finite.tex](foundation/finite.tex), 1 | 1891 | `sec:finite`
[Lemma 10.1, p. 38](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=38) | [foundation/finite.tex](foundation/finite.tex), 15 | 1905 | `f:finite-model`
[Theorem 10.2, p. 38](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=38) | [foundation/finite.tex](foundation/finite.tex), 57 | 1947 | `f:finite`
[Lemma 10.3, p. 39](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=39) | [foundation/finite.tex](foundation/finite.tex), 69 | 1959 | `f:finite-corner`
[(10.1), p. 39](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=39) | [foundation/finite.tex](foundation/finite.tex), 83 | 1973 | `f:outerquot`
[(10.2), p. 39](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=39) | [foundation/finite.tex](foundation/finite.tex), 106 | 1996 | `f:outerloop`

<a id="part-3"></a>

## Part III · Tubes and their directions

<a id="sec-tame"></a>

### 11. Radicals of modules and ranks of stable maps

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 11, p. 42](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=42) | [tubes/tameness.tex](tubes/tameness.tex), 1 | 2100 | `sec:tame`
[Lemma 11.1, p. 42](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=42) | [tubes/tameness.tex](tubes/tameness.tex), 12 | 2111 | `f:tame`
[Lemma 11.2, p. 43](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=43) | [tubes/tameness.tex](tubes/tameness.tex), 79 | 2178 | `f:coordinates`
[Lemma 11.3, p. 43](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=43) | [tubes/tameness.tex](tubes/tameness.tex), 110 | 2209 | `f:bounded`

<a id="sec-states"></a>

### 12. Modules with fixed top and radical

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 12, p. 44](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=44) | [tubes/states.tex](tubes/states.tex), 1 | 2257 | `sec:states`
[(12.1), p. 45](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=45) | [tubes/states.tex](tubes/states.tex), 22 | 2278 | `f:cross`
[(12.2), p. 45](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=45) | [tubes/states.tex](tubes/states.tex), 33 | 2289 | `f:bilinear`
[(12.3), p. 45](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=45) | [tubes/states.tex](tubes/states.tex), 44 | 2300 | `f:climit`
[Lemma 12.1, p. 45](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=45) | [tubes/states.tex](tubes/states.tex), 51 | 2307 | `f:blowup`
[(12.4), p. 45](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=45) | [tubes/states.tex](tubes/states.tex), 76 | 2332 | `f:template`
[Proposition 12.2, p. 46](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=46) | [tubes/states.tex](tubes/states.tex), 94 | 2350 | `f:states`
[(12.5), p. 47](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=47) | [tubes/states.tex](tubes/states.tex), 152 | 2408 | `f:ordinaryrank`

<a id="sec-mesh"></a>

### 13. Periodic components and the positions at the mouth

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 13, p. 47](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=47) | [tubes/mesh.tex](tubes/mesh.tex), 1 | 2418 | `sec:mesh`
[Lemma 13.1, p. 47](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=47) | [tubes/mesh.tex](tubes/mesh.tex), 7 | 2424 | `t:shape`
[Lemma 13.2, p. 48](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=48) | [tubes/mesh.tex](tubes/mesh.tex), 50 | 2467 | `t:ordinary-mesh`
[(13.1), p. 48](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=48) | [tubes/mesh.tex](tubes/mesh.tex), 52 | 2469 | `t:mesh-sequence`
[Lemma 13.3, p. 48](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=48) | [tubes/mesh.tex](tubes/mesh.tex), 97 | 2514 | `t:rank`
[(13.2), p. 48](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=48) | [tubes/mesh.tex](tubes/mesh.tex), 99 | 2516 | `t:slope`
[(13.3), p. 49](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=49) | [tubes/mesh.tex](tubes/mesh.tex), 114 | 2531 | `t:meshdef`
[(13.4), p. 49](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=49) | [tubes/mesh.tex](tubes/mesh.tex), 127 | 2544 | `t:homlayers`
[Lemma 13.4, p. 49](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=49) | [tubes/mesh.tex](tubes/mesh.tex), 143 | 2560 | `t:paths`
[(13.5), p. 50](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=50) | [tubes/mesh.tex](tubes/mesh.tex), 197 | 2614 | `t:mouthsum`
[(13.6), p. 50](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=50) | [tubes/mesh.tex](tubes/mesh.tex), 204 | 2621 | `t:twotubes`
[Proposition 13.5, p. 50](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=50) | [tubes/mesh.tex](tubes/mesh.tex), 214 | 2631 | `t:mesh`
[(13.7), p. 50](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=50) | [tubes/mesh.tex](tubes/mesh.tex), 221 | 2638 | `t:mouthcount`

<a id="sec-generic"></a>

### 14. General modules and homogeneous mouths

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 14, p. 51](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=51) | [tubes/generic.tex](tubes/generic.tex), 1 | 2668 | `sec:generic`
[(14.1), p. 51](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=51) | [tubes/generic.tex](tubes/generic.tex), 25 | 2692 | `t:smith`
[(14.2), p. 52](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=52) | [tubes/generic.tex](tubes/generic.tex), 49 | 2716 | `t:formalhom`
[(14.3), p. 52](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=52) | [tubes/generic.tex](tubes/generic.tex), 65 | 2732 | `t:jump`
[Lemma 14.1, p. 52](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=52) | [tubes/generic.tex](tubes/generic.tex), 77 | 2744 | `t:dense`
[Proposition 14.2, p. 53](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=53) | [tubes/generic.tex](tubes/generic.tex), 123 | 2790 | `t:generic`
[(14.4), p. 54](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=54) | [tubes/generic.tex](tubes/generic.tex), 162 | 2829 | `t:truncated`
[Lemma 14.3, p. 54](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=54) | [tubes/generic.tex](tubes/generic.tex), 203 | 2870 | `t:affine`
[Theorem 14.4, p. 55](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=55) | [tubes/generic.tex](tubes/generic.tex), 249 | 2916 | `t:directions`

<a id="sec-corner"></a>

### 15. Restriction to a corner

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 15, p. 56](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=56) | [tubes/corner.tex](tubes/corner.tex), 1 | 2962 | `sec:corner`
[Proposition 15.1, p. 56](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=56) | [tubes/corner.tex](tubes/corner.tex), 25 | 2986 | `f:corner`
[(15.1), p. 56](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=56) | [tubes/corner.tex](tubes/corner.tex), 30 | 2991 | `f:outside`
[(15.2), p. 56](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=56) | [tubes/corner.tex](tubes/corner.tex), 36 | 2997 | `f:corner-shift`
[Lemma 15.2, p. 57](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=57) | [tubes/corner.tex](tubes/corner.tex), 96 | 3057 | `f:exterior`
[(15.3), p. 57](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=57) | [tubes/corner.tex](tubes/corner.tex), 100 | 3061 | `f:grass`
[(15.4), p. 57](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=57) | [tubes/corner.tex](tubes/corner.tex), 101 | 3062 | `f:restbound`
[Proposition 15.3, p. 59](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=59) | [tubes/corner.tex](tubes/corner.tex), 142 | 3103 | `f:corner-tubes`
[(15.5), p. 59](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=59) | [tubes/corner.tex](tubes/corner.tex), 160 | 3121 | `f:vanishing`

<a id="part-4"></a>

## Part IV · The orthogonal subcategory and the form on visible objects

<a id="sec-ideals"></a>

### 16. The two ideals associated with a family of tubes

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 16, p. 60](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=60) | [tubes/ideals.tex](tubes/ideals.tex), 1 | 3149 | `sec:ideals`
[Definition 16.1, p. 60](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=60) | [tubes/ideals.tex](tubes/ideals.tex), 9 | 3157 | `t:visible`
[(16.1), p. 61](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=61) | [tubes/ideals.tex](tubes/ideals.tex), 63 | 3211 | `t:qdef`
[(16.2), p. 61](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=61) | [tubes/ideals.tex](tubes/ideals.tex), 93 | 3241 | `t:kerneltest`
[(16.3), p. 61](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=61) | [tubes/ideals.tex](tubes/ideals.tex), 101 | 3249 | `t:ideals`
[Lemma 16.2, p. 61](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=61) | [tubes/ideals.tex](tubes/ideals.tex), 117 | 3265 | `t:ann`
[(16.4), p. 61](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=61) | [tubes/ideals.tex](tubes/ideals.tex), 122 | 3270 | `t:pairings`
[(16.5), p. 62](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=62) | [tubes/ideals.tex](tubes/ideals.tex), 148 | 3296 | `t:eval`
[Lemma 16.3, p. 62](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=62) | [tubes/ideals.tex](tubes/ideals.tex), 163 | 3311 | `t:evalformula`
[(16.6), p. 62](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=62) | [tubes/ideals.tex](tubes/ideals.tex), 169 | 3317 | `t:eval1`
[(16.7), p. 62](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=62) | [tubes/ideals.tex](tubes/ideals.tex), 170 | 3318 | `t:eval2`
[(16.8), p. 62](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=62) | [tubes/ideals.tex](tubes/ideals.tex), 171 | 3319 | `t:eval3`
[Lemma 16.4, p. 63](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=63) | [tubes/ideals.tex](tubes/ideals.tex), 206 | 3354 | `t:interpolation`
[Lemma 16.5, p. 63](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=63) | [tubes/ideals.tex](tubes/ideals.tex), 232 | 3380 | `t:iterate`
[Proposition 16.6, p. 64](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=64) | [tubes/ideals.tex](tubes/ideals.tex), 267 | 3415 | `t:semisimple`
[(16.9), p. 64](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=64) | [tubes/ideals.tex](tubes/ideals.tex), 270 | 3418 | `t:surplus`
[Corollary 16.7, p. 64](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=64) | [tubes/ideals.tex](tubes/ideals.tex), 323 | 3471 | `t:one-orbit`

<a id="sec-rays"></a>

### 17. Detection on the ascending rays

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 17, p. 65](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=65) | [tubes/rays.tex](tubes/rays.tex), 1 | 3488 | `sec:rays`
[Lemma 17.1, p. 65](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=65) | [tubes/rays.tex](tubes/rays.tex), 19 | 3506 | `t:raykernel`
[Proposition 17.2, p. 65](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=65) | [tubes/rays.tex](tubes/rays.tex), 47 | 3534 | `t:epsilon`
[(17.1), p. 66](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=66) | [tubes/rays.tex](tubes/rays.tex), 85 | 3572 | `t:chain`
[Theorem 17.3, p. 66](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=66) | [tubes/rays.tex](tubes/rays.tex), 110 | 3597 | `t:complete`
[(17.2), p. 66](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=66) | [tubes/rays.tex](tubes/rays.tex), 113 | 3600 | `t:twice`
[(17.3), p. 67](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=67) | [tubes/rays.tex](tubes/rays.tex), 181 | 3668 | `t:rayext`

<a id="sec-restrictions"></a>

### 18. Restriction to the orthogonal subcategory

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 18, p. 68](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=68) | [tubes/restrictions.tex](tubes/restrictions.tex), 1 | 3709 | `sec:restrictions`
[Proposition 18.1, p. 68](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=68) | [tubes/restrictions.tex](tubes/restrictions.tex), 25 | 3733 | `t:restrictions`
[(18.1), p. 68](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=68) | [tubes/restrictions.tex](tubes/restrictions.tex), 29 | 3737 | `t:resker`
[(18.2), p. 68](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=68) | [tubes/restrictions.tex](tubes/restrictions.tex), 32 | 3740 | `t:resideal`
[(18.3), p. 68](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=68) | [tubes/restrictions.tex](tubes/restrictions.tex), 35 | 3743 | `t:resdim`
[(18.4), p. 68](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=68) | [tubes/restrictions.tex](tubes/restrictions.tex), 40 | 3748 | `t:phipair`
[(18.5), p. 69](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=69) | [tubes/restrictions.tex](tubes/restrictions.tex), 57 | 3765 | `t:yoneda`
[(18.6), p. 70](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=70) | [tubes/restrictions.tex](tubes/restrictions.tex), 132 | 3840 | `t:phitrace`
[Remark 18.2, p. 70](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=70) | [tubes/restrictions.tex](tubes/restrictions.tex), 141 | 3849 | `t:tracecaution`
[(18.7), p. 70](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=70) | [tubes/restrictions.tex](tubes/restrictions.tex), 151 | 3859 | `t:fiber`
[Lemma 18.3, p. 70](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=70) | [tubes/restrictions.tex](tubes/restrictions.tex), 167 | 3875 | `t:cokernels`
[(18.8), p. 70](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=70) | [tubes/restrictions.tex](tubes/restrictions.tex), 172 | 3880 | `t:qdual`
[(18.9), p. 70](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=70) | [tubes/restrictions.tex](tubes/restrictions.tex), 174 | 3882 | `t:qsize`
[(18.10), p. 70](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=70) | [tubes/restrictions.tex](tubes/restrictions.tex), 178 | 3886 | `t:pointvalue`
[(18.11), p. 71](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=71) | [tubes/restrictions.tex](tubes/restrictions.tex), 218 | 3926 | `t:three`
[Corollary 18.4, p. 71](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=71) | [tubes/restrictions.tex](tubes/restrictions.tex), 233 | 3941 | `t:mixedfiber`

<a id="sec-orders"></a>

### 19. Evaluation and polynomial matrices

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 19, p. 71](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=71) | [tubes/orders.tex](tubes/orders.tex), 1 | 3962 | `sec:orders`
[(19.1), p. 72](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=72) | [tubes/orders.tex](tubes/orders.tex), 14 | 3975 | `t:An`
[Lemma 19.1, p. 72](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=72) | [tubes/orders.tex](tubes/orders.tex), 23 | 3984 | `t:density`
[(19.2), p. 72](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=72) | [tubes/orders.tex](tubes/orders.tex), 26 | 3987 | `t:filter`
[(19.3), p. 73](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=73) | [tubes/orders.tex](tubes/orders.tex), 77 | 4038 | `t:matrix`
[Lemma 19.2, p. 73](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=73) | [tubes/orders.tex](tubes/orders.tex), 84 | 4045 | `t:poles`
[Lemma 19.3, p. 74](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=74) | [tubes/orders.tex](tubes/orders.tex), 127 | 4088 | `t:center`
[(19.4), p. 74](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=74) | [tubes/orders.tex](tubes/orders.tex), 136 | 4097 | `t:vandermonde`
[Proposition 19.4, p. 74](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=74) | [tubes/orders.tex](tubes/orders.tex), 174 | 4135 | `t:polynomial`
[(19.5), p. 74](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=74) | [tubes/orders.tex](tubes/orders.tex), 176 | 4137 | `t:polymat`

<a id="sec-points"></a>

### 20. The finite points and the completion

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 20, p. 75](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=75) | [tubes/points.tex](tubes/points.tex), 1 | 4202 | `sec:points`
[Lemma 20.1, p. 76](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=76) | [tubes/points.tex](tubes/points.tex), 25 | 4226 | `t:tubemodel`
[Lemma 20.2, p. 77](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=77) | [tubes/points.tex](tubes/points.tex), 64 | 4265 | `t:tubedense`
[Proposition 20.3, p. 77](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=77) | [tubes/points.tex](tubes/points.tex), 91 | 4292 | `t:joint`
[(20.1), p. 77](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=77) | [tubes/points.tex](tubes/points.tex), 93 | 4294 | `t:jointprod`
[(20.2), p. 78](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=78) | [tubes/points.tex](tubes/points.tex), 135 | 4336 | `t:cycdim`
[(20.3), p. 78](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=78) | [tubes/points.tex](tubes/points.tex), 143 | 4344 | `t:allsize`
[Theorem 20.4, p. 78](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=78) | [tubes/points.tex](tubes/points.tex), 170 | 4371 | `t:order`
[(20.4), p. 78](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=78) | [tubes/points.tex](tubes/points.tex), 172 | 4373 | `t:ordermat`
[(20.5), p. 79](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=79) | [tubes/points.tex](tubes/points.tex), 223 | 4424 | `t:chinese`
[(20.6), p. 79](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=79) | [tubes/points.tex](tubes/points.tex), 235 | 4436 | `t:value`
[(20.7), p. 81](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=81) | [tubes/points.tex](tubes/points.tex), 315 | 4516 | `t:point-ranks`
[Lemma 20.5, p. 81](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=81) | [tubes/points.tex](tubes/points.tex), 321 | 4522 | `t:decompose`

<a id="sec-codim"></a>

### 21. The symmetric form and local codimensions

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 21, p. 81](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=81) | [tubes/codimensions.tex](tubes/codimensions.tex), 1 | 4541 | `sec:codim`
[Lemma 21.1, p. 81](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=81) | [tubes/codimensions.tex](tubes/codimensions.tex), 18 | 4558 | `t:infinity`
[(21.1), p. 81](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=81) | [tubes/codimensions.tex](tubes/codimensions.tex), 20 | 4560 | `t:oriented`
[(21.2), p. 81](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=81) | [tubes/codimensions.tex](tubes/codimensions.tex), 25 | 4565 | `t:symcodim`
[Proposition 21.2, p. 82](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=82) | [tubes/codimensions.tex](tubes/codimensions.tex), 74 | 4614 | `t:codim`
[(21.3), p. 82](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=82) | [tubes/codimensions.tex](tubes/codimensions.tex), 76 | 4616 | `t:localcodim`

<a id="sec-realization"></a>

### 22. Realization of restriction functors and matrix cokernels

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 22, p. 83](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=83) | [tubes/realization.tex](tubes/realization.tex), 1 | 4645 | `sec:realization`
[Lemma 22.1, p. 83](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=83) | [tubes/realization.tex](tubes/realization.tex), 16 | 4660 | `t:realize`
[(22.1), p. 83](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=83) | [tubes/realization.tex](tubes/realization.tex), 21 | 4665 | `t:exactkernel`
[(22.2), p. 83](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=83) | [tubes/realization.tex](tubes/realization.tex), 32 | 4676 | `t:abstractfiber`
[(22.3), p. 84](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=84) | [tubes/realization.tex](tubes/realization.tex), 56 | 4700 | `t:fibersize`
[(22.4), p. 84](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=84) | [tubes/realization.tex](tubes/realization.tex), 107 | 4751 | `t:matrixcok`
[Proposition 22.2, p. 85](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=85) | [tubes/realization.tex](tubes/realization.tex), 112 | 4756 | `t:matrix-test`
[(22.5), p. 85](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=85) | [tubes/realization.tex](tubes/realization.tex), 114 | 4758 | `t:matrix-real`
[(22.6), p. 85](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=85) | [tubes/realization.tex](tubes/realization.tex), 139 | 4783 | `t:lastseq`
[Corollary 22.3, p. 86](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=86) | [tubes/realization.tex](tubes/realization.tex), 176 | 4820 | `t:parameters`

<a id="sec-lattices"></a>

### 23. The matrix lattices at the completion points

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 23, p. 86](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=86) | [tubes/lattices.tex](tubes/lattices.tex), 1 | 4846 | `sec:lattices`
[(23.1), p. 86](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=86) | [tubes/lattices.tex](tubes/lattices.tex), 23 | 4868 | `t:minpres`
[(23.2), p. 87](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=87) | [tubes/lattices.tex](tubes/lattices.tex), 33 | 4878 | `t:equiv`
[Lemma 23.1, p. 87](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=87) | [tubes/lattices.tex](tubes/lattices.tex), 40 | 4885 | `t:constant`
[(23.3), p. 87](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=87) | [tubes/lattices.tex](tubes/lattices.tex), 42 | 4887 | `t:constbound`
[Lemma 23.2, p. 87](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=87) | [tubes/lattices.tex](tubes/lattices.tex), 74 | 4919 | `t:twolevels`
[Proposition 23.3, p. 88](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=88) | [tubes/lattices.tex](tubes/lattices.tex), 118 | 4963 | `t:endorders`
[(23.4), p. 89](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=89) | [tubes/lattices.tex](tubes/lattices.tex), 175 | 5020 | `t:weighted`
[Lemma 23.4, p. 89](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=89) | [tubes/lattices.tex](tubes/lattices.tex), 184 | 5029 | `t:partners`
[Lemma 23.5, p. 89](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=89) | [tubes/lattices.tex](tubes/lattices.tex), 209 | 5054 | `t:firstorder`
[Proposition 23.6, p. 90](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=90) | [tubes/lattices.tex](tubes/lattices.tex), 242 | 5087 | `t:standard`
[Corollary 23.7, p. 91](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=91) | [tubes/lattices.tex](tubes/lattices.tex), 279 | 5124 | `t:Delta`
[(23.5), p. 91](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=91) | [tubes/lattices.tex](tubes/lattices.tex), 281 | 5126 | `t:Deltaeq`

<a id="sec-translation"></a>

### 24. Translation on the restriction functors

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 24, p. 91](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=91) | [tubes/translation.tex](tubes/translation.tex), 1 | 5139 | `sec:translation`
[(24.1), p. 91](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=91) | [tubes/translation.tex](tubes/translation.tex), 13 | 5151 | `t:fixedpair`
[(24.2), p. 92](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=92) | [tubes/translation.tex](tubes/translation.tex), 32 | 5170 | `t:squarepair`
[Theorem 24.1, p. 92](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=92) | [tubes/translation.tex](tubes/translation.tex), 39 | 5177 | `t:lattices`
[(24.3), p. 92](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=92) | [tubes/translation.tex](tubes/translation.tex), 43 | 5181 | `t:finitepair`
[(24.4), p. 92](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=92) | [tubes/translation.tex](tubes/translation.tex), 53 | 5191 | `t:fullness`
[(24.5), p. 92](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=92) | [tubes/translation.tex](tubes/translation.tex), 67 | 5205 | `t:precenter`
[(24.6), p. 92](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=92) | [tubes/translation.tex](tubes/translation.tex), 75 | 5213 | `t:naturalpair`
[(24.7), p. 93](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=93) | [tubes/translation.tex](tubes/translation.tex), 110 | 5248 | `t:centerid`
[(24.8), p. 93](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=93) | [tubes/translation.tex](tubes/translation.tex), 160 | 5298 | `t:sameshift`

<a id="sec-unpaired"></a>

### 25. Rank one summands in a finite family

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 25, p. 94](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=94) | [tubes/unpaired.tex](tubes/unpaired.tex), 1 | 5322 | `sec:unpaired`
[Proposition 25.1, p. 94](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=94) | [tubes/unpaired.tex](tubes/unpaired.tex), 8 | 5329 | `t:paired`
[Lemma 25.2, p. 94](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=94) | [tubes/unpaired.tex](tubes/unpaired.tex), 27 | 5348 | `t:simplecok`
[(25.1), p. 94](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=94) | [tubes/unpaired.tex](tubes/unpaired.tex), 29 | 5350 | `t:realtri`
[(25.2), p. 94](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=94) | [tubes/unpaired.tex](tubes/unpaired.tex), 36 | 5357 | `t:onechange`
[(25.3), p. 95](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=95) | [tubes/unpaired.tex](tubes/unpaired.tex), 70 | 5391 | `t:diffcok`
[Lemma 25.3, p. 95](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=95) | [tubes/unpaired.tex](tubes/unpaired.tex), 87 | 5408 | `t:repeat`
[Lemma 25.4, p. 96](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=96) | [tubes/unpaired.tex](tubes/unpaired.tex), 120 | 5441 | `t:single`
[(25.4), p. 96](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=96) | [tubes/unpaired.tex](tubes/unpaired.tex), 149 | 5470 | `t:singleeval`
[Lemma 25.5, p. 97](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=97) | [tubes/unpaired.tex](tubes/unpaired.tex), 184 | 5505 | `t:nonzeroerror`
[(25.5), p. 97](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=97) | [tubes/unpaired.tex](tubes/unpaired.tex), 192 | 5513 | `t:err`
[(25.6), p. 97](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=97) | [tubes/unpaired.tex](tubes/unpaired.tex), 212 | 5533 | `t:fiberhom`
[Proof of Proposition 25.1, p. 98](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=98) | [tubes/unpaired.tex](tubes/unpaired.tex), 270 | 5591 | `proof:t:paired`
[(25.7), p. 98](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=98) | [tubes/unpaired.tex](tubes/unpaired.tex), 292 | 5613 | `t:gap`
[(25.8), p. 99](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=99) | [tubes/unpaired.tex](tubes/unpaired.tex), 326 | 5647 | `t:product`

<a id="sec-form"></a>

### 26. The form on visible objects and additive equivalences

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 26, p. 99](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=99) | [tubes/comparison.tex](tubes/comparison.tex), 1 | 5677 | `sec:form`
[Theorem 26.1, p. 100](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=100) | [tubes/comparison.tex](tubes/comparison.tex), 15 | 5691 | `t:form`
[(26.1), p. 100](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=100) | [tubes/comparison.tex](tubes/comparison.tex), 19 | 5695 | `t:formeq`
[(26.2), p. 100](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=100) | [tubes/comparison.tex](tubes/comparison.tex), 27 | 5703 | `t:average`
[Proposition 26.2, p. 100](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=100) | [tubes/comparison.tex](tubes/comparison.tex), 55 | 5731 | `t:additive`
[(26.3), p. 101](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=101) | [tubes/comparison.tex](tubes/comparison.tex), 102 | 5778 | `t:serresummand`

<a id="part-5"></a>

## Part V · The count in the presence of nonperiodic objects

<a id="np-nonperiodic"></a>

### 27. The number of simple modules in the presence of nonperiodic modules

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 27, p. 102](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=102) | [nonperiodic/part.tex](nonperiodic/part.tex), 1 | 5803 | `np:nonperiodic`
[Theorem 27.1, p. 102](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=102) | [nonperiodic/part.tex](nonperiodic/part.tex), 5 | 5807 | `np:comparison`
[Lemma 27.2, p. 103](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=103) | [nonperiodic/states.tex](nonperiodic/states.tex), 27 | 5869 | `np:feasible`
[Lemma 27.3, p. 103](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=103) | [nonperiodic/states.tex](nonperiodic/states.tex), 53 | 5895 | `np:rank-error`
[Lemma 27.4, p. 104](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=104) | [nonperiodic/states.tex](nonperiodic/states.tex), 116 | 5958 | `np:periodic-state`
[(27.1), p. 104](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=104) | [nonperiodic/states.tex](nonperiodic/states.tex), 138 | 5980 | `np:syzygy-hom`
[(27.2), p. 105](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=105) | [nonperiodic/states.tex](nonperiodic/states.tex), 206 | 6048 | `np:linear-directions`
[Proposition 27.5, p. 106](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=106) | [nonperiodic/states.tex](nonperiodic/states.tex), 212 | 6054 | `np:uniform`
[(27.3), p. 106](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=106) | [nonperiodic/states.tex](nonperiodic/states.tex), 216 | 6058 | `np:uniform-formulas`
[Lemma 27.6, p. 107](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=107) | [nonperiodic/states.tex](nonperiodic/states.tex), 310 | 6152 | `np:disjoint-orbits`

<a id="np-mouth-section"></a>

### 28. Evaluation at the mouth of a tube

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 28, p. 108](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=108) | [nonperiodic/evaluation.tex](nonperiodic/evaluation.tex), 1 | 6197 | `np:mouth-section`
[Proposition 28.1, p. 108](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=108) | [nonperiodic/evaluation.tex](nonperiodic/evaluation.tex), 26 | 6222 | `np:evaluation`
[(28.1), p. 108](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=108) | [nonperiodic/evaluation.tex](nonperiodic/evaluation.tex), 28 | 6224 | `np:mouth-triangle`
[(28.2), p. 108](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=108) | [nonperiodic/evaluation.tex](nonperiodic/evaluation.tex), 46 | 6242 | `np:mouth-differences`
[(28.3), p. 109](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=109) | [nonperiodic/evaluation.tex](nonperiodic/evaluation.tex), 115 | 6311 | `np:turn`
[Proposition 28.2, p. 110](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=110) | [nonperiodic/evaluation.tex](nonperiodic/evaluation.tex), 128 | 6324 | `np:units`
[Lemma 28.3, p. 110](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=110) | [nonperiodic/evaluation.tex](nonperiodic/evaluation.tex), 176 | 6372 | `np:general-evaluation`
[(28.4), p. 111](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=111) | [nonperiodic/evaluation.tex](nonperiodic/evaluation.tex), 189 | 6385 | `np:linear-evaluation`
[(28.5), p. 111](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=111) | [nonperiodic/evaluation.tex](nonperiodic/evaluation.tex), 225 | 6421 | `np:three-terms`
[(28.6), p. 112](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=112) | [nonperiodic/evaluation.tex](nonperiodic/evaluation.tex), 263 | 6459 | `np:one-step`

<a id="np-rates-section"></a>

### 29. The rate of translation and the ranks of the tubes

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 29, p. 112](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=112) | [nonperiodic/rates.tex](nonperiodic/rates.tex), 1 | 6474 | `np:rates-section`
[(29.1), p. 112](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=112) | [nonperiodic/rates.tex](nonperiodic/rates.tex), 13 | 6486 | `np:one-orbit`
[(29.2), p. 112](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=112) | [nonperiodic/rates.tex](nonperiodic/rates.tex), 18 | 6491 | `np:cone-ranks`
[Proposition 29.1, p. 112](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=112) | [nonperiodic/rates.tex](nonperiodic/rates.tex), 25 | 6498 | `np:relation`
[(29.3), p. 113](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=113) | [nonperiodic/rates.tex](nonperiodic/rates.tex), 73 | 6546 | `np:common-general`
[Lemma 29.2, p. 114](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=114) | [nonperiodic/rates.tex](nonperiodic/rates.tex), 111 | 6584 | `np:signed-rate`
[Lemma 29.3, p. 114](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=114) | [nonperiodic/rates.tex](nonperiodic/rates.tex), 146 | 6619 | `np:positive-rate`
[Proposition 29.4, p. 115](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=115) | [nonperiodic/rates.tex](nonperiodic/rates.tex), 219 | 6692 | `np:principal`
[(29.4), p. 115](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=115) | [nonperiodic/rates.tex](nonperiodic/rates.tex), 224 | 6697 | `np:principal-form`
[(29.5), p. 116](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=116) | [nonperiodic/rates.tex](nonperiodic/rates.tex), 293 | 6766 | `np:ordinary-count`
[Lemma 29.5, p. 117](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=117) | [nonperiodic/rates.tex](nonperiodic/rates.tex), 303 | 6776 | `np:parity`
[Proposition 29.6, p. 117](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=117) | [nonperiodic/rates.tex](nonperiodic/rates.tex), 312 | 6785 | `np:no-unit`

<a id="np-extension-section"></a>

### 30. Extensions of direct summands of the restriction functors

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 30, p. 117](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=117) | [nonperiodic/extensions.tex](nonperiodic/extensions.tex), 1 | 6820 | `np:extension-section`
[(30.1), p. 118](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=118) | [nonperiodic/extensions.tex](nonperiodic/extensions.tex), 20 | 6839 | `np:arrow-number`
[Lemma 30.1, p. 118](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=118) | [nonperiodic/extensions.tex](nonperiodic/extensions.tex), 28 | 6847 | `np:connecting-morphism`
[(30.2), p. 118](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=118) | [nonperiodic/extensions.tex](nonperiodic/extensions.tex), 31 | 6850 | `np:connecting-sequence`
[(30.3), p. 119](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=119) | [nonperiodic/extensions.tex](nonperiodic/extensions.tex), 94 | 6913 | `np:index-sum`
[Proposition 30.2, p. 119](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=119) | [nonperiodic/extensions.tex](nonperiodic/extensions.tex), 105 | 6924 | `np:extensions`
[(30.4), p. 119](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=119) | [nonperiodic/extensions.tex](nonperiodic/extensions.tex), 109 | 6928 | `np:matching`
[(30.5), p. 120](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=120) | [nonperiodic/extensions.tex](nonperiodic/extensions.tex), 151 | 6970 | `np:extension-index`
[Proposition 30.3, p. 120](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=120) | [nonperiodic/extensions.tex](nonperiodic/extensions.tex), 186 | 7005 | `np:relative-arrows`
[(30.6), p. 120](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=120) | [nonperiodic/extensions.tex](nonperiodic/extensions.tex), 195 | 7014 | `np:shifted-index`
[(30.7), p. 121](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=121) | [nonperiodic/extensions.tex](nonperiodic/extensions.tex), 236 | 7055 | `np:general-index`
[Lemma 30.4, p. 122](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=122) | [nonperiodic/extensions.tex](nonperiodic/extensions.tex), 280 | 7099 | `np:realization-fractional`
[(30.8), p. 122](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=122) | [nonperiodic/extensions.tex](nonperiodic/extensions.tex), 283 | 7102 | `np:fractional-sequence`

<a id="np-contacts-section"></a>

### 31. The action of translation on the simple modules in the orthogonal subcategory

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 31, p. 123](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=123) | [nonperiodic/contacts.tex](nonperiodic/contacts.tex), 1 | 7154 | `np:contacts-section`
[Proposition 31.1, p. 123](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=123) | [nonperiodic/contacts.tex](nonperiodic/contacts.tex), 6 | 7159 | `np:translation-square`
[Proposition 31.2, p. 124](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=124) | [nonperiodic/contacts.tex](nonperiodic/contacts.tex), 93 | 7246 | `np:contact-period`
[Proposition 31.3, p. 125](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=125) | [nonperiodic/contacts.tex](nonperiodic/contacts.tex), 152 | 7305 | `np:contacts`

<a id="np-corners-section"></a>

### 32. Deleting the simple modules in the chosen tubes

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 32, p. 126](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=126) | [nonperiodic/corners.tex](nonperiodic/corners.tex), 1 | 7373 | `np:corners-section`
[Proposition 32.1, p. 127](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=127) | [nonperiodic/corners.tex](nonperiodic/corners.tex), 16 | 7388 | `np:restriction`
[(32.1), p. 127](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=127) | [nonperiodic/corners.tex](nonperiodic/corners.tex), 22 | 7394 | `np:sqrt-bound`
[(32.2), p. 127](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=127) | [nonperiodic/corners.tex](nonperiodic/corners.tex), 44 | 7416 | `np:adjunction-error`
[Lemma 32.2, p. 128](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=128) | [nonperiodic/corners.tex](nonperiodic/corners.tex), 93 | 7465 | `np:corner-periods`
[Lemma 32.3, p. 129](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=129) | [nonperiodic/corners.tex](nonperiodic/corners.tex), 152 | 7524 | `np:ray-chain`
[Lemma 32.4, p. 129](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=129) | [nonperiodic/corners.tex](nonperiodic/corners.tex), 181 | 7553 | `np:compressed-tubes`
[(32.3), p. 129](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=129) | [nonperiodic/corners.tex](nonperiodic/corners.tex), 184 | 7556 | `np:compressed-rank`
[Proposition 32.5, p. 131](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=131) | [nonperiodic/corners.tex](nonperiodic/corners.tex), 287 | 7659 | `np:deletion`
[(32.4), p. 131](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=131) | [nonperiodic/corners.tex](nonperiodic/corners.tex), 295 | 7667 | `np:unchanged`
[(32.5), p. 132](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=132) | [nonperiodic/corners.tex](nonperiodic/corners.tex), 329 | 7701 | `np:slope-equality`
[(32.6), p. 132](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=132) | [nonperiodic/corners.tex](nonperiodic/corners.tex), 351 | 7723 | `np:corner-adjunction`

<a id="np-four-section"></a>

### 33. The restrictions of simple modules of general rank one

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 33, p. 133](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=133) | [nonperiodic/four.tex](nonperiodic/four.tex), 1 | 7770 | `np:four-section`
[(33.1), p. 134](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=134) | [nonperiodic/four.tex](nonperiodic/four.tex), 35 | 7804 | `np:unit-sequence`
[Lemma 33.1, p. 134](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=134) | [nonperiodic/four.tex](nonperiodic/four.tex), 42 | 7811 | `np:last-evaluation`
[Proposition 33.2, p. 134](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=134) | [nonperiodic/four.tex](nonperiodic/four.tex), 75 | 7844 | `np:two-vanishings`
[(33.2), p. 134](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=134) | [nonperiodic/four.tex](nonperiodic/four.tex), 81 | 7850 | `np:threshold`
[(33.3), p. 134](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=134) | [nonperiodic/four.tex](nonperiodic/four.tex), 88 | 7857 | `np:two-tops`
[Corollary 33.3, p. 136](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=136) | [nonperiodic/four.tex](nonperiodic/four.tex), 199 | 7968 | `np:four`

<a id="np-trace-section"></a>

### 34. Modules over the quotient by the trace of the chosen tubes

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 34, p. 137](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=137) | [nonperiodic/trace.tex](nonperiodic/trace.tex), 1 | 8017 | `np:trace-section`
[Lemma 34.1, p. 137](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=137) | [nonperiodic/trace.tex](nonperiodic/trace.tex), 16 | 8032 | `np:trace-quotient`
[(34.1), p. 137](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=137) | [nonperiodic/trace.tex](nonperiodic/trace.tex), 24 | 8040 | `np:trace-formulas`
[(34.2), p. 138](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=138) | [nonperiodic/trace.tex](nonperiodic/trace.tex), 64 | 8080 | `np:trace-hom`
[(34.3), p. 138](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=138) | [nonperiodic/trace.tex](nonperiodic/trace.tex), 72 | 8088 | `np:exact-projectives`
[Lemma 34.2, p. 138](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=138) | [nonperiodic/trace.tex](nonperiodic/trace.tex), 90 | 8106 | `np:two-visible`
[(34.4), p. 139](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=139) | [nonperiodic/trace.tex](nonperiodic/trace.tex), 123 | 8139 | `np:mixed-hom-bound`
[Lemma 34.3, p. 139](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=139) | [nonperiodic/trace.tex](nonperiodic/trace.tex), 158 | 8174 | `np:socle-list`
[(34.5), p. 140](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=140) | [nonperiodic/trace.tex](nonperiodic/trace.tex), 202 | 8218 | `np:cokernels`
[(34.6), p. 140](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=140) | [nonperiodic/trace.tex](nonperiodic/trace.tex), 212 | 8228 | `np:cokernel-epsilon`
[Lemma 34.4, p. 140](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=140) | [nonperiodic/trace.tex](nonperiodic/trace.tex), 227 | 8243 | `np:partners`
[(34.7), p. 140](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=140) | [nonperiodic/trace.tex](nonperiodic/trace.tex), 229 | 8245 | `np:partner-count`

<a id="np-socles-section"></a>

### 35. Counting the factors supported on the orthogonal vertices

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 35, p. 141](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=141) | [nonperiodic/socles.tex](nonperiodic/socles.tex), 1 | 8275 | `np:socles-section`
[Proposition 35.1, p. 141](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=141) | [nonperiodic/socles.tex](nonperiodic/socles.tex), 14 | 8288 | `np:top-socle`
[(35.1), p. 141](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=141) | [nonperiodic/socles.tex](nonperiodic/socles.tex), 17 | 8291 | `np:matched-modules`
[(35.2), p. 141](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=141) | [nonperiodic/socles.tex](nonperiodic/socles.tex), 24 | 8298 | `np:no-outgoing`
[Lemma 35.2, p. 143](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=143) | [nonperiodic/socles.tex](nonperiodic/socles.tex), 120 | 8394 | `np:syzygy-pairs`
[(35.3), p. 143](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=143) | [nonperiodic/socles.tex](nonperiodic/socles.tex), 125 | 8399 | `np:syzygy-count`
[Proposition 35.3, p. 143](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=143) | [nonperiodic/socles.tex](nonperiodic/socles.tex), 168 | 8442 | `np:actual-weight`
[(35.4), p. 143](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=143) | [nonperiodic/socles.tex](nonperiodic/socles.tex), 178 | 8452 | `np:weight`
[(35.5), p. 144](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=144) | [nonperiodic/socles.tex](nonperiodic/socles.tex), 201 | 8475 | `np:x-count`

<a id="np-arcs-section"></a>

### 36. The order of rank one summands at a completion point

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 36, p. 144](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=144) | [nonperiodic/arcs.tex](nonperiodic/arcs.tex), 1 | 8508 | `np:arcs-section`
[Lemma 36.1, p. 145](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=145) | [nonperiodic/arcs.tex](nonperiodic/arcs.tex), 43 | 8550 | `np:arc-cokernels`
[(36.1), p. 145](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=145) | [nonperiodic/arcs.tex](nonperiodic/arcs.tex), 46 | 8553 | `np:arc-formulas`
[(36.2), p. 145](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=145) | [nonperiodic/arcs.tex](nonperiodic/arcs.tex), 53 | 8560 | `np:arc-quotient`
[Lemma 36.2, p. 146](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=146) | [nonperiodic/arcs.tex](nonperiodic/arcs.tex), 91 | 8598 | `np:disjoint-arcs`
[(36.3), p. 146](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=146) | [nonperiodic/arcs.tex](nonperiodic/arcs.tex), 105 | 8612 | `np:excluded-shifts`
[Lemma 36.3, p. 146](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=146) | [nonperiodic/arcs.tex](nonperiodic/arcs.tex), 130 | 8637 | `np:insert`
[Proposition 36.4, p. 147](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=147) | [nonperiodic/arcs.tex](nonperiodic/arcs.tex), 177 | 8684 | `np:saturation`

<a id="np-groups-section"></a>

### 37. The full orbits which meet the set of restrictions

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 37, p. 148](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=148) | [nonperiodic/groups.tex](nonperiodic/groups.tex), 1 | 8734 | `np:groups-section`
[Proposition 37.1, p. 148](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=148) | [nonperiodic/groups.tex](nonperiodic/groups.tex), 13 | 8746 | `np:groups`
[Definition 37.2, p. 149](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=149) | [nonperiodic/groups.tex](nonperiodic/groups.tex), 86 | 8819 | `np:detecting`
[Proposition 37.3, p. 149](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=149) | [nonperiodic/groups.tex](nonperiodic/groups.tex), 105 | 8838 | `np:detecting-first`
[(37.1), p. 150](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=150) | [nonperiodic/groups.tex](nonperiodic/groups.tex), 128 | 8861 | `np:detecting-sequence`

<a id="np-translation-section"></a>

### 38. A relative translation on a quotient of the restriction category

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 38, p. 150](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=150) | [nonperiodic/translation.tex](nonperiodic/translation.tex), 1 | 8880 | `np:translation-section`
[Proposition 38.1, p. 151](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=151) | [nonperiodic/translation.tex](nonperiodic/translation.tex), 29 | 8908 | `np:relative-translation`
[(38.1), p. 151](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=151) | [nonperiodic/translation.tex](nonperiodic/translation.tex), 31 | 8910 | `np:representability`
[(38.2), p. 151](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=151) | [nonperiodic/translation.tex](nonperiodic/translation.tex), 58 | 8937 | `np:approx-column`
[(38.3), p. 151](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=151) | [nonperiodic/translation.tex](nonperiodic/translation.tex), 74 | 8953 | `np:approx-iso`
[(38.4), p. 152](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=152) | [nonperiodic/translation.tex](nonperiodic/translation.tex), 94 | 8973 | `np:eta-natural`
[Lemma 38.2, p. 152](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=152) | [nonperiodic/translation.tex](nonperiodic/translation.tex), 115 | 8994 | `np:relative-errors`
[(38.5), p. 152](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=152) | [nonperiodic/translation.tex](nonperiodic/translation.tex), 118 | 8997 | `np:relative-index`
[Proposition 38.3, p. 153](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=153) | [nonperiodic/translation.tex](nonperiodic/translation.tex), 154 | 9033 | `np:balance`
[(38.6), p. 153](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=153) | [nonperiodic/translation.tex](nonperiodic/translation.tex), 158 | 9037 | `np:group-balance`

<a id="np-segments-section"></a>

### 39. The rank one objects orthogonal to a detecting family

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 39, p. 153](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=153) | [nonperiodic/segments.tex](nonperiodic/segments.tex), 1 | 9085 | `np:segments-section`
[Lemma 39.1, p. 154](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=154) | [nonperiodic/segments.tex](nonperiodic/segments.tex), 12 | 9096 | `np:segment-order`
[(39.1), p. 154](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=154) | [nonperiodic/segments.tex](nonperiodic/segments.tex), 42 | 9126 | `np:segments-lattice`
[Lemma 39.2, p. 154](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=154) | [nonperiodic/segments.tex](nonperiodic/segments.tex), 57 | 9141 | `np:segment-permutation`
[Proposition 39.3, p. 155](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=155) | [nonperiodic/segments.tex](nonperiodic/segments.tex), 97 | 9181 | `np:first-outside`
[Proposition 39.4, p. 156](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=156) | [nonperiodic/segments.tex](nonperiodic/segments.tex), 134 | 9218 | `np:concrete`
[(39.2), p. 156](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=156) | [nonperiodic/segments.tex](nonperiodic/segments.tex), 141 | 9225 | `np:inside-outside`
[(39.3), p. 156](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=156) | [nonperiodic/segments.tex](nonperiodic/segments.tex), 146 | 9230 | `np:concrete-count`
[Corollary 39.5, p. 157](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=157) | [nonperiodic/segments.tex](nonperiodic/segments.tex), 199 | 9283 | `np:no-orthogonal-simples`

<a id="np-change-section"></a>

### 40. Changing the family of restriction summands

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 40, p. 157](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=157) | [nonperiodic/change.tex](nonperiodic/change.tex), 1 | 9299 | `np:change-section`
[Lemma 40.1, p. 157](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=157) | [nonperiodic/change.tex](nonperiodic/change.tex), 8 | 9306 | `np:change-approx`
[(40.1), p. 157](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=157) | [nonperiodic/change.tex](nonperiodic/change.tex), 11 | 9309 | `np:change-sequence`
[(40.2), p. 158](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=158) | [nonperiodic/change.tex](nonperiodic/change.tex), 50 | 9348 | `np:change-def`
[Proposition 40.2, p. 158](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=158) | [nonperiodic/change.tex](nonperiodic/change.tex), 61 | 9359 | `np:change`
[(40.3), p. 158](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=158) | [nonperiodic/change.tex](nonperiodic/change.tex), 64 | 9362 | `np:change-e`
[(40.4), p. 158](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=158) | [nonperiodic/change.tex](nonperiodic/change.tex), 68 | 9366 | `np:phi-split`
[(40.5), p. 158](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=158) | [nonperiodic/change.tex](nonperiodic/change.tex), 73 | 9371 | `np:change-index`
[(40.6), p. 158](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=158) | [nonperiodic/change.tex](nonperiodic/change.tex), 77 | 9375 | `np:change-form`
[(40.7), p. 158](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=158) | [nonperiodic/change.tex](nonperiodic/change.tex), 84 | 9382 | `np:orthogonal-form`
[(40.8), p. 159](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=159) | [nonperiodic/change.tex](nonperiodic/change.tex), 114 | 9412 | `np:split-image`
[(40.9), p. 159](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=159) | [nonperiodic/change.tex](nonperiodic/change.tex), 126 | 9424 | `np:ann-image`
[(40.10), p. 159](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=159) | [nonperiodic/change.tex](nonperiodic/change.tex), 143 | 9441 | `np:first-variable`
[(40.11), p. 160](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=160) | [nonperiodic/change.tex](nonperiodic/change.tex), 176 | 9474 | `np:second-variable`
[Corollary 40.3, p. 160](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=160) | [nonperiodic/change.tex](nonperiodic/change.tex), 209 | 9507 | `np:inside-coordinate`
[(40.12), p. 160](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=160) | [nonperiodic/change.tex](nonperiodic/change.tex), 211 | 9509 | `np:projection-coordinate`

<a id="np-extrema-section"></a>

### 41. The two extrema and the nonperiodic count

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 41, p. 160](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=160) | [nonperiodic/extrema.tex](nonperiodic/extrema.tex), 1 | 9528 | `np:extrema-section`
[Theorem 41.1, p. 161](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=161) | [nonperiodic/extrema.tex](nonperiodic/extrema.tex), 8 | 9535 | `np:count`
[(41.1), p. 161](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=161) | [nonperiodic/extrema.tex](nonperiodic/extrema.tex), 16 | 9543 | `np:final-count`
[Lemma 41.2, p. 161](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=161) | [nonperiodic/extrema.tex](nonperiodic/extrema.tex), 37 | 9564 | `np:first-maximum`
[Lemma 41.3, p. 162](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=162) | [nonperiodic/extrema.tex](nonperiodic/extrema.tex), 66 | 9593 | `np:rank-two`
[Lemma 41.4, p. 162](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=162) | [nonperiodic/extrema.tex](nonperiodic/extrema.tex), 90 | 9617 | `np:outside-projection`
[(41.2), p. 162](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=162) | [nonperiodic/extrema.tex](nonperiodic/extrema.tex), 100 | 9627 | `np:two-lattices`
[(41.3), p. 162](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=162) | [nonperiodic/extrema.tex](nonperiodic/extrema.tex), 109 | 9636 | `np:same-row`
[Lemma 41.5, p. 163](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=163) | [nonperiodic/extrema.tex](nonperiodic/extrema.tex), 128 | 9655 | `np:second-minimum`
[(41.4), p. 163](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=163) | [nonperiodic/extrema.tex](nonperiodic/extrema.tex), 138 | 9665 | `np:outside-units`
[Proof of Theorem 41.1, p. 163](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=163) | [nonperiodic/extrema.tex](nonperiodic/extrema.tex), 172 | 9699 | `proof:np:count`
[Proof of Theorem 27.1, p. 164](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=164) | [nonperiodic/extrema.tex](nonperiodic/extrema.tex), 181 | 9708 | `proof:np:comparison`

<a id="part-6"></a>

## Part VI · Periodic objects and rigid orbits

<a id="per-simple-section"></a>

### 42. The periods of the simple modules

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 42, p. 165](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=165) | [periodic/simples.tex](periodic/simples.tex), 1 | 9732 | `per:simple-section`
[Theorem 42.1, p. 165](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=165) | [periodic/simples.tex](periodic/simples.tex), 12 | 9743 | `per:periodic-simples`
[Lemma 42.2, p. 165](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=165) | [periodic/simples.tex](periodic/simples.tex), 22 | 9753 | `per:directions`
[(42.1), p. 166](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=166) | [periodic/simples.tex](periodic/simples.tex), 79 | 9810 | `per:alpha`
[(42.2), p. 166](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=166) | [periodic/simples.tex](periodic/simples.tex), 84 | 9815 | `per:simple-alpha`
[Proposition 42.3, p. 166](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=166) | [periodic/simples.tex](periodic/simples.tex), 98 | 9829 | `per:visible-period`
[(42.3), p. 167](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=167) | [periodic/simples.tex](periodic/simples.tex), 160 | 9891 | `per:local-H`
[(42.4), p. 168](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=168) | [periodic/simples.tex](periodic/simples.tex), 208 | 9939 | `per:remaining-scalars`
[(42.5), p. 168](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=168) | [periodic/simples.tex](periodic/simples.tex), 217 | 9948 | `per:scalar-lattice`
[Proof of Theorem 42.1, p. 169](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=169) | [periodic/simples.tex](periodic/simples.tex), 264 | 9995 | `proof:per:periodic-simples`
[Lemma 42.4, p. 169](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=169) | [periodic/simples.tex](periodic/simples.tex), 288 | 10019 | `per:smaller`

<a id="per-rigid-section"></a>

### 43. Rigid orbits and evaluation triangles

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 43, p. 170](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=170) | [periodic/twists.tex](periodic/twists.tex), 1 | 10050 | `per:rigid-section`
[(43.1), p. 170](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=170) | [periodic/twists.tex](periodic/twists.tex), 8 | 10057 | `per:rigidity`
[Theorem 43.1, p. 170](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=170) | [periodic/twists.tex](periodic/twists.tex), 15 | 10064 | `per:rigid-count`
[Proposition 43.2, p. 171](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=171) | [periodic/twists.tex](periodic/twists.tex), 33 | 10082 | `per:twist`
[(43.2), p. 171](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=171) | [periodic/twists.tex](periodic/twists.tex), 36 | 10085 | `per:internal-H`
[(43.3), p. 171](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=171) | [periodic/twists.tex](periodic/twists.tex), 41 | 10090 | `per:evaluation`
[(43.4), p. 172](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=172) | [periodic/twists.tex](periodic/twists.tex), 133 | 10182 | `per:twist-source`
[Corollary 43.3, p. 173](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=173) | [periodic/twists.tex](periodic/twists.tex), 183 | 10232 | `per:twist-pair`
[Lemma 43.4, p. 173](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=173) | [periodic/graph.tex](periodic/graph.tex), 9 | 10258 | `per:four`
[(43.5), p. 174](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=174) | [periodic/graph.tex](periodic/graph.tex), 42 | 10291 | `per:edge-condition`
[Lemma 43.5, p. 174](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=174) | [periodic/graph.tex](periodic/graph.tex), 52 | 10301 | `per:align`
[(43.6), p. 174](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=174) | [periodic/graph.tex](periodic/graph.tex), 70 | 10319 | `per:d`
[(43.7), p. 174](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=174) | [periodic/graph.tex](periodic/graph.tex), 76 | 10325 | `per:total-rank`
[Proposition 43.6, p. 175](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=175) | [periodic/graph.tex](periodic/graph.tex), 91 | 10340 | `per:delete`
[(43.8), p. 175](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=175) | [periodic/graph.tex](periodic/graph.tex), 95 | 10344 | `per:corner-equivalence`
[(43.9), p. 175](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=175) | [periodic/graph.tex](periodic/graph.tex), 99 | 10348 | `per:corner-values`
[Corollary 43.7, p. 176](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=176) | [periodic/graph.tex](periodic/graph.tex), 185 | 10434 | `per:common`

<a id="per-corner-section"></a>

### 44. The directions after deleting a rigid orbit

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 44, p. 176](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=176) | [periodic/corner.tex](periodic/corner.tex), 1 | 10446 | `per:corner-section`
[Lemma 44.1, p. 176](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=176) | [periodic/corner.tex](periodic/corner.tex), 14 | 10459 | `per:exceptional`
[(44.1), p. 176](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=176) | [periodic/corner.tex](periodic/corner.tex), 16 | 10461 | `per:chi-K`
[Lemma 44.2, p. 177](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=177) | [periodic/corner.tex](periodic/corner.tex), 70 | 10515 | `per:other-tubes`
[Proposition 44.3, p. 178](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=178) | [periodic/corner.tex](periodic/corner.tex), 103 | 10548 | `per:direction-comparison`
[(44.2), p. 178](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=178) | [periodic/corner.tex](periodic/corner.tex), 127 | 10572 | `per:chi-R`
[Lemma 44.4, p. 179](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=179) | [periodic/corner.tex](periodic/corner.tex), 158 | 10603 | `per:restriction-comparison`
[Lemma 44.5, p. 180](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=180) | [periodic/corner.tex](periodic/corner.tex), 199 | 10644 | `per:unit-existence`
[Proposition 44.6, p. 181](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=181) | [periodic/corner.tex](periodic/corner.tex), 247 | 10692 | `per:corner-count`
[(44.3), p. 181](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=181) | [periodic/corner.tex](periodic/corner.tex), 250 | 10695 | `per:count-formula`

<a id="per-neighbours-section"></a>

### 45. Components containing an edge

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 45, p. 182](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=182) | [periodic/neighbours.tex](periodic/neighbours.tex), 1 | 10748 | `per:neighbours-section`
[Lemma 45.1, p. 182](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=182) | [periodic/neighbours.tex](periodic/neighbours.tex), 17 | 10764 | `per:other-vertex`
[(45.1), p. 182](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=182) | [periodic/neighbours.tex](periodic/neighbours.tex), 50 | 10797 | `per:eligible`
[Lemma 45.2, p. 182](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=182) | [periodic/neighbours.tex](periodic/neighbours.tex), 55 | 10802 | `per:unit-neighbor`
[(45.2), p. 183](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=183) | [periodic/neighbours.tex](periodic/neighbours.tex), 71 | 10818 | `per:three`
[(45.3), p. 183](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=183) | [periodic/neighbours.tex](periodic/neighbours.tex), 96 | 10843 | `per:cyclic-order`
[(45.4), p. 183](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=183) | [periodic/neighbours.tex](periodic/neighbours.tex), 109 | 10856 | `per:change`
[(45.5), p. 184](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=184) | [periodic/neighbours.tex](periodic/neighbours.tex), 119 | 10866 | `per:change-unit`
[Lemma 45.3, p. 184](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=184) | [periodic/neighbours.tex](periodic/neighbours.tex), 125 | 10872 | `per:move-unit`
[Proposition 45.4, p. 184](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=184) | [periodic/neighbours.tex](periodic/neighbours.tex), 140 | 10887 | `per:separate`
[(45.6), p. 184](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=184) | [periodic/neighbours.tex](periodic/neighbours.tex), 181 | 10928 | `per:descent`
[(45.7), p. 185](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=185) | [periodic/neighbours.tex](periodic/neighbours.tex), 211 | 10958 | `per:unused`
[Lemma 45.5, p. 186](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=186) | [periodic/neighbours.tex](periodic/neighbours.tex), 254 | 11001 | `per:two-occurrences`
[(45.8), p. 186](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=186) | [periodic/neighbours.tex](periodic/neighbours.tex), 284 | 11031 | `per:saturated`
[Lemma 45.6, p. 187](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=187) | [periodic/neighbours.tex](periodic/neighbours.tex), 350 | 11097 | `per:detect-orbit`
[Proposition 45.7, p. 188](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=188) | [periodic/neighbours.tex](periodic/neighbours.tex), 382 | 11129 | `per:detect`
[Corollary 45.8, p. 188](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=188) | [periodic/neighbours.tex](periodic/neighbours.tex), 424 | 11171 | `per:unique`
[Proposition 45.9, p. 188](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=188) | [periodic/neighbours.tex](periodic/neighbours.tex), 436 | 11183 | `per:odd`

<a id="per-ordinary-section"></a>

### 46. Simple modules relative to a rigid orbit

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 46, p. 189](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=189) | [periodic/ordinary.tex](periodic/ordinary.tex), 1 | 11224 | `per:ordinary-section`
[Lemma 46.1, p. 189](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=189) | [periodic/ordinary.tex](periodic/ordinary.tex), 12 | 11235 | `per:arrow-bound`
[Proposition 46.2, p. 190](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=190) | [periodic/ordinary.tex](periodic/ordinary.tex), 64 | 11287 | `per:simple-count`
[(46.1), p. 190](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=190) | [periodic/ordinary.tex](periodic/ordinary.tex), 76 | 11299 | `per:ordinary-count`
[Lemma 46.3, p. 191](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=191) | [periodic/ordinary.tex](periodic/ordinary.tex), 136 | 11359 | `per:internal-only`
[Corollary 46.4, p. 192](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=192) | [periodic/ordinary.tex](periodic/ordinary.tex), 164 | 11387 | `per:long-isolated`

<a id="per-vectors-section"></a>

### 47. The integral form for another system of simple modules

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 47, p. 192](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=192) | [periodic/vectors.tex](periodic/vectors.tex), 1 | 11411 | `per:vectors-section`
[(47.1), p. 192](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=192) | [periodic/vectors.tex](periodic/vectors.tex), 18 | 11428 | `per:phi-split`
[(47.2), p. 193](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=193) | [periodic/vectors.tex](periodic/vectors.tex), 45 | 11455 | `per:mouth-vector`
[Lemma 47.1, p. 193](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=193) | [periodic/vectors.tex](periodic/vectors.tex), 54 | 11464 | `per:changed-form`
[(47.3), p. 193](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=193) | [periodic/vectors.tex](periodic/vectors.tex), 56 | 11466 | `per:changed-H`
[(47.4), p. 193](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=193) | [periodic/vectors.tex](periodic/vectors.tex), 66 | 11476 | `per:representable-rank`
[(47.5), p. 194](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=194) | [periodic/vectors.tex](periodic/vectors.tex), 106 | 11516 | `per:changed-diagonal`
[Proposition 47.2, p. 194](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=194) | [periodic/vectors.tex](periodic/vectors.tex), 114 | 11524 | `per:acyclic`
[(47.6), p. 195](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=195) | [periodic/vectors.tex](periodic/vectors.tex), 187 | 11597 | `per:outside-arrow`
[(47.7), p. 195](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=195) | [periodic/vectors.tex](periodic/vectors.tex), 204 | 11614 | `per:matrix-fiber`
[Proposition 47.3, p. 196](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=196) | [periodic/vectors.tex](periodic/vectors.tex), 268 | 11678 | `per:outside-multiplicity`
[(47.8), p. 196](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=196) | [periodic/vectors.tex](periodic/vectors.tex), 271 | 11681 | `per:outside-positions`
[(47.9), p. 197](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=197) | [periodic/vectors.tex](periodic/vectors.tex), 322 | 11732 | `per:two-lists`
[Lemma 47.4, p. 198](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=198) | [periodic/vectors.tex](periodic/vectors.tex), 348 | 11758 | `per:mouth-bound`
[(47.10), p. 198](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=198) | [periodic/vectors.tex](periodic/vectors.tex), 392 | 11802 | `per:parity`

<a id="per-periods-section"></a>

### 48. Periods of the coordinates

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 48, p. 198](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=198) | [periodic/periods.tex](periodic/periods.tex), 1 | 11813 | `per:periods-section`
[Lemma 48.1, p. 199](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=199) | [periodic/periods.tex](periodic/periods.tex), 12 | 11824 | `per:no-free`
[(48.1), p. 199](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=199) | [periodic/periods.tex](periodic/periods.tex), 20 | 11832 | `per:no-free-count`
[Lemma 48.2, p. 199](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=199) | [periodic/periods.tex](periodic/periods.tex), 55 | 11867 | `per:three-units`
[Proposition 48.3, p. 200](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=200) | [periodic/periods.tex](periodic/periods.tex), 96 | 11908 | `per:common-period`
[Proposition 48.4, p. 201](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=201) | [periodic/periods.tex](periodic/periods.tex), 176 | 11988 | `per:lengths`
[Corollary 48.5, p. 202](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=202) | [periodic/periods.tex](periodic/periods.tex), 222 | 12034 | `per:edge-positive`
[(48.2), p. 202](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=202) | [periodic/periods.tex](periodic/periods.tex), 231 | 12043 | `per:w`

<a id="per-edges-section"></a>

### 49. An edge gives a rigid orbit of simple modules with a neighbor

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 49, p. 202](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=202) | [periodic/edges.tex](periodic/edges.tex), 1 | 12056 | `per:edges-section`
[Lemma 49.1, p. 202](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=202) | [periodic/edges.tex](periodic/edges.tex), 14 | 12069 | `per:assigned`
[Proposition 49.2, p. 203](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=203) | [periodic/edges.tex](periodic/edges.tex), 45 | 12100 | `per:edge-realization`
[(49.1), p. 203](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=203) | [periodic/edges.tex](periodic/edges.tex), 55 | 12110 | `per:three-positive`

<a id="per-nofree-section"></a>

### 50. Comparison in the absence of free summands

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 50, p. 205](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=205) | [periodic/nofree.tex](periodic/nofree.tex), 1 | 12206 | `per:nofree-section`
[Lemma 50.1, p. 205](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=205) | [periodic/nofree.tex](periodic/nofree.tex), 18 | 12223 | `per:folded-four`
[(50.1), p. 205](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=205) | [periodic/nofree.tex](periodic/nofree.tex), 22 | 12227 | `per:L`
[(50.2), p. 206](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=206) | [periodic/nofree.tex](periodic/nofree.tex), 53 | 12258 | `per:orbit-substitution`
[(50.3), p. 206](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=206) | [periodic/nofree.tex](periodic/nofree.tex), 60 | 12265 | `per:substitution`
[Lemma 50.2, p. 206](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=206) | [periodic/nofree.tex](periodic/nofree.tex), 94 | 12299 | `per:even-rank`
[Proposition 50.3, p. 206](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=206) | [periodic/nofree.tex](periodic/nofree.tex), 115 | 12320 | `per:free-comparison`
[(50.4), p. 207](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=207) | [periodic/nofree.tex](periodic/nofree.tex), 124 | 12329 | `per:comparison-count`
[(50.5), p. 207](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=207) | [periodic/nofree.tex](periodic/nofree.tex), 144 | 12349 | `per:directions-arrows`

<a id="per-signs-section"></a>

### 51. The signs of the cycles when the graph has no edges

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 51, p. 208](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=208) | [periodic/signs.tex](periodic/signs.tex), 1 | 12443 | `per:signs-section`
[(51.1), p. 209](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=209) | [periodic/signs.tex](periodic/signs.tex), 9 | 12451 | `per:signed-count`
[Lemma 51.1, p. 209](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=209) | [periodic/signs.tex](periodic/signs.tex), 24 | 12466 | `per:cycle-unit`
[Proposition 51.2, p. 210](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=210) | [periodic/signs.tex](periodic/signs.tex), 73 | 12515 | `per:positive-count`
[Proposition 51.3, p. 210](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=210) | [periodic/signs.tex](periodic/signs.tex), 111 | 12553 | `per:odd-maximal`

<a id="per-negative-section"></a>

### 52. Counting negative cycles

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 52, p. 211](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=211) | [periodic/negative.tex](periodic/negative.tex), 1 | 12621 | `per:negative-section`
[(52.1), p. 211](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=211) | [periodic/negative.tex](periodic/negative.tex), 9 | 12629 | `per:two-maps`
[Lemma 52.1, p. 212](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=212) | [periodic/negative.tex](periodic/negative.tex), 25 | 12645 | `per:two-coordinates`
[(52.2), p. 212](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=212) | [periodic/negative.tex](periodic/negative.tex), 32 | 12652 | `per:representatives`
[Lemma 52.2, p. 212](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=212) | [periodic/negative.tex](periodic/negative.tex), 67 | 12687 | `per:negative-bound`
[Lemma 52.3, p. 213](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=213) | [periodic/negative.tex](periodic/negative.tex), 94 | 12714 | `per:normalize`
[(52.3), p. 213](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=213) | [periodic/negative.tex](periodic/negative.tex), 97 | 12717 | `per:zero-one`
[(52.4), p. 213](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=213) | [periodic/negative.tex](periodic/negative.tex), 138 | 12758 | `per:unit-two`
[Proposition 52.4, p. 213](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=213) | [periodic/negative.tex](periodic/negative.tex), 146 | 12766 | `per:negative-count`

<a id="per-outside-section"></a>

### 53. The outside positions when a negative cycle occurs

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 53, p. 214](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=214) | [periodic/outside.tex](periodic/outside.tex), 1 | 12805 | `per:outside-section`
[Lemma 53.1, p. 214](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=214) | [periodic/outside.tex](periodic/outside.tex), 7 | 12811 | `per:bricks`
[(53.1), p. 214](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=214) | [periodic/outside.tex](periodic/outside.tex), 12 | 12816 | `per:brick-self`
[(53.2), p. 214](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=214) | [periodic/outside.tex](periodic/outside.tex), 17 | 12821 | `per:brick-other`
[(53.3), p. 214](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=214) | [periodic/outside.tex](periodic/outside.tex), 23 | 12827 | `per:brick-odd`
[(53.4), p. 215](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=215) | [periodic/outside.tex](periodic/outside.tex), 46 | 12850 | `per:brick-orbit`
[Proposition 53.2, p. 215](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=215) | [periodic/outside.tex](periodic/outside.tex), 82 | 12886 | `per:outside-count`
[(53.5), p. 215](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=215) | [periodic/outside.tex](periodic/outside.tex), 94 | 12898 | `per:zero-two`

<a id="per-comparison-section"></a>

### 54. Completing the comparison for rigid orbits

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 54, p. 216](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=216) | [periodic/comparison.tex](periodic/comparison.tex), 1 | 12947 | `per:comparison-section`
[Proposition 54.1, p. 216](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=216) | [periodic/comparison.tex](periodic/comparison.tex), 6 | 12952 | `per:positive-only`
[(54.1), p. 217](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=217) | [periodic/comparison.tex](periodic/comparison.tex), 52 | 12998 | `per:mixed-V`
[Lemma 54.2, p. 217](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=217) | [periodic/comparison.tex](periodic/comparison.tex), 56 | 13002 | `per:mixed-short`
[(54.2), p. 217](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=217) | [periodic/comparison.tex](periodic/comparison.tex), 60 | 13006 | `per:mixed-U`
[Lemma 54.3, p. 218](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=218) | [periodic/comparison.tex](periodic/comparison.tex), 97 | 13043 | `per:mixed-outer`
[Lemma 54.4, p. 218](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=218) | [periodic/comparison.tex](periodic/comparison.tex), 140 | 13086 | `per:mixed-negative`
[(54.3), p. 219](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=219) | [periodic/comparison.tex](periodic/comparison.tex), 186 | 13132 | `per:spacing`
[Proof of Theorem 43.1, p. 219](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=219) | [periodic/comparison.tex](periodic/comparison.tex), 199 | 13145 | `proof:per:rigid-count`

<a id="part-7"></a>

## Part VII · Internal arrows and the multiplication on projectives

<a id="int-arrows"></a>

### 55. Nakayama orbits with internal arrows

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 55, p. 220](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=220) | [internal/arrows.tex](internal/arrows.tex), 1 | 13164 | `int:arrows`
[Lemma 55.1, p. 220](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=220) | [internal/arrows.tex](internal/arrows.tex), 40 | 13203 | `int:three`
[(55.1), p. 220](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=220) | [internal/arrows.tex](internal/arrows.tex), 42 | 13205 | `int:eq-three`
[(55.2), p. 220](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=220) | [internal/arrows.tex](internal/arrows.tex), 47 | 13210 | `int:eq-products`
[Lemma 55.2, p. 221](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=221) | [internal/arrows.tex](internal/arrows.tex), 102 | 13265 | `int:layers`
[Lemma 55.3, p. 222](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=222) | [internal/arrows.tex](internal/arrows.tex), 131 | 13294 | `int:two-in-out`
[Lemma 55.4, p. 222](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=222) | [internal/arrows.tex](internal/arrows.tex), 160 | 13323 | `int:finite-rank`
[Lemma 55.5, p. 223](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=223) | [internal/arrows.tex](internal/arrows.tex), 184 | 13347 | `int:quadratic`
[(55.3), p. 223](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=223) | [internal/arrows.tex](internal/arrows.tex), 187 | 13350 | `int:eq-reverse`
[Lemma 55.6, p. 223](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=223) | [internal/arrows.tex](internal/arrows.tex), 219 | 13382 | `int:generator`

<a id="int-lengths"></a>

### 56. The multiplication on the radical layers

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 56, p. 224](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=224) | [internal/lengths.tex](internal/lengths.tex), 1 | 13421 | `int:lengths`
[(56.1), p. 224](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=224) | [internal/lengths.tex](internal/lengths.tex), 17 | 13437 | `int:eq-kill`
[(56.2), p. 224](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=224) | [internal/lengths.tex](internal/lengths.tex), 26 | 13446 | `int:eq-kernel`
[(56.3), p. 224](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=224) | [internal/lengths.tex](internal/lengths.tex), 36 | 13456 | `int:eq-kernel-prod`
[Lemma 56.1, p. 224](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=224) | [internal/lengths.tex](internal/lengths.tex), 48 | 13468 | `int:chains`
[(56.4), p. 224](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=224) | [internal/lengths.tex](internal/lengths.tex), 65 | 13485 | `int:eq-rad-pair`
[Lemma 56.2, p. 225](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=225) | [internal/lengths.tex](internal/lengths.tex), 78 | 13498 | `int:short-pair`
[(56.5), p. 225](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=225) | [internal/lengths.tex](internal/lengths.tex), 82 | 13502 | `int:eq-short-pair`
[Lemma 56.3, p. 225](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=225) | [internal/lengths.tex](internal/lengths.tex), 120 | 13540 | `int:socle-change`
[Corollary 56.4, p. 226](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=226) | [internal/lengths.tex](internal/lengths.tex), 145 | 13565 | `int:all-short`
[(56.6), p. 226](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=226) | [internal/lengths.tex](internal/lengths.tex), 191 | 13611 | `int:eq-idempotents`
[(56.7), p. 226](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=226) | [internal/lengths.tex](internal/lengths.tex), 197 | 13617 | `int:eq-twisted`
[Proposition 56.5, p. 226](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=226) | [internal/lengths.tex](internal/lengths.tex), 205 | 13625 | `int:long-types`
[Lemma 56.6, p. 227](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=227) | [internal/lengths.tex](internal/lengths.tex), 262 | 13682 | `int:long-words`
[(56.8), p. 227](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=227) | [internal/lengths.tex](internal/lengths.tex), 270 | 13690 | `int:eq-long`
[Proposition 56.7, p. 228](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=228) | [internal/cycles.tex](internal/cycles.tex), 3 | 13729 | `int:square-zero`
[(56.9), p. 229](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=229) | [internal/cycles.tex](internal/cycles.tex), 39 | 13765 | `int:eq-z`
[(56.10), p. 229](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=229) | [internal/cycles.tex](internal/cycles.tex), 59 | 13785 | `int:eq-k`

<a id="int-matrix"></a>

### 57. The case of matrix factors

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 57, p. 230](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=230) | [internal/matrix.tex](internal/matrix.tex), 1 | 13856 | `int:matrix`
[Lemma 57.1, p. 230](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=230) | [internal/matrix.tex](internal/matrix.tex), 18 | 13873 | `int:matrix-basis`
[Proposition 57.2, p. 231](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=231) | [internal/matrix.tex](internal/matrix.tex), 54 | 13909 | `int:matrix-form`
[(57.1), p. 231](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=231) | [internal/matrix.tex](internal/matrix.tex), 63 | 13918 | `int:eq-matrix`
[(57.2), p. 231](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=231) | [internal/matrix.tex](internal/matrix.tex), 64 | 13919 | `int:eq-sign`
[(57.3), p. 231](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=231) | [internal/matrix.tex](internal/matrix.tex), 86 | 13941 | `int:eq-matrix-change`
[(57.4), p. 231](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=231) | [internal/matrix.tex](internal/matrix.tex), 99 | 13954 | `int:eq-matrix-difference`
[Lemma 57.3, p. 232](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=232) | [internal/matrix.tex](internal/matrix.tex), 143 | 13998 | `int:matrix-upper`
[Lemma 57.4, p. 233](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=233) | [internal/matrix.tex](internal/matrix.tex), 188 | 14043 | `int:divisibility`
[(57.5), p. 233](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=233) | [internal/matrix.tex](internal/matrix.tex), 211 | 14066 | `int:eq-cut`
[Subsection 57.3, p. 233](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=233) | [internal/chains.tex](internal/chains.tex), 1 | 14076 | `int:matrix-hearts`
[Proposition 57.5, p. 233](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=233) | [internal/chains.tex](internal/chains.tex), 8 | 14083 | `int:matrix-chains`
[Lemma 57.6, p. 234](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=234) | [internal/chains.tex](internal/chains.tex), 41 | 14116 | `int:reconstruct`
[(57.6), p. 234](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=234) | [internal/chains.tex](internal/chains.tex), 65 | 14140 | `int:eq-boundary`
[(57.7), p. 234](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=234) | [internal/chains.tex](internal/chains.tex), 96 | 14171 | `int:eq-chosen`
[Lemma 57.7, p. 235](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=235) | [internal/chains.tex](internal/chains.tex), 105 | 14180 | `int:projection`
[(57.8), p. 235](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=235) | [internal/chains.tex](internal/chains.tex), 117 | 14192 | `int:eq-chi`
[(57.9), p. 235](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=235) | [internal/chains.tex](internal/chains.tex), 131 | 14206 | `int:eq-projection`
[Proof of Proposition 57.5, p. 235](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=235) | [internal/chains.tex](internal/chains.tex), 151 | 14226 | `proof:int:matrix-chains`
[(57.10), p. 235](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=235) | [internal/chains.tex](internal/chains.tex), 170 | 14245 | `int:eq-adjusted`
[(57.11), p. 236](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=236) | [internal/chains.tex](internal/chains.tex), 213 | 14288 | `int:eq-end-index`
[Corollary 57.8, p. 236](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=236) | [internal/chains.tex](internal/chains.tex), 231 | 14306 | `int:matrix-periods`

<a id="int-straight"></a>

### 58. Paths obtained by following a permutation of the arrows

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 58, p. 237](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=237) | [internal/straight.tex](internal/straight.tex), 1 | 14317 | `int:straight`
[Lemma 58.1, p. 237](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=237) | [internal/straight.tex](internal/straight.tex), 32 | 14348 | `int:prefix`
[Lemma 58.2, p. 238](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=238) | [internal/straight.tex](internal/straight.tex), 112 | 14428 | `int:rotation`
[Corollary 58.3, p. 239](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=239) | [internal/straight.tex](internal/straight.tex), 136 | 14452 | `int:leaf-weights`
[Lemma 58.4, p. 239](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=239) | [internal/straight.tex](internal/straight.tex), 169 | 14485 | `int:turns`
[(58.1), p. 239](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=239) | [internal/straight.tex](internal/straight.tex), 172 | 14488 | `int:eq-turn`
[(58.2), p. 240](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=240) | [internal/straight.tex](internal/straight.tex), 205 | 14521 | `int:eq-assoc`
[(58.3), p. 241](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=241) | [internal/straight.tex](internal/straight.tex), 267 | 14583 | `int:eq-paths`
[Lemma 58.5, p. 241](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=241) | [internal/straight.tex](internal/straight.tex), 280 | 14596 | `int:inactive`

<a id="int-mixed"></a>

### 59. The possibilities with one or two orbits

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 59, p. 241](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=241) | [internal/mixed.tex](internal/mixed.tex), 1 | 14618 | `int:mixed`
[(59.1), p. 241](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=241) | [internal/mixed.tex](internal/mixed.tex), 6 | 14623 | `int:eq-uvwx`
[Lemma 59.1, p. 242](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=242) | [internal/mixed.tex](internal/mixed.tex), 19 | 14636 | `int:one-short`
[Proposition 59.2, p. 242](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=242) | [internal/mixed.tex](internal/mixed.tex), 70 | 14687 | `int:finite-types`
[Lemma 59.3, p. 244](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=244) | [internal/traces.tex](internal/traces.tex), 8 | 14776 | `int:two-traces`
[(59.2), p. 244](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=244) | [internal/traces.tex](internal/traces.tex), 11 | 14779 | `int:eq-two`
[(59.3), p. 244](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=244) | [internal/traces.tex](internal/traces.tex), 23 | 14791 | `int:eq-triples`
[(59.4), p. 244](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=244) | [internal/traces.tex](internal/traces.tex), 33 | 14801 | `int:eq-four`
[(59.5), p. 245](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=245) | [internal/traces.tex](internal/traces.tex), 93 | 14861 | `int:eq-one-trace`
[Lemma 59.4, p. 246](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=246) | [internal/traces.tex](internal/traces.tex), 159 | 14927 | `int:three-orbits`

<a id="int-bands"></a>

### 60. Gradings and orbit lengths for the algebras given by two permutations

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 60, p. 246](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=246) | [internal/bands.tex](internal/bands.tex), 1 | 14946 | `int:bands`
[Lemma 60.1, p. 247](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=247) | [internal/bands.tex](internal/bands.tex), 10 | 14955 | `int:bands-degree`
[(60.1), p. 247](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=247) | [internal/bands.tex](internal/bands.tex), 43 | 14988 | `int:eq-peaks`
[(60.2), p. 247](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=247) | [internal/bands.tex](internal/bands.tex), 58 | 15003 | `int:eq-band`
[Lemma 60.2, p. 248](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=248) | [internal/bands.tex](internal/bands.tex), 77 | 15022 | `int:scalars`
[(60.3), p. 248](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=248) | [internal/bands.tex](internal/bands.tex), 80 | 15025 | `int:eq-scalars`
[Proposition 60.3, p. 248](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=248) | [internal/bands.tex](internal/bands.tex), 96 | 15041 | `int:straight-periods`
[(60.4), p. 248](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=248) | [internal/bands.tex](internal/bands.tex), 104 | 15049 | `int:eq-displacements`
[Lemma 60.4, p. 249](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=249) | [internal/gradings.tex](internal/gradings.tex), 13 | 15127 | `int:incidence`
[(60.5), p. 249](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=249) | [internal/gradings.tex](internal/gradings.tex), 15 | 15129 | `int:eq-incidence`
[(60.6), p. 249](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=249) | [internal/gradings.tex](internal/gradings.tex), 30 | 15144 | `int:eq-flow`
[Proposition 60.5, p. 250](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=250) | [internal/gradings.tex](internal/gradings.tex), 88 | 15202 | `int:finite-gradings`

<a id="int-corners"></a>

### 61. Algebras with representation-finite proper corners

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 61, p. 251](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=251) | [internal/corners.tex](internal/corners.tex), 1 | 15277 | `int:corners`
[Theorem 61.1, p. 251](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=251) | [internal/corners.tex](internal/corners.tex), 3 | 15279 | `int:finite-corners`

<a id="int-changes"></a>

### 62. A change of the simple modules at one orbit

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 62, p. 252](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=252) | [internal/changes.tex](internal/changes.tex), 1 | 15321 | `int:changes`
[Proposition 62.1, p. 252](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=252) | [internal/changes.tex](internal/changes.tex), 8 | 15328 | `int:change`
[Corollary 62.2, p. 253](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=253) | [internal/changes.tex](internal/changes.tex), 68 | 15388 | `int:list`

<a id="int-comparison"></a>

### 63. Comparing the orbits on the two sides

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 63, p. 253](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=253) | [internal/comparison.tex](internal/comparison.tex), 1 | 15403 | `int:comparison`
[Lemma 63.1, p. 254](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=254) | [internal/comparison.tex](internal/comparison.tex), 18 | 15420 | `int:other-quiver`
[(63.1), p. 254](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=254) | [internal/comparison.tex](internal/comparison.tex), 44 | 15446 | `int:eq-norm`
[Lemma 63.2, p. 254](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=254) | [internal/comparison.tex](internal/comparison.tex), 78 | 15480 | `int:even`
[Lemma 63.3, p. 255](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=255) | [internal/comparison.tex](internal/comparison.tex), 115 | 15517 | `int:eight`
[Lemma 63.4, p. 255](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=255) | [internal/comparison.tex](internal/comparison.tex), 144 | 15546 | `int:sixteen`
[Lemma 63.5, p. 256](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=256) | [internal/candidates.tex](internal/candidates.tex), 6 | 15575 | `int:long-rigid`
[(63.2), p. 256](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=256) | [internal/candidates.tex](internal/candidates.tex), 31 | 15600 | `int:eq-alt`
[Case (I), p. 257](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=257) | [internal/candidates.tex](internal/candidates.tex), 53 | 15622 | `int:row-I`
[Case (II), p. 257](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=257) | [internal/candidates.tex](internal/candidates.tex), 57 | 15626 | `int:row-II`
[Proposition 63.6, p. 257](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=257) | [internal/candidates.tex](internal/candidates.tex), 66 | 15635 | `int:case-I`
[(63.3), p. 257](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=257) | [internal/candidates.tex](internal/candidates.tex), 97 | 15666 | `int:eq-I`
[Proposition 63.7, p. 257](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=257) | [internal/candidates.tex](internal/candidates.tex), 105 | 15674 | `int:case-II`
[Theorem 63.8, p. 258](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=258) | [internal/candidates.tex](internal/candidates.tex), 127 | 15696 | `int:reduction`

<a id="part-8"></a>

## Part VIII · Cyclic coverings and the final tilts

<a id="cov-periods"></a>

### 64. The fourth syzygy on the cyclic coverings

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 64, p. 259](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=259) | [covers/periods.tex](covers/periods.tex), 1 | 15745 | `cov:periods`
[Lemma 64.1, p. 259](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=259) | [covers/periods.tex](covers/periods.tex), 33 | 15777 | `cov:ordinary`
[Lemma 64.2, p. 260](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=260) | [covers/periods.tex](covers/periods.tex), 72 | 15816 | `cov:twist`
[Proposition 64.3, p. 260](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=260) | [covers/periods.tex](covers/periods.tex), 125 | 15869 | `cov:two-periods`
[(64.1), p. 260](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=260) | [covers/periods.tex](covers/periods.tex), 127 | 15871 | `cov:period-formula`

<a id="cov-layers"></a>

### 65. The coverings with two and three layers

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 65, p. 261](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=261) | [covers/layers.tex](covers/layers.tex), 1 | 15895 | `cov:layers`
[(65.1), p. 261](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=261) | [covers/layers.tex](covers/layers.tex), 6 | 15900 | `cov:reverse`
[Proposition 65.1, p. 262](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=262) | [covers/layers.tex](covers/layers.tex), 37 | 15931 | `cov:two`
[Lemma 65.2, p. 262](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=262) | [covers/layers.tex](covers/layers.tex), 88 | 15982 | `cov:rank-one`
[Lemma 65.3, p. 263](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=263) | [covers/products.tex](covers/products.tex), 5 | 16026 | `cov:second-layer`
[Proposition 65.4, p. 264](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=264) | [covers/products.tex](covers/products.tex), 92 | 16113 | `cov:three`
[(65.2), p. 265](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=265) | [covers/products.tex](covers/products.tex), 101 | 16122 | `cov:bound`

<a id="cov-cofactors"></a>

### 66. A congruence for the cofactors of the folded Cartan matrix

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 66, p. 265](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=265) | [covers/cofactors.tex](covers/cofactors.tex), 1 | 16156 | `cov:cofactors`
[(66.1), p. 266](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=266) | [covers/cofactors.tex](covers/cofactors.tex), 30 | 16185 | `cov:augmentation`
[Lemma 66.1, p. 266](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=266) | [covers/cofactors.tex](covers/cofactors.tex), 36 | 16191 | `cov:identity`
[(66.2), p. 266](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=266) | [covers/cofactors.tex](covers/cofactors.tex), 38 | 16193 | `cov:ring`
[Proposition 66.2, p. 266](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=266) | [covers/cofactors.tex](covers/cofactors.tex), 73 | 16228 | `cov:K`
[(66.3), p. 266](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=266) | [covers/cofactors.tex](covers/cofactors.tex), 76 | 16231 | `cov:entries`
[(66.4), p. 267](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=267) | [covers/cofactors.tex](covers/cofactors.tex), 92 | 16247 | `cov:derivative`

<a id="cov-unequal"></a>

### 67. Tilting and the two unequal orbit lengths

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 67, p. 267](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=267) | [covers/unequal.tex](covers/unequal.tex), 1 | 16264 | `cov:unequal`
[Lemma 67.1, p. 267](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=267) | [covers/unequal.tex](covers/unequal.tex), 6 | 16269 | `cov:repeat`
[Lemma 67.2, p. 267](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=267) | [covers/unequal.tex](covers/unequal.tex), 28 | 16291 | `cov:estimate`
[(67.1), p. 267](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=267) | [covers/unequal.tex](covers/unequal.tex), 30 | 16293 | `cov:bounds`
[Proposition 67.3, p. 268](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=268) | [covers/unequal.tex](covers/unequal.tex), 70 | 16333 | `cov:exclude-II`
[(67.2), p. 268](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=268) | [covers/unequal.tex](covers/unequal.tex), 83 | 16346 | `cov:long`

<a id="cov-loops"></a>

### 68. Tilting at the vertices of a three-vertex graph

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 68, p. 269](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=269) | [covers/loops.tex](covers/loops.tex), 1 | 16383 | `cov:loops`
[(68.1), p. 269](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=269) | [covers/loops.tex](covers/loops.tex), 13 | 16395 | `cov:three-K`
[(68.2), p. 269](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=269) | [covers/loops.tex](covers/loops.tex), 27 | 16409 | `cov:three-tilt`
[Lemma 68.1, p. 269](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=269) | [covers/loops.tex](covers/loops.tex), 36 | 16418 | `cov:neighbour`
[(68.3), p. 269](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=269) | [covers/loops.tex](covers/loops.tex), 49 | 16431 | `cov:universal`
[(68.4), p. 270](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=270) | [covers/loops.tex](covers/loops.tex), 66 | 16448 | `cov:vanish`
[(68.5), p. 270](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=270) | [covers/loops.tex](covers/loops.tex), 116 | 16498 | `cov:3bound`
[Lemma 68.2, p. 270](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=270) | [covers/loops.tex](covers/loops.tex), 122 | 16504 | `cov:sum`

<a id="cov-graphs"></a>

### 69. Excluding the graphs on three vertices

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 69, p. 271](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=271) | [covers/three.tex](covers/three.tex), 1 | 16526 | `cov:graphs`
[Lemma 69.1, p. 271](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=271) | [covers/three.tex](covers/three.tex), 6 | 16531 | `cov:triangle`
[(69.1), p. 271](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=271) | [covers/three.tex](covers/three.tex), 21 | 16546 | `cov:triangle-sum`
[Lemma 69.2, p. 271](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=271) | [covers/three.tex](covers/three.tex), 34 | 16559 | `cov:both-loops`
[(69.2), p. 271](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=271) | [covers/three.tex](covers/three.tex), 53 | 16578 | `cov:leaf-change`
[Proposition 69.3, p. 272](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=272) | [covers/three.tex](covers/three.tex), 81 | 16606 | `cov:exclude-I`
[Corollary 69.4, p. 272](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=272) | [covers/three.tex](covers/three.tex), 121 | 16646 | `cov:reduction-end`

<a id="sec-conclusion"></a>

### 70. Proofs of the main theorems

Passage | Source and line | Single file | Label
--- | --- | ---: | ---
[Section 70, p. 273](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=273) | [conclusion.tex](conclusion.tex), 1 | 16656 | `sec:conclusion`
[Proof of Theorem 1.2, p. 273](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=273) | [conclusion.tex](conclusion.tex), 5 | 16660 | `proof:thm:si`
[Proof of Theorem 1.1, p. 273](../../../../pdf/1%20-%20The%20Auslander–Reiten%20conjecture%20for%20stable%20equivalences%20of%20tame%20algebras.pdf#page=273) | [conclusion.tex](conclusion.tex), 36 | 16691 | `proof:thm:main`
