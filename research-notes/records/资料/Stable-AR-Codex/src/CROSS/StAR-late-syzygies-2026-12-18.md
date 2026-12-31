# 稳定 AR 猜想与一个顶点上的合痕同构界

2026 年 12 月 18 日。工作稿。局部计算独立成立。关于稳定 AR 猜想的推论采用 [12 月 16 日旧稿 §§1、2、4](../LOCAL/LOCAL-74d66058cb.md) 的两个前置结论，本文没有重新审定实现定理。

## 1　结论和意义

固定代数闭域 $k$，代数有限维。$\mathrm{StAR}_k$ 表示一般稳定等价保持非投射单模同构类数。先用有限生成左 $R$-模，记号 $\phi_L(R)$ 表示左模的 Igusa–Todorov 维数，即所贴稿件按右模记号的 $\phi\operatorname{-dim}(R^{op})$。$\mathrm{Findim}_L$、$\mathrm{Findim}_R$ 取左右任意生成模。记 $J_R=\operatorname{rad}R$。

设 $R$ 连通、基本、非半单，$n(R)$ 数单模，$r(R)$ 数不可分解投射内射模，$q(R)=n(R)-r(R)$。沿用旧稿的 $\mathcal V$。要求存在 $a\le r(R)$ 个模 $X_i$，满足
$$
\dim_k\big(\operatorname{Hom}_R(X_i,X_j)/\mathcal I_R(X_i,X_j)\big)=\delta_{ij},
$$
且每个左单模补上某个投射内射模后，有层商取自 $X_i$ 的普通有限滤过。$\mathcal I_R(X_i,X_j)$ 只取经投射内射模分解的箭。

**在旧稿的前置结论下，以下三条等价。**

1. $\mathrm{StAR}_k$ 成立。
2. 对每个 $R\in\mathcal V$，只要 $q(R)\le1$ 且 $\mathrm{Findim}_L(R)=\mathrm{Findim}_R(R)=0$，就有 $\phi_L(R)<\infty$。
3. 只考虑第 2 条中 $q(R)=1$ 的代数。记唯一的非内射不可分解投射为 $P$，其顶为 $S$，再要求
   $$
   J_R^3P=0,\qquad J_R^2P=\operatorname{soc}P\simeq S^{\oplus3},
   \qquad \dim_k\operatorname{Ext}^1_R(S,S)=3.
   $$
   对每个这样的 $R$，存在 $t_R\ge0$，使得对任意一对**不可分解**左模 $M,N$，若组成因子全是 $S$ 且 $J_R^2M=J_R^2N=0$，则
   $$
   M\simeq N\text{ 于 }D_{\mathrm{sg}}(R\text{-mod})
   \quad\Longrightarrow\quad
   \Omega_R^{t_R}M\simeq\Omega_R^{t_R}N\text{ 于 }\underline{R\text{-mod}} .
   $$

第 2 条可换为两侧 $\phi$ 维数都有限。第 3 条的界可以依赖 $R$，却不能依赖模对。这里没有限制两个模的顶的维数。

**评价。** 第 3 条把检测对象缩到了一个顶点上的 Loewy 长度至多二的不可分解模。代价是仍要利用 $\mathcal V$ 的全局滤过条件。若 $\mathrm{StAR}_k$ 成立，第 3 条中的代数根本不存在。故这条归约本身没有排除新的稳定 AR 反例，也不能从两侧大有限维数为零推出所需的界。

## 2　一个独立的局部计算

以下构造可在任意域上做。用两族模的合痕逐步降低下标的思路可参照 [Barrios–Mata，例 54](https://arxiv.org/pdf/1911.02325#page=13)。下面直接给出所用交换局部代数和全部计算，不主张例子的文献首创性。

令 $C$ 有基 $1,a,b,c,d,e$。除单位作用外，仅有以下非零乘积
$$
a^2=b^2=c^2=d,\qquad ac=ca=e .
$$
写 $J=J_C$。三次根基乘积全零，$J^2=kd\oplus ke=\operatorname{soc}C$。确实，对 $\alpha a+\beta b+\gamma c$ 先乘 $b$ 再分别检验乘 $a$，可知被 $J$ 杀掉要求三个系数全零。

对 $(x,y)=(a,b)$ 或 $(b,c)$、$r\ge1$，在自由左模 $C^r$ 中取基 $t_1,\ldots,t_r$，写
$$
L_r(x,y)=C^r/\left(J^2 C^r+\sum_{i=1}^{r-1}k(yt_i-xt_{i+1})\right).
$$
记 $M_r=L_r(a,b)$、$N_r=L_r(b,c)$。两族的顶维数为 $r$，根基维数为 $2r+1$。$M_1=N_1=C/J^2$。

**不可分解性与区分。** 对 $L_r(x,y)$ 的自同态，设顶上矩阵为 $T$，第 $i$ 列为 $t_i$ 的像在顶上的坐标。把关系 $yt_i=xt_{i+1}$ 代入，比较 $yt_r,xt_1,yt_j=xt_{j+1}$ 的系数得
$$
T_{r,i}=T_{1,i+1}=0,\quad T_{j,i}=T_{j+1,i+1}
\qquad(1\le i,j<r).
$$
所以 $T$ 是标量矩阵。顶上为零的自同态把全模送入根基且杀根基，形成平方零理想。自同态环局部。另有
$$
\dim_k(aM_r+bM_r)=r+1,\qquad \dim_k(aN_r+bN_r)=2r .
$$
后一等式用到第二族的关系投影到 $c$ 方向线性无关。故 $r\ge2$ 时两模不同构。由于 $J^2$ 杀掉它们且 $J^2 C\ne0$，它们无投射项，稳定范畴中也不同构。

**合痕。** 设 $r\ge2$。自然投射覆盖的核以 $w_i=yt_i-xt_{i+1}$ 及所有 $dt_j,et_j$ 为基。两族都满足
$$
x w_i=-dt_{i+1},\qquad y w_i=dt_i .
$$
在第一族还有 $cw_i=-et_{i+1}$，第二族有 $aw_i=et_i$。因此 $W=\sum_i Cw_i$ 的顶维数为 $r-1$，根基维数为 $r+(r-1)$。取 $w'_j=(-1)^j w_{r-j}$，则 $y w'_j=x w'_{j+1}$ 对 $1\le j<r-1$ 成立。故 $L_{r-1}(x,y)\to W$，$t_j\mapsto w'_j$ 满射且维数相同。核中 $W$ 的补项在第一族为 $ket_1$，在第二族为 $ket_r$。两者都是单模 $k=C/J$。于是
$$
\Omega_C M_r\simeq M_{r-1}\oplus k,\qquad
\Omega_C N_r\simeq N_{r-1}\oplus k .
$$
逐次消去同一阶的公共直和项，得首次稳定同构恰在第 $r-1$ 阶。依所贴稿件 §4 的最优界命题，这已经证明 $\phi_L(C)=\phi_R(C)=\infty$。局部代数 $C$ 的两侧大有限维数都是零。此处没有声称 $C\in\mathcal V$。

## 3　把局部计算放进旧稿的归约

证明按 $1\Rightarrow2\Rightarrow3\Rightarrow1$ 进行。

**$1\Rightarrow2$。** 旧稿 §4 的第一个输入为 $\mathrm{StAR}_k$ 蕴含每个 $R\in\mathcal V$ 自入射。此时 $\Omega$ 在两侧稳定范畴上都是自等价，故两侧 $\phi$ 维数都是零。

**$2\Rightarrow3$。** 所贴稿件 *Hom-finite singularity categories and uniform bounds on syzygies* §4 的最优界命题表明，所有有限生成左模对的最小统一界恰为 $\phi_L(R)$。只取其中的指定模对即可。此命题无需假设奇异范畴 Hom-finite。

**$3\Rightarrow1$，逆否证明。** 使用旧稿 §4 的第二个输入。若 $\mathrm{StAR}_k$ 失败，则有无半单块的基本自入射代数 $\Lambda$，有 $b$ 个单模和 $a_0<b$ 个无投射项模 $Z_i$，它们稳定正交，每个单模补投射后有 $Z_i$ 滤过。

取旧稿的自入射代数 $T$。具体地，对 $\Lambda$ 的本原幂等元 $e_i$，写 $\operatorname{soc}\Lambda e_i=ks_i\simeq S_{\pi(i)}$。加顶点 $f$、箭 $\alpha_i:i\to f,\ \beta_i:f\to i$ 和向量 $s_f:f\to f$。先右后左相乘，新向量与旧根基互乘为零，新向量之间只保留
$$
\beta_{\pi(i)}\alpha_i=s_i,\qquad \alpha_i\beta_i=s_f .
$$
旧投射仍有原来的单底，$Tf$ 的底为 $ks_f$。各单模在左正则模的底各出现一次，故 $T$ 自入射。

取 $T\to k$ 为 $f$ 处的顶商，$C\to k$ 为剩余域商，构造
$$
R=T\times_k C .
$$
即在 $f$ 粘上 $J_C$ 并令其与 $J_T$ 双向互乘为零。$s_f,d,e$ 保持线性无关。两侧旧投射、旧内射均沿 $R\to T$ 原样膨胀，$P=Rf$ 满足
$$
J_R^2P=\operatorname{soc}P=ks_f\oplus kd\oplus ke,\qquad J_R^3P=0.
$$
$f$ 处恰有 $a,b,c$ 三个独立的环模掉根基平方。故 $q(R)=1$，且满足第 3 条的局部条件。

**核对 $\mathcal V$。** 将 $Z_i$ 在 $f$ 补零，另加 $S_f$。旧模间的投射因子化对应经旧 $Re_i$ 的因子化，因为 $Z_i\to\Lambda e_j$ 落入根基、$\Lambda e_j\to Z_l$ 杀底。$S_f$ 与旧模的双向 Hom 为零，且 $S_f$ 本身非投射。对滤过，置 $p=\sum_i e_i$，用旧稿的中间扩张
$$
U\longmapsto\operatorname{im}(Tp\otimes_\Lambda U\to\operatorname{Hom}_\Lambda(pT,U)),\qquad
t\otimes u\mapsto (v\mapsto(vt)u).
$$
该函子保单射和满射，在旧点等于 $U$，把无投射项模送到补零模，把 $\Lambda e_i$ 送到 $Te_i$。短正合列经它作用后中间的同调只支撑在 $f$，可插入 $S_f$ 的组成列。将所得滤过沿 $R\to T$ 膨胀即得所需滤过。项数 $a_0+1\le b=r(R)$，故 $R\in\mathcal V$。

**核对大有限维数。** 左右正则模的底都包含每个单模。以左侧为例，每个本原幂等元 $u$ 都有 $0\ne z\in Ru$ 满足 $zJ_R=0$。从 $Ru$ 到投射模且像落入根基的箭必杀掉 $z$，不可能为单射。任意生成模有极小投射分解，若投射维数正且有限，末端单射限制到一个不可分解投射项即矛盾。右侧相同。

**核对首次同构时间。** 沿 $R\to C$ 膨胀用上标 $\uparrow$ 表示。对顶维数为 $r$ 的 $C$-模 $L$，由 $Rf$ 的根基直和分解，得到
$$
\Omega_R(L^\uparrow)\simeq (J_T f)^{\oplus r}\oplus(\Omega_C L)^\uparrow .
$$
故对 $0\le j\le r-1$，存在两边相同的 $R$-模 $W_{r,j}$，使得
$$
\Omega_R^j(M_r^\uparrow)\simeq M_{r-j}^\uparrow\oplus W_{r,j},\qquad
\Omega_R^j(N_r^\uparrow)\simeq N_{r-j}^\uparrow\oplus W_{r,j}.
$$
膨胀全忠实，仅支撑在 $f$ 的模没有非零 $R$-投射直和项。稳定 Krull–Schmidt 消去 $W_{r,j}$ 的非投射部分后，首次稳定同构仍恰在 $j=r-1$。这两模在奇异范畴中同构，因为合痕在那里等于负一次移位。对同一个 $R$ 任取 $r>t_R+1$ 即否定第 3 条。右模沿相同的拉回作同一计算也得 $\phi_R(R)=\infty$。

这证明了条件性的等价。局部递推另在特征 $2,3,5$、$2\le r\le24$ 的两族上核对了乘法矩阵的秩、带符号的反序关系和补项，共 138 组。一般情形使用上面的证明。
