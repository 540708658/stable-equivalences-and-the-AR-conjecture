## Statement by Pengyun Chen

I would like to give a brief account of my work on the stable Auslander–Reiten conjecture.

I began to work systematically on the stable Auslander–Reiten conjecture with the assistance of Codex in late November 2026. My initial discussions with Codex concerned both the construction of possible counterexamples and various approaches to proving the conjecture. In particular, I devoted considerable attention to simple-minded systems and the question of what determines their cardinality.

One idea that emerged during these discussions was to consider stable equivalences which send at least one nonprojective simple module to a simple module. Under suitable assumptions, the existence of such an equivalence allows one to pass to smaller corner algebras and proceed by induction. However, we soon encountered examples of stably equivalent symmetric algebras for which no stable equivalence has this property. Interestingly, in one of these examples, the two algebras could be connected through a third algebra by two stable equivalences, each having the desired property. This led us, on 22 November, to consider a more general question of connectivity, allowing intermediate algebras within a stable equivalence class. At the time, however, we were unable to make much further progress in this direction.

I also continued to investigate simple-minded systems. On 15 December, I used Codex to study [finite weak simple-minded systems](research-notes/topics/representation-dimension.md) for finite-dimensional self-injective algebras over an algebraically closed field. I obtained a proposed proof that every such system is a simple-minded system if the algebra has representation dimension at most three.

Bohan Xing and I have collaborated for a long time and regularly discuss our research. He has been familiar with the various research projects I have been pursuing with the assistance of AI and has often given me helpful suggestions regarding possible directions of investigation. He has also been thinking about the stable Auslander–Reiten conjecture.

On 28 December, Bohan Xing shared with me his research materials concerning the stable Auslander–Reiten conjecture for algebras of polynomial growth. The following day, he sent me his proposed proof for all tame self-injective algebras, together with the complete research materials. I then asked Codex to examine the arguments carefully, taking into account our earlier investigations. In the course of this examination, we corrected several errors, supplied additional arguments where necessary and completed the reduction from arbitrary tame algebras to the self-injective case. I also arranged for Codex to prepare a detailed account of the revised proof for subsequent human verification (see [1]).

Given the considerable length of the resulting manuscript and the extensive case distinctions involved, I initially wanted to find a more uniform and hopefully shorter proof. I had long felt that a better understanding of the structure of stable equivalences might be necessary for resolving the stable Auslander–Reiten conjecture. Bohan Xing and I had discussed this possibility on several occasions, and we both felt that obtaining such a description would be quite difficult. However, the substantial progress made by Bohan Xing suggested that the tame case might now be accessible.

On the evening of 29 December, I discussed this possibility with Codex. Codex suggested that we first set aside the problem of describing a given stable equivalence as a functor and return to the question we had considered in November. Given two stably equivalent self-injective algebras, could we connect them by a finite sequence of stable equivalences, possibly passing through other self-injective algebras, such that each equivalence sends at least one nonprojective simple module to a simple module? We did not require the composite to be naturally isomorphic to the original equivalence.

I therefore asked Codex to investigate this connectivity problem for tame algebras without relying on the equality of the numbers of nonprojective simple modules obtained in the earlier proof.

At the same time, I asked Codex to explore the stable Auslander–Reiten conjecture for wild algebras. For basic self-injective algebras $A$ without semisimple direct summands, we obtained a [counting argument](research-notes/topics/monomial-socle.md) for the conjecture whenever the quotient of $A$ by its socle is a monomial algebra, regardless of the representation type of $A$.

Codex produced more material than I could handle, but I tried to follow its progress. I gradually realized that the connectivity problem was of considerable interest in its own right and therefore encouraged Codex to concentrate on this problem and the structure of the intermediate stable equivalences.

Eventually, we arrived at a proposed proof of a structure theorem for stable equivalences of tame algebras (see [2]). In particular, in the case of stable equivalences of Morita type, the intermediate steps admit a description in terms of stable equivalences of proper corner algebras. The stable Auslander–Reiten conjecture for tame algebras then follows as a corollary.

Bohan Xing and I intend to examine the arguments carefully and prepare a systematic account of these results under the supervision of Yuming Liu, together with members of his research group who have a long-standing interest in this conjecture. We hope to complete this work in 2027, post it on arXiv and submit it for publication. It remains unclear at this stage how many papers will emerge from these investigations.

Given the remarkably rapid progress of AI-assisted mathematical research and the increasing possibility of independent researchers arriving at closely related results, we have decided to share these preliminary results with the mathematical community. We sincerely welcome discussions, comments and corrections from anyone interested in this problem, and would be particularly grateful to hear from researchers pursuing related directions. We hope that communicating our progress at this early stage will help avoid unnecessary duplication of substantial efforts and encourage further collaboration.

### References

[1] *The Auslander–Reiten conjecture for stable equivalences of tame algebras*.

[2] *Stable equivalences of Morita type and proper corners* — *Matching simple modules for tame algebras*.
