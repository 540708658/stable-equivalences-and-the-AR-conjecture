# 用短项和投射覆盖的线性部分计算稳定单模数

项目 2 · 2026 年 12 月 26 日 · 研究稿，供独立审读

## 1　陈述

设 $A$ 是代数闭域 $k$ 上基本有限维自入射代数，无半单直因子。取有限维左模，$J=\operatorname{rad}A$，$P_a=Ae_a$ 的顶和底分别为 $S_a,S_{\pi a}$。记 $H$ 为稳定 Hom，$\mathcal P$ 为经投射因子化的箭，$p=\dim_k\mathcal P$。稳定对象取无投射项代表。设 $\mathcal X$ 是一族 sms，亦即在稳定范畴中按扩张生成的有限正交砖族。删去以普通单模身份出现的成员及其顶点，所余顶点集为 $Q$，$q=|Q|$。非单项 $X_i$ 有普通顶 $T_i$ 和底 $S(i)$，用小写 $t_i,s_i$ 表示重数列。称 $J^2X_i=0$ 的非单项为短项，其余为长项，数目分别为 $s,l$。

以下两个定理均只需要给定 sms。

**短项定理。** 假设各非单项间的投射因子化都从顶作用到底。一个充分条件是 $I^2\subseteq\operatorname{soc} A$，其中 $I=\operatorname{tr}_{\oplus X_i} A$ 为这些项在正则模中的迹。则在全部 $2q$ 个顶点的分离箭图中，下文 (2) 的同构条件定义的范畴恰以这些短项为全部单对象，且其一次扩张图无有向圈。这个结论适用于 sms，无需给定另一端。它可从所有项的投射矩阵读出短项数。

**交叉支撑计数定理。** 假设 $Q=P\sqcup R$，满足

* 各短项的顶支撑于 $P$，底支撑于 $R$。
* 各长项的顶支撑于 $R$，底支撑于 $P$。
* 令 $I_l$ 为全体长项在 $A$ 中的迹，$L_2=\{x\in A:J^2x=0\}$。要求
\[
                 I_l\cap J^2\ \subseteq L_2.                         \tag{1}
\]

则 $s+l=q$，从而 $|\mathcal X|=n(A)$。允许有已匹配的普通单模，中间层可以经过已匹配点。若 $J^4=0$，(1) 自动成立。若 $\mathcal X$ 来自两个这样的自入射代数间的加性稳定等价，用 [Koenig–Liu 定理 3.2](https://arxiv.org/pdf/1009.1427#page=7) 即得两端计数相同。在 (1) 下，前两条也可表述为短项之间、长项之间的两张投射因子化矩阵分别为零。确实对非单项全部顶到底箭都稳定为零，且顶、底各自覆盖 $Q$。反向见 §3。

## 2　把短项从所有项分离

沿用[两层计数稿](StAR-hereditary-count-2026-12-26.md)的记号和基本事实。$\nu$ 置换 $\mathcal X$，$Q$ 在 $\pi$ 下稳定，两组顶、底支撑各自覆盖 $Q$。每个 $a\in Q$ 有 $J^2P_a\ne0$。取 $Q$ 上分离箭图 $\Delta$，箭 $a^+\to v^-$ 由 $e_v(J/J^2)e_a$ 的基给出。对偶元 $c_\alpha\in e_a L_2 e_b$ 满足 $\gamma c_\alpha=\delta_{\alpha\gamma}\omega_b$，其中 $v=\pi b$，$\omega_b$ 是相应单底基元。这里 $J L_2,L_2J\subseteq\operatorname{soc}A$，故 $c_\alpha$ 在任意 $X_i$ 上都诱导顶到底的线性映射 $B_{i,\alpha}:T_i(b)\to S(i)(a)$。无须把 $c_\alpha$ 模掉 $J^2$。

写 $\mathcal H=\operatorname{rep}_k\Delta$，$Z\in\mathcal H$ 的正负空间记作 $Z^+,Z^-$，$\widehat Z$ 为以这些空间和箭给出的两层 $A$ 模。令
\[
 \begin{split}
 \Phi_{Z,i}:\bigoplus_b\operatorname{Hom}_k(Z^-_{\pi b},T_i(b))
   &\longrightarrow\bigoplus_a\operatorname{Hom}_k(Z^+_a,S(i)(a)),\\
 (\phi_b)&\longmapsto
 \left(\sum_{\alpha:a^+\to(\pi b)^-} B_{i,\alpha}\phi_b Z_\alpha\right)_a,\\
 \mathcal W&=\{Z:\Phi_{Z,i}\text{ 对每个非单项 }i\text{ 均为同构}\}.
 \end{split}                                                       \tag{2}
\]
以 $D_i$ 记 $\operatorname{soc}^2 X_i/\operatorname{soc}X_i$ 和 $\operatorname{soc}X_i$ 及其间的箭组成的表示，以 $K_i$ 记 $T_i$ 和 $JX_i/J^2X_i$ 及其间的箭组成的表示，两者都限制到 $Q$。短项时二者等于 $M_i$，即 $X_i$ 自身的分离表示。

由两层稿 §3 的内射延拓计算，
\[
 \dim H(\widehat Z,X_i)=
        \dim\operatorname{Hom}_{\mathcal H}(Z,D_i)
                    +\dim\operatorname{coker}\Phi_{Z,i}.             \tag{3}
\]
确实任意箭的像被 $J^2$ 杀掉，故在 $\operatorname{soc}^2 X_i$ 中。投射因子化用 $X_i$ 的整个投射覆盖计算，所得的仍是 (2) 的像。从已匹配点射出的额外箭在源表示上没有正份，射到已匹配点的箭在靶表示上没有负份，故对表示同态没有额外方程。类似地，从 $X_i$ 到 $\widehat Z$ 的同态由 $K_i$ 到 $Z$ 的表示同态及顶到底块给出，这里先要求 $Z^-$ 确为普通根基和底。

当 $Z\in\mathcal W$ 时，覆盖性和 (2) 的单满性使 $Z^\pm$ 确为顶、底，见两层稿 §4。任意经投射的 $X_i\to\widehat Z$ 也只从顶作用到底，因为 $X_i$ 在其内射包的根基内。由 $p(X_i,\widehat Z)=p(\widehat Z,\nu X_i)$ 和 (2) 的单性，这些块全部被用尽。因此
\[
 H(\widehat Z,X_i)\simeq\operatorname{Hom}_{\mathcal H}(Z,D_i),
 \qquad H(X_i,\widehat Z)\simeq\operatorname{Hom}_{\mathcal H}(K_i,Z)
 \quad(Z\in\mathcal W).                                             \tag{4}
\]
只在 (4) 中使用向量空间同构。

在短项定理的假设下，
\[
        \dim\operatorname{Hom}_{\mathcal H}(K_i,D_j)
              =\begin{cases}1&i=j\text{ 为短项},\\0&\text{其余}.\end{cases}       \tag{5}
\]
一支表示同态补零到全图后，给出 $X_i/J^2 X_i\to\operatorname{soc}^2 X_j$ 的箭，模掉顶到底块后仍可恢复原同态。若 $i\ne j$ 或其中有长项，该箭由稳定正交及不可逆性必经投射，故只有顶到底块。短项对角用恒等。若 $I^2\subseteq\operatorname{soc} A$，任意经投射的箭的像都落在底，因为 $X_j$ 嵌入 $I$ 的有限直和。箭既落在底也就杀掉根基。

**关键的取像步骤。** 若 $Z\in\mathcal W$，则长项 $i$ 满足 $\operatorname{Hom}(K_i,Z)=0$。否则取一支非零箭的像 $V\subseteq Z$。对每个 $j$，$\Phi_{V,j}$ 都满，因为 (2) 两端都是正合逆变函子。又由 (5) 和 $K_i\twoheadrightarrow V$ 得 $\operatorname{Hom}(V,D_j)=0$。代入 (3)，$\widehat V$ 失去全部非单项的检测，已匹配单模也检测不到它，与 $\widehat V\ne0$ 且无投射项矛盾。

对任何 $Z\in\mathcal W$ 非零，由 (4) 和反向检测有某短项 $M_i\to Z$ 非零。每个短项 $M_i$ 本身在 $\mathcal W$ 中，因为短项与任意成员间的两向投射因子化都恰为顶到底块，故用 $p(U,V)=p(V,\nu U)$ 知 (2) 两端维数和秩相同。$\mathcal W$ 是宽子范畴，即对核、余核和扩张封闭。若 $Z$ 在其中单，前一支箭满，又有 $Z\to D_j$ 非零，结合 (5) 便知 $j=i$ 且复合为同构。每个 $M_i$ 取单商再用 (5)，也必为单。于是
\[
                  \mathcal W=\operatorname{Filt}_{\mathcal H}(M_i:i\text{ 短}).   \tag{6}
\]
对滤过逐层用 (5) 可知长项在 (4) 两边都不给贡献。若短项在 $\mathcal H$ 中的一次扩张有圈，按两层稿 §5 用遗传性沿任意长的路提升一次扩张，得到 $\dim\widehat Z$ 无界而 $h_{\mathcal X}(\widehat Z)=1$ 的对象，违反 [Chen–Xing–Zhang 定理 3.4](https://arxiv.org/pdf/2612.34085#page=8)。故它们成例外序列。这证明短项定理。

## 3　交叉支撑下只用 $q$ 个顶点

以下若 $q=0$ 已无非单项，否则 $P,R$ 由顶、底覆盖性唯一确定，且在 $\pi$ 下稳定。写
\[
 f_i:\mathsf P_i=\bigoplus_a P_a\otimes T_i(a)
     \longrightarrow\mathsf I_i=\bigoplus_b P_b\otimes S(i)(\pi b)
\]
为 $X_i$ 的极小投射覆盖复合内射包。长项的矩阵元在 $e_R I_l e_P$ 中。两个长项间的经投射映射由 $f_j h f_i$ 给出，$h:\mathsf I_i\to\mathsf P_j$ 逐块为根基箭，因为 $P,R$ 不交。任意相邻的长项系数和 $h$ 的系数相乘落入 $I_l\cap J^2\subseteq L_2$，再乘另一长项系数落入 $e_R(\operatorname{soc} A)e_P=0$。因此长项间 $p=0$。有短项参与的两向投射因子化均只从顶作用到底，见 (2)–(4) 的计算。于是 §2 的假设满足。

现在用 $\Delta$ 中的满子图 $\Gamma$，只留 $P^+$ 和 $R^-$，从 $b^+$ 到 $a^-$ 的箭记为 $\alpha$，其中 $b\in P,a\in R$。以下也把 $b^+$ 简记作 $b$，把 $a^-$ 简记作 $a$。记 $\mathcal H_1=\operatorname{rep}_k\Gamma$。短项都在这张图上。把表示补零到 $\Delta$，(6) 给出
\[
 \{Z\in\mathcal H_1:\Phi_{Z,i}\text{ 对全部长项为同构}\}
            =\operatorname{Filt}_{\mathcal H_1}(M_j:j\text{ 短}).   \tag{7}
\]
这里短项的 (2) 自动是 $0\to0$，因为顶、底支撑分离。

**长项给出的另一边。** 取图 $\Gamma'$，顶点为 $R$ 和 $P$，对每个 $\alpha:b\to a$ 画 $a\to\pi b$。将长项 $f_i$ 的矩阵元模 $J^2$，得到 $\Gamma'$ 的表示 $F_i$，在箭 $a\to\pi b$ 上的映射为 $\alpha$ 的系数
\[
                       T_i(a)\longrightarrow S(i)(\pi b).
\]
对任意同形表示 $F=(T,S,F_\alpha)$，定义 $\Gamma$ 上的顶点投射间箭
\[
 \beta_F:\bigoplus_{a\in R}\mathsf P_a^\Gamma\otimes T(a)
     \longrightarrow\bigoplus_{b\in P}\mathsf P_b^\Gamma\otimes S(\pi b).
                                                                    \tag{8}
\]
在负点 $a$ 用各分量 $F_\alpha$ 指定。对短项 $M_j$，
$\operatorname{Hom}(\beta_{F_i},M_j)$ 把 $(u_b:S(i)(\pi b)\to T_j(b))$ 送到
$(\sum_{\alpha:b\to a}(M_j)_\alpha u_b(F_i)_\alpha)_a$。这正是预合成 $f_i$ 后从顶作用到底的矩阵，因为 $J^2X_j=0$。它的秩为 $p(X_i,X_j)$。其值域维数为 $t_i^\top s_j$，源维数为 $\sum_b s_i(\pi b)t_j(b)$。前者等于此秩，后者也等于此秩，因为
$p(X_i,X_j)=p(X_j,\nu X_i)$。故为同构。

定义
\[
 \mathcal L=\{F\in\operatorname{rep}_k\Gamma':
                  \operatorname{Hom}(\beta_F,M_j)\text{ 对全部短项为同构}\}.
                                                                    \tag{9}
\]
这是宽子范畴，含全部 $F_i$。联合出箭在每个 $a\in R$ 上为单，否则 (8) 经 Hom 后不能满到取值于 $S(j)(a)$ 的任意映射。对每个 $a$ 可选 $S(j)(a)\ne0$。类似地 $S(\pi b)$ 被入箭张成。故 $\beta_F$ 单，记其余核为 $N(F)$，非零 $F$ 对应非零 $N(F)$。

用两层稿 §6 反射的核与余核互逆证明，得到正合等价
\[
  N:\mathcal L\xrightarrow{\sim}\mathcal V:=
       \{Y\in\mathcal H_1:\operatorname{Hom}(Y,M_j)=
              \operatorname{Ext}^1(Y,M_j)=0\text{ 对全部短项}\}.     \tag{10}
\]
确切地说，(8) 是余核的投射分解。反向任一 $Y\in\mathcal V$ 的负点均由入箭生成，否则有负点单直和项，能非零映入某个短项，与垂直性矛盾。对每个负点取联合入箭的核，得到 $\Gamma'$ 的表示，再在 $P$ 上按 $\pi$ 重标，便还原 (8)。

对一般 $Z\in\mathcal H_1$，$\operatorname{Hom}(\beta_{F_i},Z)$ 的对偶为 (2) 中以 $\nu X_i$ 作目标的矩阵，至多差固定可逆换基。也可完全免去配对基的选择。此 Hom 箭的秩正是 $p(X_i,\widehat Z)$，因为 $J^2\widehat Z=0$ 且 $f_i$ 的各项在 $J$ 中。由 $p(X_i,\widehat Z)=p(\widehat Z,\nu X_i)$，两矩阵同秩，源、靶维数恰好互换。由于 $\nu$ 置换全体长项，(7) 给出
\[
  \{Z\in\mathcal H_1:\operatorname{Hom}(N(F_i),Z)=
    \operatorname{Ext}^1(N(F_i),Z)=0\text{ 对全部长项}\}
                  =\operatorname{Filt}_{\mathcal H_1}(M_j:j\text{ 短}).       \tag{11}
\]

## 4　长项是 (9) 中互异的单对象

这里用[任意 sms 的重数缺额公式及压缩引理 (1)–(6)](StAR-sms-defect-2026-12-26.md)。令 $d(Z)$ 为沿非零 $X_i\to Z$ 逐步取锥归零时的标号重数列，$K$ 的第 $v$ 列为 $d(S_v)$，$C_{\mathcal X}$ 的第 $i$ 列为 $\mathbf e_i+d(\Sigma X_i)$，此次恢复全部标号。对无投射项 $A$ 模 $Z$ 有
\[
                d(Z)=K[Z]-C_{\mathcal X}\big(p(X_j,Z)\big)_j.        \tag{12}
\]

特别地，对非单 $X_i$，
\[
 [Z]\le [X_i],\quad p(Z,X_j)\ge p(X_i,X_j)\ \text{对每个 }j
         \quad\Longrightarrow\quad Z\simeq X_i                    \tag{13}
\]
只要 $Z\ne0$ 且无投射项。事实上 $p(U,V)=p(V,\nu U)$ 且 $\nu$ 置换 sms，故秩的不等式可反过来测试。由 (12) 得 $0\ne d(Z)\le d(X_i)=\mathbf e_i$，所以一步即归零，$Z\simeq X_i$。

现固定长项 $i$，若 $F_i$ 在 (9) 中有非零真子对象，选适配基，使所有线性系数矩阵同时分块上三角，两个对角表示为 $F',F''\in\mathcal L$。在每个 $e_a I_l e_b$ 中选取其模 $J^2$ 的像的一组基及固定线性提升，用这些提升展开 $f_i$。每个系数矩阵仍为分块上三角，因为只是原箭基坐标的线性组合。把它们换成分块对角部分，并把 $I_l\cap J^2$ 中的余项全部去掉。所得投射间箭为 $f_i^0$，像记作 $Z$。它分成两个非零直和项，因为非零的 $F',F''$ 都有非零箭。像没有投射直和项，因为像在 $\mathsf I_i$ 根基内，投射项若有就必是 $\mathsf I_i$ 的直和项。

对短项 $j$，由 $F'\oplus F''\in\mathcal L$，用 (8) 得 $p(Z,X_j)=p(X_i,X_j)$。这里不要求新投射箭仍给出极小覆盖及包络。预合成它得到的秩等于 $p(Z,X_j)$，只用它满到像，及从像到投射的箭可延拓到 $\mathsf I_i$。长项和已匹配单模处原有 $p(X_i,X_j)=0$。

令 $\mu(f)$ 为 $J\mathsf P_i\to\mathsf I_i/\operatorname{soc}\mathsf I_i$ 的像的组成列。由 (1)，被去掉的深项在此映射上为零。逐顶点对分块上三角矩阵取秩，其秩至少是两个对角秩之和。因此
\[
         [Z]\le t_i+s_i+\mu(f_i^0)\le t_i+s_i+\mu(f_i)=[X_i].       \tag{14}
\]
最右等号用原覆盖、包络的极小性和底包含于根基。由 (13) 必有 $Z\simeq X_i$，与分解矛盾。故 $F_i$ 是单对象。

若两个长项给出同构的 $F_i,F_h$，则它们的顶、底和 (14) 中的中间层组成均相同，后一项可用同一组线性提升计算。它们对各短项的投射秩也相同，其他位置均为零。由 (13) 得 $X_i\simeq X_h$。因此 (10) 的 $N(F_i)$ 是 $\mathcal V$ 中互异的单对象。

## 5　完备性给出计数

简述此处遗传范畴的秩论证，避免把任意一族测试的数目直接当成垂直范畴的余秩。短项 $M_j$ 在 $\mathcal H_1$ 中仍成例外序列，因为补零反映扩张的分裂。在 $D^b(\mathcal H_1)$ 中，对任意 $Z$ 按短项例外序列的正序依次取余求值箭
\[
              Z\longrightarrow\bigoplus_t
                 D\operatorname{Hom}(Z,M_j[t])\otimes_k M_j[t]
\]
的纤维，$D$ 表示 $k$ 对偶。每次消掉到当前 $M_j$ 的所有移位的箭，已消掉的保持为零。最终对象 $pZ$ 的所有上同调均在 $\mathcal V$，因为遗传性给出上同调移位分解。对 $V\in\mathcal V$，自然有
$\operatorname{Hom}(V,pZ[t])\simeq\operatorname{Hom}(V,Z[t])$。

特别地，对普通内射余生成元 $D(k\Gamma)$ 作此操作，所得 $E$ 集中在零次。否则取某个非零上同调作为 $V$ 就会在非零次数得到非零态射。故 $E$ 是 $\mathcal V$ 的有限维内射余生成元。这里 $\mathcal V$ 对核、余核和扩张封闭，可由 (10) 或垂直条件直接验证。每个单对象嵌入 $E$，故只有有限多个。若一次扩张有圈，用遗传性沿任意长的路向右构造具有单底的迭代扩张，即两层稿 §5 论证的对偶。这样的对象都嵌入 $E$，因为底上的单射可延拓且底本质，矛盾。全部单对象故可排成例外序列。若存在遗漏的单对象，取其在 $\mathcal V$ 内的内射包，便与全部 $N(F_i)$ 的 Hom 和一次扩张均为零。内射包可直接取 $E$ 中含该单对象的一个不可分解内射直和项，其底为单。由 (11) 该包有短项滤过，但它是 $\mathcal V$ 的非零对象，不能有短项单商。矛盾。

所以短项及全部 $N(F_i)$ 先后拼成例外序列。上述纤维计算给出其类生成 $K_0(\mathcal H_1)$，单位上三角欧拉矩阵给出独立性。$\Gamma$ 只有 $q$ 个顶点，故 $s+l=q$。补回匹配点即得定理。

## 6　范围

长项的单性使用了 (12) 及 (14)。若同组有非零投射因子化，则压缩后对同组的秩下界需要另证。若 (1) 不成立，高次项可能改变 (14) 中从根基到去底的秩。两点均不能凭 (7) 略去。实际等价给出的压缩见[普通扩张及退化区间稿 (1)–(7)](../P2W/additive-intervals.md)，本次换用重数缺额公式去掉了这一额外前提。
