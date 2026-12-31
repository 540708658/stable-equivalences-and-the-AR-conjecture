# 加性稳定等价下的普通扩张中项及全部退化区间

2026 年 12 月 20 日。接同调组 StAR-rankminimum §1、本组 QH-AR-pairing §§13–19 与 work/dec19-open §1。QH-AR-pairing 已在 $k$ 线性加性情形给出带投射的逐条搬运与数值伴随。这里改从连接箭参数化全部扩张类，允许非 $k$ 线性的加性等价。后者已有 Morita 型的开集及两两交。以下改用加性等价，保留每条普通短列上的投射直和项。结论在对象同构类上成立，未构造模范畴的正合函子。尚无计数不等式。

设 $A,B$ 为代数闭域上基本有限维自入射代数，去掉半单块。设 $F:\underline{A\text{-mod}}\to\underline{B\text{-mod}}$ 是加性等价，$G$ 为逆。$M^0$ 为去掉投射项的模，稳定对象用这样的模代表。$S_i,T_v$ 为两组单模，$X_i=FS_i,Y_v=GT_v$。$H$ 表示稳定 Hom，$p(M,N)$ 表示经投射分解的普通箭空间的维数，$P_A(z)=\bigoplus_i(Ae_i)^{z_i}$，$d$ 为组成列。设
\[
 L_{\cdot i}=d_B X_i,\quad E_{\cdot v}=d_A Y_v,\quad
 U=L^{\mathsf t},\ W=E^{\mathsf t},\quad
 Q_{ij}=p_B(X_j,X_i),\quad Q'_{vw}=p_A(Y_w,Y_v).
\]

## 1　移位的对象和弱核

先去掉稳定范畴里孤立的不可分解对象，即每一支以它为靶的非零不可分解间箭均可逆的对象。此处要求双向孤立与此相同。事实上稳定 Serre 对偶给出从逆 Serre 像来的非零箭，故该像同构于它，反向同样孤立。任一此类对象是单模，因为无投射项模到单商的投影稳定非零。若 $S$ 孤立，$P(S)/\operatorname{soc}P(S)\to S$ 和 $S\to JI(S)$ 均稳定非零，两模不可分解，故入射与投射包长均为二。$\Omega$ 保持孤立，沿底置换反复即得一个无外连箭的根基平方零整块。反之这类块的不可分解非投射模均为单模，可从投射覆盖的半单核按重数选基看出。因此所删对象在两端对计数贡献相同。

对剩余部分，有 $F(\Omega V)\simeq\Omega(FV)$，此处只说对象。对不可分解 $V$ 选非零非同构 $f:D\to V$，$D$ 亦不可分解。在三角
\[
 \Omega V\longrightarrow E_f\longrightarrow D\xrightarrow f V
\]
中，$E_f\to D$ 是极小右弱核。若有非零直和项的包含在此映为零，则经 $\Omega V$ 分解。因 $\Omega V$ 不可分解，$\Omega V\to E_f$ 分裂单，违背 $\Omega f\ne0$。这里用 Krull–Schmidt 范畴中右极小等价于没有映为零的非零直和项。前一支也是极小右弱核，因 $f$ 非分裂满而前一支非零，其源不可分解。两次取极小右弱核由加性等价保持，给出断言。对逆移位同理。

对任意 $f:D\to V$，选分解 $V=V_0\oplus V_1$，使 $f=(f_0,0)$ 且 $f_0$ 左极小。上述 $E_f$ 是 $E_{f_0}\oplus\Omega V_1$。这里 $E_{f_0}\to D$ 仍为极小右弱核。否则 $\Omega V_0$ 有非零分裂满分量杀掉 $\Omega f_0$，与左极小相矛盾。因此 $F E_f\simeq E_{Ff}$，包括原三角含有平凡项的情形。未用三角函子结构。

## 2　同时补齐投射项

在任意普通模上定义对象
\[
 \Phi M=F(M^0)\oplus P_B((p_A(M,Y_v))_v),\qquad
 \Psi N=G(N^0)\oplus P_A((p_B(N,X_i))_i).                          \tag{1}
\]
两者保持直和，送投射的重数矩阵分别是 $W,U$，送单模到 $X_i,Y_v$。

**断言。** 固定普通两端 $V,D$，有集合双射
\[
 \operatorname{Ext}^1_A(D,V)\longleftrightarrow
             \operatorname{Ext}^1_B(\Phi D,\Phi V)                 \tag{2}
\]
将中项为 $M$ 的扩张送到中项同构于 $\Phi M$ 的扩张。无需双射对所有两端的态射自然。

确实，把两边写成稳定箭 $D\to\Sigma V$ 及 $FD\to\Sigma FV$，用 $F$ 和任选的靶端同构。对 $0\to V\to M\to D\to0$ 及稳定连接箭 $f:D\to\Sigma V$，任意 $Y$ 满足
\[
 p(M,Y)=p(V,Y)+p(D,Y)+
         \dim\operatorname{im}\big(H(\Sigma V,Y)\xrightarrow{f^*}H(D,Y)\big).
                                                                    \tag{3}
\]
投射内射使限制经投射的箭到 $V$ 满。核中箭唯一经 $D$ 分解，所用 $D\to Y$ 在稳定范畴里恰落在式中所示的像。对 $Y=Y_v$ 和 $T_v$ 比较两端，像的维数相等。因为像为相应稳定端环上的模，其长度就是维数，加性等价保持该长度。目标端的 $p(-,T_v)$ 计算投射重数，源端前两项正是按 (1) 已补入的重数。结合 §1 对非投射部分的结论即得 (2)。

于是
\[
 d_B\Phi M=L d_A M,\qquad
 \Psi\Phi M\simeq M\oplus P_A(Qd_A M),                            \tag{4}
\]
并有反向结论。第一式用组成列。第二式对单模即定义，归纳时在 (2) 中选取反向的靶端同构使复合连接箭还原原箭。两端此前多出的投射项在短列中分裂，故重数按组成相加。特别地
\[
 L C_A=C_B W,\quad EL=I+C_AQ,\quad UW=I+QC_A,\quad WQ=Q'L .
\]
最后一式在 $\Phi\Psi\Phi S_i$ 上比较两种分解。无需 Cartan 非奇异。

还有
\[
 \dim\operatorname{Hom}_B(\Phi M,\Phi N)
 -\dim\operatorname{Hom}_A(M,N)=(d_A M)^{\mathsf t}Q^{\mathsf t}d_A N . \tag{5}
\]
固定 $N$ 时左式对 $M$ 的短列可加，因为普通 Hom 的满性缺额由 $H(\Sigma V,\Sigma N)\to H(D,\Sigma N)$ 的像给出，此处在 $f$ 上预合成，等价保持。固定 $M$ 时普通缺额由 $H(M,D)\to H(M,\Sigma V)$ 的像给出，同样保持。投射项不影响缺额。故可在单模对上定出值。

特别地有两向的数值伴随
\[
 \dim\operatorname{Hom}_B(N,\Phi M)=\dim\operatorname{Hom}_A(\Psi N,M),
 \qquad\dim\operatorname{Hom}_B(\Phi M,N)=\dim\operatorname{Hom}_A(M,\Psi N).
\]
在 (5) 把第一个变量换成 $\Psi N$，左边额外投射给 $(d_B N)^{\mathsf t}(Q')^{\mathsf t}L d_A M$（即将 $d_B N$ 整列转置）。右边相同，因为 $QE=UQ'$。另一式对换代数。也可各自减去稳定 Hom，得相同的投射因子化维数等式。

## 3　整个开区间

写 $M\preceq N$ 表示 $N$ 在 $M$ 的普通轨道闭包中，维数向量固定。由 [Zwara 的退化定理](https://www.cambridge.org/core/journals/compositio-mathematica/article/degenerations-of-finitedimensional-modules-are-given-by-extensions/4BE71C7F23DFA1FFFEF0D68EDB0F289C)，这等价于有短列 $0\to N\to M\oplus Z\to Z\to0$。故 (2) 保持普通退化。反向用 (4) 消去两边相同的投射项即可。消去的理由是，在固定投射内射直和项存在的开集内，可在特殊点附近正则选取该直和项的分裂单满对，再对补空间局部选基。具体地，到投射的 Hom 与从投射出发的 Hom 由对应顶点的对偶及原向量空间给出，可先延拓两支箭再用可逆复合修正。因此一边的补项在另一边补项的轨道闭包中。

令 $a\in\mathbb N^n$，$X^a=\bigoplus X_i^{a_i}$。有
\[
 \{\Phi M:d_A M=a\}=\{N\in\operatorname{Rep}_B(La):N\preceq X^a\}
   =\{N\in\operatorname{Rep}_B(La):(p_B(N,X_i))_i\ge Qa\}.          \tag{6}
\]
取全部换基。第一项含于第二项因为 $M$ 退化到半单化。$p_B(N,X_i)$ 是 $\operatorname{Hom}_B(N,B)\otimes_B X_i\to\operatorname{Hom}_k(N,X_i)$ 的像维数，也可将张量改在 $k$ 上。前一 Hom 随 $N$ 成向量丛，故秩在特殊化下不增。由此第二项含于第三项且第三项开。在第三项写 $\Psi N=M\oplus P_A(Qa)$，用 (4) 先得 $d_A M=a$，再消去 $P_B(WQa)=P_B(Q'La)$ 得 $N\simeq\Phi M$。

因而固定维数向量的全部普通轨道的偏序同构于这个开集的轨道偏序，保持轨道之间的维数差，最后一点由 (5) 得到。两开集的交仍由 work/dec19-open (2) 给出，只需用 (4) 替换复合函子等式。所有 $X$ 旗能按扩张逐次提升到普通组成列，若固定旗的重数为 $a$，其对象恰在 (6)。未声称原等价在模簇上给出正则映射。

**一个更强的秩检验。** 若 $d_B N=La-b$，$b\ge0$，而 $p_B(N,X_i)\ge (Qa)_i$ 对全部 $i$ 成立，则
\[
               N\simeq P_B(Q'b)\oplus\Phi M',\qquad
                          d_A M'=a-Eb .                            \tag{7}
\]
因为 $N\oplus T^b$ 落入 (6)，其原像必有 $Y^b$ 为直和项。用 $\Phi Y^b=T^b\oplus P_B(Q'b)$ 消去。反过来该分解也足够。故把原像的组成减少 $b$ 时即使允许投射项，也须逐项补入至少 $Q'b$。例如 $a$ 不逐项支配任何 $Y_v$ 的组成列时，根本不能发生严格减少。

尚未找出从这些开集强制 $n\le m$ 的论证。限制到去底商以后，不同 $a$ 的开集可以落在不同不可约分支。在实际 Morita 型输入，(1) 就是原函子的对象值。
