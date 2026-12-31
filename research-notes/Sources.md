# Sources and versions

[Research notes](README.md) · [Inventory](manifest.tsv) · [Checksums](SHA256SUMS.txt)

This collection accompanies the two preliminary manuscripts of Pengyun Chen and Bohan Xing. The English guides and tables were prepared for this collection. The mathematical records retain their original languages and numbering. Intermediate claims, including negative tests and corrections, belong to their respective stages of the project.

### Manuscripts and review records

The current TeX and PDF files are in the sibling directories `../tex` and `../pdf`. The [reading guide](Manuscripts.md) points to these files. The first TeX manuscript has the same text from line 82 onwards as the December 29 review copy, after normalization of line endings. The second agrees throughout with the December 31 review copy after the same normalization. The older split sources are retained for the line references in the [E index](index/E-labels.md).

In the inventory, `Tame-AR-Final/` denotes the December 31 review collection. Its own inventory distinguishes original records from reading copies, extracts, indices and guides. The `source_kind` column preserves this distinction where the earlier file is the source. The archive member is given directly when it could be matched byte for byte to the source copy.

### Archive sources

The five source archives are listed here for version comparison. Each folder contains a selection from the corresponding archive. The December 29 folder includes all 373 numbered drafts. Its indices and checksums refer to the files distributed here. Repeated numbers across different archives need not denote the same document.

| Archive | Included material | SHA-256 of the source archive |
|---|---|---|
| `StAR-1.zip` | AR-realization, AR-bridge, AR-diagonal, AR-acyclic, AR-Bass and selections from AR-Gorenstein | `8cc8dedc8a6331ff2b2abfdd331ed8af9f53160d808e3bd192741acdc0b4db9c` |
| `StAR-2.zip` | Two quasi-hereditary arguments, the short account and the mathematical excerpt from the overview | `b8973cfb92f2921f00467d540b24597af929cc563482b7eba49716643f0b131d` |
| `StAR-3.zip` | StAR-joint, sections 1 and 2 of the December 16 summary, Hom-finite-Findim, AR-ideal, AR-additive, AR-descent and AR-trunc | `303648f991257fe6c2f82cc96bc6f8c3b58239daec2f4303d8c57c19820150dc` |
| `Stable-AR-Codex-2026-12-28.zip` | Selected earlier papers, T notes, checks and auxiliary records | `3d0d4c775dc07d48772187b57066b7829ffb30489ddc9913caa82614e4997326` |
| `Tame-AR-Codex-2026-12-29.zip` | T1–T373, supporting records, reviews and checks (677 files) | `ce05f28f74fb442bf6d8bc20317767071566cbf1161bd792ab7c822cf9f3bbf7` |

### Four dated records

| Record | Where the date is found | Source and SHA-256 |
|---|---|---|
| [Monomial quotient](records/资料/Wild-AR-20261229/119-去单底商为任意单项式代数的稳定AR计数.md) | 29 December 2026, opening paragraph | `Wild-AR-20261229/119-去单底商为任意单项式代数的稳定AR计数.md` · `4186ff291f0f63916ea44111ef249da89751f388b287e1e0929f02bb316f4086` |
| [Representation dimension](records/Weak-SMS-20261215.md.txt) | 15 December 2026, opening paragraph | `稳定AR猜想-用矩阵空间的秩统一估计两层扩张上的稳定Hom.md` · `3bb86fabbebbf211a3de7426f11d18f9c525b2fdf95444862f6cb03ef81379dd` |
| [Quasi-hereditary reduction](records/Xing/StAR-2/history/papers/QH-tilting.tex#L1804-L1824) | December 2026, title page. See also the [account as of 15 December](records/Xing/StAR-2/history/reading-copy/brief.tex#L25). | `StAR-2.zip!StAR-2/history/papers/QH-tilting.tex` · `9262dce87ad7f8f281ba81c180c5403aadda864c47292b7905fdd86756ef1129` |
| [Class V, module conditions](records/Xing/StAR-1/outputs/AR-realization.tex#L380-L397) | 14 December 2026, title page. See also [the December 16 formulation in §4](records/资料/Stable-AR-Codex/src/LOCAL/LOCAL-74d66058cb.md). | `StAR-1.zip!StAR-1/outputs/AR-realization.tex` · `1e69daf3dc5f14274073ce6160b237054f56ccebab4cc948748988948dc8d655` |

The four files in this table are preserved byte for byte. File dates and dates in the text document the internal chronology of the project. These checksums allow copies to be compared. Neither the dates nor the checksums independently establish a date of public disclosure or priority.

### Further dated records

| Record | Date in source | File of origin |
|---|---|---|
| [Hom-finiteness and right finitistic dimension](records/Xing/StAR-3/outputs/Hom-finite-Findim.tex) | 15 December 2026 | `StAR-3.zip!StAR-3/outputs/Hom-finite-Findim.tex` |
| [Comparison of left and right injectives](records/Xing/StAR-1/outputs/AR-Bass.tex) | 16 December 2026 | `StAR-1.zip!StAR-1/outputs/AR-Bass.tex` |
| [A single simple in the singularity category](records/资料/Stable-AR-Codex/src/CROSS/StAR-sync-2026-12-17.md) | 17 December 2026 | `Stable-AR-Codex-2026-12-28.zip!Stable-AR-Codex/src/CROSS/StAR-sync-2026-12-17.md` |
| [Finitistic dimensions one on both sides](records/资料/Stable-AR-Codex/src/CROSS/StAR-single-marker-2026-12-18.md) | 18 December 2026 | `Stable-AR-Codex-2026-12-28.zip!Stable-AR-Codex/src/CROSS/StAR-single-marker-2026-12-18.md` |
| [Local complete intersections](records/Local-complete-intersection-original.md.txt) | 15 December 2026 | `稳定AR猜想-任意特征交换局部完全交上的完整SMS与Morita型稳定等价.md` |
| [Complete intersection factors](records/Central-complete-intersection-original.md.txt) | 26 December 2026 | `稳定AR猜想-中心完全交扩张与一般纤维的固定单模.md` |
| [A central non-zero-divisor](records/资料/稳定AR猜想-全支撑时的单向计数与单条中心正则关系.md) | 26 December 2026 | `稳定AR猜想-全支撑时的单向计数与单条中心正则关系.md` |
| [Local symmetric algebras](records/资料/稳定AR猜想-局部对称代数的十一维界.md) | 26 December 2026 | `稳定AR猜想-局部对称代数的十一维界.md` |
| [Reduction for positive gradings](records/Wild-121-original.md.txt) | 29 December 2026 | `Wild-AR-20261229/121-正分次自入射计数与有向代数平凡扩张的等价及两层拟遗传端环.md` |
| [Three vertices](records/资料/Wild-AR-20261229/198-任意方阵铅笔及三顶点非负判别式的稳定AR计数.md) | 30 December 2026 | `Wild-AR-20261229/198-任意方阵铅笔及三顶点非负判别式的稳定AR计数.md` |
| [Several matrix pencils](records/资料/Wild-AR-20261229/203-共享首角和末端的任意多方阵铅笔的完整计数.md) | 30 December 2026 | `Wild-AR-20261229/203-共享首角和末端的任意多方阵铅笔的完整计数.md` |

The [additional index](index/Further-sources.md) includes the original TeX papers from the StAR-1 and StAR-3 archives, selected notes from the December 28 archive and related work from the project notebooks. The note on the complete intersection tensor product in the December 26 series and the earlier note on monic central extensions now link to their supporting records. The version of Wild 121 with the original paths is supplied as plain text alongside a reading copy. The five files formerly listed only by title in the local deformation discussion are now included.

### How to read the inventory

Of the 2,343 archived files, 2,265 are unchanged from the indicated source, 59 are adapted copies and 19 are extracts. The inventory records the source digest and the distributed digest separately. For extracts the source digest covers the full source file. A new guide or a fresh program output has no earlier source digest. The inventory excludes itself and the outer checksum list. The latter covers every other file in this directory, including the inventory.

Some records omit internal instructions and plans for further work. Other changes concern links, navigation and checksums. The review directory has a refreshed checksum list. The extracts from research notebooks retain the original section numbers or state the original line range. The AR-Gorenstein extracts give the source line ranges and are not standalone TeX documents.

The collection omits conversations, generated HTML readers, build caches and duplicate copies of the two current PDFs. Some earlier archives also contain working drafts and notes on related problems, including material not used in the two proofs. Public references and the [statements of cross-project inputs](records/03-跨项目引理和外部文献.md) are included where relevant. Older project catalogues describe their original scope. Use the current inventory to check which files are present.
