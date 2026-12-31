# 由两个遗传垂直范畴的秩计算两层 sms 的大小

项目 2 · 2026 年 12 月 26 日 · 独立研究稿，待外部审读

## 1　定理及计数机制

固定代数闭域 $k$。设 $A$ 是有限维基本自入射 $k$ 代数，无半单直因子，$J=\operatorname{rad}A$。均取有限维左模，记 $H$ 为稳定 Hom，$\mathcal P$ 为投射因子化空间，$p$ 为其维数。稳定对象用无投射直和项的模表示。令 $\mathcal X$ 为稳定模范畴中的 simple-minded system（sms），即有限稳定正交砖族，且在稳定范畴中按扩张生成全体对象。$n(A)$ 是普通单模同构类数。

**定理。** 若每个 $X\in\mathcal X$ 满足 $J^2X=0$，则
\[
                             |\mathcal X|=n(A).
\]
同样的结论适用于 $\Omega^s\mathcal X$ 整族满足上述条件的情形，其中 $s$ 为同一个整数。代数 $A$ 的 Loewy 长度不受限制。特别，当 $J^3=0$ 时，结论对每个 sms 成立。

**稳定等价推论。** 对两个无半单块的基本自入射代数之间的加性稳定等价，若一端全体单模在另一端的像（或其同次移位）满足上述两层条件，则两端单模数相同。使用 [Koenig–Liu 定理 3.2](https://arxiv.org/pdf/1009.1427) 对 sms 的保持性。对 $J^3=0$ 的特例，非投射不可分解模被 $\operatorname{soc}A$ 杀掉，因为若从某个不可分解投射出发的箭在单底上非零，该箭就分裂单。再用 $J^2\subseteq\operatorname{soc}A$。全文不要求加性等价搬运指定三角。

**证明思路。** 删除已匹配单模的坐标，设余下顶点有 $q$ 个，非单项有 $r$ 个。构造有 $2q$ 个顶点的二部箭图。由普通双向检测，某个垂直范畴恰以 $r$ 个给定对象为单对象。再用 Frobenius 乘法取出配对非退化的箭空间，在保留全部顶点的子箭图上，垂直范畴的另一边由原来 $r$ 个对象同时反射得到。两组对象拼成满例外序列，给出 $2q=2r$。需要证明的核心是垂直范畴内没有额外单对象，以及删去退化的箭后原对象确实保留。

下文只用 sms 的以下性质。
1. 稳定 Hom 满足 $H(X_i,X_j)=k\delta_{ij}$，Nakayama 函子 $\nu$ 置换各项。后者见 [Chen–Xing–Zhang 引理 2.5](https://arxiv.org/pdf/2612.34085#page=5)。
2. 每个非零稳定对象从某个成员收到非零箭，也有到某个成员的非零箭。若一个方向全零，对扩张表达逐步使用三角长正合列，则该对象的恒等也为零。
3. 存在 $c>0$ 使 $h_{\mathcal X}(Z):=\sum_{X\in\mathcal X}\dim H(Z,X)\ge c\dim_k Z$ 对所有无投射项模 $Z$ 成立。可用 [Chen–Xing–Zhang 定理 3.4](https://arxiv.org/pdf/2612.34085#page=8)。所需方向也可对每个普通单模固定一条有限扩张表达，由长正合列将普通顶重数控制在 $h_{\mathcal X}(Z)$ 的常数倍内，再取 $Z$ 的投射覆盖。

## 2　投射因子化恰好用尽顶到底块

写 $P_v=Ae_v$，顶为 $S_v$，底为 $S_{\pi v}$，故 $\nu S_v=S_{\pi^{-1}v}$。记 $Q$ 为没有以单模身份出现在 $\mathcal X$ 的顶点集。$Q$ 在 $\pi$ 下稳定。将非单成员记为 $X_1,\ldots,X_r$，令
\[
 T_i=X_i/JX_i,\qquad R_i=JX_i=\operatorname{soc}X_i,\qquad
 T_i(a)=e_aT_i,\quad R_i(a)=e_aR_i.
\]
根基等于底，因为一个非单不可分解两层模没有单直和项。写 $t_i(a)=\dim T_i(a)$、$s_i(a)=\dim R_i(a)$。无投射项模到单模以及从单模出发的箭均无非零投射因子化。因此稳定正交及双向检测分别给出
\[
 \bigcup_i\operatorname{supp}T_i
       =Q=\bigcup_i\operatorname{supp}R_i.
\]
$Q=\varnothing$ 时已得结论，以下设 $q=|Q|>0$。对 $a\in Q$，$J^2P_a\ne0$。否则 $P_a$ 长二，取到某个 $X_i$ 中顶向量的映射，核若非零，则像为单模且不在根基内，矛盾。核若为零，内射性给投射直和项，也矛盾。

对 $i,j$，从 $X_i$ 到 $X_j$ 的顶到底箭都经投射分解。这些箭稳定地为零，因为它们不可逆，而两项稳定正交，且无投射不可分解模的稳定可逆自箭普通可逆。反向，每个投射因子化都经 $X_i$ 的内射包 $I_i$ 到 $X_j$ 的投射覆盖 $P_j'$ 的某个箭给出。$X_i\subseteq JI_i$，投射间根基箭送 $JI_i$ 到 $J^2P'_j$，故只有投射间的同型标量块起作用。于是
\[
 p(X_i,X_j)=\sum_a t_i(a)s_j(a)
                  \ \le\ \sum_b s_i(\pi b)t_j(b).                       \tag{2.1}
\]
对全部有序对求和，因 $\nu$ 置换非单项，总底重数在 $\pi$ 下不变，两边和相等。故 (2.1) 逐对取等，且由投射间标量块到顶到底块的映射逐对为同构。

以下还用到
\[
                       p(U,V)=p(V,\nu U).                              \tag{2.2}
\]
令 $a:P_U\to I_U$ 为 $U$ 的覆盖接内射包。左边是沿 $a$ 预合成 $\operatorname{Hom}_A(I_U,V)\to\operatorname{Hom}_A(P_U,V)$ 的秩，因为投射内射且可从覆盖检测是否为零。其对偶是沿 $\nu a$ 后合成 $\operatorname{Hom}_A(V,\nu P_U)\to\operatorname{Hom}_A(V,\nu I_U)$。后一秩由投射提升和内射包的单性等于右边。

## 3　将全部投射因子化写成同一组线性映射

记 $L_2=\{x\in A:J^2x=0\}=\{x:xJ^2=0\}$，等号由 Frobenius 对偶及 Nakayama 自同构保持 $J^2$ 给出。选 Frobenius 泛函在每个 $P_b$ 的单底基元 $\omega_b$ 上取值一，只用 $e_{\pi b}Ae_b$ 形状的块。这样的泛函非退化，因为任意非零左理想都碰到正则模的底，底的各单模互不同构。对 $a,v\in Q$ 置
\[
 E_{va}=e_v(J/J^2)e_a,\qquad
 E_{va}^0=\operatorname{im}\big(e_v L_2 e_a\to E_{va}\big).
\]
$L_2e_a\subseteq Je_a$，因为 $J^2P_a\ne0$。取 $b=\pi^{-1}v$。由乘法
\[
                        x y=\langle x,y\rangle\omega_b
       \qquad(x\in e_vJe_a,\ y\in e_a L_2 e_b)
\]
得到完美配对
\[
             E_{va}\ \times\ e_a(L_2/\operatorname{soc}A)e_b\to k.     \tag{3.1}
\]
确实右根基由 $Jy=0$ 给出，左根基由 $xL_2=0$ 给出，即 $x\in J^2$。在块上只需所写互补位置，因为 $JL_2$ 落在底中。左消去子等于 $J^2$ 也可由有限维 Frobenius 正交补取两次得到。

选 $E_{va}$ 的基 $\alpha$，先取 $E_{va}^0$ 的基再补齐。以 $c_\alpha$ 记 (3.1) 的对偶基提升，故 $\beta c_\alpha=\delta_{\alpha\beta}\omega_b$。对 $c_\alpha$ 再模 $J^2$，得到线性映射
\[
                    E_{va}^*\longrightarrow E_{a b}^0.                \tag{3.2}
\]
此映射满，核恰为 $(E_{va}^0)^\perp$。若 $c_\alpha$ 的线性组合在 $J^2$，它被 $L_2$ 乘成零。反之，若相应泛函在 $E_{va}^0$ 上消失，按底块的位置，该组合被 $L_2$ 左乘为零，故在 $J^2$。因此补齐基对应的 $c_\alpha$ 在所有 $X_i$ 上作用为零，原基对应的像是 $E_{a b}^0$ 的一组基。

令 $\Delta$ 有顶点 $a^+,a^-$（$a\in Q$），每个基箭 $\alpha\in E_{va}$ 给一支 $a^+\to v^-$。记 $\mathcal H=\operatorname{rep}_k\Delta$，这是遗传范畴。对其中的表示 $Z=(Z_a^+,Z_v^-,Z_\alpha)$，令 $\widehat Z$ 为 $A/J^2$ 模，顶点空间取 $Z_a^+\oplus Z_a^-$，箭只从正份作用到负份，其他顶点置零。正负份是指定空间，暂不要求它们等于普通顶底。由于 $J^2P_a\ne0$，$\widehat Z$ 永无投射项。令 $M_i$ 为由 $X_i$ 的顶底及箭作用构成的 $\Delta$ 表示，$\widehat{M_i}\simeq X_i$。

定义 $B_{i,\alpha}:T_i(b)\to R_i(a)$ 为 $c_\alpha$ 的作用，其中 $v=\pi b$。使用下列自然映射
\[
 \begin{split}
 \Phi_{Z,i}:\bigoplus_b\operatorname{Hom}_k(Z^-_{\pi b},T_i(b))
       &\longrightarrow \bigoplus_a\operatorname{Hom}_k(Z_a^+,R_i(a)),\\
 (\phi_b)_b&\longmapsto
    \left(\sum_{\alpha:a^+\to(\pi b)^-}
                           B_{i,\alpha}\phi_b Z_\alpha\right)_a .
 \end{split}                                                         \tag{3.3}
\]
和式在固定 $a$ 时遍历所有 $b$ 和所示箭。

**引理。** $\mathcal P(\widehat Z,X_i)$ 等于 (3.3) 的像，视为从正份到 $R_i$ 的映射。特别
\[
       \dim H(\widehat Z,X_i)
            =\dim\operatorname{Hom}_{\mathcal H}(Z,M_i)
                       +\dim\operatorname{coker}\Phi_{Z,i}.            \tag{3.4}
\]

**证明。** 任意 $\widehat Z\to X_i$ 送负份到底，普通同态在选定的向量空间分裂下由一支表示同态及任意正份到底的块组成。经投射分解可先经 $P'_i=\bigoplus_b P_b\otimes T_i(b)$。到 $P'_i$ 的箭在负份上取值于底，限制可任取 $\omega_b\otimes\phi_b$，因为 $P'_i$ 内射。对 $z\in Z_a^+$，在 $e_a P_b\otimes T_i(b)$ 中，其像模底由全部箭 $\beta$ 左乘后的值唯一决定。由 (3.1)，该像模底为 $\sum_{\alpha:a^+\to(\pi b)^-} c_\alpha\otimes\phi_b Z_\alpha(z)$。覆盖 $P'_i\to X_i$ 杀底，因为 $X_i$ 无投射项。合成后正好给出 (3.3)。这也说明 $Z$ 有额外单直和项时公式仍然成立。证毕。


## 4　双向检测排除多余单对象

令
\[
             \mathcal W=\{Z\in\mathcal H:\Phi_{Z,i}
                          \text{ 对所有 }i\text{ 均为同构}\}.
\]
两边是正合逆变函子，故 $\mathcal W$ 对核、余核和扩张封闭。它是有限长度阿贝尔范畴，严格子对象链的长度受普通总维数控制。由 (2.1) 和引理，$M_j\in\mathcal W$，且 $\operatorname{Hom}_{\mathcal H}(M_j,M_i)=k\delta_{ij}$。

对 $Z\in\mathcal W$，各正份上出箭的公共核为零，否则 (3.3) 的像在此核上为零，与满性及 $\bigcup_i\operatorname{supp}R_i=Q$ 矛盾。各负份被入箭的像张成，否则取非零 $\phi_b$ 杀掉入箭的像，利用 $\bigcup_i\operatorname{supp}T_i=Q$，违反单性。因此 $\widehat Z$ 的普通顶和底正是指定的正负份。

由 (3.3) 满性，$\dim H(\widehat Z,X_i)=\dim\operatorname{Hom}_{\mathcal H}(Z,M_i)$。反向，由 (2.2) 和 $\nu X_i\in\{X_j\}$，有
\[
 p(X_i,\widehat Z)=p(\widehat Z,\nu X_i)
     =\sum_b \dim Z^-_{\pi b}\, t_i(\pi b).
\]
右边恰为从 $T_i$ 到 $\operatorname{soc}\widehat Z$ 的全部顶到底块维数。投射因子化均在这些块内，故
\[
                  \dim H(X_i,\widehat Z)
                         =\dim\operatorname{Hom}_{\mathcal H}(M_i,Z).
\]
已匹配单模的顶点不在 $Q$，对 $\widehat Z$ 两向均无同态。于是 $\mathcal W$ 中每个非零对象从某个 $M_i$ 收到非零态射，又向某个 $M_j$ 发出非零态射。

若 $L$ 在 $\mathcal W$ 中单，取这两支非零箭 $M_i\to L\to M_j$。前者满，后者单，复合非零，正交性使 $i=j$ 且复合可逆。因此 $L\simeq M_i$。反之，$M_i$ 的任一单商已知形如 $M_j$，故商映射是同构。得到
\[
        \mathcal W=\operatorname{Filt}_{\mathcal H}(M_1,\ldots,M_r),
        \qquad\operatorname{sim}\mathcal W=\{M_1,\ldots,M_r\}.         \tag{4.1}
\]
这里 $\operatorname{Filt}$ 只用实际有限滤过。

## 5　定量检测排除扩张圈

画 $i\to j$ 当且仅当 $\operatorname{Ext}^1_{\mathcal H}(M_i,M_j)\ne0$。若有有向圈，重复绕圈得任意长的路 $i_1\to\cdots\to i_l$，允许标号重复。对每条路构造 $Z\in\mathcal W$，有这些商层、满射 $Z\to M_{i_1}$，并满足
\[
                  \dim\operatorname{Hom}_{\mathcal H}(Z,M_b)
                                             =\delta_{i_1 b}.        \tag{5.1}
\]
长度一取 $M_{i_1}$。对后半条路已有 $Z'\twoheadrightarrow M_{i_2}$，因为 $\mathcal H$ 遗传，
\[
 \operatorname{Ext}^1_{\mathcal H}(M_{i_1},Z')
        \longrightarrow\operatorname{Ext}^1_{\mathcal H}(M_{i_1},M_{i_2})
\]
满。提升一个非零类得到 $0\to Z'\to Z\to M_{i_1}\to0$。对 $M_b$ 取反变 Hom，唯一可能非零的限制到 $Z'$ 的位置是 $b=i_2$。该处的连接映射把满射基元送到选定的非零类，故限制仍为零。因而 (5.1) 成立，包括自圈。

由 §4，$h_{\mathcal X}(\widehat Z)=1$ 而 $\dim\widehat Z\ge l$，与定量检测矛盾。因此扩张图无圈，重新排序可使 $(M_1,\ldots,M_r)$ 为例外序列，即每项端环为 $k$、无正次自扩张，且靠后项到靠前项的 Hom 和扩张全为零。特别各 $\dim M_i$ 线性无关，因为欧拉型在它们上的矩阵是单位上三角。

**删去退化的箭。** 保留 $\Delta$ 的全部顶点，只留下各 $E^0_{va}$ 的基箭，记所得图为 $\Delta_0$，$\mathcal H_0=\operatorname{rep}_k\Delta_0$。把 $M_j$ 在删去的箭上的作用全部改为零。由 (3.2)–(3.3) 所有 $\Phi_{-,i}$ 不变，改动后的表示仍在 $\mathcal W$，仍有维数向量 $\dim M_j$。由 (4.1) 和线性无关，它只有一层 $M_j$，故同构于原表示。箭的秩在同构下保持，所以原来这些箭在每个 $M_j$ 上就都为零。

以补零视 $\mathcal H_0$ 为 $\mathcal H$ 的满子范畴，记 $\mathcal W_0=\mathcal H_0\cap\mathcal W$。子模和商模仍被删去的箭杀掉，故 (4.1) 给
\[
                    \mathcal W_0=\operatorname{Filt}_{\mathcal H_0}(M_i).
                                                                        \tag{5.2}
\]
补零是正合全忠实的，因而反映扩张的分裂，$M_i$ 在 $\mathcal H_0$ 中仍为例外序列。这里不要求补零的像在整个 $\mathcal H$ 中扩张封闭。

## 6　反射与满性

写 $P_{a^+}^0,P_{v^-}^0$ 为 $\Delta_0$ 的顶点投射，满足 $\operatorname{Hom}(P_x^0,Z)=Z_x$。在 $\mathcal H_0$ 定义
\[
 \begin{split}
 \beta_i:\ \bigoplus_b P_{(\pi b)^-}^0\otimes T_i(b)
        &\longrightarrow \bigoplus_a P_{a^+}^0\otimes R_i(a),\\
 T_i(b)&\longrightarrow
       \bigoplus_{\alpha:a^+\to(\pi b)^-}R_i(a),
       \qquad x\longmapsto (B_{i,\alpha}x)_\alpha .
 \end{split}                                                         \tag{6.1}
\]
第二行规定每个源生成空间在对应负顶点的取值。由 (3.2)，对于固定 $b$，$c_\alpha$ 模 $J^2$ 遍历从 $b$ 出发、终点在 $Q$ 的各 $E^0_{a b}$ 的基。原来其余箭均在 $M_i$ 上作用为零，且正份的出箭公共核为零。因此 $\beta_i$ 单。记 $N_i=\operatorname{coker}\beta_i$。

逐个矩阵块用迹配对取对偶，$\operatorname{Hom}_{\mathcal H_0}(\beta_i,Z)$ 正是 $\Phi_{Z,i}$ 的对偶，因为 $(g_a:R_i(a)\to Z_a^+)_a$ 被送到 $(\sum_{\alpha:a^+\to(\pi b)^-} Z_\alpha g_a B_{i,\alpha})_b$。应用 (6.1) 的两项投射分解得到
\[
     \mathcal W_0=\{Z\in\mathcal H_0:\operatorname{Hom}(N_i,Z)=
                      \operatorname{Ext}^1(N_i,Z)=0\quad\forall i\}.
                                                                        \tag{6.2}
\]

**为何 $N_i$ 也成例外序列。** 在 $\Delta_0$ 的原表示上，先将从 $b^+$ 到 $a^-$ 的箭统一换成由 $c_\alpha$ 给出的基。这是所有表示同时采用的可逆换基。将每个正顶点的联合出箭 $T(b)\to\bigoplus R(a)$ 取余核，反转箭的方向，箭映射取各份到余核的典范映射。将旧 $a^-$ 重标为 $a^+$，旧 $b^+$ 重标为 $(\pi b)^-$，由 (3.2) 得到的图同构于 $\Delta_0$。反射所得 $M_i$ 的像恰为 $N_i$。在联合出箭为单的满子范畴与反射后联合入箭为满的满子范畴之间，逆函子取对应的核。这两个子范畴都扩张封闭，由蛇引理两函子在其中正合。因此对应对象间的普通 Hom 和一次扩张均保持。故 $(N_1,\ldots,N_r)$ 也为例外序列。

**为何没有遗漏的方向。** 由 (6.2)，序列
\[
                    M_1,\ldots,M_r,\ N_1,\ldots,N_r                  \tag{6.3}
\]
是例外序列。下面直接验证其生成性。在 $D^b(\mathcal H_0)$ 中任取 $Z$，按 $i=r,r-1,\ldots,1$ 依次将当前对象 $Z'$ 换成下列求值箭的锥
\[
       \bigoplus_{t\in\mathbb Z} N_i[-t]\otimes_k
                \operatorname{Hom}_{D^b}(N_i,Z'[t])
                           \longrightarrow Z'.
\]
和式有限。$\operatorname{Hom}(N_i,N_i[t])=k\delta_{0t}$ 保证换后从 $N_i$ 到所得对象的各次箭全为零。先前已处理的 $N_j$ 满足 $j>i$，从 $N_j$ 到 $N_i$ 的各次箭全零，故先前消失不受影响。最后所得对象分裂成其上同调模的移位直和，因为 $\mathcal H_0$ 遗传，标准截断三角中相应的二次及更高扩张均为零。每个上同调模都在 (6.2) 中，由 (5.2) 有 $M_i$ 的有限滤过。

因此 (6.3) 的 $2r$ 个类生成 $K_0(\mathcal H_0)$，并且由单位上三角欧拉矩阵线性无关。由于 $\Delta_0$ 仍有 $2q$ 个顶点，包括任何孤立点，$2r=2q$。补回匹配的单模得 $|\mathcal X|=n(A)$。证毕。

## 7　范围与依赖

起点 (2.1) 与同调组 [StAR-simultaneous §1](../ca/StAR-simultaneous.md) 的投射矩阵有关。该稿后续使用普通逆向单模像得到上界。这里用双向检测认出 (4.1)，由定量检测排除任意长的 (5.1)，再经 (6.1)–(6.3) 得到下界并同时得到上界。不要求给定对端代数，也不从全部短项类直接推到任意层数。对长项而言，普通同态的正份到底块以外通常还有中间层的可动部分，(3.4) 与 (4.1) 必须重新论证。

文献范围可对照 [Chen–Xing–Zhang 定理 1.3、1.5](https://arxiv.org/pdf/2612.34085#page=2)。他们的计数定理针对分裂自入射双列代数。本文借用的是一般检测判据和 Nakayama 稳定性。本文的条件允许任意箭重数、任意顶底重数，也允许非双列的野表示型。此处不主张已完成优先权调查。

