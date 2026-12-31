# 稳定等价的单模像组成矩阵可以怎样改变

2026-12-18　拟遗传组研究稿，供独立复核。文中只讨论有限维左模。先解释连续两层的相邻普通 Hom，再利用本来会丢失的非单核信息，选择添点模来改变整张组成矩阵。

## 1　设定和结论

固定代数闭域 $k$，取有限维基本自入射代数 $A,B$，均非零且无半单直积因子。取给出 Morita 型稳定等价的正合双伴随 $F:A\text{-mod}\to B\text{-mod}$ 和 $G$。实现双模去掉投射双模直和项。记单模为 $S_i,T_v$，种数为 $n,m$，顶到底的置换矩阵为 $\Pi_A,\Pi_B$。规定
\[
 X_i=FS_i,\quad Y_v=GT_v,\quad Z_i=\Omega_B X_i,\qquad
 L_{vi}=[X_i:T_v],\quad E_{iv}=[Y_v:S_i].
\]
$\Omega$ 取极小合痕，$\Sigma$ 取极小余合痕。$X_i,Y_v$ 均不可分解非投射。Cartan 矩阵取投射的组成向量为列。对底置换 $\sigma$，$\Pi\mathbf e_i=\mathbf e_{\sigma i}$，Nakayama 函子 $\nu$ 在单模上给 $\sigma^{-1}$。

**主定理。** 设全部 $X_i$ 非单。任给整数矩阵 $M$，其大小 $m\times n$，满足
\[
                      \Pi_B M=M\Pi_A. \tag{1}
\]
可在两端各添 $s=m+13$ 个点，得到基本自入射代数 $A',B'$ 间真实的 Morita 型稳定等价。新代数没有半单块，新的底置换是原置换分别直和同一置换 $\pi$。存在整数可逆且与相应底置换交换的两矩阵 $U,W$，使新等价的单模像组成矩阵 $L'$ 满足
\[
               U L' W=\begin{pmatrix}M&0\\0&I_s\end{pmatrix}. \tag{2}
\]
具体地，$U,W$ 在各自整格上行列式为 $\pm1$。等价先提升到中间扩张，再取一次合痕。实际 $L'$ 的条目仍然非负。(2) 指定的是整消元结果。若所给输入尚有单模像为单的情形，只需先在两端各添一个固定点，再取一次合痕，见第 8 节。

在特征零辅助域上，可同时使每一个底置换特征空间上的秩达到两端维数的较小值。若两端底置换均恒等，则所有辅助域上都可同时达到最大秩。例如假设 $n>m$，新 $L'$ 可取为整分裂满射，$\ker (L')^{\mathsf t}=0$。这没有假设原来两边的核中有一边为零。

## 2　相邻阶的普通 Hom 恢复什么

写 $Z$ 的第 $i$ 列为 $Z_i$ 的组成，$E_1$ 的第 $v$ 列为 $\Sigma_A Y_v$ 的组成，$P$ 的第 $i$ 列为 $X_i$ 的顶重数。记
\[
 Q_{ji}=\dim_k\mathcal P_B(X_i,X_j),\qquad
 H^0_{ji}=\dim_k\operatorname{Hom}_B(X_i,Z_j).
\]
这里 $\mathcal P_B$ 是经投射因子化的箭。由覆盖和双伴随，
\[
 \begin{aligned}
 Z&=C_B P-L,& E_1&=C_A P^{\mathsf t}\Pi_B^{\mathsf t}-E,\\
 H^0&=P^{\mathsf t}\Pi_B^{\mathsf t}L-Q,&
 EL&=I+C_AQ,\qquad L^{\mathsf t} E^{\mathsf t}=I+QC_A .
 \end{aligned} \tag{3}
\]
第二式用 $\operatorname{soc}Y_v$ 的重数是 $P^{\mathsf t}$，由 $F\dashv G$ 得到，且 $P$ 交换两底置换。第三式对 $0\to Z_j\to P_{X_j}\to X_j\to0$ 取 $\operatorname{Hom}(X_i,-)$。末两式分别在单模和投射上计算 $GF$，其投射双模余项在 $S_i$ 上给各投射的重数恰为 $Q_{ji}$，用 $G\dashv F$ 检验到 $S_j$ 的投射因子化即可。由 $LC_A=C_BE^{\mathsf t}$ 和 $\Pi_B^{\mathsf t} C_B=C_B^{\mathsf t}$ 得
\[
          C_AH^0=I+E_1L,\qquad H^0C_A=I+Z^{\mathsf t}E^{\mathsf t}. \tag{4}
\]
于是任意辅助域上 $H^0$ 给
\[
        \ker L \xrightarrow{\sim}\ker E^{\mathsf t},
        \qquad x\longmapsto -Qx,\quad \text{逆为 }C_A .
\]
为核对落点，在投射余项上比较 $GFG$ 的两种结合，或再用 $FG$ 的余项重数矩阵 $Q_B$。由 $G(FG)=(GF)G$ 得 $L^{\mathsf t} Q_B=QE$，由 $(FG)F=F(GF)$ 得 $E^{\mathsf t}Q=Q_BL$。反向由 $LC_A=C_BE^{\mathsf t}$。特别 $\operatorname{rank}L=\operatorname{rank}E$。不能把 $\ker E^{\mathsf t}$ 视作 $\ker L^{\mathsf t}$。

更一般地，对无投射项的任一 $B$-模 $V$，用 $d(V)$ 表示组成向量，$V^\star$ 表示 $GV$ 去掉投射项。令 $h(V)$ 为列向量，$h(V)_i=\dim\operatorname{Hom}_B(V,Z_i)$。则
\[
                    C_A h(V)=E_1d(V)+d(V^\star). \tag{5}
\]
确实 $h(V)=P^{\mathsf t}\Pi_B^{\mathsf t}d(V)-(\dim\mathcal P_B(V,X_i))_i$。末列正是 $GV$ 的投射项重数。特别地，不可只把 $V$ 用组成向量替代。

## 3　同一组实际模提供两种独立的整坐标

置 $D_0=B/\operatorname{soc} B$。无 $B$-投射项的模恰为 $D_0$-模。每个 $Z_i$ 在 $D_0$ 上不可分解且非内射。因为 $D_0$ 的不可分解内射恰为各 $J_BP_b=\Omega_B T_b$，若 $Z_i$ 是其中之一，则 $X_i$ 是单模。这里 $P_b$ 表示 $B$ 上顶为 $T_b$ 的投射覆盖。取 $D_0$ 上几乎裂列
\[
             0\longrightarrow Z_i\longrightarrow R_i
                      \longrightarrow W_i\longrightarrow0. \tag{6}
\]
取实际模表 $\mathcal V=(V_j)_{j=1}^r$，收全部 $T_v$ 和每个 $i$ 的 $Z_i,R_i,W_i$，重复项独立用点，$R_i$ 不拆开。$r=m+3n$。$\nu_B^{-1}$ 置换这些标号，因为稳定等价交换 Serre 函子与平移，且几乎裂列同构唯一。记标号置换及其置换矩阵为 $\rho$，所以 $V_{\rho j}\simeq\nu_B^{-1}V_j$。写
\[
       D=(d(V_j))_j,\qquad H_{ji}=h(V_j)_i .
\]
令 $R:\mathbb Z^m\to\mathbb Z^r$ 选最初 $m$ 个位置，$S:\mathbb Z^n\to\mathbb Z^r$ 的第 $i$ 列在 (6) 三项的位置分别写 $1,-1,1$，其余写零。则
\[
           DR=I_m,\quad DS=0,\quad S^{\mathsf t}H=I_n . \tag{7}
\]
第三式对 (6) 取 $\operatorname{Hom}_{D_0}(-,Z_l)$。被左几乎裂箭漏掉的商正好是根基商，在 $i=l$ 时一维，其余为零。所有矩阵均与相应置换交换。尤其 (5) 与 (7) 合起来还给出
\[
                (d(V_j^\star))_j S=C_A .
\]
这里的有符号组合在 $B$ 上逐点组成全零，送回 $A$ 去掉投射项后恰好留下整张原 Cartan 矩阵。这是控制行和列分开的关键。

## 4　带指定新角的 Frobenius 代数

先对任意一族非零无投射项模 $V_j$ 和置换 $\rho$ 如上构造代数 $B^\flat$，使旧角为 $B$，新点 $g_j$ 满足 $e B^\flat g_j\simeq V_j$，$e$ 是旧点之和，底置换为 $\Pi_B\oplus\rho$。新角 Cartan 减单位等于
\[
                  K_*=(\dim\mathcal P_B(V_i,V_j))_{ij}+\rho . \tag{8}
\]
以下详述，以允许 $V_j$ 分解、有重复、互相有稳定箭。

取以旧不可分解投射和新标号模为对象的加性范畴。对任意两标号 $U,V$，先取
\[
       \mathcal T(U,V)=U^\vee\otimes_B V,\qquad U^\vee=\operatorname{Hom}_B(U,B).
\]
普通评价 $\varepsilon$ 把 $a\otimes y$ 送到 $u\mapsto a(u)y$，像为 $\mathcal P_B(U,V)$。复合取
\[
        (b\otimes z)\circ(a\otimes y)=a\otimes b(y)z .
\]
即将两段投射因子化在中间实际复合。由张量平衡即得结合，在任一端为投射时评价为同构。每个新标号另加一个形式恒等元，旧投射处使用通常恒等元。$\ker\varepsilon$ 在两边与张量复合均为零，因为上式也可先在另一边取普通复合。

给每个对象 $U$ 指定对应 $\nu U$ 的标号 $U^\nu$ 和同构 $U^\nu\to\nu U$。在新点 $U=V_i$ 时标号为 $\rho^{-1}i$。有自然完美配对
\[
          D_k\mathcal T(U,V)=\operatorname{Hom}_B(V,\nu U),\qquad
          D_k\ker\varepsilon=\underline{\operatorname{Hom}}_B(V,\nu U).
\]
后一式来自一投射满射 $P\to U$ 和一投射内射包 $U\to I$。$\operatorname{Hom}(I,V)$ 满到张量，$\operatorname{Hom}(U,V)$ 嵌入 $\operatorname{Hom}(P,V)$，复合由 $P\to U\to I$ 给出。对偶后，评价像的对偶嵌入 $\operatorname{Hom}(V,\nu U)$ 中为经 $\nu P$ 分解的全部箭。

在 $\mathcal T(U,U^\nu)$ 取对应指定同构的线性型 $\ell_U$。对每个 $U,V$ 的张量核作如下商。若 $V$ 不是标号 $U^\nu$，杀掉整个核。若 $V=U^\nu$，只杀掉核中 $\ell_U$ 的零空间。由于张量核与张量箭复合全为零，逐块商去的子空间构成理想。指定同构的稳定类非零，故恰在对应位置留一维。形式恒等上的 $\ell$ 取零。

对 $a:U\to V$ 和 $b:V\to U^\nu$ 的配对 $\ell_U(ba)$ 非退化。在两边的张量部分，其左右根基正是上述保留的核。具体地它把第一支张量与第二支的实际投射因子化配对，故左根基为第一支的核，右根基为第二支的核。左核只在 $V=U^\nu$ 的新点位置出现，直接与 $1_V$ 配对非零。右核只在 $V=U$ 的新点位置出现，与 $1_U$ 配对非零。即便两处同时出现，先与右核配对检测左侧恒等系数，再与张量和恒等配对即可检出其余部分。

取全体标号直和的自同态环的对立为 $B^\flat$。以上配对给出内射的可表函子，故 $B^\flat$ 自入射，底置换如所述。新标号上的张量全落在根基，因为模掉张量核后，两个新点之间的张量是投射因子化，旧新之间的复合也是投射因子化。更具体地，映到实际模的箭时，旧点根基及新旧交叉箭在普通直和自同态环的根基内，新点张量箭也在此根基内。评价若在另加的恒等处有非零系数，其新对角块在原模上不可能为零，因为投射因子化在根基内。故余下评价核平方零，这证明上述根基描述，代数基本。(8) 由保留的核维数得到。

允许再加入若干 $V_j=0$ 的标号，另成置换轨道。先直积上沿这些轨道的根基平方零自入射代数，底按指定置换，每个点保留一个单底，包括固定点的环。将 (8) 中投射因子化表补零，置换相应扩大，仍以 $\rho$ 暂记。

**调整尺寸。** 对任意整数矩阵 $K\ge K_*$（逐项）且 $(K+I)^{\mathsf t}=\rho^{-1}(K+I)$，可将新角 Cartan 减单位改为 $K$。在每个 $g_i B^\flat g_j$ 添 $(K-K_*)_{ij}$ 支箭。这一数目与位置 $(\rho j,i)$ 相同，指定两个空间的非退化配对，后者左乘前者的值放在 $g_j$ 的单底中。每个有序位置分别指定，单一空间自配时取单位矩阵。新箭与原根基的乘积为零，其余未规定的新箭乘积为零。三项根基乘积只要含新增箭即为零，故乘法结合，原 Frobenius 型在新箭上延拓为零后仍非退化。旧新交叉块和旧角均不变。保留的新角仍记 $B'=S$。


## 5　稳定等价的提升与添点后的合痕

这一节复述《QH-AR-trace》§§2–4 以及合作者第 4 项的限制与诱导证明，核对这里使用的非半单新商。令 $W_0=\operatorname{End}_A(GB)^{op}$，$B\subset W_0$ 由右乘给出。$GB$ 为投射生成元，因为 $A\mid GFA$。用 $\operatorname{Hom}_A(GB,-)$ 作 Morita 等价，$F$ 即限制，$G$ 即诱导。于是
\[
              W_0=B\oplus P,\quad
              W_0\otimes_B W_0=W_0\oplus K_0.
\]
第一式以包含作第一项的嵌入，第二式以乘法作第一项投影，余项分别是 $B^e,W_0^e$ 上投射双模。确实单位和余单位在稳定范畴可逆，将包含或乘法与任一已有双模分解的正则项复合，给出的中心元在每个单模上稳定可逆，因无半单块即为单位。调整直和分解可取指定嵌入和投影。

以 $S=B'$，$eSe=B$，作
\[
        S'=S\oplus(Se\otimes_B P\otimes_B eS).
\]
$S$ 为子代数。两个纯张量 $[x,u,y]$ 和 $[x',v,y']$ 的积，先在 $W_0$ 算 $w=u(yx')v=w_B+w_P$，再取 $xw_B y'+[x,w_P,y']$。两种三重积都将 $u(yx')v(y'x'')z$ 在 $W_0$ 内分解，故乘法结合。由此
\[
 \begin{aligned}
 eS'e&=W_0,& S'e&=Se\otimes_B W_0,& eS'&=W_0\otimes_B eS,\\
 S'/S'eS'&=S/SeS .
 \end{aligned}
\]
由 $\operatorname{add}Se=\operatorname{add}D_k(eS)$，乘法给 $Se=\operatorname{Hom}_B(eS,B)$，可在 $D_k(eS)$ 的直和项上由张量伴随检验。进而
\[
  \operatorname{Hom}_{W_0}(eS',W_0)
   =\operatorname{Hom}_B(eS,W_0)
   \simeq\operatorname{Hom}_B(eS,B)\otimes_B W_0=S'e.
\]
这个同构由乘法给出。$W_0$ 自入射且取角正合，所以 $S'e$ 左内射，右边的 $eS'$ 同理。

乘法核为
\[
 \ker(S'\otimes_S S'\to S')
       \simeq S'e\otimes_{W_0}K_0\otimes_{W_0}eS'.
\]
映射用两边相乘。将第二因子模 $S$，乘法核同构于 $S'\otimes_S(S'/S)$，逆为 $x\otimes\bar y\mapsto x\otimes y-xy\otimes 1$。同样将 $K_0$ 作为左 $W_0$ 右 $B$ 双模写成 $W_0\otimes_B P$。两边于是都化为 $S'e\otimes_B P\otimes_B eS$，且所写映射给恒等。故核是投射内射双模，乘法分裂。$S'/S$ 是投射双模，限制和诱导给出 Morita 型稳定等价。$S'$ 在 $S$ 上投射内射，$\operatorname{Hom}_S(S',S')$ 以源的右乘给左 $S'$ 作用，是余诱导的内射模。乘法的双模截面给正则模在该模中的分裂嵌入，故 $S'$ 左自入射。取其基本代数 $A'$。

单模标号方面，用
\[
 cX=\operatorname{im}\big(Se\otimes_B X\to
                      \operatorname{Hom}_B(eS,X)\big)
\]
表示中间扩张，$c'$ 指 $S'$ 的对应构造。$cX$ 的顶和底均仅在旧点。事实上它是由旧点生成的模的商，又是由旧点余生成的模的子模。反过来，任何顶底仅在旧点的模都由上述像给出。因 $S'e=Se\otimes_B W_0$ 且 $eS'=W_0\otimes_B eS$，$c'U$ 限制到 $S$ 恰为 $c(U|_B)$，两箭均用 $(yx)u$ 求值。$W_0$-单模的中间扩张给全部 $e$ 不杀的单模。其余是 $S/SeS$ 的单模，每个新点一个，在限制下一一匹配。这里并未要求 $S/SeS$ 半单，亦未把 $S$ 的新本原幂等元直接当作 $S'$ 的本原幂等元。旧像为 $cX_i$，不含投射项，因为旧投射限制到 $B$ 为投射，新投射有新顶。故 $S'$ 无半单块。新底置换由匹配单模及 $\nu$ 与稳定等价交换得到。旧投射的底置换也由取旧角或 $\nu c=c\nu$ 得到。

现在把提升后的等价左复合 $\Omega_S$，取给定稳定函子的极小张量实现。这里用到自入射代数的正则双模合痕与余合痕给出 Morita 型稳定自等价。极小实现没有投射双模项，因此单模像不含投射项。若含某投射 $Q$，从 $Q$ 提升单模像中的嵌入到实现双模第 $i$ 列，得到 $Q\otimes_k e_iA'\to U$，其中 $U$ 是该双模。右模取顶后单，因两侧在右侧都投射，提起顶上的左逆即得单射。源是内射双模，矛盾。

在 $S$ 上，$Se\otimes_B P_{X_i}\to cX_i$ 是极小覆盖，顶由中间扩张保持。该投射也等于 $\operatorname{Hom}_B(eS,P_{X_i})$。由后一个描述及左正合性，
\[
           \Omega_S cX_i=\operatorname{Hom}_B(eS,Z_i).
\]
限制旧角为 $Z_i$，在新点 $j$ 处的维数为 $\dim\operatorname{Hom}_B(V_j,Z_i)$。新单模 $T'_j$ 的像则是 $J_Sg_j$。因此实际组成矩阵为
\[
                    L'=\begin{pmatrix} Z&D\\H&K\end{pmatrix}. \tag{9}
\]
这里和下节给增加的零模标号在 $D,H$ 中分别补零列、零行。

## 6　整消元及底置换修正

须注意扭转关系的对象是 $K+I$。它等价于
\[
            (K-\pi)^{\mathsf t}=\pi^{-1}(K-\pi), \tag{10}
\]
$\pi$ 是新标号的底置换。若 $\pi$ 非恒等，通常 $K^{\mathsf t}\ne\pi^{-1}K$。下列做法将需要一般对称整矩阵的操作全部放在固定点上。

**第一步　选 $m$ 个实际模。** 第 3 节的模表只作材料用。记 $\alpha_i=[Z_i]+[W_i]-[R_i]$，则 $d(\alpha_i)=0$，$h(\alpha_i)=\mathbf e_i$。记 $H_T$ 的第 $b$ 行为 $h(T_b)^{\mathsf t}$，置 $a=M-Z-H_T$。取 $V_0$ 为第 3 节整个模表的充分多份直和，重数大于 $|a_{bi}|$ 的最大值。对每个 $b$ 取实际模 $U_b$，在分裂群中要求
\[
          [U_b]=[T_b]+\sum_i a_{bi}\alpha_i+[V_0].
\]
上述重数保证每个材料位置在消去负号后都有非负重数，故这样选的 $U_b$ 存在。$V_0$ 受 $\nu_B$ 保持。因 $a$ 与两置换交换，$\nu_B^{-1}$ 在 $U_b$ 上给 $\Pi_B$。记 $\mathbf1$ 为长度 $m$ 的全一列，$d_0=d(V_0)$，$h_0=h(V_0)$。以这 $m$ 个模作新标号，得到第 (9) 式相应两块
\[
 D_1=I_m+d_0\mathbf1^{\mathsf t},\qquad
 H_1=M-Z+\mathbf1 h_0^{\mathsf t}.
\]
在下文最终添正箭前的形式矩阵中，先给这 $m$ 个点取 $-I_m$ 的块。它满足 (10)。消元所得
\[
      Z+D_1H_1=M+\mathbf 1 h_0^{\mathsf t}+d_0 w^{\mathsf t},
           \qquad w^{\mathsf t}=\mathbf1^{\mathsf t}H_1 . \tag{11}
\]
所多的两项都是外积，两个列向量和两个行向量分别受相应置换保持。

**第二步　六个固定点承载两个外积。** 第一个固定点取 $\bigoplus_b T_b$，第二个取 $V_0$。对于 $x=h_0,w$，各取两个实际模 $V_x^+,V_x^-$，按第 3 节材料位置把 $\sum_i x_i\alpha_i$ 的正负重数拆开。因 $x$ 受置换保持，正负两份可各自取为 $\nu_B$ 不变的模。设按此顺序的六个点对应 $D_2,H_2$。在 $\mathbb Z^6$ 的标准基 $e_j$ 中令
\[
 B_0=e_1(e_3-e_4)^{\mathsf t}+e_2(e_5-e_6)^{\mathsf t},
 \qquad T_0=B_0+B_0^{\mathsf t}.
\]
由 $d(\alpha_i)=0$ 得 $D_2B_0^{\mathsf t}=0$，于是
\[
             D_2 T_0 H_2=\mathbf1 h_0^{\mathsf t}+d_0w^{\mathsf t}. \tag{12}
\]

**第三步　整可逆的新角。** 再添六个取零模的固定点。构造形式矩阵及其整逆
\[
 \mathcal K=\operatorname{diag}
       \left(-I_m,\begin{pmatrix}0&I_6\\ I_6&-T_0\end{pmatrix}\right),
 \qquad
 \mathcal K^{-1}=\operatorname{diag}
       \left(-I_m,\begin{pmatrix}T_0&I_6\\I_6&0\end{pmatrix}\right).
\]
最后加一个固定空点，令 $\pi=\Pi_B\oplus I_{13}$。取长度 $m+12$ 的充分大正整数常列 $u$，设
\[
 K=\begin{pmatrix}\mathcal K+uu^{\mathsf t}&u\\u^{\mathsf t}&1\end{pmatrix}
  =\begin{pmatrix}I&u\\0&1\end{pmatrix}
     \operatorname{diag}(\mathcal K,1)
     \begin{pmatrix}I&0\\u^{\mathsf t}&1\end{pmatrix}. \tag{13}
\]
因 $u$ 是常列，(10) 仍成立。$K$ 整可逆，且 $K^{-1}$ 删去末行末列的块是 $\mathcal K^{-1}$。最后一个点取零模，故该点对角元 $1$ 正合 (8) 的最低要求。其余每项都可增大至超过 (8)。第 4 节遂实现这一实际的 $K$。代入
\[
       D=[D_1\ D_2\ 0],\qquad H=[H_1^{\mathsf t}\ H_2^{\mathsf t}\ 0]^{\mathsf t}
\]
并用 (11)、(12)，得到
\[
             Z-DK^{-1}H=Z+D_1H_1-D_2T_0H_2=M. \tag{14}
\]
用整可逆变换在 (9) 消去交叉块，再在新块左乘 $K^{-1}$，得到 (2)。所有操作都与相应置换交换。任一辅助域上有
\[
 \begin{aligned}
     \ker L'&=\{(x,-K^{-1}Hx): x\in\ker M\},\\
     \ker (L')^{\mathsf t}&=\{(y,-K^{-\mathsf t}D^{\mathsf t}y):y\in\ker M^{\mathsf t}\}.
 \end{aligned} \tag{15}
\]
这里不需要 $C_A,C_B$ 可逆。

## 7　可选取得到的秩

在 $\mathbb C$ 上记 $a_\lambda,b_\lambda$ 为 $\Pi_A,\Pi_B$ 的 $\lambda$ 特征空间维数。所有满足 (1) 的复矩阵在各特征空间之间可独立指定，因为有限阶置换在特征零可对角化。各空间上满可能秩是有限个非空开条件的交，在该线性空间内非空。该空间有整基，按 $(v,i)\mapsto(\sigma_B v,\sigma_A i)$ 的轨道取示性矩阵即可。整数点在复线性空间内 Zariski 稠密，故可以取整 $M$ 同时达到。由 (15)，两种核的 $\lambda$ 重数分别是
\[
                  (a_\lambda-b_\lambda)_+,\qquad
                  (b_\lambda-a_\lambda)_+ .
\]
对转置用 $\lambda^{-1}$ 上的秩，置换在互逆特征值处的维数相同。特别两个核没有公共特征值。等价添点后两端底置换各轨道长度的数目差也原样保留。

若两置换均为恒等且 $n\ge m$，在 (1) 中取 $M=[I_m\ 0]$，则 $L'$ 在整格上分裂满，所有辅助域上同时满行秩。$n\le m$ 时取转置型，得分裂单。不论原置换如何，$M=0$ 都能同时留下 $n,m$ 个缺失方向。

## 8　消除初始匹配的假设

从原 $B$ 及其指定底置换出发，添一固定点 $g$。新投射 $B_1g$ 的单底在 $g$。从每个旧点 $u$ 到 $g$ 和反向各添三支箭，另在 $g$ 添三个环。写 $a_{u,t}:u\to g,\ b_{u,t}:g\to u$，$s_u$ 为旧单底基，$s_g$ 为新单底基。规定
\[
 b_{\sigma u,t}a_{u,t}=s_u,\qquad
 a_{u,t} b_{u,t}=s_g,\qquad c_t^2=s_g .
\]
其余涉及新向量的根基乘积为零，$c_t$ 是新环。含新增向量的根基三重积都为零。原 Frobenius 型取各 $s_u$ 上值为一，在 $s_g$ 上取一后配对仍完美。旧模 $FS_i$ 被 $\operatorname{soc}B$ 杀掉，故中间扩张只是在 $g$ 补零。按第 5 节提升，两端各添一个匹配点。旧像取合痕时，覆盖源的每个顶坐标都给出三支通往 $g$ 的独立箭属于核。新单模合痕 $J_{B_1}g$ 也非单。故全部单模像均非单，可使用主定理。

**适用范围。** 原料只用实际 Morita 型输入，无需两端等数，亦不限代数的特征或 Loewy 长度。主定理表明，可以在处理一般计数差时排除来源相同的两份秩损失，或者按需要人为产生这种损失。它不表明给定的 $F$ 本身有最大秩。获得最大秩后仍待消去两端剩余的维数差。


## 9　计算的范围

同目录脚本 StAR-prescribe-check.py 只用 Python 整数。对 $1\le n\le9$ 个顶点、截断长度 $3\le l\le12$ 的有向圈，取 $F=\Omega$。用单列模 $U(i,a)$ 的商和子模算出 $X_i$、$Z_i$、(6) 及每个材料模的实际普通 Hom 和投射因子化维数。对 $U(i,a)\to U(j,b)$，普通 Hom 的基由 $0\le t<b,\ t\ge b-a,\ j+t\equiv i$ 给出，投射因子化再要求 $t\ge l-a$。90 组中逐项核对了 (5)、(7)、(10)、(14)，还用扩大后 Cartan 乘顶再减组成的另一种算法复算 (9)。初版漏掉 (10) 中单位项引起的修正，非平凡底置换的测试报错。现在按 (11)–(13) 处理后均通过。

另对 210 组容许 $n\ne m$ 的形式数组核对了第 6 节的整消元、取非负重数和扭转对称性。这里只检验矩阵部分。没有在计算机上建造不等数的稳定等价，也未用整数实验替代范畴构造。

相关资料见 [Hu–Xi，Lemma 3.1](https://arxiv.org/pdf/1412.7301#page=8) 的双伴随输入，原研究稿《QH-reduction》的带核张量构造、《QH-AR-trace》§§2–4 及合作者第 4 项。此处对多标号、非正交、含零模的情形给出了所用的具体商及新角乘法。
