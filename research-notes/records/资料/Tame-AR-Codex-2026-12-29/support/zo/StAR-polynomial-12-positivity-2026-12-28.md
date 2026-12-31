# 12　相对 Cartan 矩阵在 Nakayama 固定空间的正性

本章给第 13 章分次签名所需的独立论证。关键是覆盖上未给出另一端代数。约定 $H$ 为稳定 Hom，$h$ 为维数，$p_A$ 为普通 Hom 中过投射箭的维数，$Y,Z$ 默认取约化代表。设 $A$ 基本自入射、无半单块。只要求同构类参数维数的线性界，以下两处用到它。

准确地，固定总维数 $d$ 的模若由有限个参数维数至多 $c d$ 的可构造族覆盖到同构，则所需界成立。也可用稍弱的版本，按换基轨道维数 $b$ 分层后，表示簇相应部分维数至多 $b+c d$。后者用于估算时，从含换基参数的关联中扣除轨道维数。tame 时直接将不可分解模的有限批一参数族及有限例外取直和即可，取 $c=1$。

取 $X_1,\ldots,X_m$ 满足

* $h(X_i,X_j)=\delta_{ij}$，
* 每个非零稳定对象都能由有限步 $X_i\to Y\to Y'\to\Sigma X_i$ 抽至零，各步首箭非零，
* $\nu$ 置换这一族。

以下以 $P_X=P$ 记 $\nu X_j=X_{\rho j}$ 的置换矩阵，即 $Pe_j=e_{\rho j}$。以 $P_A$ 记 $\nu$ 在投射上的置换矩阵。两者都按 $\nu$ 的方向，投射顶到底为 $P_A^{-1}$。

## 12.1　缺额及幺模性

取 $Z_*=(P_a,X_i)$，前段为全部不可分解投射，令
\[
 M_{ij}=p_A((Z_*)_i,(Z_*)_j),\quad
 \Phi(Y)_i=p_A((Z_*)_i,Y),\qquad \Pi=\operatorname{diag}(P_A,P).
\]
对任意 $Y,Z$ 有 $p_A(Y,Z)=p_A(Z,\nu Y)$。取盖和内射包的复合 $P(Y)\to I(Y)$，向 $Z$ 取 Hom 的秩就是左式。用投射的 Nakayama 对偶，得从 $Z$ 映到 $\nu P(Y)\to\nu I(Y)$ 的秩。过投射箭沿盖提升，正是右式。于是 $M^t=M\Pi=\Pi M$。

对普通短列 $0\to L\xrightarrow f E\to N\to0$，过投射箭沿末箭提升，故
\[
       p_A(Y,E)-p_A(Y,L)-p_A(Y,N)=\dim\ker H(Y,f)=k_Y .           \tag{1}
\]
确实过投射到 $E$ 后映到零的箭恰是经 $L$ 且在稳定范畴被 $f$ 消去的普通箭。抽层三角取加投射的中项实现时，$k_{X_j}=0$ 由正交性。因此所有 $\Phi(Y)$ 列在 $M$ 的整列格中。普通单模给前段标准列，因为过投射的约化模到单模的箭为零。以 $0\to X_i\to I(X_i)\to\Sigma X_i\to0$ 应用 (1) 给后段标准列。故 $M$ 幺模。

令 $-C^t$ 为 $M^{-1}$ 的右下块，$C^t=PC=CP$。记
\[
 \begin{split}
 d(Y)&=(M^{-1}\Phi(Y))_{\rm 后段},\qquad \ell(Y)=\sum_i d_i(Y),\\
 p(Y,Z)&=p_A(Y,Z)-\Phi(Y)^t M^{-t}\Phi(Z),\\
 t_i(Y)&=h(Y,X_i),\qquad s_i(Y)=h(X_i,Y).
 \end{split}
\]
$p(Y,Z)=p(Z,\nu Y)$，任一位置为投射或标号时为零。对稳定三角
$\Omega N\xrightarrow\alpha L\xrightarrow f E\to N\xrightarrow\delta\Sigma L$，置 $k=(k_{X_i})_i$。按 (1) 用 $E$ 加投射补项计算，并用稳定 Hom 的长正合列得
\[
 \begin{aligned}
 d(L)+d(N)-d(E)&=C^t k,\\
 p(Y,L)+p(Y,N)-p(Y,E)&=d(Y)^t k-k_Y,\\
 t(E)+Pk&=t(L)+t(N)-(\operatorname{rk}H(\alpha,X_i))_i,\\
 s(E)+k&=s(L)+s(N)-(\operatorname{rk}H(X_i,\delta))_i.            \tag{2}
 \end{aligned}
\]
第三式中 $\operatorname{rk}H(\delta,X_i)=k_{X_{\rho^{-1}i}}$，由 $H(X_j,\alpha)$ 的 Serre 对偶再移位。故 $k=0$ 等价于 $f$ 对全部 $H(X_i,-)$ 单，也等价于第二箭对全部 $H(-,X_i)$ 单。以下称这两类箭为相对单、相对满，称相应三角相对正合。它们各自对复合封闭。

沿抽层，$d$ 正是非负重数且与选择无关，$\ell=0$ 恰为稳定零。$p$ 沿第二变量抽层累加非负核维数，故 $p\ge0$。对中项为零的三角用 (2) 得
\[
 \begin{array}{ll}
 d(\Sigma Z)=C^ts(Z)-d(Z),&
 p(Y,\Sigma Z)=d(Y)^ts(Z)-p(Y,Z)-h(Y,Z),\\
 d(\Omega Z)=Ct(Z)-d(Z),&
 p(Y,\Omega Z)=d(Y)^tP^{-1}t(Z)-p(Y,Z)-h(Z,\nu Y).                \tag{3}
 \end{array}
\]
特别 $Ce_i=e_i+d(\Omega X_i)$，故 $C\ge0$ 逐项成立。普通单模作标号时就是普通投射组成矩阵。对于实际等价来的标号，第 1 章恢复锥对象，向实际普通单模一端搬运即得抽层，对应每次商掉普通单模子对象，$C$ 恰为该端普通 Cartan 矩阵。下证正性不要求这样的实现。

## 12.2　统一层数

两向检测由抽层和长正合列得出。任一约化模的 $\ell$ 和普通维数互相线性控制。沿抽层普通维数至多为各标号维数之和，反向沿普通组成列用 (2) 及 $C\ge0$。又
$h(Y,S_a)\le\sum_i d_i(S_a)t_i(Y)$，故普通顶长、维数均由 $\sum_i t_i(Y)$ 的常数倍控制。底有对偶界。

取 $Y\to X^{t(Y)}$ 为基评价，$X^v=\bigoplus_i X_i^{v_i}$，这是相对满箭。其三角前箭相对单，且在全部 $H(-,X_i)$ 上为零。这样的零作用箭形成幂零理想。若前接 $a,b$ 支理想箭分别消去所有到 $L,N$ 的稳定箭，则对三角 $L\to E\to N$，到 $E$ 的箭前接 $b$ 支就经 $L$ 分解，再前接 $a$ 支为零。先用各普通单模的抽层，再用普通根基列，得统一指数 $\operatorname{LL}(A)\max_a\ell(S_a)$。所以连续取上述前箭在这么多层内终止，因复合相对单而为零即源为零。

任意稳定箭可写为相对满后接相对单。若非相对单，取其所杀的一个非零 $X_i\to Y$。该箭相对单，沿相对商分解，长度少一。归纳即得。此分解不声称唯一。

## 12.3　两个极值与稳定扩张误差

取非负整数列 $u,v$，支撑不交且 $Pu=u,Pv=v$。取 $a\ge1$ 和约化模 $Z$，限制
\[
                          t(Z)\le au,\quad s(Z)\le av .
\]
所有可行 $\ell(Z),\dim Z$ 为 $O(a)$。置
\[
 r=\sup\ell(Z)/a,\qquad
 b=\lim_{\epsilon\downarrow0}\inf_{\ell(Z)/a>r-\epsilon}
                          \dim\operatorname{End}_A Z/a^2 .
\]
取两比值趋 $r,b$ 的可行序列，同时 $a\to\infty$，直和同比放大不改两比值。以下渐近量只沿此序列。

任一普通自扩张中项 $E$ 的约化部对 $2a$ 可行。由 (2) 得 $Pk\le2au,\ k\le2av$，故 $k=0$，$\ell(E)=2\ell(Z)$。于是 $\dim\operatorname{End}_A E\ge(4b-o(1))a^2$ 一致成立，包括有投射直和项的中项。写 $D=\dim Z,e=\dim\operatorname{End}_A Z$，则
\[
        h(\Omega Z,Z)=\dim\operatorname{Ext}^1_A(Z,Z)
                \le 2c D+4e-\min_E\dim\operatorname{End}_A E
                 \le o(a^2).                           \tag{4}
\]
具体地，固定上下两份 $Z$，上三角作用的余循环空间维数为 $\dim\operatorname{Ext}^1+D^2-e$。固定中项时，嵌入参数至多 $\dim\operatorname{Hom}(Z,E)\le2e$，商标定再用 $e$，向量空间截面再用 $D^2$。到余循环的每个非空纤维含中项自同构群的自由轨道，故扣去其维数。再计中项同构类至多 $2cD$ 个参数，即得不等式。若只用轨道分层版，允许 $E$ 在整个表示簇变动，扣除的自由群为整个 $\operatorname{GL}_{2D}$，因换基使 $E$ 本身也变。轨道维数是 $(2D)^2-\dim\operatorname{End}_A E$，得到相同结果。

## 12.4　过投射余项

以下写 $K=\Omega Z,L=\Sigma Z$，均有普通维数 $O(a)$。沿 §12.2 对 $L$ 的逐层顶核三角 $U\to U'\to X^w$，由 (2)
\[
        p(K,L)=\sum_{\text{各层}}
                   \dim\ker\{H(K,U)\to H(K,U')\}=o(a^2).           \tag{5}
\]
为证最后的估计，反设有子列，某一层的核维数至少 $\epsilon a^2$。其中存在一支箭，不能经 $\ell(W)<\delta a$ 的模分解，$\delta>0$ 为固定小常数。确实这些模的约化维数 $d\le c_1\delta a$，两支普通箭及中间模至多用 $(\dim K+\dim U+c)d$ 个参数，取复合再到稳定商即可。仅有轨道分层界时，固定中间模同构类的复合像维数至多 $(\dim K+\dim U)d$，因为换基不改像。按中间模轨道维数分层，对给定复合，允许的中间模集合包含整个相应轨道，故关联投影再扣去轨道维数即得同一界。对每个 $a$ 只取有限并，$\delta$ 充分小则不能覆盖核。

给该箭取相对像，再将 $U$ 接入 $L$，得相对满 $\alpha:K\to W$、相对单 $\beta:W\to L$，$\ell(W)\ge\delta a$ 且 $\beta\alpha=0$。于是 $H(\beta,X_i)=0$，因前接 $\alpha$ 单。取三角
\[
                    Z\to F\xrightarrow{q} W
                                      \xrightarrow{\beta}\Sigma Z .
\]
它相对正合，$\ell(F)=\ell(Z)+\ell(W)$，且 $s(F)=s(Z)$、$t(F)\le t(Z)+t(W)$，由 $\beta$ 相对单及 (2)。提升 $\alpha$ 为 $\gamma:K\to F$，$q\gamma=\alpha$。对三角 $K\xrightarrow{\gamma} F\to E\to Z$，由 $\operatorname{rk} H(\gamma,X_i)\ge t_i(W)$ 得
\[
                       t(E)+Pk\le 2t(Z),\quad s(E)+k\le2s(Z).
\]
所以 $k=0$，$E$ 对 $2a$ 可行而长度 $2\ell(Z)+\ell(W)$，违反上确界。这证明 (5)。

## 12.5　未用尽的顶底预算

记 $u'=au-t(Z), v'=av-s(Z)$。证明
\[
                 (u')^td(L),\quad (v')^td(K),\quad
                     (u')^t C^t v'\quad\text{均为 }o(a^2).          \tag{6}
\]

若 $d_i(L)>0$，在相对单入 $L$ 且含 $i$ 的对象中选最短的 $W$。任一非零 $W\to X_j$ 均相对满，其三角核相对单入 $W$，重数只少 $e_j$。故必有 $j=i,\ d_i(W)=1$。再用相对顶的基评价得 $t(W)=e_i$。在相对商中重复。连续相对满箭的三角核由八面体成为两核的扩张，长度由相减可加，顶由 (2) 次可加。因此对每个 $l\le d_i(L)$ 有 $W_l$ 相对单入 $L$，长度至少 $l$，且 $t(W_l)\le le_i$。

若 $u'_i,d_i(L)$ 同时至少为 $\epsilon a$，取 $l=\lfloor\epsilon a\rfloor$，把 $W_l\to L$ 补成上一节第一条三角。由 (2) 得 $t(F)+Pk\le t(Z)+le_i$，$s(F)+k\le s(Z)$。故 $k=0$，原预算下长度增加至少 $l$，矛盾。对 $K$ 取最短相对商，再对其核递推，同样给 $l\le d_j(K)$ 时的相对满 $K\to W_l$，长度至少 $l$，$s(W_l)\le le_j$。补三角 $K\to W_l\to F\to Z$，得 $t(F)+Pk\le t(Z)$，$s(F)+k\le s(Z)+le_j$。故 $v'_j$ 与 $d_j(K)$ 也不能同时有线性规模。

若 $(C^t)_{ij}>0$，且 $u'_i,v'_j$ 均有线性规模，则 $i\ne\rho j$，因为 $u,v$ 固定且支撑不交。由 (3) 得 $d_i(\Omega X_{\rho j})=(C^t)_{ij}>0$，$s(\Omega X_{\rho j})=e_j$。取其中最短含 $i$ 的相对子对象，必有顶 $e_i$、底 $e_j$。直和添加线性多份又违反上确界。各坐标为 $O(a)$，有限坐标取子列即得 (6)。

## 12.6　结算

仅为记录双线性项引入形式符号 $Q(w)$，约定
\[
 p(Q(w),Y)=w^t d(Y),\quad p(Y,Q(w))=d(Y)^tP^{-1}w,\quad
                       p(Q(w),Q(z))=w^t C z .
\]
由 (3) 记 $x=d(Z),t=t(Z),s=s(Z)$，逐项计算
\[
 \begin{aligned}
 p(K,K)&=t^tCt-x^t(1+P^{-1})t+p(Z,Z),\\
 p(L,L)&=s^tCs-x^t(1+P)s+p(Z,Z),\\
 p(K,L)&=t^t C^t s-x^t(s+t)+p(Z,Z)+h(Z,Z)-h(K,Z).
 \end{aligned}
\]
例如 $p(K,Z)=p(Z,\Omega\nu Z)=x^tt-p(Z,Z)-h(Z,Z)$，而 $p(L,Z)=x^t Ps-p(Z,Z)-h(Z,\nu Z)$。后一式的末项被 $h(L,Z)$ 消去，未设 $\nu Z=Z$。

置 $K'=K\oplus Q(u'),L'=L\oplus Q(Pv')$。上面三式左边换成带撇号项等于右边将 $t,s$ 换成 $au,av$，用 $C^t=CP=PC$ 验证。混合项所添的三项恰为 (6)，因此 $p(K',L')=o(a^2)$。于是
\[
 a^2(u-v)^t C(u-v)=
 p(K',K')+p(L',L')-2p(K',L')+2h(Z,Z)-2h(K,Z).
\]
两个负贡献由 (4)–(6) 受控，其余非负。除以 $a^2$，得
\[
                     \boxed{\,w^t C w\ge0\quad(Pw=w)\,}             \tag{7}
\]
先对整数固定列取正负部分，再由稠密性扩到实固定空间。$C$ 在其上对称，故也给复固定空间上的 Hermitian 半正定性。此证明不使用标号在覆盖上有对端实现，亦不使用 Nakayama 自同构在全部模上有限阶。
