# 三个项目可以合用的两条限制

2026 年 12 月 20 日。以下是交叉核对得到的研究笔记，供三个项目复核。第 1、2 节给出同一条扩张判据的抽象形式和可直接算的形式。第 3 节单独处理去底投射的切分。

全篇取代数闭域上的有限维基本自入射代数 $A,B$，去半单直因子。$F$ 是从 $A$ 到 $B$ 的加性稳定等价，$G$ 为逆，模一律取左模，像取无投射直和项的代表。记 $X_i=FS_i$，$J=\operatorname{rad}B$，$I=\operatorname{rad}A$。下文不要求等价由双模给出。

## 1　把顶到底的无圈性推广到任意真子模

对每个非单像可选任意一个或多个切分
\[
 c=(i,L),\qquad 0\ne L\subsetneq X_i,\qquad
 L\xrightarrow{u_c} X_i\xrightarrow{q_c} K_c=X_i/L .
\]
对 $c=(i,L)$ 和 $c'=(j,L')$，规定 $c\to c'$ 当且仅当
\[
 \mathcal D(c,c')=\operatorname{im}\left[
 \operatorname{Ext}^1_B(K_c,L')\xrightarrow{q_c^*,\, (u_{c'})_*}
 \operatorname{Ext}^1_B(X_i,X_j)\right]\ne 0.                     \tag{1}
\]

**结论。** 存在一个同时适用于全部切分的正整数 $h(c)$，每支箭都使它严格下降。若 $L\subseteq L_1\subsetneq X_i$，则 $h(i,L)\ge h(i,L_1)$。因而固定每个标号的一种切分后，矩阵 $\dim_k\mathcal D(c_i,c_j)$ 经同一个行列置换成为严格上三角阵。也可以把不同切分作为不同顶点一起用。不能直接把同一标号的不同切分并成一个顶点再断言无圈。

**证明。** 项目 2 [StAR-propercut §1](../zo/StAR-propercut.md) 的短列给出
\[
 0\longrightarrow N_c=G\Omega_B K_c
 \xrightarrow{a_c} M_c=GL
 \xrightarrow{\beta_c} S_i\longrightarrow0,                       \tag{2}
\]
其中 $a_c$ 代表连接箭 $\alpha_c:\Omega_B K_c\to L$ 的像，$\beta_c$ 可取 $Gu_c$ 的代表。按该稿证明， $a_c$ 已是单射且余核是 $S_i$。$u_c$ 是 $\alpha_c$ 的弱余核，故 $Gu_c$ 也是弱余核，稳定非零，因为 (2) 的普通商映射稳定非零。到单模的经投射映射在无投射项的源上为零，故 $Gu_c$ 的代表杀掉 $a_c$，并与 (2) 的普通商映射仅差一个非零标量。

取 $A$ 中对应 $S_i$ 的本原幂等元 $\varepsilon_i$，定义
\[
 h(c)=\min\{\,\ell\ell_A(Am):m\in\varepsilon_i M_c,\quad
                          \beta_c(m)\ne0\,\}.                         \tag{3}
\]
若 $L\subseteq L_1$，对包含施 $G$ 并取普通代表。它在到 $S_i$ 的两个商映射间严格交换，因为此处投射因子化为零。取像不会增加循环模的 Loewy 长度，得所述单调性。

若 (1) 非零，则有一支稳定箭 $f:\Omega_B K_c\to L'$ 使
$u_{c'}f\,\Omega_B q_c\ne0$。这是 $\operatorname{Ext}^1$ 用稳定 Hom 描述后的自然性。取 $Gf$ 的代表 $g:N_c\to M_{c'}$。因 $a_c\,G(\Omega_B q_c)=0$ 在稳定范畴成立，$G(\Omega_B q_c)$ 经过 (2) 的连接箭 $\partial_c:\Omega_A S_i\to N_c$ 分解。因此
\[
                  \beta_{c'}g\partial_c\ne0 .
\]
这里使用的是 (2) 自己的稳定三角，完全不需要把 $G$ 当作三角函子。

用达到 (3) 的 $m$ 提升 $A\varepsilon_i\to S_i$，其中投射覆盖把 $\varepsilon_i$ 送到 $\beta_c(m)$。把 $N_c$ 识别为 (2) 中的子模后，$\partial_c$ 有代表 $r\mapsto rm$，$r\in I\varepsilon_i$。于是某个 $rm$ 满足 $\beta_{c'}g(rm)\ne0$。取 $m'=\varepsilon_j g(rm)$，则
\[
       h(c')\le\ell\ell_A(Am')\le\ell\ell_A(I m)
                         \le h(c)-1 .
\]
证毕。每条有向路的长度因而至多为 $\ell\ell(A)-1$。这也给出了项目 1 [StAR-matching §3](../ca/StAR-matching.md) 中顶到底无圈性的一种证明，取 $L=JX_i$ 后把靶限制到 $\operatorname{soc}X_j\subseteq JX_j$ 即可。

## 2　末层切分给出的精确公式

固定 $d\ge1$，只看满足 $J^{d+1}X_i=0$ 的一批非单像。写
\[
 P_i\twoheadrightarrow X_i,\qquad N_i=\ker(P_i\to X_i),\qquad
 L_i=J^dX_i,\quad K_i=X_i/L_i,\quad
 D_{ij}=\dim_k\mathcal D((i,L_i),(j,L_j)).
\]
此节的 $N_i$ 是 $B$ 上的覆盖核。若 $L_i=0$，仍按 (1) 定义，此时第 $i$ 列为零，可以将这些顶点排在最前面。记 $t_i,b_i,a_i$ 依次为下列半单模的重数列
\[
       \operatorname{top}X_i,\qquad L_i,\qquad
       N_i/(JN_i+J^{d+1}P_i).
\]
用 $[U,V]$ 表示普通 $\dim_k\operatorname{Hom}_B(U,V)$。则
\[
 \boxed{\ D_{ij}=a_i^{\mathsf t}b_j-[K_i,K_j]
                    -t_i^{\mathsf t}b_j+[X_i,X_j]\ }.             \tag{4}
\]
所以右侧必须非负，对角为零，所有正项组成的图无圈。

**证明。** $K_i$ 的投射覆盖核是 $\widetilde N_i=N_i+J^dP_i$。从 $\widetilde N_i$ 到 $L_j$ 的箭限制到 $N_i$，恰好得到从 $N_i/(JN_i+J^{d+1}P_i)$ 到 $L_j$ 的全部箭。这是因为 $J\widetilde N_i=JN_i+J^{d+1}P_i\subseteq N_i$，半单模间可以延拓。这些箭再复合 $L_j\hookrightarrow X_j$，模掉从 $P_i$ 延拓的部分就是 (1)。

可用于延拓的是所有 $f:P_i\to X_j$ 满足 $f(N_i)\subseteq L_j$。把 $f$ 投到 $K_j$，恰得到从 $K_i$ 到 $K_j$ 的全部箭，因为 $P_i$ 投射且 $J^dK_j=0$。核的维数为 $t_i^{\mathsf t}b_j$。限制到 $N_i$ 时又要扣除 $[X_i,X_j]$，相减即得 (4)。

### 2.1　单顶的二次关系及其多顶版本

定义
\[
 C_i=\frac{N_i\cap J^dP_i}{(JN_i\cap J^dP_i)+J^{d+1}P_i},
 \qquad
 \mathcal A_i=\operatorname{im}\big(\operatorname{End}_B(K_i)
                 \longrightarrow\operatorname{End}_{B/J}(\operatorname{top}X_i)\big).
\]
由 $D_{ii}=0$ 得
\[
 \boxed{\quad\sum_z \dim e_z C_i\, b_i(z)
             \le\dim_k\mathcal A_i-1\le\sum_z t_i(z)^2-1.\quad}    \tag{5}
\]
确实，每支 $C_i\to L_i$ 的箭都可以延拓到 $N_i/(JN_i+J^{d+1}P_i)$。由对角消失，它来自某支 $P_i\to X_i$，在 $K_i$ 上诱导端同态。该箭在 $J^dP_i$ 上的值只由顶上的作用决定，因为两个提升若只差取值在 $JX_i$ 的箭，差在 $J^d P_i$ 上为零。标量作用在 $C_i$ 到 $L_i$ 上给零。故 (5) 成立。

若 $X_i$ 单顶，甚至只要 $\mathcal A_i$ 只有标量，则 $b_i(z)>0$ 强制
\[
 e_z(N_i\cap J^dP_i)=e_z\big((JN_i\cap J^dP_i)+J^{d+1}P_i\big).       \tag{6}
\]
$d=2$ 时 $JN_i\subseteq J^2P_i$，这就是 Cartan 项目 [refine.tex 的 (S20)](../earlier/refine.tex)。$b_i(z)=0$ 时左边自然等于 $e_zJ^2P_i$。因此在三层单顶下可从一次关系、$b_i$ 的支撑以及 $B/J^3$ 的乘法读出全部二次关系。这里已经去掉了 Morita 型假设。

### 2.2　三层单顶时能排除哪些重复

承接项目 1 [StAR-cyclicarrows §2、§5](../ca/StAR-cyclicarrows.md) 与项目 2 [StAR-hidden §1](../zo/StAR-hidden.md)。现在假定每个非单像都单顶且 $J^3X_i=0$。取 $d=2$，$P_i=Be_x,\ P_j=Be_y$，定义
\[
 \begin{aligned}
 V_{xy}&=e_x(J/J^2)e_y,\qquad U_i=\{u\in e_xB:N_i u=0\},\\
 R_i(z)&=\operatorname{im}(e_z N_i\to V_{zx}),\qquad
 W_i(y)=\operatorname{im}(U_i e_y\to V_{xy}).
 \end{aligned}
\]
以 $r,w$ 表相应维数。设 $\eta_{ij}=1$ 当且仅当 $x=y$ 且所有 $R_i(z)\subseteq R_j(z)$，否则取零。则
\[
 \boxed{\quad D_{ij}=a_i^{\mathsf t}b_j-\dim V_{xy}
               +r_j(x)+w_i(y)+\delta_{ij}-\eta_{ij}.\quad}          \tag{7}
\]
因为 $[K_i,K_j]=\dim V_{xy}-r_j(x)+\eta_{ij}$，分别计入生成元映到根基的自由度和可以映到顶的维数。另一方面，稳定正交和项目 2 的因子化公式给出 $[X_i,X_j]=\delta_{ij}+w_i(y)+b_j(x)$。代入 (4) 即得。特别地，
\[
              r_i^{\mathsf t}b_i+r_i(x)+w_i(x)=\dim V_{xx},          \tag{8}
\]
这里用 (6) 把 $a_i^{\mathsf t}b_i$ 换成 $r_i^{\mathsf t}b_i$。

**直接的排除条件。** 若 $i\ne j$ 同顶，整组一次关系 $(R_i(z))_z$ 与 $(R_j(z))_z$ 必须按逐点包含不可比。特别地，若每个顶上的候选一次关系族按逐点包含排成链，便已等数，无需再验项目 2 的混合乘法条件。这里只说整组按同一个方向逐点包含。若每个点的包含方向可以不同，推论不适用。

**证明。** 对任意 $i:x,j:y$ 定义
\[
 \Theta_{ij}:V_{xy}\longrightarrow
       \bigoplus_z\operatorname{Hom}_k(R_i(z),e_zJ^2X_j),\qquad
 v\longmapsto (r\longmapsto r\tilde v\,\xi_j)_z,
\]
其中 $\xi_j$ 为顶生成元，箭取任意提升。Cartan 稿的 (S21) 给出
\[
      \ker\Theta_{ij}=W_i(y)\oplus R_j(x).
\]
确实，核条件恰好说把 $X_i$ 的生成元送到 $\tilde v\,\xi_j$ 定义了一支到 $X_j$ 根基的箭。由稳定正交它经投射分解，故该取值来自 $U_i$。交零用项目 1 §2 或项目 2 §1 的加性证明。这一步不使用混合乘法条件。由 (8)，每个 $\Theta_{jj}$ 都满射。

反设 $i\ne j$ 同顶 $x$，且对每个顶点 $z$ 都有 $R_i(z)\subseteq R_j(z)$。对任意非单标号 $k:y$，$\Theta_{ik}$ 是把 $\Theta_{jk}$ 的值限制到较小的关系空间。因此 $w_i(y)\ge w_j(y)$。利用项目 2 的投射换位公式
\[
 b_i(\pi y)-w_i(y)=b_k(x)-w_k(\pi^{-1}x)=b_j(\pi y)-w_j(y)
\]
可知 $b_i\ge b_j$。这里 $y$ 遍历未匹配点，它们受 $\pi$ 置换，所有 $b_i$ 在其余点均为零。由 (6)，$a_i^{\mathsf t}b_j=r_i^{\mathsf t}b_j$。又 $\Theta_{ij}$ 是满射 $\Theta_{jj}$ 后接限制，仍然满射。代入 (7) 得
\[
             D_{ij}=\dim\operatorname{coker}\Theta_{ij}-1=-1,
\]
矛盾。反向包含同理。若每个顶上的一次关系族是链，故每个未匹配顶点至多有一个标号。顶覆盖又给出至少一个，得到等数。

**还可同时比较不同的顶。** 由刚证的结论，(7) 中总有 $\eta_{ij}=\delta_{ij}$。因此
\[
 D_{ij}=\dim\operatorname{coker}\Theta_{ij}
                 +\sum_z(\dim e_z C_i)\, b_j(z).                     \tag{9}
\]
任一项非零都强制同一个有向图中的箭 $i\to j$。例如某点 $z$ 在 $i$ 处有不由一次关系生成的二次关系，而 $e_z J^2 X_j\ne0$，则反向的 $\Theta_{ji}$ 必须满射，且 $C_j$ 的支撑与 $J^2 X_i$ 的支撑必须不交。长圈同样被排除。

**尚缺的步骤。** (S21) 的核通过 $B/J^3$ 的乘法和 (6) 可算，但它仍依赖 $R_j$ 本身。(9) 增加了跨标号限制，尚未排除所有一次关系不可比的重复顶，也没有推出项目 2 用到的 $N_iJ(U_j\cap J^2)=0$。所以目前不能据此声称所有三层单顶像都已等数。

## 3　项目 2 的去底投射切分可以直接检查 Cartan 矩阵

沿用项目 2 [StAR-heartcut](../zo/StAR-heartcut.md) 和 Cartan 项目 [heart.tex](../earlier/heart.tex)。本节重新用 $a_i,b_i$ 表示短列中的重数。假设**全部非单像**均有
\[
       0\to\bar P(a_i)\to X_i\to T(b_i)\to0,\qquad
       \bar P_v=Be_v/\operatorname{soc}Be_v .
\]
记 $P,Q$ 分别为各 $a_i,b_i$ 的支撑并集。由两稿对顶的计算，$\operatorname{top}X_i=T(a_i+b_i)$，且 $P\cup Q$ 恰为未匹配点集。若 $\operatorname{soc}Be_v=T_{\pi v}$，以 $\Pi e_v=e_{\pi v}$ 表示置换，Cartan 矩阵以投射为列，则有更强的零块
\[
 \boxed{\qquad (C_B-1-\Pi)_{P\setminus Q,\ Q\setminus P}=0.\qquad} \tag{10}
\]
这里 $1$ 表示单位阵。Cartan 稿排除了这两个集合间相应方向的箭，(10) 还排除去底后的所有更深根基层。允许两侧支撑有重合。

**证明。** 反设 $v\in Q\setminus P,\ u\in P\setminus Q$，且 $e_u J\bar P_v\ne0$。取非零 $w$ 在此空间内，循环模 $Bw$ 有单顶 $T_u$。将其到 $T_u$ 的满射复合到内射包 $I(T_u)$，再沿包含延拓到 $\bar P_v$。令像为 $Z$。它的顶是 $T_v$，底是 $T_u$，根基非零，且为 $Be_v$ 的非零真商，故非投射。

对任意 $X_i\to Z$，若 $X_i$ 已是匹配单模，因 $u$ 未匹配，箭为零。其余标号限制到 $\bar P(a_i)$ 后像落在 $JZ$，因为 $v\notin P$。这段限制可以提升到 $JBe_v$。具体地，先从各个投射 $Be_s$ 出发提升顶生成元的值，再用 $(\operatorname{soc}B)J=0$ 知提升杀掉其底。因此得到 $\bar P(a_i)\to Be_v$，用 $Be_v$ 的内射性延拓到 $X_i$。减去该投射因子化后，剩余箭穿过 $T(b_i)$，而 $u\notin Q$，故为零。于是所有 $\underline{\operatorname{Hom}}_B(X_i,Z)$ 都为零，违反检测性。证毕。

若 $P,Q$ 不交，结合两稿的投射换位公式与底的覆盖性便得到全部 $b_i=0$，进而等数。具体地，未匹配 $v$ 的投射模必有 $J^2Be_v\ne0$，否则有此顶的非单无投射项不可能存在。因此 (10) 给出箭数矩阵 $H_{P,Q}=0$。由项目 2 的式 (4) 换序可知
\[
             b_i^{\mathsf t}(\operatorname{soc}X_j)_{\rm mult}
                         =a_i^{\mathsf t}H b_j=0 .
\]
每个未匹配单模都出现在某个非单像的底，故 $b_i=0$。不可分解性、稳定正交和顶覆盖给出每个未匹配点恰有一个 $\bar P_v$。在支撑有重合时，(10) 是额外必要条件，尚不足以代替项目 2 的秩界。
