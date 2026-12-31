# 去底商和投射顶底置换相同则全部 sms 原样对应

项目 2，2026 年 12 月 28 日。研究证明，尚待独立复核。这个结论直接允许在同一去底商上另外选择投射单底的乘法。没有取伴随分次，也不要求乘法变动形成平坦族。

## 1　主定理

设 $k$ 为代数闭域，$A,A'$ 为两个基本有限维自入射 $k$ 代数，均无半单块。使用有限生成右模。固定标号和一个代数同构，将两端去底商识别为
\[
                  \Lambda=A/\operatorname{soc} A
                        =A'/\operatorname{soc} A'.
\]
记 $S_v$ 为第 $v$ 个单模，假定两端投射盖 $P_v,P'_v$ 具有相同的底标号 $\pi v$。该假设应当单独检查。约化模指不含投射直和项的模。这些模恰是有限维 $\Lambda$ 模，因为单底上的非零像会给出投射的分裂嵌入。

**定理。** 有以下三项结论。

1. 若 $X$ 在固定维数向量的 $\Lambda$ 模簇中轨道开，则
\[
       \Omega_A X\simeq\Omega_{A'}X,\qquad
       \Sigma_A X\simeq\Sigma_{A'}X
                           \quad\text{作为 }\Lambda\text{ 模}.        \tag{1}
\]
对每个约化模 $Y$ 有
\[
 \begin{split}
        p_A(Y,X)&=p_{A'}(Y,X),\qquad p_A(X,Y)=p_{A'}(X,Y),\\
        h_A(Y,X)&=h_{A'}(Y,X),\qquad h_A(X,Y)=h_{A'}(X,Y).           \tag{2}
 \end{split}
\]
$p$ 数经投射分解的普通箭的维数，$h$ 数稳定 Hom 维数。
2. 两端的 simple-minded systems（sms）作为 $\Lambda$ 模同构类的有限子集**完全相同**。取任一这样的族 $\mathcal X$，每个约化模在两端的最短 $\mathcal X$ 重数列相同。该族的每个整数合痕移位也逐项同构，两端在这族上的 Nakayama 置换相同。
3. 若 $A'$ 上所有 sms 均有 $n$ 项，则对任意自入射 $B$，普通加性等价 $\underline{\operatorname{mod}} A\simeq\underline{\operatorname{mod}} B$ 蕴涵 $s(B)=s(A)=n$。这里 $s$ 只计非投射单模。该步不要求给出 $A'$ 到 $B$ 的稳定等价。

前两项不要求 tame。第三项中的 $A'$ 可以是与 $A$ 共用去底商和置换、有合适分次的 tame 自入射代数。定理没有给出两稳定范畴的等价，(2) 也没有声称所有箭的投射分解子空间本身相同。

## 2　关键的换基群

固定半单顶 $T$，记 $P=P_A(T), P'=P_{A'}(T)$。写
\[
 Q=P/\operatorname{soc}P=P'/\operatorname{soc}P',\quad
 H=\operatorname{rad}Q,\quad W=\operatorname{rad}P,\quad
 W'=\operatorname{rad}P'.
\]
$Q$ 为 $\Lambda$ 上同一顶的投射盖。$W$ 和 $W'$ 分别为 $P,P'$ 中被各自代数底理想消去的最大子模。逐个投射项看，根基外的元素生成整个不可分解投射，不能被底理想消去。因而 $W=\operatorname{Hom}_A(\Lambda,P)$，是 $\Lambda$ 上的内射模，其底与 $P$ 相同。另一端同理。同一 $\pi$ 保证存在 $\Lambda$ 模同构 $c:W\to W'$。它在两边模去底后给出
\[
                    g:H\longrightarrow H.
\]
$g$ 未必由 $Q$ 的自同构限制而来。所需的是它正规化子群
\[
   G=\operatorname{im}\big(\operatorname{Aut}_\Lambda Q
                                 \longrightarrow\operatorname{Aut}_\Lambda H\big).
                                                                    \tag{3}
\]

**引理。** 在 $H=W/\operatorname{soc}W$ 上，$\operatorname{Aut}_\Lambda W$ 的像恰为 $G$。对 $W'$ 也成立，故 $gGg^{-1}=G$。

**证明。** 给定 $Q$ 的任一自同构，其与 $P\to Q$ 的复合可沿此满射提升为 $P$ 的自箭。在顶上可逆，故提升可逆。限制到 $W$ 再模底，得到给定的 $H$ 上作用。反过来，$W$ 的任一自同构是 $A$ 线性的，接入 $P$ 后沿 $W\subset P$ 延拓为 $P$ 的自箭。此自箭在全部底上可逆，所以核为零，进而是自同构。下降到 $Q$ 后，实现同一个 $H$ 上的作用。两端对称证明，最后用 $c$ 共轭。该证明也覆盖 $H$ 有零直和项的情况。

## 3　投射盖的开轨道和核

设 $X$ 满足第一项的开轨道条件，$T=\operatorname{top}X,\ U=XJ_\Lambda$。从 $\Lambda$ 投射盖 $Q\to X$ 限制得到满射 $f:H\to U$。考虑不可约开集
\[
                  \mathcal O=\{w\in\operatorname{Hom}_\Lambda(H,U):
                                                  w\text{ 满}\}.
\]
在其中，$Q/\ker w$ 与 $X$ 同构的点恰好是一条 $\operatorname{Aut}_\Lambda U\times G$ 轨道。一方面两种换基均不改变商同构类。另一方面商同构可提升为 $Q$ 的自同构，因为两商均以 $Q$ 为投射盖。使两个核对应后，余下差别只是 $U$ 的自同构。

这条轨道开。具体地，对各顶点固定 $Q$ 中顶的基提升，把 $Q/\ker w$ 的向量空间统一写作 $T\oplus U$。根基元素在 $U$ 上照旧作用，在顶基上的作用则是原来在 $Q$ 上的根基像再施 $w$。故得到到固定维数向量模簇的正则映射，所求轨道是 $X$ 开轨道的逆像。

由 §2，$w\mapsto w g^{-1}$ 是 $\mathcal O$ 的自同构，且把上述群的一条轨道送到一条轨道。不可约空间至多有一条开轨道，所以 $f g^{-1}$ 与 $f$ 同轨。特别有 $r\in G$ 使
\[
                         r g(\ker f)=\ker f .                        \tag{4}
\]
$\Omega_A X$ 是 $\ker f$ 在 $W$ 中的完整原像，$\Omega_{A'} X$ 是相同子空间在 $W'$ 中的完整原像。由 §2 取实现 $r$ 的 $W'$ 自同构，接在 $c$ 之后。由 (4) 正好限制成两核的 $\Lambda$ 模同构。对反代数和 $D_k X$ 应用同一证明，因对偶保持开轨道，得到余合痕同构。

对任意约化 $Y$，每支经投射分解的 $Y\to X$ 都可沿 $P\to X$ 提升。故
\[
       p_A(Y,X)=\dim\operatorname{Hom}_\Lambda(Y,W)-
                            \dim\operatorname{Hom}_\Lambda(Y,\Omega_A X).
\]
得到第一方向的 (2)。对偶得到第二方向。普通 Hom 均在 $\Lambda$ 上计算，稳定维数也就相同。


## 4　sms 的生成性怎样传递

$\mathcal X=(X_i)_{i=1}^m$ 是 $A$ 上的 sms，取稳定正交砖且经有限扩张、有限直和及直和项生成的定义。每个 $X_i$ 在约化模簇上都有开轨道。这一步与 tame 第 26 稿 §1 一致，下面列出证明以标清不要求刚性。

固定测试源 $X_j$，当靶 $M$ 在 $\Lambda$ 模簇上变化时，普通 Hom 维数上半连续。$p_A(X_j,M)$ 是对 $P(X_j)\to X_j\to I(X_j)$ 的复合施行 $\operatorname{Hom}_A(-,M)$ 的秩，源靶均为固定顶点向量空间的和，故下半连续。因此所有 $h_A(X_j,M)$ 同时不超过它们在 $M=X_i$ 的值的条件是开的。取此邻域。非零约化模一定被某个 $X_j$ 检出，否则按扩张生成，恒等箭也为零。故在此邻域 $h_A(X_i,M)=1$。再缩小邻域使 $\dim\operatorname{Hom}_A(X_i,M)$ 不增且 $p_A(X_i,M)$ 不降，则二者只能保持原值。在常秩的普通 Hom 方程中用非零子式消元，局部选取在 $X_i$ 处等于恒等的箭 $X_i\to M$。可逆仍是开条件，得到所需开轨道。

由 (2)，$\mathcal X$ 在 $A'$ 上仍稳定正交，且仍检测每个非零对象。下面从检测推到有限生成时，须用重数，检测本身没有这一步的效力。

令 $d(M)$ 是 $A$ 上最短 $\mathcal X$ 旗的重数列。记 $E$ 的第 $v$ 列为 $d(S_v)$，$D$ 的第 $i$ 列为 $\mathbf e_i+d(\Sigma_A X_i)$，$[M]$ 表示普通组成列。由[重数缺额稿 §§1–3](StAR-sms-defect-2026-12-26.md)，对含投射项的普通模也有
\[
                       d(M)=E[M]-D\,(p_A(X_i,M))_i.                \tag{5}
\]
所用输入是三角 $L\xrightarrow f M\to N\to\Sigma L$ 满足
$d(L)+d(N)-d(M)=D\,(\dim\ker\mathcal T(X_i,f))_i$，以及普通短列的投射分解缺额。由普通组成列即得 (5)。该稿的直接证明适用于此处的右模，或整体取反代数。

在 $A'$ 上定义
\[
                       d'(M)=E[M]-D\,(p_{A'}(X_i,M))_i.
\]
在约化模上，$d'=d$ 由 (2) 成立。在两边对应投射模上亦相等，因为组成列都是共同去底商的投射列加相同的单底，$\operatorname{Hom}(X_i,P_v)$ 由底标号及 $[X_i]$ 决定。故 $d'$ 在投射模上为零，在稳定非零对象上为非零非负整列，且 $d'(X_i)=\mathbf e_i$。

取 $A'$ 上稳定非零的任一 $X_i\to M$。补成三角 $X_i\to M\to N\to\Sigma_{A'}X_i$，用普通短列 $0\to X_i\to M\oplus P'\to N\to0$ 实现，允许在普通项中分裂投射。因首箭在每个 $\mathcal T_{A'}(X_j,-)$ 上单，投射分解缺额为零，故
\[
                       d'(N)=d'(M)-\mathbf e_i .
\]
上式来自 $d'$ 的定义，尚未假定目标端已生成。反复用检测取箭，坐标和每步减一，故有限步归零。于是得到生成性及最短重数相同。交换两端完成集合相等。

合痕、余合痕把 sms 送到 sms，故 (1) 可以逐次使用。为核对 Nakayama 的作用，用 $\nu$ 置换 sms 的结论，见 [Chen–Xing–Zhang，引理 2.5](https://arxiv.org/pdf/2612.34085#page=5)。若 $\nu_A X_i=X_j$，则 $\mathbb S_A X_i=\Omega_A X_j$。由 (2) 与 Serre 对偶，在两个代数上计算 $h(X_i,\Omega X_l)$ 均相同，在第一端等于 $\delta_{lj}$。第二端 $\nu_{A'}X_i$ 同样在该族内，由这些数读出其标号也是 $j$。这里比较共用 $\Lambda$ 和 $\pi$ 的两端，未把普通加性等价当作识别稳定孤立部分的置换。

## 5　计数应用和范围

实际普通加性稳定等价的单模原像形成 sms。非孤立部分用[切分复核稿](StAR-tame-split-2026-12-27.md)的极小弱核、锥对象恢复，将单模旗逐步转回。稳定孤立块是半单稳定范畴，逐个取其不可分解稳定对象，直接计数。孤立单模数可在普通加性等价下加回，跨该等价不识别孤立点上的 $\nu$ 循环型。故第三项成立。

若 $A$ tame，则 $A'$ 也是 tame，因为两端非投射不可分解模由同一 $\Lambda$ 的模给出。若 $A'$ 满足 tame 第 25、26 稿的非零单底次数条件，或第 38–39 稿的分歧提升条件，则可把这些关于 **任意 sms** 的结论用到 $A$，再得到任意自入射普通加性等价端的计数。需要对所用分次或提升定理分别核查条件。只有关于实际等价的特例定理一般不能通过 §4 直接移用。

本稿独立消去的是**同一去底商和同一置换下的单底乘法变形**。尚未证明任意 tame 自入射代数的去底商都能这样完成到一个可计数的自入射代数。也没有主张给定两端的全部稳定 Hom 维数或稳定范畴相同。

