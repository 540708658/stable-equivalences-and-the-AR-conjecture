# 稳定 AR 猜想与同调条件（节选）

2026 年 12 月 16 日 · 待独立复核

固定代数闭域 $k$，代数有限维，默认左模，$D=\operatorname{Hom}_k(-,k)$。目标是稳定等价保持非投射单模种数。一般加性版本记为 StAR，Morita 型版本记为 $\mathrm{StAR}_{\rm M}$。第一节讨论 Morita 型稳定等价，推广到一般加性版本还需另一项归约。

## 1. 只比较一个 1-Gorenstein 代数的左右正则模

设 $\Lambda$ 连通基本，左右自内射维数均为 1，两侧均无投射单模。对 $R=\Lambda,\Lambda^{\rm op}$ 写极小内射分解
$$
0\to {}_RR\to I_R^0\to I_R^1\to0.
$$
令 $S_R,T_R$ 分别为两项的 socle 去掉重复单模后的直和，$b_0(R)$ 为 $S_R$ 的单模种数。两侧均要求
$$
\operatorname{Ext}^1_R\big(S_R\oplus D\operatorname{Ext}^1_R(T_R,R),T_R\big)=0. \tag{*}
$$
为缩短证明，可再要求 $S_\Lambda$ 与 $DS_{\Lambda^{\rm op}}$ 的成员恰好不交地分割全部左单模。

**候选等价。** $\mathrm{StAR}_{\rm M}$ 等价于上述代数均有 $b_0(\Lambda)=b_0(\Lambda^{\rm op})$。这是在数能嵌入投射模的单模种数，也就是该范围内的 Gorenstein 投射单模种数。重数不计。

**保留差值。** 一般 Morita 型输入先去半单块、取 Frobenius 部分。给定无半单块的基本自入射代数间的 Morita 型稳定等价，设从 $B$ 到 $A$ 的双模为 $P_0$。取
$$
P=P_0\oplus(A\otimes_k B)^{\oplus2},\qquad
\Lambda=\begin{pmatrix}A&P\\0&B\end{pmatrix}.
$$
新增投射双模项保持稳定函子并连接两块。左右正则模的底分别识别出 $A,B$ 两块，故 $b_0(\Lambda)-b_0(\Lambda^{\rm op})=n(A)-n(B)$，其中 $n$ 数全部单模。

**逆向论证（待复核）。** 按两族底分点。$(*)$ 的第一部分消去一个方向的箭，恢复三角矩阵形。用自内射维数上界验证两角自入射、$P$ 两侧投射。将第二部分翻译成张量函子与伴随的余单位核在每个单模上取投射值，再用双模投射覆盖证明核本身为投射双模。两侧都要做。

## 2. 相对稳定正交族与一个局部障碍

对连通基本非半单代数 $R$，令 $\mathcal P$ 为投射内射模，$r$ 为其不可分解对象种数。定义 $R\in\mathcal V$ 为存在 $m\le r$ 个模 $X_i$，满足
$$
\dim_k\big(\operatorname{Hom}_R(X_i,X_j)/[\mathcal P](X_i,X_j)\big)=\delta_{ij},
$$
且每个左单模 $L$ 都可补上某个 $P_L\in\mathcal P$，使 $L\oplus P_L$ 有以 $X_i$ 为层商的有限滤过。商仅模掉经过投射内射模分解的箭。

**跨稿推论。** 沿用一般稳定计数归约，StAR 等价于对所有满足
$$
R\in\mathcal V,\quad n(R)-r\le3,\quad
\max\{\operatorname{Findim}R,\operatorname{Findim}R^{\rm op}\}\le1
$$
的 $R$，右模奇异范畴中半单商的自同态空间有限维。Findim 计任意模。

**关键依赖。** 原稿主张 StAR 成立时 $\mathcal V$ 中每个代数自入射。若计数失败，复制放大差值后可对指定 $C$ 构造
$$
R=\begin{pmatrix}C&(C\otimes_k gT)^{\oplus2}\\0&T\end{pmatrix}\in\mathcal V ,
$$
其中 $T$ 自入射，$g$ 是指定幂等元，且 $n(R)-r=n(C)+2$。这一步需核查，任取 $T,g$ 并不保证属于 $\mathcal V$。

取 $C=k\langle x,y\rangle/(x,y)^2$。唯一单模 $U$ 满足 $\Omega U=U^{\oplus2}$，奇异自同态空间是矩阵空间沿 $f\mapsto f\otimes 1_2$ 的余极限，故无限维。分块限制与诱导的误差为投射模，右模奇异范畴保留 $C$ 的奇异范畴为直因子。两角的大有限维数均为零，三角分解给出两侧上界 1。

**原稿定位。** 第一节见《AR-Bass》BN1–7、18–19，第二节见《AR-Gorenstein》IN7、IN9–14 与《AR-acyclic》AK29–31。目前尚未证明一般稳定 AR。
