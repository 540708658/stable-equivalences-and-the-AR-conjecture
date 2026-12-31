# 两点伙伴的角间模在去底代数上没有一次自扩张

2026-12-16。研究稿，供复核。本文加强 [开轨道定理](LOCAL-e0b38fbc29.md)。仍设 $k$ 为特征零代数闭域，$A$ 为非半单交换局部有限维自入射代数，$L=\dim_k A$，$B$ 为与 $A$ 有实际 Morita 型稳定等价的基本连通两点对称代数，且
\[
             C_B=\begin{pmatrix}L&Lq\\Lq&Lq^2+1\end{pmatrix},
                         \qquad q\ge1 .
\]
记 $E=eBe,\ F=fBf,\ X=fBe,\ Y=eBf$，$e,f$ 是依次对应两个点的正交幂等元，$X$ 取右 $E$-模结构。写 $J=\operatorname{rad}E,\ I=\operatorname{soc}E$。

**定理。** 有
\[
                    \operatorname{Ext}^1_{E/I}(X,X)=0.                 \tag{1}
\]
换言之，任一 $E$ 上非分裂的 $X$ 通过 $X$ 的自扩张，其中项必有非零投射直和项。这里尚未排除这种扩张。

**输入。** 用 [等长角识别](LOCAL-b6dbf20980.md) 得 $E=e Z(B)\cong A$、两点无环箭、转移和中心提升的特殊纤维结论。于是两只普通单模 $S_i$ 的等价像 $U_i$ 都满足
\[
   \operatorname{Ext}^1_A(U_i,U_i)=0,\qquad
   \underline{\operatorname{Hom}}_A(\Sigma U_i,\Omega U_i)=0.          \tag{2}
\]
前者由无环箭和张量稳定等价得出，后者由对称性下的 Serre 对偶得出。取无投射双模直和项的等价双模，$U_i$ 无投射直和项。由 [导子检测](LOCAL-c8047ed3ab.md) 和等长角识别，$X$ 为稳定砖，$HH^1(B)\to HH^1(E)$ 同构。还要用开轨道定理 §4 中 (7) 和紧接 (8) 的迹式。本篇不从约化簇中的开轨道直接推出刚性。

证明的难点在双数环上。即使某个矩阵的约化为幂零矩阵，迹仍可能是非零的一阶量。先在 $X$ 上排除这个偏差，之后再用两只刚性模把对端的负一次关系计算提升到双数环。

## 1. 一阶模族中根基乘法的迹

记 $R=k[\epsilon]/(\epsilon^2)$，下标 $R$ 表示常值延拓。取任一 $R$-自由的 $(E/I)_R$-模 $\mathcal X$，模 $\epsilon$ 后为 $X$。这样的模族正好给出 (1) 中的自扩张，以乘 $\epsilon$ 作为商到子模的同构。令
\[
    \mathcal Y=\operatorname{Hom}_{E_R}(\mathcal X,E_R),\quad
    \mathcal P=\mathcal P_{E_R}(\mathcal X,\mathcal X),\quad
    \mathcal H=\operatorname{End}_{E_R}\mathcal X .
\]
$\mathcal Y$ 是 $\mathcal X$ 的 $R$-对偶。$\mathcal P$ 指由 $xy:v\mapsto x y(v)$ 张成的子模。特殊纤维上恒等及这些复合已张满普通端环，故其一组基能提升。具体地，将端环写成底空间上线性方程组的核，按约化秩消去一个单位子式。这些解的提升使余下的方程全为零，故 $\mathcal H$ 自由且与约化相容。

每个 $xy$ 的普通 $R$-迹为零。换序到 $E_R$ 上是乘 $y(x)$ 的迹，而 $I_R$ 消去 $\mathcal X$，故 $y(x)\in J_R$。恒等的迹 $qL$ 是单位。因此
\[
                   \mathcal H=R1\oplus\mathcal P,\qquad
                   \mathcal P=\ker\operatorname{Tr}_R|_{\mathcal H}.
\]
这里用取迹核的约化正是特殊纤维的投射分解空间，再用 Nakayama 引理。$\mathcal P$ 是双边理想，故到第一分量的投影为代数同态。

取 $a\in J$。在 $\mathcal X$ 上乘 $a$ 记为 $a_{\mathcal X}$，上式给出
\[
            a_{\mathcal X}=\tau(a)1+p_a,\qquad
                 \tau(a)\in\epsilon k,\quad p_a\in\mathcal P .
\]
断言 $\tau(a)=0$。只须对一次层的一组基的提升证明，因为 $\tau$ 对乘法相容。取极小盖 $p:P\to X$，提升为 $\pi:P_R\to\mathcal X$，记核为 $\mathcal K$。取 $h:\mathcal X\to P_R$ 使 $\pi h=p_a$。记约化为 $h_0:X\to P$。不能假定它恰好等于开轨道定理 §4 选定的提升，以下检查所需的两个性质。

令 $Q$ 为 $X$ 的极小内射包，$\iota:X\to Q$。将任意这样的 $h_0$ 延拓为 $\hat h:Q\to P$。顶上的 $H_a$ 对延拓和所选提升均可能有依赖，但仍有
\[
  \operatorname{rank}H_a=q,\qquad
     \operatorname{top}(a_P-h_0p)\,H_a=0,                            \tag{3}
\]
第二式把 $a_P-h_0p$ 的靶取成 $\ker p$。后一式沿用开轨道定理 §4 的零伦平方论证，它对任意选定分量均成立。前一式只须核对迹。若 $h_0$ 改变，$h_0p$ 的迹变化是某个 $X\to\ker p\hookrightarrow P$ 接 $p$ 的迹。将差写成坐标 $y_l\in Y$，取 $P$ 的标准基像 $u_l\in X$，则 $\sum u_l y_l$ 在 $F$ 中消去 $X$，故在 $\operatorname{soc}F$ 中。原迹差为 $\sum y_l u_l$，在交换子商中同类，经第一角的同构即在 $I$ 中。故一次迹未变，仍为 $q\,\xi(a)$，由开轨道定理 (7) 得 (3)。

令
\[
          C=a_{P_R}-\tau(a)1-h\pi:P_R\longrightarrow\mathcal K .
\]
由 (3) 可取顶非零的 $v\in P$，使 $C$ 的约化送 $v$ 到 $J\ker p$。故对其任一提升 $\tilde v$，
\[
             C\tilde v\in J_R\mathcal K+\epsilon\mathcal K
                            \subseteq J_R P_R .
\]
最后一步用 $\ker p\subseteq JP$ 及 $\epsilon^2=0$。另一方面，$h$ 的像被 $I_R$ 消去，包含在 $J_R P_R$ 内。故 $\tau(a)\tilde v\in J_R P_R$，这迫使 $\tau(a)=0$。断言得证。

## 2. 二点代数的一阶族和相对根基

用开轨道定理 §1 的同一乘法令
\[
           \mathcal F=Rf\oplus\mathcal P\oplus R\sigma,\quad
           \mathcal B=\begin{pmatrix}E_R&\mathcal Y\\
                           \mathcal X&\mathcal F\end{pmatrix}.
\]
这里 $\mathcal P$ 和 $\mathcal H$ 的换底已在 §1 核对。其余配对、非退化性、结合律及特殊纤维检查只用自由性和模极大理想的检验，原证明均适用。置
\[
           \mathcal J=\begin{pmatrix}J_R&\mathcal Y\\
                             \mathcal X&\mathcal P\oplus R\sigma
                           \end{pmatrix},\qquad
              \mathcal I=I_R\oplus R\sigma.
\]
$\mathcal J$ 是幂零理想，商为 $R^2$，$\mathcal I$ 是它的左右消去子。后者可由完美对称化迹取正交补，也可逐块计算。两种混合乘积各自张满所在角的相对根基，即上式 $\mathcal J$ 的相应对角块，因模 $\epsilon$ 后如此。尤其用 $\mathcal S_i$ 表示商 $R^2$ 上相应的两个秩一模时，$\mathcal S_i$ 都提升了 $S_i$。

$Z(\mathcal B)\to E_R$ 满且核为 $R\sigma$。事实上由 §1，$a\in J_R$ 的乘法由 $\mathcal P$ 中某个元素实现，取已选的 $\mathcal F$ 分量，便与 $a$ 一起组成中心元。反向行动由 $\mathcal Y$ 的对偶描述得到，交换 $\mathcal F$ 内部的乘积由 $\mathcal X\mathcal Y$ 张满得出。于是中心是自由的，模 $\epsilon$ 后给出全中心。另有
\[
       \mathcal V=\mathcal J/[\mathcal B,\mathcal B]\cong J_R
                  \quad\text{通过第一角的包含}.                       \tag{4}
\]
交换子在 $\mathcal J$ 内，非对角块在交换子内，$\mathcal X\mathcal Y$ 可循环到 $\mathcal Y\mathcal X$，故第一角满。特殊纤维上由等长角识别知为同构。为确保无扭结，取完美对称化迹，中心元素给出的泛函均消去交换子。特殊纤维上已有 $L-1$ 个这样的泛函在 $J$ 上构成对偶基，现均能提升，故得单性。

所需的精确迹消失是
\[
     \operatorname{Tr}_{R}\big(L_b R_c\mid\mathcal B e_i\big)=0
       \quad(b\in\mathcal J,\ c\in e_i\mathcal B e_i).               \tag{5}
\]
只须看 $b$ 的对角块。在 $E_R$ 块上由根基的普通迹为零。在 $\mathcal X$ 块上，左乘第二角相对根基是投射分解算子，与任意右乘复合后仍是这种算子，迹为零。对于右乘第一角根基和左乘第二角任意元，也为零，因为标量部分用 §1，余下部分如前。$\mathcal Y$ 块按对偶处理。最后第二角取 $b=x\cdot y$，将 $L_x L_y R_c$ 的迹换序到 $\mathcal Y$ 上，得到 $L_{y(x)}R_c$ 的迹，$y(x)\in J_R$。这证明 (5)。

## 3. 对端的一阶代数、增广和去底商

将 $\,{}_B N_A$ 按开轨道定理 §2 提升为 $\,{}_{\mathcal B}\mathcal N_{\mathcal A}$。此处只须解一次取值在投射兼内射双模中的二次圈。该节关于子代数、对称化迹、右自由性和两端作用嵌入余核的证明同样适用。以 $\mathcal M=D_R\mathcal N$ 记逆向双模，有
\[
    \mathcal N\otimes_{\mathcal A}\mathcal M\cong\mathcal B\oplus Q,\qquad
    \mathcal M\otimes_{\mathcal B}\mathcal N\cong\mathcal A\oplus P',
\]
其中 $Q,P'$ 是相对于 $R$ 的包络代数投射模，由特殊纤维的外积投射项提升而来。

$\mathcal A$ 交换。说明这一点时，对分别于两侧投射的双模，仍可模去相对包络代数投射模取稳定 Hom。由上述两分解，向 $\mathcal N$ 左右两侧张量仍给出稳定等价，故 $\mathcal A,\mathcal B$ 的中心在各自模去经投射双模分解的映射后同构。这个对应与约化相容，因为可直接将两个中心元在 $\mathcal N$ 上的作用之差的投射分解约化。特殊纤维 $A$ 上经投射双模分解的中心乘法都在 $\operatorname{soc} A$ 中。确实，移动到 $N$ 之后对任意 $u\in\operatorname{rad}B$ 先左乘再取迹等于零，而 $t_N$ 送根基类满到 $\operatorname{rad}A$。因此从 $Z(\mathcal B)$ 提升特殊中心元，再取对应的 $\mathcal A$ 中心代表，约化后至少张满 $A/\operatorname{soc}A$。由于 $\operatorname{soc}A\subseteq\operatorname{rad}^2A$，这些约化生成 $A$。提升后的中心遂由 Nakayama 引理张满 $\mathcal A$，得交换性。

取右自由模上的迹转移 $t_{\mathcal N}$，令
\[
                       \mathfrak n=t_{\mathcal N}(\mathcal V).
\]
由 (4) 和特殊纤维的同构，$\mathcal A=R1\oplus\mathfrak n$，且 $t_{\mathcal N}:\mathcal V\to\mathfrak n$ 是同构。任一 $a\in\mathcal A$ 有中心对应 $z(a)\in Z(\mathcal B)$，使两作用之差经相对投射双模分解。于是
\[
                  t_{\mathcal N}([b z(a)])=a\,t_{\mathcal N}([b])
                            \quad(b\in\mathcal J).                    \tag{6}
\]
同等长角识别 (4) 的矩形迹证明，只将幂零性换成这里的 (5)。故 $\mathfrak n$ 是理想，给出增广 $\alpha:\mathcal A\to R$。并且
\[
                       \operatorname{Tr}_R(L_a\mid\mathcal A)
                                    =L\alpha(a).                      \tag{7}
\]
对 $a=t_{\mathcal N}([b])$，左端即为 $L_b$ 在 $\mathcal N$ 上的 $R$-迹，由左投射性和 (5) 得零。对单位直接成立。

令 $\mathfrak i=\operatorname{ann}_{\mathcal A}\mathfrak n$。由对称性它是自由秩一的直和项，约化为 $\operatorname{soc} A$。对 $a\in\mathfrak i$，(7) 左边等于 $\alpha(a)$，故 $\mathfrak i\subseteq\mathfrak n$。由 (6)，在 $t_{\mathcal N}$ 下的两个作用代数一致，得到
\[
           \mathcal A/\mathfrak i\xrightarrow{\ \sim\ }
             Z(\mathcal B)/\mathcal I\xrightarrow{\ \sim\ }(E/I)_R .   \tag{8}
\]
详细地，$\mathcal A$ 在 $\mathfrak n$ 上作用的核为 $\mathfrak i$，中心在 $\mathcal V$ 上作用的核由 (4) 即为 $\mathcal I$。故第一箭由对应确定并单射，它模 $\epsilon$ 后为同构，又两端均自由，故为同构。第二箭取第一角。这个同构还保增广。乘 $a\in\mathfrak n$ 在 $\mathfrak n$ 上的迹由 (7) 为零，而相应的第一角元在 $J_R$ 上的迹是其标量部分的 $L-1$ 倍。于是 $z(a)\in\mathcal J$，因为 §1 也保证中心在两个点上的标量相同。最后 $\mathfrak n^2$ 是 (8) 下 $J_R^2/I_R$ 在 $\mathfrak n$ 中的全逆像。包含成立，且该逆像为自由直和项，约化后由 $\operatorname{soc} A\subseteq\operatorname{rad}^2 A$ 知乘积张满，故相等。特别 $\mathfrak i\subseteq\mathfrak n^2$，$\mathfrak n/\mathfrak n^2$ 自由。

## 4. 两个刚性模和一次权重

由 (8)，每个 $U_i$ 在 $\mathcal A$ 上有一个经 $(E/I)_R$ 的常值提升。另一方面 $\mathcal U_i=\mathcal S_i\otimes_{\mathcal B}\mathcal N$ 也提升 $U_i$，且 $R$-自由。由 (2)，两提升同构。事实上在相同的约化基下，两套作用矩阵之差除以 $\epsilon$ 后是一次自扩张的非对角项，刚性使它可用恒等模 $\epsilon$ 的换基消去。因而
\[
           \mathfrak i\mathcal U_i=0,\qquad
                      \mathcal I\mathcal N\subseteq\mathcal N\mathfrak n .
                                                                        \tag{9}
\]
后一式由左投射性，$\mathcal I\mathcal N$ 作为右 $\mathcal A$-模是两只 $\mathcal U_i$ 的直和。右自由模 $\mathcal N$ 中被 $\mathfrak i$ 消去的部分恰为 $\mathcal N\mathfrak n$。这里没有从特殊纤维无投射项直接推断底在提升后仍为零。

设 $w_i$ 为等长角识别 §3 的整数权重，即 $(w_1,w_2)=\pm(1,q)$。要在 $R$ 上证明
\[
           t_{\mathcal N}([e_i z(a)])\equiv w_i a
                           \pmod{\mathfrak n^2}
                    \qquad (a\in\mathfrak n).                         \tag{10}
\]
将特殊纤维的极小双模投射盖提升为相对投射模到 $\mathcal N$ 的满射 $\gamma$，并选 $H$ 使 $\gamma H=R_a-L_{z(a)}$。这里用后者经相对投射模分解。施 $\mathcal S_j\otimes_{\mathcal B}-$ 得 $p:P\to\mathcal U_j$ 和 $h:\mathcal U_j\to P$，有 $ph=a_{\mathcal U_j}$。$P$ 是自由 $\mathcal A$-模，$K=\ker p\subseteq\mathfrak n P$，因为 $\mathcal U_j$ 的顶由常值提升而自由，约化的盖极小。选特殊纤维极小内射包的提升 $\iota:\mathcal U_j\to P'$，$P'$ 自由。可用相对对称性将 $\mathcal A$-值同态经迹换成 $R$-值泛函来提升。约化后为单射，故余核 $V$ 自由。像包含 $\mathfrak i P'$，因为 $\mathcal U_j$ 中被 $\mathfrak n$ 消去的部分是常值提升，在底上模 $\epsilon$ 后即满。因而 $\mathfrak i V=0$。

将 $h$ 延拓为 $\hat h:P'\to P$，由相对内射性可行。则
\[
                   (a_P-hp)\hat h:P'\to K
\]
消去 $\mathcal U_j$，故经过 $V$。每个 $\mathcal A$-映射 $V\to K$ 都经自由模分解。约化后由 (2) 得到分解，进自由模和出自由模的两箭分别由相对对称性和自由性提升。减掉这个复合，余下映射是模 $\epsilon$ 后某个 $V_0\to K_0$ 的映射乘 $\epsilon$，再用一次 (2) 和提升即可。由于 $\mathfrak i V=0$，故
\[
                    (a_P-hp)\hat h(P')\subseteq\mathfrak n K
                                                  \subseteq\mathfrak n^2P.
\]
取 $\xi\in\operatorname{Hom}_R(\mathfrak n/\mathfrak n^2,R)$。令 $H_0$ 为 $\hat h$ 模 $\mathfrak n$ 的矩阵，$D_\xi$ 为 $\iota p$ 的一次矩阵沿 $\xi$ 的值。于是
\[
                         H_0D_\xi H_0=\xi(a)H_0.
\]
若 $a$ 是一次层的基向量提升且 $\xi(a)=1$，则 $H_0D_\xi$ 是幂等，迹为特殊纤维的整数秩 $p_j$。这里用局部环上投射模自由。该特殊秩与所选提升无关。事实上，在所有满足 $ph=a_{U_j}$ 的 $h$ 及其延拓的仿射空间上，同一公式给出的都是幂等。秩局部常数，故取值为等长角识别中的 $p_j$。再对 $\xi$ 作差，得到任意 $\xi$ 下的迹为 $p_j\xi(a)$。

在 $e_i\mathcal N$ 上对 $\gamma H$ 取迹，换序到提升的投射盖。由 (5) 和对称化迹给出的左右转置，$e_i\mathcal B e_j$ 上右乘 $e_j\mathcal J e_j$ 的迹为零，故仍只需将 $hp$ 的迹乘 $C_{ij}$ 再求和。于是一次系数仍为 $v_i-\sum_j C_{ij}p_j=w_i$，其中 $v_i=\operatorname{rank}_{\mathcal A} e_i\mathcal N$。对一次基向量的提升已证 (10)，对 $\mathfrak n^2$ 用 (6) 及 (8) 即得，因为中心选择之差在 $\mathcal I$ 中，转移后在 $\mathfrak i\subseteq\mathfrak n^2$ 中。

## 5. 关系类的迹和结论

说明 [等长角识别](LOCAL-b6dbf20980.md) §4 的计算如何在 $R$ 上使用，避免把域上的结论直接套到一阶族。选 $\mathfrak n/\mathfrak n^2$ 的基提升 $x_l$，取对应的 $z_l=z(x_l)$。由幂零性，$x_l$ 生成 $\mathcal A$。每个多项式关系 $g(x)=0$ 的常数和一次系数都为零，由 (8) 有 $g(z)\in\mathcal I$。

双模取以有限生成相对投射模组成的完全分辨率。两端的相对包络代数是对称 $R$-代数，故可向两个方向延拓，所有短列按 $R$ 分裂。取盖处为上节的 $\gamma$。对 $\partial h_l=x_l-z_l$ 仍可解零伦方程，因为两作用之差在 $\mathcal N$ 上经相对投射模分解。写
\[
          g(X)-g(Y)=\sum_l (X_l-Y_l)G_l(X,Y),\qquad
                  b_g=\sum_l G_l(x,z)h_l,\qquad \partial b_g=-g(z),
\]
其中 $G_l(0,0)=0$。取 $\mathcal A$ 的对称化泛函 $\lambda$，令
\[
          \mu_j=\lambda\operatorname{Tr}_{\mathcal A}
                   \big(\mathcal S_j\otimes_{\mathcal B}(b_g^1d^0)\big).
\]
由同一矩形换序和 (5)，有
\[
                  -\lambda t_{\mathcal N}([e_i g(z)])
                                   =\sum_j C_{ij}\mu_j .             \tag{11}
\]

对前一节的 $\xi$，沿 $a\mapsto\alpha(a)+u\,\xi(a-\alpha(a))$ 映到 $R[u]/(u^2)$。这里 $u$ 与 $\epsilon$ 是两个独立参数。用 $\mathcal N$ 的右基写 $\mathcal B$ 作用的矩阵，变为 $\rho_0+u\rho_1$。由 (9)，$\rho_0(\mathcal I)=0$，因而
\[
       \Delta(b)(\bar c)=\operatorname{Tr}_R(\rho_1(b)\rho_0(c))
               \quad\text{取值于 }D_R(\mathcal B/\mathcal I).
\]
它为导子。等长角识别 (10) 的三个等式在 $R$ 上成立。具体地，$z_l\Delta$ 为内导子仍由 $\gamma,H$ 的两项矩阵展开得到。$\Delta(z_l)$ 在 $\mathcal J$ 上消失由 (6) 给出，在 $e_i$ 上的值由 (10) 为 $w_i\xi(x_l)$。对分辨率矩阵的 $\mathcal B$ 系数施 $\Delta$，记所得矩阵带点。则 $z_l\dot d$ 及 $x_l\dot d$ 都是边界，模 $\mathcal I$ 后 $b_g$ 为圈。故 $[h_j,b_g]\dot d$ 为边界，因 $[h_j,h_l]$ 是圈且 $G_l$ 没有常数项。

在次数负一的对偶系数矩阵上取 $\mathcal L(T)=(\operatorname{ev}_1\otimes\lambda)\operatorname{Tr}((Td)|_{P^0})$。仍由有限矩阵迹换序，它消去边界，亦消去 $[h_j,K']$，其中 $K'$ 为次数零的对偶系数圈。取 $K'=b_g\dot d$，用
$\partial\dot h_j+[h_j,\dot d]=-\dot z_j$，即得
\[
                       0=\mathcal L(b_g\dot z_j)
                                     =\xi(x_j)\sum_i w_i\mu_i .
\]
取 $\xi(x_j)=1$。由 $C$ 的第一行是 $w$ 的 $\pm L$ 倍，(11) 给出 $\lambda t_{\mathcal N}([e g(z)])=0$。这个泛函在 $I_R$ 上为同构，因特殊纤维上非零。因此 $e g(z)=0$。

于是 $x_l\mapsto e z_l$ 给出 $\mathcal A\to E_R$ 的代数同态。特殊纤维上由 (8) 在去底商上是同构，又底在根基平方中，故特殊纤维上是同构，两端 $R$-自由等秩，得 $\mathcal A\cong E_R$。与特殊纤维的同构的常值逆复合，可使平凡化在模 $\epsilon$ 后为恒等。

现在 $\mathcal B$ 嵌入常值的 $\operatorname{End}_{A_R}(\mathcal N)$，特殊纤维的嵌入有 $B$-双模退缩。照开轨道定理 §3 的一次项计算，乘法偏差经退缩即为 $B$ 内的余边界，故 $\mathcal B$ 平凡。先共轭固定幂等元，再由 $HH^1(B)\to HH^1(E)$ 满射消去第一角的导子，即可使同构在 $E_R$ 上为恒等。取 $f(-)e$ 得 $\mathcal X\cong X_R$，证明 (1)。

## 6. 一个等价的检测条件

在 $E$ 上取极小投射盖 $p:P\to X$，$K=\Omega X$。有单射
\[
        \underline{\operatorname{Hom}}_E(K,X)
              \longrightarrow \operatorname{Hom}_k(\operatorname{soc}K,
                                                       \operatorname{soc}X),
                              \qquad [g]\longmapsto g|_{\operatorname{soc}K}.
                                                                         \tag{12}
\]
确实，$\operatorname{soc}K=IP$。经投射分解的映射可延到 $P$，故消去 $IP$。沿 $g$ 推出的扩张中，$I$ 在中项上的像恰为 $g(IP)$，故 (12) 的核就是 (1) 的左边。利用 $E$ 的对称性，推论也可写成每个非零稳定 $X\to\Sigma X$ 都在顶上非零。

**依赖范围。** 使用开轨道时，只用其给出的特殊纤维上零伦的两个顶关系。开轨道定理通过域上的等长角识别完成，既未使用 (1)，也未使用双数环的识别。相对识别再使用两点无环箭给出的 (2)，故没有先设角间模刚性。
