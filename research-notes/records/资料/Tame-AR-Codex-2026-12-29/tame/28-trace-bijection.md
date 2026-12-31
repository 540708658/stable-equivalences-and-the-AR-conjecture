# 有限清单上的完美整数配对与去底重数

2026 年 12 月 27 日。本文给出一个不依赖曲面或分次的降维。它把[第 17 稿](17-before-cartan.md)中的稳定复合秩矩阵 $N$ 换成约化原像**模去整个底以后各个不可分解直和项的重数矩阵**。两者的整行格完全相同。证明给出两份对偶清单上逐项的双射以及一张幺模整数矩阵。

## 1. 两份清单

设 $A$ 为代数闭域上的有限维基本自入射代数，无半单块。用右模，$J=\operatorname{rad} A$。$\mathcal D=\operatorname{ind}\operatorname{Fac} J$，即投射根基的有限直和的不可分解商。对偶地，$\mathcal E=\operatorname{ind}\operatorname{Sub}(A/\operatorname{soc} A)$。各自按同构类列一次。记单模族为 $\mathcal S$，令
\[
 \mathcal W=\Omega\mathcal S,\quad \mathcal V=\Sigma\mathcal S,\quad
 \mathcal D_0=\mathcal D\setminus\mathcal W,\qquad
 \mathcal E_0=\mathcal E\setminus\mathcal V .
\]
这里 $\mathcal W$ 是 $\operatorname{rad}P_a$ 全体，$\mathcal V$ 是 $I_a/\operatorname{soc}I_a$ 全体。两份清单都含全部单模。任一单模是某个投射根基的商，因为箭图每个点有入箭，否则对应的内射为单模。对偶地每个单模嵌入某个内射模去底后的商。

tame 时两份清单都有限，使用 [Chen–Chen–Wen–Xia，Proposition 5.2、Remark 5.3](https://arxiv.org/pdf/2611.41684#page=24) 和对偶。第 2 节的双射无需有限性。

用 $\langle-\rangle$ 表示直和项重数列。若 $Z$ 无投射项，则
\[
            J_Z=ZJ\in\operatorname{add}\mathcal D_0,\qquad
            H_Z=Z/\operatorname{soc}Z\in\operatorname{add}\mathcal E_0 .
\]
第一件是由投射盖在根基上的限制得到的商。若 $\operatorname{rad}P$ 嵌入 $ZJ$，将其到 $P$ 的包含沿 $Z$ 延拓，因 $Z$ 约化，延拓的像落在 $\operatorname{rad}P$。这迫使包含分裂，但非零直和项不可能含于 $ZJ$。第二件用对偶。

反之 $\mathcal D_0$ 的每一件 $R$ 都可写成某个约化模的根基。任取满射 $\operatorname{rad}P\to R$，它在每个投射根基的底上为零，否则单底会迫使该项分裂单入 $R$。分裂性仍用延拓到投射的论证。故将 $P$ 模去该满射的核便得到所求约化模。对偶地，$\mathcal E_0$ 的每一件都为某个约化模模去底。构造中若有单模直和项可以删去。

## 2. 逐项双射

有互逆且与 Nakayama 置换交换的双射
\[
 \boxed{\quad
    \mathcal E_0\longrightarrow\mathcal D_0,\quad H\mapsto R_H=(\Omega H)J,
   \qquad
    \mathcal D_0\longrightarrow\mathcal E_0,\quad
                 R\mapsto H_R=(\Sigma R)/\operatorname{soc}(\Sigma R).
 \quad}                                                            \tag{1}
\]
先在加性闭包上验算。写 $H=Z/\operatorname{soc}Z$，其中 $Z$ 约化且无单模直和项。$Z\to H$ 不改变顶，取同一个投射盖的源 $P$，则 $\Omega H$ 是 $\operatorname{soc}Z$ 的原像。置 $K=\Omega Z$，有
\[
        R_H=\operatorname{tr}_{\mathcal D}K
             :=\sum_{Y\in\mathcal D,\ f:Y\to K}\operatorname{im} f.    \tag{2}
\]
事实上只需对投射根基的箭求和。任一 $\operatorname{rad}P'\to K$ 接入 $P$ 后延拓为 $P'\to P$，延拓像乘 $J$ 落入 $K$，故像在 $\Omega H$。反过来用投射满到 $\Omega H$，其根基的像就是 $R_H$ 且在 $K$ 内。

$K$ 含 $P$ 的全部底，$\mathcal D$ 含单模，由 (2) 知 $R_H$ 也含全部底。因此 $P=I(R_H)$。又有
\[
                  \{x\in P:xJ\subseteq R_H\}=\Omega H.             \tag{3}
\]
包含 $\Omega H$ 由定义，反包含因 $R_H\subset K$。由 (3) 知 $H_{R_H}=P/\Omega H=H$。

反向取 $R=ZJ$，同样去掉 $Z$ 的单模项。此时 $R$ 含 $Z$ 的底，内射包相同，记为 $I$。$\Sigma R=I/R$ 不能有简单直和项，否则 $R$ 会有 $\Omega S$ 项。故 $I$ 是 $H_R$ 的投射盖，$\Omega H_R=\{x\in I:xJ\subseteq R\}$。它含 $Z$，于是
\[
                  R=ZJ\subseteq(\Omega H_R)J\subseteq R .
\]
这证明互逆。两种操作都保持直和，互逆也就保存并反映不可分解性。特别地，在有限情形 $|\mathcal D|=|\mathcal E|$。

## 3. 完美整数配对

假设 $\mathcal D$ 有限。令 $H_{\mathcal D}$ 为普通 Hom 维数方阵，行源列靶。则
\[
                             H_{\mathcal D}\in\operatorname{GL}_{|\mathcal D|}(\mathbb Z).
\]
证明如下。对每个 $L\in\mathcal D$，取从 $\mathcal D$ 各件到 $L$ 的全部根基箭的基合成 $f:E\to L$。$\operatorname{Hom}_A(Y,f)$ 的像维数为 $\dim\operatorname{Hom}_A(Y,L)-[Y=L]$，此处用代数闭性。其核由 $\operatorname{Hom}_A(Y,\operatorname{tr}_{\mathcal D}\ker f)$ 给出。迹是清单中模的有限直和的商，所以仍在加性闭包。这样每个标准列都是普通 Hom 矩阵列的整数线性组合，得证。

对 $Y\in\mathcal D\setminus\mathcal S$、$H\in\mathcal E_0$ 定义
\[
 K(Y,H)=\dim\operatorname{Hom}_A(Y,\operatorname{rad} I(R_H))
                      -\dim\operatorname{Hom}_A(Y,R_H).
\]
这是非负的幺模矩阵。事实上把 $H_{\mathcal D}$ 的列分成 $\mathcal W$ 和 $\mathcal D_0$，前者保留，后者每列由它的内射包根基列减去自身列，最后按 (1) 重排。把单模行放在最前，左上块为置换阵，右上块为零。右下块就是 $K$，所以幺模。

更重要的是，对任意约化 $Z$，有
\[
 \boxed{\qquad
       \big(p_A(Y,Z)\big)_{Y\in\mathcal D\setminus\mathcal S}
                          = K\langle Z/\operatorname{soc}Z\rangle .
 \qquad}                                                            \tag{4}
\]
对 $Z$ 的单模直和项两边全零，故可假定没有这种项。对 $P\to Z$ 取 $\operatorname{Hom}_A(Y,-)$，像就是经投射分解的箭，核为 $\operatorname{Hom}_A(Y,\Omega Z)$。第一项亦即 $\operatorname{Hom}_A(Y,\operatorname{rad}P)$，因为 $Y$ 约化。第二项按 (2) 等于 $\operatorname{Hom}_A(Y,R_{H_Z})$。又 $P=I(R_{H_Z})$，故得 (4)。转到反代数可用所有 $Y\in\mathcal E\setminus\mathcal S$ 测 $p_A(Z,Y)$，完整且整地恢复 $\langle ZJ\rangle$。

## 4. 与稳定复合秩逐列对齐

取任意有限的约化族 $Z_1,\dots,Z_m$，记
\[
                 Q=(\langle Z_i/\operatorname{soc}Z_i\rangle)_i .
\]
令 $U$ 的行由 $i$ 编号，列为 $Y\in\mathcal D$，条目是 $p_A(Z_i,Y)$。则 $U$ 的非单模列部分转置后为 $K$ 乘 $Q$，其中须对 $\mathcal E_0$ 的坐标再施加一次 $\nu$ 置换，因为 $p_A(Z_i,Y)=p_A(Y,\nu Z_i)$。这不影响幺模性。单模列全零。

再取[第 14 稿 §3](14-finite-relations.md)的整核基
\[
 c_Y=\langle Y\rangle-\langle Y/\operatorname{soc}Y\rangle
        -\langle W\rangle+\langle W/\operatorname{soc}Y\rangle,\quad
 W=\operatorname{rad}I(Y),\quad Y\in\mathcal D_0.
\]
它与普通单模列合成整基。故 $N=-U(c_Y)_Y$ 满足
\[
                             N^{\mathsf T}=K' Q
                         \quad\text{某个幺模 }K'.                    \tag{5}
\]
该 $K'$ 只依赖 $A$ 和基次序，与测试族无关。因此 (5) 不仅保秩，在每个特征和每个素数幂的模数下都保留同一个行模。若 $Z_i$ 无单模项，$N_{iY}$ 即从 $Z_i$ 到 $Y$ 的稳定箭中经单模分解的子空间维数。单模测试行按原定义为零。

## 5. 计数上的新写法

现在令 $Z_i=X_i$ 为实际等价的对端单模原像，记 $T_*=(t_A X_i)_i$ 并将匹配列置零。由[第 17 稿 (4)、(6)](17-before-cartan.md)得到
\[
 s(B)-s(A)
 \le \operatorname{rk}(\langle X_i/\operatorname{soc}X_i\rangle)_i
                                      -\operatorname{rk} T_* .       \tag{6}
\]
对偶地可用 $\langle X_iJ\rangle$ 的秩减非匹配底重数秩。所有秩可在同一任意域上取，也可在特征零按 $\nu$ 特征空间取。这里 $T_*$ 本来就是对 (6) 的第一张矩阵逐列取普通顶所得。

尤其若这些去底商所张成的分裂群子空间中，普通顶重数已经单射，就给出 $s(B)\le s(A)$。本稿的实质是 (1)–(5) 的整数识别，可把有限清单上的所有投射分解测试替换成通常的直和分解。单独的 (6) 尚未迫使右端为零。
