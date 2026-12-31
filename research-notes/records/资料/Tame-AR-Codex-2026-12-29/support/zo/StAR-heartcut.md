# 半单商与去底投射子模给出的单向计数界

2026 年 12 月 20 日，拟遗传组研究稿。以下只处理自入射输入。设 $k$ 代数闭，$B$ 基本有限维自入射、无半单块。记 $J=\operatorname{rad}B$，$P_v=Be_v$，$T_v$ 是顶，$T_{\pi v}$ 是底，$\Pi e_v=e_{\pi v}$。Nakayama 函子 $\nu$ 按 $\pi^{-1}$ 移动顶点。写
\[
 \bar P_v=P_v/\operatorname{soc}P_v,\quad
 H_{uv}=\dim\operatorname{Ext}^1_B(T_v,T_u),\quad
 D_{uv}=[J\bar P_v:T_u],\quad S_{uv}=[\operatorname{soc}\bar P_v:T_u].
\]
所以 $S=H^{\mathsf t}\Pi$，由内射包 $P_v$ 的第二底层即得。$D=C_B-I-\Pi$，其中 $C_B$ 按投射列记，Frobenius 对偶给 $D^{\mathsf t}=D\Pi^{-1}$。

## 1　界

取一族稳定正交砖 $X_i$，它们都无投射直和项，整族受 $\nu$ 置换，并且对每个非投射 $Z$ 至少一项有 $\underline{\operatorname{Hom}}_B(X_i,Z)\ne0$。例如两端基本自入射去半单块后的加性稳定等价下，取 $X_i$ 为单模像的无投射代表。加性前提的说明见 [StAR-propercut §1](StAR-propercut.md)。

任取一批**非单**标号 $I_0$，每个均有短列
\[
        0\longrightarrow\bar P(a_i)\longrightarrow X_i
                 \longrightarrow T(b_i)\longrightarrow0,             \tag{1}
\]
括号内是直和重数列。允许 $b_i=0$。以 $P,Q$ 分别记这些 $a_i,b_i$ 支撑的并，取秩时用有理数。则
\[
 \boxed{\quad |I_0|\ \le |P|+|Q|-
 \max\{\operatorname{rank}H_{P,Q},\operatorname{rank}H_{\pi P,Q}\}.\quad} \tag{2}
\]
特别地，设 $M$ 为去掉 $X_i=T_v$ 所匹配的点后余下的普通顶点集。若每个非单标号都能如此切分，且 (2) 的两个秩至少有一个达到 $|P\cap Q|$，则整族大小至多 $n(B)$。这里的“达到”包括超过。也可直接使用右端不超过 $|M|$。较易检查的一种情形是 $H_{M,M}$ 非奇异，直接把 $P,Q$ 都扩大到 $M$。反方向若也有相应的界，加性稳定等价两端就等数。

## 2　证明

(1) 的包含自动在顶上单射。把 $P(b_i)$ 到 $T(b_i)$ 的覆盖提升到 $X_i$，其在 $JP(b_i)$ 上的限制给出 $\alpha:JP(b_i)\to\bar P(a_i)$。若 $\alpha$ 有一个分量 $JP_v\to\bar P_w$ 在顶非零，就是满射。源靶都是 $B/\operatorname{soc}B$ 模，靶在这个商上投射，所以分裂。源有单底，因而这个分量是同构。这会使 $P_v\to X_i$ 的提升在根基上单射，故在整个 $P_v$ 上单射，因内射性导致 $X_i$ 含投射直和项，矛盾。故 $\operatorname{im}\alpha\subseteq J\bar P(a_i)$，从而
\[
 JX_i=J\bar P(a_i),\qquad \operatorname{top}X_i=T(a_i+b_i),\qquad
                       \operatorname{soc}X_i=T(Sa_i).
\]
最后一步用非单不可分解模的底含于根基。特别 $P,Q\subseteq M$，因为映到普通单模的箭在无投射代表上没有非零的投射因子化。

令 $p_{ij}=\dim\mathcal P_B(X_i,X_j)$，行是源。则
\[
                    p_{ij}=a_i^{\mathsf t}D a_j+b_i^{\mathsf t}S a_j.
                                                                       \tag{3}
\]
确实，从源限制到 $\bar P(a_i)$ 在经投射的箭上满，因为投射内射。核为全部 $T(b_i)\to X_j$，它们沿商复合后必经投射，因为稳定正交且这样的自箭不可逆。最后 $\mathcal P_B(\bar P_v,X_j)$ 由顶生成元取值恰为 $e_v JX_j$，所有落入根基的值都可以从 $P_v$ 提升到靶的投射覆盖的根基，再通过 $\bar P_v$ 分解。

对投射覆盖接内射包的箭用投射 Nakayama 对偶，得 $p_{ji}=p_{i,\nu j}$，见 [StAR-cyclic §2](StAR-cyclic.md)。右端选取 (1) 中第 $j$ 列经 $\nu$ 的短列即可，不要求其他切分预先相容。由 (3) 消去 $D$ 项得
\[
                a_i^{\mathsf t}S^{\mathsf t} b_j
                   = b_i^{\mathsf t}S\Pi^{-1}a_j .                  \tag{4}
\]
记 $a,b$ 为这些列组成的矩阵。$\binom ab$ 满列秩。事实上若有整数关系，将正负两边分别作直和，则相应的两组中项具有同构的子模和同构的商，与 [StAR-propercut §3](StAR-propercut.md) 的固定两端检验矛盾。对来自加性稳定等价的族，亦可由逐模公式 $E L=1+C_Ap^{\mathsf t}$ 及 (3) 直接得出，计算 $p_{ij}$ 时允许 $j$ 不在 $I_0$，把 $D a_j,S a_j$ 换成其根基与底的组成列即可。

现在在 $\ker a$ 上，$b$ 单射，且 (4) 给 $(S\Pi^{-1})_{Q,P}^{\mathsf t} b(\ker a)$ 正交于 $\operatorname{im}a$。交换 (4) 的两个自变量也给 $S_{Q,P}^{\mathsf t} b(\ker a)$ 正交于该空间。对其中任一矩阵 $Z: \mathbb Q^{Q}\to\mathbb Q^P$，有
\[
 \dim\ker a\ \le\ |Q|-\operatorname{rank} Z+|P|-\operatorname{rank} a.
\]
代入 $S$ 得 (2)。

## 3　剩余问题

没有假设 Loewy 长度或限制顶底重数。(2) 控制指定切分的全部列，不必逐点给单模像配对。一般输入未必有 (1)。即使有 (1)，若箭数矩阵有核，(4) 也可能不控制 $\ker a$ 在这些核内的像。没有用稳定等价误推箭数矩阵非奇异。

## 4　任意切分的高度与这里的混合项

本节加上来自两自入射代数间加性稳定等价的假设。综合稿《StAR-Cartan-sync-2026-12-20》(1)–(4) 的核查如下。取切分 $c=(i,U)$，$0\ne U\subsetneq X_i$，相应三角写为
\[
       \Omega V\xrightarrow{\alpha}U\xrightarrow{u}X_i
                          \xrightarrow{q}V .
\]
由 [StAR-propercut §1](StAR-propercut.md)，$a=G\alpha:N\to M$ 的代表是保持底的单射。这里可以用纯加性的方式识别它的余核。$u$ 稳定非零，否则 $V$ 稳定含 $X_i$ 直和项，这与长度矛盾。普通商 $M\to\operatorname{coker}a$ 和 $Gu$ 都是稳定弱余核，两者都是左极小的。对普通商，若靶自同态稳定地固定商映射，它普通地固定商在顶上的映射，因为从无投射项的 $M$ 出发的经投射箭都落入根基。故该自同态在顶上为恒等，是同构。于是两弱余核同构。普通商无投射项，故等于 $S_i$，可取商箭 $\beta$ 代表 $Gu$。同理，$G(\Omega q)$ 与 $0\to N\to M\to S_i\to0$ 的连接箭 $\partial$ 都是 $a$ 的稳定弱核，彼此经对方分解，此处不需要极小性。

对两个切分，若
\[
 D(c,c')=\dim_k\operatorname{im}[\operatorname{Ext}^1_B(V,U')
                 \longrightarrow\operatorname{Ext}^1_B(X_i,X_j)]>0 ,
\]
则有 $g:N\to M'$ 使 $\beta' g\partial$ 稳定非零。记 $I=\operatorname{rad}A$，$\varepsilon_i$ 是 $S_i$ 对应的幂等元。令 $h(c)$ 为 $\varepsilon_i M$ 中不被 $\beta$ 杀掉的向量 $m$ 生成的循环模的最小 Loewy 长度。取达到最小值的 $m$，$\partial$ 由 $r\mapsto rm$ 表示，$r\in I\varepsilon_i$。那么 $\varepsilon_j g(rm)$ 对某个 $r$ 给出 $h(c')\le h(c)-1$。同一标号下增大子模也不会增大高度，因为诱导箭与两个到单模的箭普通交换。不同切分不能直接合并。

最后一层取 $U_i=J^d X_i,\ J^{d+1}X_i=0$ 时，若 $P_i\to X_i$ 的核为 $N_i$，则 $V_i$ 的覆盖核是 $N_i+J^dP_i$，其根基为 $JN_i+J^{d+1}P_i\subseteq N_i$。故限制到 $N_i$ 恰好得到 $N_i/(JN_i+J^{d+1}P_i)$ 到 $U_j$ 的全部箭。可延拓的部分由 $P_i\to X_j$ 中诱导 $V_i\to V_j$ 的箭给出。投射性及 $J^d V_j=0$ 保证这些诱导箭遍历整个 Hom，提升的自由度为 $[P_i,U_j]$，限制时核为 $[X_i,X_j]$。这核实了综合稿的 (4)。

现在回到本稿 (1)，定义
\[
 R_{vu}=\dim\operatorname{Ext}^1_B(T_v,\bar P_u),\qquad
 t_i=a_i+b_i,\qquad \Delta_{ij}=D((i,\bar P(a_i)),(j,\bar P(a_j))).
\]
$b_i=0$ 时规定整行为零。则
\[
 \boxed{\quad I-\Delta=t^{\mathsf t}t-b^{\mathsf t}(I+R)a.\quad}      \tag{5}
\]
这里左边矩阵按同一置换是单位上三角。纯去底投射列的靶子模等于 $X_j$，可把这些零行排在最后。

证明如下。写 $U_i=\bar P(a_i)$，$V_i=T(b_i)$。从 $\operatorname{Ext}^1(V_i,U_j)$ 推到 $\operatorname{Ext}^1(V_i,X_j)$ 损失 $b_i^{\mathsf t}b_j$ 维，因为 $V_i\to X_j$ 只能落在根基内。再拉回到 $X_i$ 时，核由 $U_i\to X_j$ 给出。每支这样的箭推出的扩张都在上一步的像内，因为 $JP(b_i)\to U_i$ 的像落在根基，继续复合到 $V_j$ 为零。$[U_i,X_j]=a_i^{\mathsf t}(D a_j+t_j)$。从 $X_i$ 限制来的部分恰有 $a_i^{\mathsf t}D a_j+\delta_{ij}$ 维。经投射的部分可用内射性延拓，剩下的只可能是同一标号的真包含或恒等，均稳定非零。因此
\[
 \Delta_{ij}=b_i^{\mathsf t}R a_j-b_i^{\mathsf t}b_j
                  -a_i^{\mathsf t}(a_j+b_j)+\delta_{ij}.
\]
这也解释了不能略去 $a_i^{\mathsf t}b_j$。它来自 $U_i$ 的顶到 $V_j$ 的箭。

综合稿 (10) 的论证也有效。若所有非单项均如此切分，则 $D_{P\setminus Q,Q\setminus P}=0$。实际上一个反例即给出顶 $v\in Q\setminus P$ 底 $u\in P\setminus Q$ 的非投射模 $Z$，可通过将 $e_u J\bar P_v$ 中的非零向量所生成的子模映满 $T_u$，再延拓到 $I(T_u)$ 并取像得到。每个 $U_i\to Z$ 都落入根基，可提升到投射且从 $U_i$ 延拓到 $X_i$。余下的 $V_i\to Z$ 及已匹配单模到 $Z$ 的箭均为零，违反检测性。若只对一批非单标号有切分，不能这样排除。

## 5　覆盖和内射包给出的严格不等式

仍取两自入射代数之间的加性稳定等价，以下假设**全部非单标号**都有 (1)。称 $b_i\ne0$ 的标号为混合项，其余非单标号为纯项。$X_i=\bar P_u$ 纯项的顶 $u$ 不能再出现在别的顶中，因为 $\underline{\operatorname{Hom}}(\bar P_u,Z)$ 的维数正是无投射代表 $Z$ 的顶中 $T_u$ 的重数。以下 $a,b,t$ 只保留混合列，$P_0,Q$ 分别是它们的 $a,b$ 支撑，$P$ 仍包含纯项。记
\[
          K=a^{\mathsf t}H b=b^{\mathsf t} S a,\qquad
          w_j=\ell_A(P^A_j),\qquad
          y_v=\ell_A(Y_v),\quad m_v=\ell_A(G\bar P_v),\quad
          n_v=\ell_A(G\Omega T_v).
\]
$w$ 在下面的矩阵乘积中只取混合标号。$\ell$ 是组成长度。对 $v\in P_0\cup Q$ 有
\[
       m_v+y_v=(t w)_v,\qquad
       n_v+y_v=(Sa\, w)_v\quad(v\in Q),\qquad
       a^{\mathsf t}m-b^{\mathsf t}n=\mathbf 1 .                     \tag{6}
\]
其中第一式只用 $v\in P_0\cup Q$，第二式只用 $v\in Q$。证明时 $Y_v$ 的底重数和顶重数依次是所有 $X_j$ 在 $v$ 的顶重数和底重数，来自稳定等价以及与单模之间无投射误差。第一式用 $G\bar P_v=\Sigma_A Y_{\pi v}$ 的内射包。$\ell_A Y_{\pi v}=\ell_A Y_v$，对应内射包长度与 $Y_v$ 的内射包长度相同，因为 Nakayama 平移保持长度。顶与底对应的不可分解投射和内射也有相同长度。第二式用 $Y_v$ 的投射覆盖。匹配项不影响这两式，纯项在 $Q$ 上的底重数由 (4) 为零。第三式是 §4 的实际单模余核。孤立稳定单模的整块可先删掉。

任取非零非负实列 $\lambda$，置 $d=(a\lambda)\vee(b\lambda)$，逐坐标取大者。则
\[
  0<\sum_i\lambda_i
     =m^{\mathsf t}a\lambda+y^{\mathsf t}b\lambda-w^{\mathsf t} K^{\mathsf t}\lambda
     \le w^{\mathsf t}(t^{\mathsf t}d-K^{\mathsf t}\lambda).                    \tag{7}
\]
这里 $(Sa)^{\mathsf t} b=K^{\mathsf t}$。由于全部 $w_j$ 严格为正，下式不可能成立
\[
        K^{\mathsf t}\lambda\ \ge\ t^{\mathsf t}
                       ((a\lambda)\vee(b\lambda)).                  \tag{8}
\]
该限制使用实际逆像以及两端的投射、内射长度。它没有用任意矩阵可否互为转置的假设。

## 6　混合项的两侧各一项时消去一类奇异块

**定理。** 在 §5 假设下，若每个混合项 $a_i=e_{u_i}, b_i=e_{v_i}$，且 $H_{P_0,Q}$ 每项都严格为正，则 $n(A)=n(B)$。允许有匹配单模、纯去底投射以及任意 Loewy 长度。无需 $H_{P_0,Q}$ 满秩。实际上混合项至多一个，而且若有，它必满足 $u_i=v_i$。

**证明。** 画边 $v_i\to u_i$。若两边的起点彼此不同且终点彼此不同，取 $\lambda$ 为这两边的指示列。则 $d$ 每个坐标至多一，$t_j$ 每列总和二，而 $K$ 全正，故 $K^{\mathsf t}\lambda\ge2\mathbf 1\ge t^{\mathsf t}d$，违反 (8)。因此所有边共有起点或所有边共有终点。这里在起点、终点两份顶点之间作匹配，允许一支边的起点等于另一支边的终点。

没有重复边，由 §2 的满列秩即得。若有环边 $u_i=v_i=x$，(5) 对角给任一非环边 $j$ 满足 $R_{v_j,u_j}=1$。若 $u_j=x$，则 $\Delta_{ji}=-1$，若 $v_j=x$，则 $\Delta_{ij}=-1$，均矛盾。因此有环边时只有这一条边。若非空而无环边，共有起点或终点就意味着 $P_0\cap Q=\varnothing$。纯项顶不在 $Q$，于是 $P\cap Q=\varnothing$。§4 末尾的零块给 $D_{P,Q}=0$。未匹配顶的投射根基平方非零，故 $H_{P,Q}=0$，矛盾。最后按顶覆盖，纯项、匹配项及可能的唯一环边各占一个不同的顶，得到等数。

**秩一版本。** 若 $P_0$ 受 $\pi$ 置换，$H_{P_0,Q}$ 的秩为一就足够。每个 $v\in Q$ 都在某个混合标号的底上出现，故该块的每一列非零。每个混合标号 $i$ 的 $b_i$ 支撑在某一混合标号的底上出现，由 $K_{ij}=a_i^{\mathsf t}H b_j$ 知每行非零。非负秩一矩阵没有零行列时全正。未假定每组所选切分都自动与 $\pi$ 相容。

**与先前检验的区别。** 只取形式整数，三个顶点和四列 $(u_i,v_i)=(0,1),(0,2),(1,0),(2,0)$，置 $H,R$ 都为三阶全一阵，$\Pi=I$。上下两组列合起来满秩，(2) 只给五，(4) 成立，零块没有限制，(5) 只有 $\Delta_{32}=\Delta_{41}=1$ 非零，图无圈。但第 1、3 列已经违反 (8)。这是数值条件间的严格区别，没有声称存在相应代数或稳定等价。

## 7　稀疏箭数块的匹配检验

保留 §6 的单重数切分，撤去全正条件。把 $P_0,Q$ 当作两份不交的顶点，即使原顶同名也分开。连接每对 $(u_i,v_i)$，得到的二部图是森林，因偶圈交替和或重边之差都违反 §2 的列独立性。将连通分量记为 $c$，其中点集为 $P_c,Q_c$，边集为 $I_c$，最大匹配数为 $\rho_c$。

矩阵 $K_{ij}$ 只依赖 $i,j$ 所在的分量，记作 $k_{cd}$。这是因为按 $a^{\mathsf t}H b$ 同头的行相等，按 $b^{\mathsf t}S a$ 同尾的行相等，列亦然。每个分量选一个最大匹配，合起来仍是匹配，故 (7) 强制存在一个分量 $d$ 满足
\[
                     \sum_c k_{cd}\rho_c\le 1 .                      \tag{9}
\]
若 $P_0$ 受 $\pi$ 置换，列均非零。因此有一列只有唯一一个非零元，该元是 $1$，所在行对应的分量是星形或一条边。无需假定 $K$ 满秩。若有混合项而上式不可能，则排除该种切分。不能在一个分量上孤立使用全正结论，因为它的原顶可能在另一分量的另一份顶点中出现。

## 8　覆盖核到一层箭的映射在对端为单射

以下仍要求全部非单项有 (1)，允许任意重数。对每个 $u$，以 $B_u\subset\operatorname{soc}Y_u$ 表示来自所有混合项商映射 $X_j\to T(b_j)$ 的第 $u$ 个坐标的和，故 $[B_u:S_j]=b_j(u)$。这里沿坐标取全部重数，稳定等价虽可能不是 $k$ 线性的，但保持源端稳定除环上的基。

对每个 $v\in Q$，投到顶的普通箭 $JP_v\to T(H_{\cdot v})$ 在逆向诱导一支实际单射
\[
   G JP_v\ \lhook\joinrel\longrightarrow\
                 \bigoplus_u (Y_u/B_u)^{H_{uv}}.                    \tag{10}
\]
先对投到顶的箭取 $G$ 的普通代表，再模去所示的底，复合即为单射。特别地
\[
                     n_v\le\sum_u H_{uv}\left(y_u-\sum_i b_i(u)\right).
\]
若 $H_{\cdot v}=e_u$，且第 $i$ 项为 $a_i=e_u,b_i=e_v$，则
$m_u\le y_u+1-\sum_j b_j(u)$。这一步只在该列的**全部普通顶点**上有唯一一支箭时适用。

**证明。** 取非单标号 $j$。限制稳定箭到 $\bar P(a_j)$ 给单射
\[
 \underline{\operatorname{Hom}}(X_j,JP_v)
             \longrightarrow\underline{\operatorname{Hom}}(\bar P(a_j),JP_v).
\]
核来自 $T(b_j)\to JP_v$。由稳定 Serre 对偶，核的来源箭到左边的映射对偶于 $T_v\to\nu X_j$ 后接 $\nu X_j\to\nu T(b_j)$，它为零，因为底在根基中。右边投到 $JP_v$ 的顶是同构，由去底投射出发的稳定箭只看顶。故 $X_j\to JP_v$ 投到顶后，再模掉来自 $T(b_j)$ 的箭仍单射。匹配单模 $X_j$ 在 $JP_v$ 的底没有位置，因为 $v$ 未匹配且未匹配集受底置换保持。传到 $A$ 端即上述复合在底上单射，得证。


## 9　用全部内射包的像检验支撑

保留 §5 的全族切分，不要求重数为一。记 $P_0$ 是混合项的子模支撑，$P$ 还包括纯项的顶，$Q$ 是商支撑，$M_0$ 是原已匹配顶的集合。对任一 $q\in Q$，都能取到同一个混合标号 $i$ 和顶点 $u,z$，使
\[
 b_i(q)a_i(u)>0,\qquad z\in P,\quad H_{u z}>0,\qquad
                         D_{q z}>0 .                 \tag{11}
\]
若 $q\in Q\setminus P$ 且 $\pi^{-1}q\in Q\setminus P$，则必能取 $z\in P_0\cap Q$，并且 $D_{q z}>0$。

反向对 $p\in P_0$，可取一个混合标号 $j$ 和 $v,z$，使
\[
 a_j(p)b_j(v)>0,\qquad z\in Q\cup M_0,\quad H_{z v}>0,\qquad
                          D_{z p}>0.                 \tag{12}
\]
若 $p,\pi p\in P_0\setminus Q$，则 $z\in P_0\cap Q$，且 $D_{z p}>0$。特别在底置换恒等时，两个独有支撑的每个点都分别受上述交集内见证点的限制。这里的 $D=C_B-I-\Pi$。

**证明 (11)。** 设 $I_q=P_{\pi^{-1}q}$，其底为 $T_q$。对每个混合标号 $i$ 及投影 $T(b_i)\to T_q$ 的每个坐标，取复合
\[
            X_i\twoheadrightarrow T(b_i)\to T_q\hookrightarrow I_q
\]
沿 $X_i\hookrightarrow I(X_i)$ 向内射包的延拓。所有延拓都落入 $JI_q$。否则有一支满射，在 $I(X_i)$ 中分裂出一份 $I_q$。这一份的底包含在 $X_i$ 中，但原复合杀掉整个底，矛盾。

将这些延拓的像相加，得 $0\ne V\subseteq JI_q$，底为 $T_q$。由检测性有稳定非零箭 $X_l\to V$。匹配单模不能提供该箭，因 $q$ 未匹配。对其余标号，若限制到 $\bar P(a_l)$ 后在顶上为零，就能先经投射提升这段限制，再由内射性延拓到全模，减去后只剩 $T(b_l)\to V$。而这类箭与商映射的复合全都经投射分解，正是前面选取的延拓所保证的。因此 $V$ 的顶至少有一个 $z\in P$。

同时 $V$ 是所用各个 $I(X_i)$ 之和的商。因 $\operatorname{soc}X_i=T(Sa_i)$，该内射包在 $z$ 的顶重数为 $(Sa_i)_{\pi z}=\sum_u H_{u z}a_i(u)$，故有同一个 $i$ 满足 (11) 的前两个正性条件。每个 $X_i$ 都在 $JI(X_i)$ 中，因为普通包含若在某个投射顶上非零，就会分裂出投射项。所以 $T_q\subset JV$，$V$ 必非单。它的顶已在 $JI_q/\operatorname{soc} I_q$ 中出现，给 $D_{z,\pi^{-1}q}=D_{q z}>0$。若 $q,\pi^{-1}q$ 都在 $Q\setminus P$，由 §4 的零块，非单情形的 $z$ 不可能在 $P\setminus Q$。


**证明 (12)。** 转到 $B^{op}$，取 $D_k\Omega_B X_i$，同时对源模取 $k$ 对偶。这仍是加性稳定等价的单模像。混合列的投射覆盖 $P(a_i)\oplus P(b_i)\to X_i$ 给实际短列
\[
         0\longrightarrow T(\Pi a_i)\longrightarrow
                    \Omega X_i\longrightarrow JP(b_i)\longrightarrow0.
\]
最右箭是投到第二坐标。故新切分为 $a_i'=\Pi b_i,\ b_i'=\Pi a_i$。混合项仍非单，因为合痕若为单模则原模为某个去底投射，只有一个顶。原纯项变成匹配单模，原匹配点 $v$ 变成 $\bar P'_{\pi v}$，它可以是纯项，也可能仍单。因此 $P'_0=\pi Q,\ Q'=\pi P_0,\ P'\subseteq\pi(Q\cup M_0)$。以 $H'=H^{\mathsf t}, D'=D^{\mathsf t},\pi'=\pi^{-1}$ 对 $q'=\pi p$ 用 (11)，取 $z'=\pi z$，得到 (12)。在独有顶的情形应用的是对立端的整个零块，因此 $M_0$ 中的顶也不会进入所需的交集。

**列非零的补充。** §7 的 $K$ 事实上无需 $P_0$ 在 $\pi$ 下封闭就无零列。每一行因当前 $Q$ 中的底重数都来自混合项而非零。对立端同理，而 $K'=(\Pi b)^{\mathsf t}H^{\mathsf t}(\Pi a)=K^{\mathsf t}$。因此 (9) 中可以直接取等号一并得到唯一的前驱及一条边或星形的结论。§6 的秩一版本也无需 $P_0$ 受 $\pi$ 置换这个额外条件。


## 10　分量间的箭数表为单位矩阵时

取 §7 的单重数切分，设 $\pi=1$ 且 $(k_{cd})$ 是单位矩阵。若确有混合项，则二部森林中**必须同时有最大匹配数为一的分量和最大匹配数至少二的分量**。特别是当每个分量都是星形或一条边时，全部混合项均被排除，因而等数。这里 $H$ 本身不必非奇异，也没有限定所有非零箭都在该子表内。

**证明。** 将分量 $c$ 上 $m_u\ (u\in P_c),\,y_v\ (v\in Q_c)$ 的共同值分别记为 $g_c,h_c$。确实每条边 $i$ 给 $m_{u_i}+y_{v_i}=1+W_c$，其中 $W_c=\sum_{j\in I_c}w_j$，故同侧同值。$g_c\ge2$ 来自单模余核的真包含，$h_c\ge2$ 因 $Q$ 中无匹配点。每个 $w_i\ge2$。

若 $Q_c=\{q\}$，必有 $q\in P_0$。否则 (11) 给出 $z\in P_0\cap Q$ 及 $u\in P_c$ 使 $H_{u z}>0$，由单位阵假设得 $z\in Q_c$，矛盾。取 $q\in P_d$，记 $r=\sum_{j:u_j=q}w_j$。在普通点 $q$ 上用 (6)，得到
\[
                 g_d+h_c=r+W_c,\qquad g_d=r+g_c-1>g_c.
\]
$d$ 不可能只有一个头，因为那样 $r=W_d$ 而 $g_d=W_d+1-h_d<W_d$。所以从任何只有一个尾的分量出发，若未遇到两侧各至少两点的分量，就还可在下一个分量继续，严格增加的 $g$ 排除了无限进行。只有一个头时用 §9 对立输入，头尾互换，$k$ 转置，条件不变。最后 (9) 保证有一个只有一个头或一个尾的分量。证毕。

