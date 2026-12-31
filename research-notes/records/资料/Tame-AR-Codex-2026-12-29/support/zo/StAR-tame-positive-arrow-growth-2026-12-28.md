# 双边复合的非负增长矩阵和周期删点的逐方向比较

项目 2，2026 年 12 月 28 日。研究证明，待独立复核。用[函子商半单性](StAR-tame-direction-quotient-2026-12-28.md)、[一次原始性](StAR-tame-primitive-tube-2026-12-28.md)、[角上幺半群复核](StAR-tame-corner-tests-audit-2026-12-28.md)的记号。以下依赖 tame 第 155 稿的全部对象单边箭秩增长极限，以及第 142 稿的方向置换。用 $H=\underline{\operatorname{Hom}}$，$\chi(f)$ 为各方向上一般箭秩列，$b(X)=\chi(1_X)$。$\sigma$ 是合痕在方向上的置换，$P e_y=e_{\sigma y}$。对于 $\epsilon=\pm$，
\[
       \lim_{n\to\infty} n^{-1}r_g(\tau^{\epsilon n}X)
                         =m^\epsilon(X)^t\chi(g).
\]

## 1　比对象双线性更强的结论

有非负有理方阵 $A^+,A^-$ 使
\[
   \boxed{\quad m^\epsilon(X)^t=b(X)^t A^\epsilon
          \quad\text{对每个 } X,\qquad A^\epsilon P=P A^\epsilon,\quad
                       A^+ = (A^-)^t P .\quad}                       \tag{1}
\]
这里 Serre 关系的朝向由 §3 核对。特别，若 $b(X)=b(Y)$，所有固定测试箭在两种平移尾的增长都相同。原来只知道恒等箭上的增长相同，即 $m^\epsilon(X)-m^\epsilon(Y)$ 与所有对象值正交。即使一部分反号方向从对象列看不出来，(1) 同样约束这些方向的实际增长。没有要求矩阵满秩或表示唯一。

更强的版本不取极限。对任意两支稳定箭 $f:X_0\to X_1,\ g:Y_0\to Y_1$，置
\[
       a_n^\epsilon(f,g)=
         \operatorname{rk}\big(H(\tau^{\epsilon n}X_1,Y_0)
                      \xrightarrow{\ u\mapsto g u \tau^{\epsilon n} f\ }
                                    H(\tau^{\epsilon n}X_0,Y_1)\big).
\]
在商 $\mathcal Q$ 中，各方向 $y$ 对应唯一单对象 $S_y$，记 $d_y=\chi_y(S_y)>0$，可用第 146 稿得到 $d_y=1$，这里保留一般记法。取一支箭 $g_y$ 使 $H(-,g_y)$ 的像在商中为 $S_y$。可行是因为每个有限表示函子都由可表表示箭的一个三角实现为像。记
\[
         (A_n^\epsilon)_{yz}=\frac{a_n^\epsilon(g_y,g_z)}{d_y d_z}.
\]
则
\[
       \boxed{\qquad a_n^\epsilon(f,g)
           =\chi(f)^t A_n^\epsilon\chi(g)+o_{f,g}(n).\qquad}          \tag{2}
\]
若用第 155 稿有界误差版，所有此类 $o(n)$ 均可换成 $O(1)$。本文只需前一版本，不声称每个矩阵元除以 $n$ 一定有通常极限。

## 2　证明 (2)

以 $\mathcal V$ 记有限维 $k$ 空间的序列范畴，限于维数为 $O(n)$ 的序列，再商去维数为 $o(n)$ 的 Serre 子范畴。它是阿贝尔范畴，序列的维数模 $o(n)$ 在商中良定义、正合可加。先固定 $X$。把 $U\in\mathcal A$ 送到
\[
                              (U(\tau^{\epsilon n}X))_n .
\]
这在 $\mathcal V$ 中是正合函子，且经 $\mathcal Q$ 分解。确实在任何像函子上所需的增长与零类消失正是单边增长极限。任一 $f$ 在这样的两个函子之间给自然变换，其逐对象的像是 $\mathcal Q$ 上的加性函子，因商半单而正合。在 $U=\operatorname{im}H(-,g)$ 上的维数正是 $a_n^\epsilon(f,g)$ 模 $o(n)$。这给定 $f$ 得对第二个变量的公式
\[
        a_n^\epsilon(f,g)
                =\sum_z\frac{\chi_z(g)}{d_z}\,a_n^\epsilon(f,g_z)+o(n).
\]

对第一个变量也要正合，不能把像函子在任意三角上的正合性当作已知。固定 $Y$，在可表上 $\big(H(\tau^{\epsilon n}X,Y)\big)_n$ 对 $X$ 反变。经 Serre 对偶自然同于
\[
              \big(D_k H(\tau^{-\epsilon n}\mathbb S^{-1}Y,X)\big)_n .
\]
故从可表延到全部 $\mathcal A$，公式是 $U\mapsto(D_k U(\tau^{-\epsilon n}\mathbb S^{-1}Y))_n$。它同样经 $\mathcal Q$ 正合分解。固定 $g$ 在两函子间给自然变换，取像为反变加性函子，同样由半单性正合。对 $H(-,f)$ 的像应用，即得其值的维数为 $a_n^\epsilon(f,g)$。详细地，反变正合把 $H(-,X_0)\to\operatorname{im}H(-,f)\to H(-,X_1)$ 送成从 $X_1$ 上的值满到中间值、再嵌入 $X_0$ 上的值，横向 $g$ 的秩恰为原方块从左上到右下的复合秩。因此
\[
        a_n^\epsilon(f,g)
                =\sum_y\frac{\chi_y(f)}{d_y}\,a_n^\epsilon(g_y,g)+o(n).
\]
代回得 (2)。关键是两次均可在**半单商**上取自然变换的像。只知道商长度有限不足以作这一步。

## 3　对偶、合痕及有理矩阵

这些双边秩有精确对称性
\[
       a_n^\epsilon(f,g)=a_n^{-\epsilon}(g,\mathbb S f),\qquad
       a_n^\epsilon(f,g)=a_n^\epsilon(\Omega f,\Omega g).
\]
第一式用 Serre 对偶把复合箭换向，再同时平移 $-\epsilon n$。$\chi(\mathbb S f)=P^{-1}\chi(f)$，因为 $\mathbb S=\Sigma\tau$。所以 (2) 给
\[
       A_n^\epsilon=P A_n^{-\epsilon\,t}+o(n),\qquad
       A_n^\epsilon=P^t A_n^\epsilon P+o(n).
\]
即得 (1) 中的矩阵关系。取一组 $A_n^\pm/n$ 的共同收敛子列，极限非负，且在 $f=1_X$ 时由 (2) 给 (1) 的第一式，因各 $g_y$ 分离方向。这个子列不依赖于 $X$，无需对所有对象做对角抽取。全部等式有有理系数，变量有限，线性等式可取有限子系，非负性是有限个有理线性不等式。故有有理可行点。若另用第 159 稿 (3) 的 $L^\epsilon$，则
\[
                          L^\epsilon=A^{\epsilon\,t}(1+P) .         \tag{3}
\]
由 $b(\beta r)=(1+P)\chi(r)$ 及各方向分离即得。特别 $L^\epsilon$ 逐项非负，且在 $\ker(1+P)$ 上为零。第 161 稿的两方向单点例没有冲突，那里的两方向仍能由单支箭区分，(3) 强制的是增长矩阵抹去反号核。

(1) 的一个直接后果是每个方向都有对象可检出。更精确地，任一 $y$ 有 $b_y(S)>0$，这里 $S$ 为普通单模之和，因其一般模有非零顶。因此 $m^\epsilon_y$ 在全体对象上恒零等价于 $A^\epsilon$ 的第 $y$ 列全零，亦等价于仅在 $S$ 上为零。各尾的活跃方向集都与所选系统无关，任一生成系统用其直和的 $b$ 亦可检验。合痕保持每尾的活跃集。对偶交换正尾的行与负尾的列，尚未由此断言正负两种尾各自的活跃集合相同，也不保证每一方向都活跃。

## 4　删周期点后，所有对象在例外集外的增长不变

令 $A$ 为 tame 自入射代数，$D=eAe$，$e$ 非空且对 Nakayama 置换稳定，外点 $O$ 的单模全部平移周期。记 $R(X)=Xe,\ F(Y)=Y\otimes_D eA$。$\mathscr H_A$ 经[角上幺半群复核稿](StAR-tame-corner-tests-audit-2026-12-28.md)与 $\mathscr H_D$ 的保留子集 $J$ 认同，以 $\iota$ 表示坐标嵌入。令 $E$ 是[一次原始性稿 §7](StAR-tame-primitive-tube-2026-12-28.md) 的例外方向集，由外点投射限制所在的管以及合痕轨给出。则对任意 $A$ 模 $X$ 有
\[
        \boxed{\qquad
           \operatorname{pr}_{E^c}m_D^\epsilon(RX)
             =\operatorname{pr}_{E^c}\iota\, m_A^\epsilon(X).
                    \qquad}                                         \tag{4}
\]
因此可对任意 $D$ 模 $Y$ 取 $X=FY$。这次不必限于 $A$ 上的周期对象或限制模有界的情形。

证明如下。取 $X_n=\tau_A^{\epsilon n}X$ 的约化代表，$Y_n=RX_n$。对固定的角内稳定箭 $g$ 有
\[
                   r_g(Y_n)= r_{Fg}(X_n)+O_{X,g}(1).                \tag{5}
\]
$F$ 在稳定范畴全忠实，故左侧等于 $r_{Fg}(FY_n)$。普通余单位 $FY_n\to X_n$ 的核、余核均有界。用 $X_n$ 的前两项极小投射表示，外点项的重数由 $h_A(X_n,S_j)$ 和 $h_A(\Omega X_n,S_j)$ 控制，两者均有界，因为 $S_j$ 周期。前两投射上的余单位在内点部分同构，故在余核上所得箭的核、余核有界，见[周期传递稿 §3](StAR-tame-periodic-transfer-2026-12-28.md)。对该箭按像分成两段，长正合列在 $Fg$ 的源、靶处的维数损失均有界，得 (5)。由 $\chi_y^A(Fg)=\chi_{\iota y}^D(g)$，在 $\mathcal V$ 中用 $Y_n$ 求值得到 $\mathcal Q_D$ 上的正合函子，维数权为 $\iota\,m_A^\epsilon(X)$。

另一方面，有比较三角，正向时写作
\[
         Z_n=\tau_D^n(RX)\ \longrightarrow\ Y_n\
                     \longrightarrow C_n\longrightarrow\Sigma Z_n ,
\]
负向时用 $Y_n\to Z_n$，$Z_n=\tau_D^{-n}(RX)$。这是对 $\nu_A^{\epsilon n}X$ 用周期传递稿 (6)。该稿的项数界在扭转下统一，因为 $\nu$ 置换投射、单模和外点模，且与合痕、限制交换。锥 $C_n$ 除表示有限块外只涉及 $E$ 的有限批管，项数一致有界，准长总和 $O(n)$。任一固定次数移位后仍如此，因为这些管只涉及 $W$ 的有限合痕轨。因此用 $C_n$ 或移位在 $\mathcal V$ 求值仍通过 $\mathcal Q_D$，并且在 $E^c$ 的全部单对象上为零，见一次原始性稿 (2)(7)。

对每个可表 $H_U$，上述三角给求值间长正合列，所有移位均在**被求值的源**上实施，$H_U$ 保持不动。列中各项是 $\mathcal Q_D$ 到 $\mathcal V$ 的正合函子在 $H_U$ 上的值，箭为自然变换。取 $H_U$ 的任一直和因子，正合性作为复形的直和因子保留。每个单对象都是某可表在商中的直和因子，因为有可表满射且商半单。于是对 $E^c$ 中每个单对象，比较箭两端的求值在 $\mathcal V$ 中同构。以这份单对象的维数权检验即得 (4)。这里真正消掉了连接箭在 $E^c$ 上的秩，若只在整个可表上作维数不等式，不能得到这个结论。

令 $\mathscr H_D^{\rm act}$ 表示在任一尾上活跃的方向的并集。由 (4) 得
\[
         \mathscr H_D^{\rm act}\setminus E
                          =\iota(\mathscr H_A^{\rm act})\setminus E ,
               \qquad
         \mathscr H_D^{\rm act}\setminus J\ \subseteq E .            \tag{6}
\]
两端等式逐尾也成立。因此每删一个外点轨道，在**全部对象、全部测试箭**的增长中，至多有两条方向的合痕轨道会改变，若外点间无箭则至多一条。这比只在周期限制上控制支撑更强。对所有增长不活跃的一般族，未由此证明 $J$ 包含它们。

## 5　例外集内仍有的可加约束

在同一序列范畴上，对每个 $y$ 用 $S_y$ 作上节的测试。在正向三角 $Z_n\to Y_n\to C_n\to\Sigma Z_n$ 中记 $B_n$ 为 $Z_n\to Y_n$，$q_{y,n}$ 为其在 $S_y$ 上反变求值的秩除以 $d_y$，$\widetilde q_{y,n}$ 是 $\Sigma B_n$ 的对应秩。则
\[
       c_{y,n}= n\Big((\iota m_A^+(X))_y+
                                   (P^{-1}m_D^+(RX))_y\Big)
                                  -q_{y,n}-\widetilde q_{y,n}+o(n),  \tag{7}
\]
其中 $c_{y,n}$ 是 $C_n$ 在该方向所有准长除以相应管秩后的和，表示有限部分忽略。确实应取长正合列
\[
 H(\Sigma Y_n,U)\longrightarrow H(\Sigma Z_n,U)
       \longrightarrow H(C_n,U)\longrightarrow H(Y_n,U)
       \longrightarrow H(Z_n,U)
\]
的对应直和因子。序列商中态射的秩指像的维数模 $o(n)$，可以用该像对象的任意序列代表。又 $\widetilde q_{y,n}=q_{\sigma y,n}+o(n)$，因为在源作 $\Sigma$ 等于在靶函子上作相反移位，置换单型且 $d_{\sigma y}=d_y$。$q_{y,n}$ 介于零与相邻两端相应维数权的最小值间，模 $o(n)$ 理解。对负向交换 $Y_n,Z_n$ 可得同式。这样不同方向上的损失确实逐项可加，同一方向的两次相邻损失仍然要保留。

**边界。** (1) 给出的非负性与 (4) 的例外界控制的是增长。没有把失去的活跃方向数当作失去的单模数，也没有在全周期块上宣称有任何正增长测试。

## 6　矩阵本身的删点修正只在 $E\times E$

这里选 §1 明写的双边箭矩阵序列，再取共同子列。两端可同时选取 (1) 的非负有理矩阵，使
\[
         A_D^\epsilon-\iota A_A^\epsilon\iota^t
                      \ \text{支撑在 } E\times E .                  \tag{8}
\]
这也对实际双边秩序列成立，矩阵在 $E\times E$ 外的差为 $o(n)$。不从 $b$ 满秩出发。

在 §4 的正向比较中加入一支普通 $A$ 箭 $u:X\to X'$。比较的整个方块在稳定 $D$ 范畴中交换。具体地，取两套投射分解之间的一支提升，逐次限制后由短列的自然性给交换方块，首项是 $\tau_D^n(Ru)$，末项是所选的 $\tau_A^n u$ 代表的限制。因为此处**先**选实际提升再限制，不要求 $R$ 保投射。各次连接箭按次序复合，应用 $\nu$ 时用其与限制的自然同构。负向用内射分解同理。若改变末项的代表，差经 $D$ 投射及固定 $W_j$ 分解，单个固定代表的秩上界不一定一致，故以下始终用所选相容提升。

固定角内测试箭 $g$，其 $\chi_D(g)$ 支撑在 $E^c$。在 $\mathcal V$ 中取 $U=\operatorname{im}H(-,g)$ 的值。其商像只含 $E^c$ 单型，故由 §4 对 $X,X'$ 的两支比较箭在 $U$ 上均为同构。交换方块另两支箭在此处的秩因此相等模 $o(n)$。再用 $FY_n\to X_n$ 的自然方块，(5) 中的比较在 $Fg$ 的像函子上有核余核均有界，对 $X'$ 同理。得到
\[
          a_{n,D}^\epsilon(Ru,g)
                 = a_{n,A}^\epsilon(u,Fg)+o(n).                     \tag{9}
\]
若 $u$ 改动一个过投射项，左边的第一箭因移位后仍经固定 $W$ 的移位分解，差是有界的。用 $u=Ff$，取 $f=g_y,\ g=g_z,\ z\notin E$，代入 (2)，并用 $\chi_A(Ff)=\iota^t\chi_D(f)$ 得 (8) 的列结论。另一变量用 §3 的对偶和 $E$ 在合痕下封闭性即可。共同子列及所有线性条件上的有理取点如 §3。

特别地，在**合痕固定子空间**上，任一方向矩阵的修正秩至多 $2\#(O/\pi)$，外点无箭时至多 $\#(O/\pi)$。该界对同一批删点一次使用，若分步删点，后续必须重算角内单模的周期性。还不能据此把每一条矩阵行的修正固定为一。

