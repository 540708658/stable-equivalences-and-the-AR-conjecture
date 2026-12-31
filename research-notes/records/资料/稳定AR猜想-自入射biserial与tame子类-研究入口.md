# 稳定 AR 猜想在几类自入射代数上的进展

2026 年 12 月 14 日。这里问的是普通加性稳定等价是否保持非投射单模同构类数 \(s(A)\)。除特别注明外，取代数闭域，特征任意，有限维代数。按块应用时剥去半单直因子。本文是项目证明的索引，不主张这些推导已经发表或经过同行评审。

## 1. 目前哪些情形有计数证明

下表各行都是单侧结论。只要求 \(A\) 满足该行条件。对任何与它普通加性稳定等价的 Artin 代数 \(\Lambda\)，都有 \(s(\Lambda)=s(A)\)。在列出的自入射端，实际证明的是每个有限 weak SMS 都是 SMS 且恰有 \(s(A)\) 项。普通稳定等价只用于把另一端的非投射单模送成有限 weak SMS。

| 自入射端的假设 | 证明和适用范围 |
|---|---|
| split 自入射 biserial | 任意域。原有 计数稿，thm:main 和 cor:AR（sms-cardinality.tex，包外引用） 还给出每项的稳定端环为 \(k\)。有限 weak SMS 稿（finite-weak-sms-biserial-261213.tex，包外引用） 给出扩张生成性。这里是 biserial 代数，不限于 special biserial。 |
| Euclidean 型、tubular 型及两类的任意自入射 socle 变形 | [轨道代数 §§1、8、10](稳定AR猜想-Euclidean型与tubular型的有限weak-SMS.md)。这里按 Euclidean 倾斜代数、tubular 代数的重复范畴的 admissible 循环轨道定义两类。无需另一端也是同型。 |
| 任意 tame 重复范畴轨道代数及其自入射 socle 变形 | 同一记录 §10。底代数有限维，不要求有限整体维数，允许非循环 admissible 群。 |
| 分段遗传代数的重复范畴的 admissible 无限循环轨道代数 | 同一记录 §§1–7。任意域，底代数基本连通且整体维数有限，允许 wild 型。这里另有不通过 tame 的直接证明。 |
| tame 且 \(A/\operatorname{soc} A\) 有正分次 | [分次记录](稳定AR猜想-从socle商的分次到tame自入射代数的计数.md)。特别包括所有 \(J(A)^4=0\) 的 tame 自入射代数。更一般的充分条件是该记录 §2 的逐理想条件，或某个同 socle 商的自入射实现有非零次的齐次 Frobenius 泛函。 |
| 全部 tame 局部自入射代数 | [局部记录 §§3–5](稳定AR猜想-tame局部自入射代数与三种tame型.md)。不加弱对称性。最后的局部 quaternion 型用下一行的独立计数。 |
| dihedral、semidihedral、quaternion 型 | [局部记录 §2](稳定AR猜想-tame局部自入射代数与三种tame型.md)。按 Erdmann 的定义，包括 Cartan 非奇异条件。实现系统后的 Morita 型计数见[复核 §§2–6](稳定AR猜想-Zhou和Zimmermann两篇论文的计数结论复核.md)，不使用 Pogorzały 的 special biserial 封闭性断言。 |
| 自入射 weighted surface 代数、hybrid 代数及其各角代数 | [形变构造](稳定AR猜想-weighted-surface代数的对称阶形变.md)、[单侧计数](稳定AR猜想-weighted-surface代数的单侧计数.md)、[hybrid 及真角](稳定AR猜想-hybrid代数与weighted-surface代数的角代数.md)。按 [Hybrid algebras, Definition 3.3 及 Assumption 3.4](https://link.springer.com/article/10.1007/s00209-024-03451-6) 的范围。包括允许的边界项和弱对称 socle 变形。奇异 triangle 和奇异 spherical 本身并不自入射。 |
| 有 biregular Gabriel 箭图或有这种导出等价代表的 generalized quaternion type 代数，代表至少三点 | [单侧计数 §8](稳定AR猜想-weighted-surface代数的单侧计数.md)，使用 [biregular 分类预印本 Main Theorem](https://arxiv.org/pdf/2603.15086)。允许 Cartan 奇异，包括相应的 generalized weighted surface、higher spherical、higher tetrahedral 族。 |
| 表示无限的 tame 四周期对称代数，反对称箭数矩阵的模二秩至多四 | [小模二秩的证明](稳定AR猜想-模二秩不超过四的tame四周期对称代数.md)。稳定 Grothendieck 群的自由秩至多五时自动满足。至多八个单模的 TSP4 也已覆盖，另见[小顶点数计算](稳定AR猜想-TSP4代数的小顶点数验证.md)。 |
| 有 Heisenberg 群分次、对称化迹支撑在非零中心次数的 tame 对称代数 | [群分次的证明 §§1–5](稳定AR猜想-Heisenberg群分次与正亏格的weighted-surface代数.md)。其中 §6 给正亏格 weighted surface 代数的另一条路线。 |

对完美域还可用等变计数的证明（稳定AR猜想-完美域与有限weak-SMS上的置换.md，包外引用）。若扩到代数闭包后 tame，生成性成立。若几何基本代数还满足分次记录 §2 的条件，计数也成立，特别包括几何上自入射 biserial 的情形。仅知扩域后两个集合等势不足以比较原域的单模数。

## 2. 一般 tame 情形还差什么

[一般 tame 自入射代数的有限 weak SMS](稳定AR猜想-tame自入射代数的有限weak-SMS.md) 给出生成性。其证明先从正交系统得到有限长度心，证明对应的完备代数有限维，再用逼近得到扩张生成。无限维情形的矛盾在 §§5–9，依次用极小无限顶点商、局部角、\(k[[t]]\) 上有限生成及截断的稳定同构类。此项论证不依赖曲面代数的分类或有限枚举。

**还缺一般的项数定理。** 从 finite weak SMS 到 SMS 后，[项目已有的实现论证 §§1–2](稳定AR猜想-自入射代数的零根基余中心归约.md) 另造一个自入射端及一个 Morita 型稳定等价，让系统成为单模像。没有证明给定的普通等价本身可以提升。这个归约仍需在对应类别证明 Morita 型的单模数不变。单凭 tame 端的 Cartan 型在 Nakayama 不动空间上半正定，还缺把两端维数联系起来的等式。分次路线中这一步是 [Laurent 矩阵和签名，§§7–8](稳定AR猜想-从socle商的分次到tame自入射代数的计数.md)。

若目标只是 Euclidean、tubular，两条证明互相独立。短路线用轨道代数记录 §10 的整数特征和分次计数，扩到自入射 socle 变形时不需要预先给定相同的 Nakayama 置换。另一条路线是 §§2–7，在重复范畴提升，限制到相邻两层，用变形排除扩张圈，再用满例外序列计数。另有 [socle 传递 §3](稳定AR猜想-有限weak-SMS与socle变形.md) 在相同置换时逐个比较系统成员。相关的旧记录为[主记录 §§14、18、23–24、136–137](../稳定AR猜想-研究记录-2026-11-21.md) 和 [SMS 方向 §§4、9](SMS方向研究记录.md)。

**2026 年 12 月 15 日对 Zhou–Zimmermann 引用的复核。** [复核 §§7–9](稳定AR猜想-Zhou和Zimmermann两篇论文的计数结论复核.md) 给出原汇总表 1-07、1-20、1-22、3-01、3-02 的证明状态。三种型的计数以及依赖这一计数的局部、一两点四周期结论均保留。刊本 Lemma 5.6 的例外代数 \(Q(3A)_1^{2,2}(d)\) 的普通中心应为 \(k[X,Y]/(X,Y)^3\)。计数只用其模 socle 的商。

**Polynomial growth 的口径。** 对 standard 且表示无限的自入射端，domestic 和非 domestic 多项式增长的情形分别使用 Euclidean 和 tubular 轨道表示。这里只需要从 standard 端得到轨道表示，不用反向，参见 [Asashiba, Theorem A 之后的说明](https://arxiv.org/pdf/2610.34119)。已给定的 \(\Omega(T)\) 和 tubular 型的自入射 socle 变形也有独立计数。若要覆盖所有非标准端，另需名单穷尽性的结构定理。综述所引的 [Sk6]、[Sk7] 均列为准备中，本项目未独立核实完整证明。故从这些具体类推广到全部多项式增长自入射代数仍按条件推论处理。

## 3. 四周期分支的依赖次序与复核

1. [四周期对称代数的三个数值公式](稳定AR猜想-四周期对称代数的固定环箭与单模数.md) 原先给出双侧比较。若 \(M\) 为 Gabriel 箭数矩阵，\(r_2=\operatorname{rank}_{\mathbb F_2}(M-M^{\mathsf T})\)，三角箭图情形 \(3+3r_2/2\) 是顶点数加 \(f\)-不动箭数。不能直接把它当作顶点数。
2. [模二秩至多四](稳定AR猜想-模二秩不超过四的tame四周期对称代数.md) 使用 [秩二程序](check_tsp4_rank2.py) 和 [秩四程序](check_tsp4_rank4.py) 排除没有 biregular 代表的候选。这一步已能单侧处理六点及以下，使用第 1 项，不依赖下面的一般形变。
3. [对称阶形变](稳定AR猜想-weighted-surface代数的对称阶形变.md) 与[单侧计数](稳定AR猜想-weighted-surface代数的单侧计数.md) 处理任意亏格、至少七点的 weighted surface 代数。先取互异根确定全部一般单模，再通过第二个参数将同一轨道的根合并，比较分解映射的核及 \(D_d\) 的判别型。这里借用了[主记录 §§49、53、80–81、89–92](../稳定AR猜想-研究记录-2026-11-21.md) 的形变、最小中心与格的论证。长证明建议优先复核循环词的迹、重根特化和 \(D_8\) 情形。若只考虑正亏格，另有群分次证明。[零亏格覆盖](稳定AR猜想-零亏格weighted-surface代数的覆盖.md) 是在其所列数值条件下的一条备用路线。
4. [小顶点数验证](稳定AR猜想-TSP4代数的小顶点数验证.md) 使用 [按点数生成的程序](check_tsp4_small.py)，只在有需要时运行高秩情形。[分离箭图和四支出箭](稳定AR猜想-四周期对称代数的分离箭图与四支出箭.md) 给出可将各点入度、出度降到至多三的推导。尚未证明所有 TSP4 代数都有一个导出等价的 biregular 代表。即使各点入度和出度都至多二，仍须处理入度与出度不同的点。

本轮的其余计算仅用于检查证明中的局部公式。[局部代数验算](check_tame_cases.py) 在特征 \(2,3,5,101\) 及 \(2\le l\le9\) 检查四元数型分辨率的三个秩，并检查 Ringel 的两种参数族。[曲面验算](check_weighted_surface.py) 用参数 `--max-n 9 --all` 在 7、8、9 点分别遍历 309、1092、2883 个带标号的连通粘合，允许同构重复。检查权重不等式、秩、零行，以及在特征二和 101 下的 208968 组表示矩阵。没有用这些抽样替代一般证明。

## 4. 暂停位置

本轮止于上述计数、形变及小箭图计算。若后续继续四周期方向，可先检验三支出箭邻点的二次关系是否足以继续变异。一般 tame 方向仍需无需额外分次或曲面结构的项数论证。旧的12 月 13 日交接记录（稳定AR猜想-本轮进展与续研入口-2026-12-13.md，包外引用） 中交换局部 \(J^4=0\) 的证明没有 tame 限制，范围与本轮的 tame 局部结果交叉。旧记录中的一般问题、候选和对辅助策略的反例没有在这里改作已证结论。
