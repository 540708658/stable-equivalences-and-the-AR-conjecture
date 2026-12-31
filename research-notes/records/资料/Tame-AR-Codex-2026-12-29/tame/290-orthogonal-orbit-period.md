# 同一正交分量两端都有标号时，轨长必相同

2026 年 12 月 28 日。沿用[第 287 稿](287-maximal-orthogonal-components.md)及第 227、228 稿。原端记为 $\Lambda$，分量 $\mathcal H$ 有普通单模轨 $\mathcal O$，$q=|\mathcal O|$。另一套标号可取实际对端的普通单模原像。本文不比较两种角，也不要求两套标号在 $\mathcal H$ 内相同。

**定理。** 若 $X\in\mathcal H$ 是有限稳定正交检测族的一件，即满足[第 26 稿](26-open-labels.md)第 1 节的假设，则 $\nu^q X\simeq X$。因此，若同一正交分量在两套实际系统中都有标号，标号数相等。更确切地，各自的单轨长度互相整除。

## 1　角的两端及二次扩张类

仍用右模。置 $D=e\Lambda e$，$\Gamma=\Lambda/\Lambda e\Lambda$，角限制、诱导、余诱导和中间延拓记 $R,F,I,K$。外点商是 $q$ 点有向圈的等长 $n$ 截断。取约化 $X$，写
\[
 V=RX,\qquad L=L(V)=\ker(FV\to IV),\qquad
 U=U(V)=\operatorname{coker}(FV\to IV).
\]
此处 $U$ 仅表示外点商模。$V$ 没有角内投射项，由 $\operatorname{soc} D=e(\operatorname{soc}\Lambda)e$。第 287 稿 (5) 给 $V\in\operatorname{add}\mathcal E$。在 $\mathcal E$ 有
\[
                              \nu_D^q V\simeq V.                    \tag{1}
\]
事实上 $W_j$、全部移位和同一射线上各层均由这次幂逐件固定。$\Gamma$ 上任一保顶点自同构均逐件保持模的同构类，因为不可分解单列模由顶和长确定。

对任意两个 $\Gamma$ 模 $T,B$，遗忘给自然同构
\[
       \operatorname{Ext}^a_\Gamma(T,B)\longrightarrow
                 \operatorname{Ext}^a_\Lambda(T,B),\quad a=0,1,2.
\]
一次由支撑。二次先对 $\Gamma$ 投射 $G_j$ 用第 227 稿的 $\operatorname{Ext}^2_\Lambda(G_j,S_t)=0$，再按 $B$ 的组成列得对全部 $B$ 消失。对 $T$ 取 $\Gamma$ 投射表示作维数平移即可。于是
\[
 \gamma=\gamma_V=[0\to L\to FV\to IV\to U\to0]
                          \in\operatorname{Ext}^2_\Gamma(U,L).       \tag{2}
\]
这里用上面的逆同构。$V$ 分解时 (2) 为各直和项的对角和。

写 $N=\ker(FV\to X)\subseteq L$，$X_0=Xe\Lambda=FV/N$，$T=X/X_0$。$X$ 由 $X_0$ 和 $T$ 的一次扩张给出。对任意 $N\subseteq L$，有
\[
\begin{split}
 \operatorname{Hom}_\Lambda(T,X_0)&=\operatorname{Hom}_\Gamma(T,L/N),\\
 0\to\operatorname{Ext}^1_\Gamma(T,L/N)&\to\operatorname{Ext}^1_\Lambda(T,X_0)
       \to\operatorname{Hom}_\Gamma(T,U)
              \xrightarrow{\ \partial_N\ }\operatorname{Ext}^2_\Gamma(T,L/N).
\end{split}                                                          \tag{3}
\]
末箭为沿 $T\to U$ 拉回、沿 $L\to L/N$ 推出 (2)，整体符号无关。的确 $\operatorname{Hom}_\Lambda(T,IV)$ 和 $\operatorname{Ext}^1_\Lambda(T,IV)$ 都为零，后者因以 $IV$ 为子模的该扩张经 $R$ 后是同构，右伴随即给缩回。由 $0\to KV\to IV\to U\to0$ 再用 $0\to L/N\to X_0\to KV\to0$ 得 (3)。

## 2　保留 (2) 的半线性变换群不可约

先说明一个小模条件。每个不可分解 $V_a\in\mathcal E$ 给出的 $U_a,L_a$，或者均半单，或者均为长度不超过二的不可分解单列模。采用自然同构
\[
         U(V)e_j=H_D(W_j,V),\qquad
         (L(V)e_j)^*=H_D(V,W_{\nu j}).                              \tag{4}
\]
右式为第 84 稿 (3)，左式由 $\eta$ 的像正是经角内投射的箭得出。外点箭 $j\to g j$ 作用分别是预合成和对偶的后合成，用 $W_{gj}\to W_j$ 及其 Nakayama 像。左乘箭确给出第 228 稿里的非零根基箭，因为 $FW_j=\Omega G_j$ 经第 227 稿的自然嵌入落在 $e_j\Lambda$，左乘在商和核上分别为 $G_{gj}\to G_j$ 和其合痕。根基平方在这些空间上为零。

* 若 $W_j$ 全是口，所列根基箭为几乎消失箭。在 $V_a$ 不是这些口时，两侧根基作用均零。在是口时，每侧总维数二，恒等与一条几乎消失箭由根基作用相连。
* 若 $W_j$ 全为准长二，$\mathcal E$ 为该管及其不同的 Serre 像管。在原管中由有限路径算出两侧总维数都是 $\min(2,\operatorname{ql}V_a)$。准长至少二时，选同射线准长二项嵌入 $V_a$，预合成层间非零根基箭仍非零。对另一侧用同余射线的满射再后合成根基箭。这里嵌入和满射指循环幂零表示的路径表，有限路径的首项已经非零。在像管中以 Serre 对偶作同一计算，因 $\mathbb S_D^2=\tau_D\nu_D$ 保持原层。故总维数二时根基作用均非零。

取 $\mathcal G$ 为三元组 $(\beta,u,l)$ 所成的代数群，$\beta$ 是 $\Gamma$ 的保顶点自同构，$u,l$ 是 $U,L$ 上相应的可逆半线性映射，且对 (2) 的同步变换保持 $\gamma$。半线性仅指对 $\Gamma$ 的作用，均为 $k$ 线性。其底群 $\operatorname{Aut}_0\Gamma$ 不可约，因每支圈箭可独立送到相同首尾的箭的非零倍数加同首尾的高次路径，所有这样的替换恰可逆。

每个 $\beta$ 均能提升。按 (2) 的对角分块逐块证明。若 $U_a,L_a$ 半单，则二次扩张只在 $S_i$ 和 $S_{g^n i}$ 之间一维。各非零块在 $\beta$ 下只受一个非零标量，可在对应靶重数空间消去，互不冲突。若两者单列不可分解，用
\[
       \operatorname{Ext}^2_\Gamma(U_a,L_a)
             =\underline{\operatorname{Hom}}_\Gamma(\Omega_\Gamma^2U_a,L_a).
\]
投射情形为零。否则 $\Omega_\Gamma^2 U_a$ 仍单列，每条非零普通箭由其生成元像决定。模自同构后只需记录像在 $L_a$ 中的根基深度，因为同一顶点上同深度的向量相差一个可逆的圈路径多项式作用。对稳定箭也可直接选普通代表，转送时普通像深度不变。任意初始半线性同构及投射盖的同步提升都保持这个深度，故再用一个靶的线性模自同构即可复原稳定类。得到全部提升。

最后核实不可约性。对固定 $\beta$ 先不要求 $u,l$ 可逆。半线性条件和把 $\gamma$ 沿 $l$ 推出等于沿 $u$ 拉回的条件，都是关于 $(u,l)$ 的联立线性条件。它们随 $\beta$ 正则局部变化。例如在各单列模上用路径基，送生成元到自身、路径换成 $\beta$ 的像，即给出逐块正则的参考半线性同构。利用参考同构把方程写到固定的 Hom 和 Ext 空间，二次类的转送可用普通有限维 bar 复形的前四项和固定的线性取商计算。每个 $\beta$ 已有可逆解，所以各线性解空间与恒等处等维，由合成一个可逆解识别。遂为常秩向量丛，可逆部分为非空开集，$\mathcal G$ 不可约。

## 3　把两个标号放在同一不可约族

$\nu_\Lambda^q$ 可用一个保持所给本原幂等元集合的自同构扭转实现，必要时复合内自同构。它固定外点的每个顶点，作用在角上为 $\nu_D^q$。选取 (1) 的同构，经 $F,I$ 及 (2) 的自然性，得到 $\mathcal G$ 的一个元。它把 $N$ 送到 $\nu^q X$ 的对应子模 $N'$，而两次的商 $T$ 同构。

若 $N\ne0$，在 $\mathcal G$ 上移动 $lN$。各 $L/lN$ 同构，且 (3) 的末箭秩恒定，因为 $T$ 也可取同步的半线性同构。故 (3) 的普通 Hom 及一次扩张维数恒定。把所有 $T$ 被 $FV/lN$ 扩张的普通模矩阵同时参数化。这是不可约族。具体地，商模逐顶点向量丛可在两个指定点的共同开邻域上选基。可取与两个指定子空间都横截的固定补空间。上三角扩张矩阵的非对角部分是关于箭的线性一次余循环，其空间维数为一次扩张维数加逐点换基的非对角空间维数，再减普通 Hom 维数。故常秩，给向量丛。该族含 $X,\nu^qX$ 的同构代表，没有全投射模。否则内点投射的限制含投射项，而外点投射及其直和的自然映射 $FRP\to P$ 为单射，由第 227 稿 (2)，与 $lN\ne0$ 矛盾。

若 $N=0$，两个标号本来就在固定 $FV,T$ 的扩张族内。在该线性一次余循环空间再加 $\operatorname{soc}\Lambda$ 作用为零的线性方程。对角项满足条件，因它们本来是 $X$ 的子商。两件仍在该不可约族中，且没有全投射模。

对这样的族，第 26 稿第 1 节证明适用。各标号的同构类的逆像均为开集。确实稳定 Hom 上半连续，正交检测和排除全投射使标号到附近模的稳定 Hom 维数恰为一，普通 Hom 维数遂局部不变，恒等可局部延拓成同构。$\nu^q X$ 也属于一个这样的检测族。两个非空开集必相交，得 $X\simeq\nu^q X$。

将该结论用到另一端标号在 $\mathcal H$ 的原像，得其轨长整除 $q$。反过来再做一遍即相等。这里用普通加性等价在非孤立块上传送 Nakayama 的对象置换。未要求等价传送模簇或半线性作用。若一端没有放标号，本文只限制位于此分量的其他检测族成员的周期，尚未得出应补的标号数。
