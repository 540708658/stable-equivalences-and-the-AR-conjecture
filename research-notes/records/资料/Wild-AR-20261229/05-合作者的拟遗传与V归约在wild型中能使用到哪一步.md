# 合作者的拟遗传与 \(\mathcal V\) 归约在 wild 型中能使用到哪一步

2026 年 12 月 29 日。记 \(s(A)\) 为非投射单模种数，\(n(A)\) 为全部单模种数。除一般加性稳定等价的原问题外，下文 \(A,B\) 通常基本自入射且无半单直因子，故 \(s=n\)。取代数闭域和左模。

**判断。** 两条归约都能用。相对正交滤过族的约化适合排除局部情形，拟遗传约化则给单模像的普通模论数据。单靠扩大后代数具有拟遗传性，或 \(\mathcal V\) 的投射内射补项具有给定数目，都还不能证明一般计数。在使用 [tame 型修订稿 §1](../Tame-AR-独立核查-20261229/00-独立核查与总判定.md) 的结论后，重点可以集中到 wild 自入射角上。以下说明哪些是原稿输入，哪些另有直接论证。

## 1. 原始材料和量词

查过 12 月 28 日包（本次仅选录相关原稿） 的文件名及项目中相应原文。包里有独立的 [AR-Gorenstein](../../Xing/StAR-1/AR-Gorenstein-extract.tex)、[AR-Vd](../Stable-AR-Codex/src/SYN/AR-Vd.tex)、[LOCAL](../Stable-AR-Codex/src/LOCAL/LOCAL-74d66058cb.md) 和多份 QH-AR 稿。另在 [较早的 StAR-2.zip](../../../topics/quasi-hereditary.md) 中直接读到原稿 [QH-reduction.tex](../../Xing/StAR-2/history/papers/QH-reduction.tex)，题为《把单模像的忠实商化为左强拟遗传代数》。以下“原稿”指这一份。

[LOCAL §§1–3](../Stable-AR-Codex/src/LOCAL/LOCAL-74d66058cb.md) 给出的接口为一般加性稳定等价的计数归约到自入射端，再把全部单模的像作为一组对象实现为某个 Morita 型稳定等价下的单模像。若采用这个项目输入，下面针对 Morita 型或具体 SMS 的结论可以作用于原计数问题。这里不要求原加性等价自然同构于后来得到的张量函子。

## 2. \(\mathcal V\) 在单个代数上的判定

[AR-Gorenstein IN7、IN9–IN14](../../Xing/StAR-1/AR-Gorenstein-extract.tex) 和 [LOCAL §4](../Stable-AR-Codex/src/LOCAL/LOCAL-74d66058cb.md) 采用的全称命题为
\[
    {\rm StAR}_k
    \quad\Longleftrightarrow\quad
    \text{每个 }R\in\mathcal V\text{ 自入射}.
\]
\(R\) 连通基本非半单，投射内射模有 \(r\) 种。要求有至多 \(r\) 项的族，模去投射内射分解后正交且各端环为 \(k\)，补投射内射后可滤过生成每个普通单模。与按不同内射包表述的等价见 LOCAL §4。[AR-Vd](../Stable-AR-Codex/src/SYN/AR-Vd.tex) 中的 \(r+1\) 及主导维数限制是另一种全称问题。

[第 01 篇](01-相对正交滤过族逐个删去投射内射项与自入射角.md) 不使用实现，给出每个 \(R\) 的等价条件
\[
        n(R)-r\le\sum_{B\ {\rm block\ of}\ R_{\rm Frob}}\big(n(B)-b(B)\big),
\]
其中 \(b(B)\) 为补投射滤过生成的稳定正交砖族的最小项数。故即使 \(R\) 本身是 wild，只要它的 Frobenius 部分没有 wild 块，用 tame 和实现两项输入即得 \(R\in\mathcal V\Rightarrow R\) 自入射。反例的缺额必须落在 wild 块上。还可进一步删去已匹配点，仅保留未匹配角。相同的自入射角和相同的 \(n(R)-r\) 给出相同的成员资格，故单独加复杂的外围关系无助于消除此缺额。

## 3. 忠实商上的拟遗传结构

给定单模像族 \(N=(N_i)_{1\le i\le n}\)，仍以 \(N\) 表各项直和，\(H=B/\operatorname{Ann}_B N\)，\(\mathfrak a=\operatorname{rad}H\)，\(m=n(B)\)。原稿主定理和 §§8–15 对任意 \(d\ge\operatorname{LL}(H)\) 得两端单模种数 \(n+(d-1)m,\ dm\)，正层的 \((d-1)m\) 个单模已匹配。原稿的双模提升见 §§2–7。若只要求 SMS 的计数，可只取右端分层，直接作中间扩张并补正层单模，见 [AR-Vd §§10–11](../Stable-AR-Codex/src/SYN/AR-Vd.tex) 和第 01 篇。

略去无效顶点的独立标量因子，忠实商和提升模为
\[
 D_{ij}=(\mathfrak a^{(j-i)_+}+L^i)/L^i,\quad
 L^i=\{b\in H:\mathfrak a^i b=0\},\qquad
 c_d(X)_i=X/\operatorname{soc}^i X,\qquad 0\le i,j<d .
\]
按层号升序，标准模有投射分解
\[
              0\to P_{i+1,a}\to P_{ia}\to\Delta_{ia}\to0 .
\]
逐行可见较高层投射模的迹就是第一项，且商只在本层有一个本标号的单模，其余因子均在低层。向 \(c_d(X)\) 取 Hom 得相邻商的自然满射，故有余标准滤过。这里 \(D\) 左强拟遗传。第零层角仍为任意的 \(H\)，其整体维数没有自动变有限。

原稿 §15 明确给出有标准滤过的充要条件 (21)。特别地，若每个 \(N_i\) 都是某个 \(He_a/\mathfrak a^t e_a\)，则顶标号不会重复，因为同顶的两个这种商之间有满射，在稳定范畴仍非零。每个顶都出现，故 \(n=m\)。原稿 §§16–19 给出 \(\operatorname{domdim}D\ge2\) 必须 \(H\) 自入射以及列重合条件。计数只用 \(H\) 自入射就够，因忠实性使 \(H\) 嵌入 \(N\) 的有限直和，自入射使之分裂，任何额外项都有来自某个 \(He_a\) 的非零顶箭。该论证也启发了第 06 篇对单个投射内射模的处理。

不能直接要求额外的标准滤过。原稿 §19 的 \(B=k[x,y]/(x^2,y^2)\)，\(N=\Omega k\) 有二维顶，\(H=B/(xy)\)，因而不满足标准滤过条件，且 \(\operatorname{domdim}D=0\)。即便在 wild 类也有同一障碍，取第 02 篇的 \(S_g\) 及整组单模的 \(\Omega\) 像，其中 \(\Omega S_g\) 的顶含 \(S_g\) 至少六份。原稿 §§20–23 的偶次合冲构造和 [QH-AR-lift 定理 1](../Stable-AR-Codex/src/P2/QH-AR-lift.tex) 的初段消失则是另外的扩大，不能与第 02 篇的统一二次自扩张非零直接并用。

## 4. 生成元自同态环与共同角

另见 [morita-ar-reductions 无分次构造](../Stable-AR-Codex/src/MOR/morita-ar-reductions.tex) 第 236–276 行。取全部截断投射基本化得到 \(A\oplus Z\)，另一端取 \(B\oplus Z^\star\)，其中 \(\star\) 去掉对应稳定像中的投射部分。两自同态环的对立仍有原单模计数差，因为非投射标号按同构类逐个相同。稿中由双模提升使它们 Morita 型稳定等价，一端是 ADR 代数，两端有限整体维数。这里的计数先按全部本原投射来读。对一般代数须另区分非投射单模。

[QH-AR-relative §5](../Stable-AR-Codex/src/P2/QH-AR-relative.tex) 允许在两边的非投射对象清单中预先放入有限个指定模再扩大。加回生成余生成元后有主导维数下界。删除两端的投射模时相应的两个角本来就有相同的标号数，差值在被删的部分。一端的左强拟遗传性和另一端的有限整体维数并不足以把两组标准模逐个转移。[QH-AR-mesh §§5–6](../Stable-AR-Codex/src/P2/QH-AR-mesh.tex) 将两组未匹配数写成二次 Ext 表及一次增量表的秩。[AR-QH-Hom §§1–3](../Stable-AR-Codex/src/SYN/AR-QH-Hom.tex) 给出判据。若较大端的未匹配数为 \(p\)，另一端为 \(q\)，在稿中所述未匹配角上
\[
        \operatorname{rank}_{\mathbb Q}\big(I_p+C(K-I_p)\big)\le q ,
\]
其中 \(C\) 按内射包的单底编号，\(K\) 用普通 Hom。非奇异即够，奇异不能推出计数不同。[QH-AR-common](../Stable-AR-Codex/src/P2/QH-AR-common.tex) 又给两组未匹配标号构造了共同左强拟遗传代数，其整体维数至多二，仍有两类开链要配平。这一节保留原稿输入，未逐篇独立证明提升和全部判据。

## 5. 两层合冲的误差

[QH-AR-trace 定理 1](../Stable-AR-Codex/src/P2/QH-AR-trace.tex) 在两边各添两个点再作相反方向移位，使单模像在两边的去底商上分别逐个忠实，同侧一次扩张全零。能令顶和底重数任意大，故无法同时用 §3 的截断单顶条件。按 [QH-AR-tails 定理 9 及 (19)–(21)](../Stable-AR-Codex/src/P2/QH-AR-tails.tex)，对调整后的 \(n,m\)，取 \(s\ge3\) 及连续两层合冲，得
\[
  2n=\operatorname{rank}_{\mathbb Q}\binom P U+
    \dim_{\mathbb Q} V(\ker P\cap\ker U)\le 2m+c_s.
\]
\(P,U,V\) 分别记录去底商上的覆盖、核的单项及非单项的实际重数。对同维数刚性模不能直接断言在同一不可约分支上。此处的独立性用固定源靶间微分的仿射空间。

后续 [StAR-completion (2)](../Stable-AR-Codex/src/P2/StAR-completion.md) 和 [StAR-nesting (5)](../Stable-AR-Codex/src/P2/StAR-nesting.md) 已给单层的精确差及跨层包含。按该文的单层记号，对 \(a=s+1\) 有
\[
         c_B(a)-c_{A^{\rm op}}(a)=2(n-m).
\]
反向须取对立上的对偶族。逐层新增数相等不能消掉初始差。第 04 篇给了无需实现的多组同时检测及刚性，但测试族越大，核标号也可能越多。在此处我优先考察完整性对忠实商、两侧同时存在的部分投射内射模及普通 Hom 的约束。
