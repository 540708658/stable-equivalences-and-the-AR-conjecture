# 两点伙伴有等长本原角时的整数限制，不分行列式符号

2026-12-16。独立续研，供复核。设 $k$ 为特征零代数闭域，$A$ 为非半单交换局部有限维自入射代数，$L=\dim_k A$。设基本连通两点对称代数 $B$ 与 $A$ 有实际 Morita 型稳定等价，且有一个本原角 $E=eBe$ 的维数为 $L$。记 $f=1-e,\ F=fBf,\ X=fBe,\ Y=eBf$。采用右模。

**定理。** 必有
\[
 \begin{gathered}
      E=eZ(B)\cong A,\qquad
      C_B=\begin{pmatrix}L&Lq\\Lq&Lq^2+\varepsilon\end{pmatrix},
             \qquad q\in\mathbb Z_{\ge2},\qquad\varepsilon=\pm1,       \tag{1}\\
       \delta=\pm(1,0)^{\mathsf T},\qquad w=\pm(1,q)^{\mathsf T}
 \end{gathered}
\]
（两处符号一致）。主要增加的部分是负行列式时，交叉维数也是 $L$ 的整倍数，并且等长本原角与原代数同构。这里没有排除负号本身。

**与其他证明的次序。** §1 只用 [等长角识别](LOCAL-b6dbf20980.md) 中在代入特定 Cartan 矩阵前的计算和 [导子检测](LOCAL-c8047ed3ab.md)。§2 用模族作独立微分计算。§3–4 用双模变形的基本步骤，逐段列出使用范围。在 §5 推出整除性以后，才可以直接使用第一行为 $(L,Lq)$ 的特殊计算。下文不调用角间模刚性或其任意阶提升结论。

## 1. 起初能得到的形式

在 Grothendieck 群上模去投射类，实际等价给出同构，故 $|\det C_B|=L$。写
\[
          C_B=\begin{pmatrix}L&x\\ x&y\end{pmatrix},
                \qquad \det C_B=\varepsilon L,\qquad x>0 .
\]
等长角识别 §§2–3 的双向迹及零伦计算，在使用特定矩阵之前已给出
\[
          C_B\delta=Lw,\qquad \delta^{\mathsf T}w=1
\]
的整数列。写 $u^\perp=(u_2,-u_1)^{\mathsf T}$。以 $\delta,w^\perp$ 为整基，Gram 矩阵为 $\operatorname{diag}(L,\varepsilon)$，故
\[
             C_B=Lww^{\mathsf T}
                           +\varepsilon\delta^\perp(\delta^\perp)^{\mathsf T}.
                                                                    \tag{2}
\]
因此每个 $w_i$ 非零，否则该点对角维数为 $\pm1$，与至少有单位和单底矛盾。两个角的中心像各自等长 $L$，两点无环箭，$E=eZ(B)$。这些结论只用两个 $w_i$ 非零，同等长角识别 §3 末段。故 $E$ 是交换局部 Frobenius 代数。由导子检测，$X$ 为稳定砖，且 $Y=\operatorname{Hom}_E(X,E)$。有 $YX=J=\operatorname{rad}E,\ XY=\operatorname{rad}F$，$X$ 被 $I=\operatorname{soc}E$ 消去。

此处尚未得到 $E\cong A$。具体地，
\[
     \delta_2=\varepsilon(Lw_2-xw_1),\qquad
                  L=L w_1^2+\varepsilon\delta_2^2 .
\]
由第二式本身不能在负号时排除 $|w_1|>1$。

令 $V=J/I$，作为无单位代数使用。固定 $B$ 的对称化迹 $\lambda$，规范化两点的单底生成元 $s_e,s_f$ 使迹均为一。$V$ 上有完美结合对称形式
\[
                          b(a,c)=\lambda_E(ac).
\]
在此用任意根基提升作乘法。对 $a\in J$，取 $b_a\in\operatorname{rad}F$ 使 $(a,b_a)$ 中心，写 $b_a=\sum_i x_i y_i$。定义
\[
                   T(\bar a)=\sum_i y_i x_i\bmod I\quad\text{于 }V .
\]
它良定义。因第二角的作用核为 $k s_f$，该直线循环换序后落在 $I$，见等长角识别 §§2–3 的根基交换子商。$T$ 是 $E$-线性的，且
\[
           \lambda_F(b_a b_c)=b(T\bar a,\bar c),\qquad
                 T=\beta\,1+D,\qquad \beta=w_2/w_1,                  \tag{3}
\]
其中 $D$ 把 $V$ 送到 $V^2$。第一式循环换序直接给出，也说明 $T$ 关于 $b$ 自伴。第二式由两点的一次迹之比，理由同 [开轨道定理](LOCAL-e0b38fbc29.md) (8)，只用第一角等长且 $w_1,w_2$ 非零。$D$ 依次提高根基层数，且消去 $\operatorname{soc}V=\operatorname{ann}_V V$。最后一句因为 $\operatorname{soc}V=(V^2)^\perp$，再用自伴性。

以下用到 $A$ 的一个具体描述。在向量空间 $k\oplus V\oplus k s$ 上令 $s$ 消去根基，根基上两元素的乘积取
\[
                  a*c=ac+b(P a,c)s,\qquad P=\delta_1\,1+\delta_2 T .
                                                                    \tag{4}
\]
右边 $ac$ 指 $V$ 内的乘法。则该代数同构于 $A$，且在 $V$ 上的对应为双模给出的去底中心对应。事实上，$P$ 的标量部分为
\[
                    p=\delta_1+\delta_2\beta=1/w_1\ne0 .
\]
$Z(B)$ 模掉两条单底后为 $E/I$。给每个 $a\in V$ 选中心提升，使两角的迹分别为零，因单底的迹已规范化，可唯一做到。两提升相乘减去积的提升，在两个单底上的系数由 (3) 分别为 $b(a,c), b(Ta,c)$。故 (4) 正是
\[
                     Z(B)/\{u s_e+v s_f:\delta_1u+\delta_2v=0\}.
\]
此商与 $A$ 的同构为《稳定AR猜想-负一次关系类与对端中心的代数提升-Hochschild》§6 的论证。核对所需的一步，等长角识别 §4 的 (8) 和 (9) 在代入第一行之前都成立，故任一关系的单底误差列被 $\delta^{\mathsf T}$ 消去，因为 $\delta^{\mathsf T} C_B=Lw^{\mathsf T}$。两点单底的迹规范化与该处一致到公共非零标量，因为在根基交换子商中它们同类。于是给出 $A$ 到上述商的同态。它在去底商上为同构，且 (4) 的底在根基平方内，故同态满，再由等维得同构。这里 $L>2$，否则 $A$ 只有一个无投射项的不可分解模，不能实现两点。$V$ 中非零的单底向量与某个 $c$ 在 $b(P-, -)$ 下非正交，因此 (4) 的底确在根基平方内。

## 2. 角间模变形时 $T$ 的变化

取 $R=k[[t]]$，下标 $R$ 表常值延拓。考虑任一 $R$-有限自由的 $(E/I)_R$-模 $\mathcal X$，特殊纤维为 $X$。按开轨道定理 §1，稳定端环维数在特殊和几何一般纤维都是一，故普通端环与投射分解空间的形成都与换底相容。这里用到一般纤维被 $I$ 消去，未使用 $x=Lq$。$J_R$ 的乘法均经投射分解，因普通端环模投射分解空间为 $R$，幂零标量只能为零。

取盖和内射包的提升
\[
                  P_R\xrightarrow{\pi}\mathcal X
                                 \xrightarrow{\iota} Q_R,\qquad
                  d=\iota\pi .
\]
两个自由 $E_R$-模仍取特殊纤维的极小秩。第二箭可用对偶泛函提升，两箭均按 $R$ 分裂。对 $a\in J$，选 $h_a:Q_R\to P_R$ 使
\[
                        d h_a d=a d .
\]
存在性由经自由模分解和相对内射性得到。定义
\[
                      T_t(\bar a)=\operatorname{Tr}_{E_R}(h_a d)\bmod I_R.
\]
这就是 (3) 中的换序公式。也可直接看出良定义，若 $d h d=0$，则对每个 $c\in J$，
\[
                c\operatorname{Tr}(h d)=\operatorname{Tr}(h d h_c d)=0 .
\]
若 $a\in I_R$ 可取零矩阵。由同式 $T_t$ 仍为 $E_R$-线性并关于常值 $b$ 自伴。

**引理。** $T_t-T$ 在 $V_R^2$ 上为零，且像在 $(\operatorname{soc}V)_R$ 中。

对 $t$ 求导，用点表示。对 $a,c\in J$ 置
\[
          W_{a,c}=c h_a+a h_c-h_a d h_c-h_c d h_a:Q_R\to P_R .
\]
有 $d W_{a,c}=0=W_{a,c}d$。微分 $d h_a d=a d$，左乘 $h_c$ 取迹，循环换序得
\[
          c\,\frac{d}{dt}\operatorname{Tr}(h_a d)
                              =\operatorname{Tr}(W_{a,c}\dot d).       \tag{5}
\]
具体地，$c\operatorname{Tr}(\dot h_a d)=\operatorname{Tr}(h_c d\dot h_a d)$，在此替换 $d\dot h_a d=a\dot d-\dot d h_a d-d h_a\dot d$，再加 $c\operatorname{Tr}(h_a\dot d)$ 即得。

右边属于 $I_R$。事实上，$\dot d$ 把 $\ker d$ 送入 $\operatorname{im}d$，因为对核中每个幂级数向量 $v$ 微分 $dv=0$ 即得。任取 $u\in J$，有
\[
         u W_{a,c}=(u-h_u d)W_{a,c}.
\]
这里 $u-h_u d:P_R\to P_R$ 的像在 $\ker d$ 中。因此
\[
        u\operatorname{Tr}(W_{a,c}\dot d)
         =\operatorname{Tr}\big(W_{a,c}\dot d\,(u-h_u d)\big)=0 .
\]
这甚至不必在一般纤维调用稳定配对。由 (5)，$\dot T_t$ 取值在 $\operatorname{soc}V_R$，又为 $E_R$-线性，故消去 $V_R^2$。特征零下逐项积分得引理。

## 3. 两点代数族本身平凡

按开轨道定理 §§1–2 将 $\mathcal X$ 扩成 $\mathcal B$，同时提升 $\mathcal A$ 和等价双模。这里所需的输入只有特殊 $X$ 为稳定砖、被 $I$ 消去、两点无环箭，以及左方 $A$ 交换局部长度为 $L$。没有使用 $E\cong A$。具体地，一般纤维的两角根基仍由混合乘积张满，第一角仍为 $E$ 的扩标，全中心到第一角满、核一维，中心维数为 $L+1$。双模迹将两点端根基的交换子商单射到对端的根基类空间。前者维数为 $L-1$，后者至多为 $L-1$，故对端仍交换局部。于是可以对几何一般纤维重复 §1。

一般纤维的 $\beta'$ 也等于 $w'_2/w'_1$，因此属于 $\mathbb Q$。$T_t$ 在 $V_R/V_R^2$ 上的矩阵在几何一般点是 $\beta'$ 倍恒等，取特殊纤维即知 $\beta'=\beta$。由于整数列 $w,w'$ 均本原，$w'=\pm w$。于是 $\delta'=\pm\delta$，可同时改变符号。两权重同时取反只需将 (4) 的底生成元换号。因此一般纤维的对端可用 (4) 描述，将 $P$ 换成 $P_t=\delta_1+\delta_2 T_t$。

令 $D_t=P_t-P$。由 §2 及 (3)，$D_t$ 消去 $V_R^2$ 且像在 $\operatorname{soc}V_R$，$P$ 限制在这个底上为 $p$ 倍恒等。取
\[
                        G=(1+P^{-1}D_t)^{1/2}.
\]
二项式级数在 $t$-进拓扑收敛。$G-1$ 消去 $V_R^2$ 且像在其底，故 $G$ 为 $V_R$ 的代数自同构。$P^{-1}D_t$ 关于 $b(P-,-)$ 自伴，因而
\[
                         b(P G a,G c)=b(P_t a,c).
\]
所以两种 (4) 在 $R$ 上同构，也就给出 $\mathcal A$ 的几何一般纤维与特殊纤维扩标同构。

现在用开轨道定理 §3 的前两步，先微分乘法并解线性方程，再在右作用的矩阵代数内用双模退缩。由此 $\mathcal A$ 和 $\mathcal B$ 都可平凡化，模 $t$ 为恒等。后者可保持 $e,f$。暂时不能要求在 $E_R$ 上为恒等，因为尚未证明 $A\cong E$，不知 $HH^1(B)\to HH^1(E)$ 满。

## 4. 即使换了第一角的基，$T$ 的一阶项仍是零

上节的平凡化在 $E_R$ 上给一个模 $t$ 为恒等的自同构。取方向从常值族到所给族，记它在 $V_R$ 上诱导的自同构为 $g_t$。由换序定义的自然性有
\[
                    T_t=g_t T g_t^{-1}.
\]
设 $u=\dot g_0$，它是 $E$ 的一个导子在 $V$ 上诱导的导子。记 $C=[T,u]$。由 §2，$C$ 消去 $V^2$，像在 $\operatorname{soc}V$。以下证明 $C=0$。

先记一条相容性。**$A$ 的任何导子在 $V$ 上诱导的算子均与 $T$ 交换**，这里用 (4) 的对应。事实上，导子检测 §2 的两向一次扩张同构和联络公式，从任一 $\partial\in\operatorname{Der}_k A$ 给出 $d_B\in\operatorname{Der}_k B$ 和 $H:N\to N$，满足
\[
                  H(bna)=d_B(b)na+b H(n)a+bn\partial(a).
\]
减内导子可令 $d_B$ 消去两个幂等元。它在去底中心的作用与 $\partial$ 对应。为见这点，用另一个双数参数 $v$，$1+v H$ 将 $1+v d_B$ 和 $1+v\partial$ 两个作用扭曲交织起来。将两端中心作用之差的投射双模分解同时扭曲，再取 $v$ 的系数，仍是经投射双模分解。具体地，扭曲后的外积自由双模可按这两个自同构换回原自由双模，一阶系数为两个经原投射模分解的复合之和。故去底中心上的作用相同。特征零下导子保持根基，可在常值幂级数环上取指数后对根基的幂零元取一次项，在此只需交换局部角和中心。$d_B$ 保持两个角和混合乘积，故由 (3) 的换序定义，其在 $V$ 上的作用与 $T$ 交换。这就证明了相容性。

按迹为零的截面，$E$ 是 (4) 取 $P=1$ 时的代数。因 $u$ 得自 $E$ 的导子，有标量 $d_0$ 和线性泛函 $\ell:V\to k$ 使
\[
                 b(u a,c)+b(a,u c)=d_0 b(a,c)+\ell(ac).
\]
这是导子在单底上的系数等式。反向也成立，给 $V$ 上的导子加上 $\ell(-)s_e$，再令单底上为 $d_0$ 倍恒等即可。对 (4) 计算，
\[
 \begin{aligned}
        b(P u a,c)+b(P a,u c)
           &=d_0 b(P a,c)+\ell(P(ac))+\delta_2 b(Ca,c).             \tag{6}
 \end{aligned}
\]
若 $\delta_2\ne0$，因左右前面各项都是对称双线性形式，$C$ 关于 $b$ 自伴。$C$ 消去 $V^2$ 且像在底中，故本身是 $V$ 的导子，并且
\[
                 PC=CP=p C,\qquad TC=CT=\beta C .
\]
若 $\delta_2=0$，(6) 已说明 $u$ 来自 $A$ 的导子。否则将
\[
                            u'=u-\frac{\delta_2}{2p}\,C
\]
代入 (6) 左边，最后的误差项完全消去。于是 $u'$ 来自 $A$ 的导子，因而与 $T$ 交换。由 $C$ 与 $T$ 交换，$u$ 也与 $T$ 交换。两种情形都得到 $C=0$，即
\[
                                 \dot T_0=0 .                         \tag{7}
\]

## 5. 用核的变形得到整数

仍取特殊纤维的盖 $\pi:P_0\to X$、核 $K$ 及内射包 $\iota:X\to Q_0$，记 $d_0=\iota\pi$。由 $L\mid x^2$，$X$ 和 $K$ 均不为单模，也都无投射项且不可分解。给定 $a\in J\setminus J^2$，先固定一张满足 $d_0 h d_0=a d_0$ 的矩阵 $h:Q_0\to P_0$。

在 §2 的任一族中，可以取 $h_a$ 约化为这张预先固定的 $h$。事实上矩阵线性算子 $U\mapsto d U d$ 的像在两纤维的维数分别就是对应的投射分解空间维数，因可沿盖提升并自内射包延拓。这两个维数相同，故取核与换底相容，可对任一特解加上核的提升。

任取 $\ell:K/JK\to k$，$y\in P_0$ 满足 $\pi(y)\in\operatorname{soc}X$。有 $Jy\subseteq JK$。理由是 $y\in JP_0$，对 $u\in J$ 取 $h':X\to P_0$ 使 $\pi h'=u_X$，于是
\[
             uy=(u_{P_0}-h'\pi)y+h'\pi(y)\in JK+I P_0=JK .
\]
这里 $\operatorname{soc}K=I P_0\subseteq JK$。用 $v-t\ell(v)y$，$v\in K$，在 $P_{0,R}$ 中张成子模并取商得到 $\mathcal X$。它是自由底模且被 $I_R$ 消去。取对应的盖及内射包提升，微分满足
\[
                       \dot d_0(v)=\ell(v)\,\iota\pi(y)\qquad(v\in K).
\]
下标零在此指 $t=0$。将 $c=a$ 代入 (5)。由 (7)，$\frac{d}{dt}\operatorname{Tr}(h_a d)|_{t=0}$ 属于 $I$，故
\[
                   \operatorname{Tr}_{E}\big(\dot d_0(a-hd_0)h\big)=0 .
\]
这里 $W_{a,a}(0)=2(a-hd_0)h$，已除去二。矩阵 $(a-hd_0)h$ 的像在 $K$ 中。令 $\iota\pi(y)$ 逐一取遍 $Q_0$ 标准基向量乘 $s_e$，则上式正是 $s_e$ 乘 $\ell$ 在相应列上的值。因 $\ell$ 任意，得
\[
                              (a-hd_0)h(Q_0)\subseteq JK .
\]
这一步的所有变形都使用同一张特殊矩阵 $h$。

取 $H=h\bmod J$，$D_\xi$ 为 $d_0$ 在 $\xi\in (J/J^2)^*$ 方向的一次矩阵。由 $JK\subseteq J^2P_0$ 及 (3)，有
\[
                 H D_\xi H=\xi(a)H,\qquad
                 \operatorname{Tr}(H D_\xi)=\beta\,\xi(a).
\]
取 $\xi(a)=1$，第一式使 $H D_\xi$ 为幂等，故 $\beta$ 是非负整数。又 $w_2\ne0$，故为正整数。$w$ 本原，$\beta=w_2/w_1$ 迫使 $w_1=\pm1$。由 (2)，$\delta_2=0,\ \delta_1=w_1,\ x=L\beta$，并得 (1) 中的矩阵。此时 (4) 中 $P=\pm 1$，故 $A\cong E$。若 $\varepsilon=1$，$q=1$ 已在开轨道定理中排除。若 $\varepsilon=-1$，$q=1$ 使第二角维数为 $L-1$，小于其中心像维数 $L$，也不可能。证毕。

**边界。** 本文在 §3 只把两点代数平凡化。§4 为导子层的校正，以得到 $T$ 的一次变化为零。证明并未从两个去底中心同构直接推出两侧代数同构，也未在负号情形先行调用开轨道结论。
