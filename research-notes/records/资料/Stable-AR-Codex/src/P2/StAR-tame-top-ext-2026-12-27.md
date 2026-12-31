# 两端的顶映射与根基切分的高次扩张

2026 年 12 月 27 日，项目 2。右模，沿用[切分单射复核](StAR-tame-split-2026-12-27.md)。本篇需要实际加性稳定等价 $F$，不要求它线性或三角。根基切分同时在两端提供一张有限投射分解，二次扩张的位置有一个严格下降关系。尚未从它得到等数。

## 1　取顶的范畴

在 $B$ 上用 $\mathcal E$ 表示无投射项模的范畴，态射只保留普通模箭在顶上的作用。亦即
\[
 \mathcal E(M,N)=\operatorname{im}(\operatorname{Hom}_B(M,N)
            \longrightarrow\operatorname{Hom}_B(\operatorname{top}M,\operatorname{top}N)).
\]
因为经投射分解箭的顶为零，这是稳定范畴的商。设 $P_N=\mathcal E(-,N)$，在逆变加性函子范畴中是投射对象。每个函子在对象 $N$ 上取自然的 $k$ 向量空间值，用 $N$ 的标量自箭定义。特别 $P_{T_j}=\operatorname{Hom}_B(-,T_j)$。以下取 $i,j$ 为未匹配标号。写
\[
 U_i=X_iJ_A,\qquad L_i=\operatorname{top}_A X_i,\qquad
 V_i=F U_i,\qquad W_i=F\Omega_A L_i.
\]
以[切分单射复核 (1)](StAR-tame-split-2026-12-27.md)的普通短正合列
\[
             0\to W_i\longrightarrow V_i\xrightarrow{f_i} T_i\to0       \tag{1}
\]
标定 $W_i$。定义
\[
 R_i=\operatorname{im}(P_{V_i}\xrightarrow{f_i}P_{T_i}),\qquad
 Q_i=P_{T_i}/R_i .
\]
在稳定范畴的全部对象上，$R_i(M)$ 是经 $f_i$ 的箭组成的子空间。等价逆拉后，就是到 $X_i$、在 $A$ 的顶上为零的稳定箭。因 $U_i\to X_i$ 是普通包含，这个识别逐箭成立。故 $Q_i$ 拉回就是 $A$ 端可表的顶映射函子，靶为 $X_i$。这里的识别作加性函子解释。对 $B$ 的标量作用直接在 $B$ 侧计算，未使用 $F$ 的线性。

## 2　有限投射分解与二次扩张

记 $J=J_B$，
\[
 Z_0=T_i,\qquad Z_{2a+1}=V_iJ^a,\qquad Z_{2a+2}=W_iJ^a
                         \quad(a\ge0).
\]
则有有限投射分解
\[
 \cdots\longrightarrow P_{Z_3}\longrightarrow P_{Z_2}
       \longrightarrow P_{Z_1}\longrightarrow P_{Z_0}\longrightarrow Q_i\to0.       \tag{2}
\]
最后一支投射箭来自 $f_i$，其余均来自包含。确实 $Z_1\supseteq Z_2\supseteq Z_3\supseteq\cdots$，$Z_{a+2}=Z_aJ$ 对 $a\ge1$ 成立。从 $M$ 到 $Z_a$ 的箭在接到 $Z_{a-1}$ 后顶为零，恰要求它的像落在 $Z_{a+1}$，包括 $a=1$ 用 $f_i$ 的情形。逐点评价即得正合性。没有要求分解极小。也可把范畴限制在任何包含上述全部项的有限直和封闭清单上。若 $B$ tame，$a\ge3$ 的项都在 $\operatorname{add}\operatorname{Fac}J_B$ 内。

$Q_i(T_l)=k^{\delta_{il}}$。因 $f_i$ 不是分裂满射，$R_i(T_l)=0$。故 $\dim\operatorname{Hom}(Q_i,Q_j)=\delta_{ij}$。此外
\[
                 \operatorname{Ext}^1_{\mathcal E}(Q_i,Q_j)=0.          \tag{3}
\]
将 (2) 送入 $Q_j$，只须看 $Q_j(V_i)\to Q_j(W_i)$。在 $A$ 上它把 $U_i\to X_j$ 的顶映射与覆盖的限制 $\Omega_A L_i\to U_i$ 的顶映射预合成，后者是满的。这里可用极小弱核的唯一性作源换基。因而此箭为单。

设 $h_i$ 为非零 $R_i(M)$ 的最小普通 $B$ 长度 $\ell_B(M)$。这就是[严格下降稿 (3)](StAR-relative-height-2026-12-27.md)的 $h(i,U_i)$。有
\[
 \boxed{\quad
 \operatorname{Ext}^2_{\mathcal E}(Q_i,Q_j)\ne0
                 \ \Longrightarrow\ h_j<h_i .\quad}                 \tag{4}
\]
更精确地，任选 $N\subseteq V_i$ 满足 $f_i(N)\ne0$、$\ell_B(N)=h_i$，置 $K=N\cap W_i$。有维数界
\[
 \dim\operatorname{Ext}^2_{\mathcal E}(Q_i,Q_j)
              \le \dim R_j(K)-\dim\operatorname{im}(R_j(W_i)\to R_j(K)).           \tag{5}
\]
**证明。** 最短见证可换成到 $V_i$ 的箭的像。若 $N$ 顶长大于一，再取顶中一个仍映满 $T_i$ 的单方向的原像，即可缩短。故 $K=NJ\subseteq V_iJ$ 而 $\ell_B(K)=h_i-1$。二次上闭链用 $w:W_i\to T_j$ 代表，条件为 $w|_{V_iJ}\in R_j(V_iJ)$，所以 $w|_K\in R_j(K)$。换代表造成 (5) 右端的分母，二次上边界来自 $V_i\to T_j$，限制到 $K$ 为零。若该商像为零，减去一支 $R_j(W_i)$ 中的箭可使 $w|_K=0$。在 $V_i=W_i+N$ 上按 $W_i$ 用 $w$、按 $N$ 用零延拓，即知它为边界。这给出所述单射。特别 (4) 成立。即使 $N$ 不在投射分解所用的清单内，此证明仍然有效。$\nu$ 保持 (1) 的族、普通长度及 (5) 的维数，故下降在轨道之间也成立。

## 3　与切分列的关系及高次的具体限制

设 $J_*$ 是在 $B$ 端分裂群取普通根基的算子，$\mathbf j_i=\langle V_i\rangle-\langle W_i\rangle$。分解 (2) 的投射交错类为
\[
        [P_{T_i}]-(1-J_*)^{-1}\mathbf j_i ,                         \tag{6}
\]
第二项仍以可表对象标示，逆是有限和。对任一有限值函子 $G$，这是可直接求值的 Euler 公式。因此把 $G=Q_j$ 代入并不能只截到 (4)。高于二次的项使用不同的子模。

对 $a\ge2$，有精确描述
\[
 \operatorname{Ext}^{a}_{\mathcal E}(Q_i,Q_j)=
 \frac{\operatorname{im}(\operatorname{Hom}_B(Z_a,T_j)\to
               \operatorname{Hom}_B(Z_{a+1},T_j))\ \cap\ R_j(Z_{a+1})}
      {\operatorname{im}(R_j(Z_a)\to R_j(Z_{a+1}))}.                   \tag{7}
\]
这是把代表限制到 $Z_{a+1}$。限制的核恰好等于从 $Z_{a-1}$ 来的箭，因为 $Z_{a+1}=Z_{a-1}J$，在半单顶上可以延拓。选 $a=2$ 时 (5) 又把测试缩到最短见证的根基。对 $a\ge3$，$Z_{a-1}/Z_a$ 可能远大于单模，原来的 $N$ 不再自动张满该商，不能照搬延拓。

更一般地，若 $N\subseteq Z_{a-1}$ 且 $N+Z_a=Z_{a-1}$，则 (7) 可再限制到 $NJ$ 以得到和 (5) 同型的单射，需选择 $N$ 使 $N\cap Z_a=NJ$。这总可用 $Z_{a-1}/Z_{a+1}$ 中 $Z_a/Z_{a+1}$ 的一个补空间、提升其基并取生成模实现。因为 $Z_{a-1}J=Z_{a+1}$，生成模的顶映到 $Z_{a-1}/Z_{a+1}$ 正好为该补空间且为单。故仅当这类 $N$ 的最短 $NJ$ 长度不及 $h_j$ 时即可直接推出消失。这一长度并未在一般情况下受 $h_i$ 控制。

