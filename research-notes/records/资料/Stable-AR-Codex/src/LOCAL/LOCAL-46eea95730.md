# 两点伙伴的角间模在整个交换自入射角上刚性

2026-12-16。研究稿，供复核。下文是 [去底代数上一次自扩张消失](LOCAL-39e0833bd9.md) 的后续。仍设 $k$ 为特征零代数闭域，$A$ 为非半单交换局部有限维自入射代数，$L=\dim_k A$，$B$ 为基本连通两点对称代数。假设 $A$ 与 $B$ 有实际 Morita 型稳定等价，且
\[
              C_B=\begin{pmatrix} L & Lq \\ Lq & Lq^2+1\end{pmatrix},
                            \qquad q\ge1 .
\]
写 $E=eBe,\ F=fBf,\ X=fBe,\ Y=eBf$，取右模，记 $J=\operatorname{rad}E,\ I=\operatorname{soc}E$。

**定理。** 有
\[
                       \operatorname{Ext}^1_E(X,X)=0 .               \tag{1}
\]
由 [等长角识别](LOCAL-b6dbf20980.md)、[导子检测](LOCAL-c8047ed3ab.md)、[开轨道与秩计算](LOCAL-e0b38fbc29.md)，$E\cong A$，$X$ 是维数 $qL$ 的非投射稳定砖。普通单模的两个像 $U_i$ 刚性，原因是两点无环箭。这里另证的是 $X$ 刚性，未把它预设为某个单模像。

取 $R=k[\epsilon]/(\epsilon^2)$，下标 $R$ 表示常值延拓。令 $\mathcal X$ 为任一 $R$-自由的 $E_R$-模，约化为 $X$。由前篇，只须证明 $I_R\mathcal X=0$。本篇先用张量积构造第二角，不预设这个消失，也不预设第一点的单模能提升。算出特殊的迹消失后，经投射双模分解的中心元恰给出一个固定的商。最后从对端的模提升回到第一点，迫使第一角根基在提升的单模上为零，进而得到所需的消失。

## 1. 不要求底作用为零的一阶迹等式

写 $\alpha:E_R\to R$ 为常值增广，$\mathcal Y=\operatorname{Hom}_{E_R}(\mathcal X,E_R)$。同前篇 §1，$\mathcal H=\operatorname{End}_{E_R}\mathcal X$ 作为 $R$-模自由，约化到特殊端环。这一步只用所有特殊自同态都是恒等和投射分解映射的线性组合，以及 $\mathcal Y\cong D_R\mathcal X$。投射分解空间本身此时还没有证明是直和项。

**断言。** 任意 $a\in J$ 在 $\mathcal X$ 上的乘法均满足
\[
                      \operatorname{Tr}_R(a_{\mathcal X})=0.          \tag{2}
\]
选择表示
\[
             a_{\mathcal X}=c\,1+\sum_l x_l y_l,\qquad
             c\in\epsilon k,\quad x_l\in\mathcal X,\quad y_l\in\mathcal Y ,
\]
其中 $x_l y_l$ 表示 $v\mapsto x_l y_l(v)$。存在性由上述张成和 Nakayama 引理，$c$ 模 $\epsilon$ 为零由特殊纤维上的稳定砖性。此处不要求 $c$ 唯一。矩形换序给出
\[
      \operatorname{Tr}_R(a_{\mathcal X})
                      =qL c+L\sum_l\alpha(y_l(x_l)).                 \tag{3}
\]
第二项不能直接删去。注意任意 $y(x)$ 都在约化后属于 $J$。若 $a$ 是两个根基元的乘积，其迹已经为零。确实，各标量项为 $\epsilon$ 的倍数，相乘或乘另一个约化为零迹的算子再取迹都为零，且
\[
                \operatorname{Tr}_R(x y x' y')
                        =L\alpha(y(x'))\alpha(y'(x))=0.
\]

现取 $a$ 为一次层的非零向量的提升。将特殊纤维的极小盖和极小内射包提升为
\[
                P_R\xrightarrow{\pi}\mathcal X
                              \xrightarrow{\iota}Q_R .
\]
第一箭满，第二箭可由相对对偶提升，且作为 $R$-模嵌入分裂。记 $\mathcal K=\ker\pi$，特殊纤维为 $K$。提升 $x_l$ 到 $P_R$ 中的 $\tilde x_l$，延拓 $y_l$ 到 $Q_R$ 上的 $\hat y_l$。令
\[
      \hat h=\sum_l\tilde x_l\hat y_l,\qquad d=\iota\pi,\qquad
      C=a_{P_R}-c\,1-\hat h d : P_R\longrightarrow\mathcal K .
\]
$C$ 的靶成立，因为 $\pi\hat h\iota=a_{\mathcal X}-c\,1$。

模 $\epsilon$ 后，$\hat h$ 在顶上给出秩为 $q$ 的矩阵 $H$，且 $C\hat h$ 的约化取值在 $JK$ 内。这正是前篇 §1 的 (3)，只针对特殊纤维，对任意所选提升成立。故
\[
        C\hat h(Q_R)\subseteq J_R\mathcal K+\epsilon\mathcal K
                                                    \subseteq J_R P_R .
\]
最后一步用 $K\subseteq JP$ 和 $\epsilon^2=0$。现在只模 $J_R$，保留 $\epsilon$。因 $d$ 的特殊纤维极小，可写 $d\bmod J_R=\epsilon G$，另写 $c=\epsilon c_1$。得
\[
                      H G H=-c_1 H .
\]
因 $H G$ 取值在 $\operatorname{im}H$ 内且在该像上为 $-c_1$ 倍恒等，$\operatorname{Tr}_k(H G)=-q c_1$。另一方面，在 $P_R$ 上取 $E_R$-值矩阵迹再施 $\alpha$ 得
\[
            \sum_l\alpha(y_l(x_l))
                       =\alpha\operatorname{Tr}_{E_R}(\hat h d)
                       =\epsilon\operatorname{Tr}_k(H G)=-q c .
\]
代入 (3)，证得 (2)。这个计算允许 $G$ 非零，也允许 $\mathcal X$ 的顶不是 $R$-自由模。

## 2. 张量形式的第二角

定义
\[
        \mathcal F=Rf\oplus(\mathcal X\otimes_{E_R}\mathcal Y),\qquad
        \mathcal B=\begin{pmatrix}E_R&\mathcal Y\\
                              \mathcal X&\mathcal F\end{pmatrix}.
\]
$f$ 为第二角单位，混合乘积为 $y\cdot x=y(x)$ 和 $x\cdot y=x\otimes y$，后者在 $\mathcal X$ 上按复合 $xy$ 作用，在 $\mathcal Y$ 上按预复合作用，第二角的乘法为
\[
                  (x\otimes y)(x'\otimes y')
                             =x y(x')\otimes y' .
\]
结合律直接由平衡张量积得出。张量项的 $R$-对偶为 $\mathcal H$，故它也自由，因为 $R$ 是 Frobenius 环，有限模的 $R$-双对偶为自身。特殊纤维上的 $X\otimes_E Y\to\operatorname{rad} F$ 满，且两边维数同为 $Lq^2$。后一等式用 $\dim\operatorname{End}_E X=Lq^2$，它来自稳定砖性和 $\operatorname{rad} F$ 在 $X$ 上的作用核是一维单底。因此 $\mathcal B$ 约化为 $B$。在第一角延拓原对称化迹 $\lambda_E$，在第二角取原来的 $f$ 值并令
\[
                \lambda_{\mathcal F}(x\otimes y)=\lambda_E(y(x)).
\]
这给出对称化迹 $\lambda_{\mathcal B}$，因交换取迹由公式可验，完美性只须检查约化。

作用 $\mathcal F\to\mathcal H$ 满，核自由秩一。每个 $a\in E_R$ 的乘法都由第二角某个 $b$ 实现，此时 $(a,b)$ 属于全中心。确实，在 $\mathcal Y$ 上有 $yb=ay$，而 $(b x)\otimes y=x\otimes(ay)$。故
\[
                  Z(\mathcal B)\longrightarrow E_R
\]
满，核为上述秩一模，中心自由且约化为全中心。这里未称整个张量项的作用像为直和项，也未使用 $y(x)\in J_R$。

## 3. 稳定中心的计算

对有限自由对称 $R$-代数 $D$，记 $H(D)$ 为 $Z(D)$ 中作为正则双模自同态经相对包络代数投射模分解的部分。取对称化迹 $\lambda$ 的对偶基 $b_i,b_i^*$，有
\[
         H(D)=\operatorname{im}h_D,\quad h_D(c)=\sum_i b_i c b_i^*,
         \qquad
             \lambda(a h_D(c))=\operatorname{Tr}_R(L_a R_c\mid D).
                                                                         \tag{4}
\]
确实，$D\otimes_R D\cong\operatorname{End}_R D$，$x\otimes y$ 对应 $v\mapsto x\lambda(yv)$。故一个双模映射 $D\to D\otimes_R D$ 在 $1$ 的值对应于与全部左乘交换的算子，即某个右乘。于是该值为 $\sum b_i u\otimes b_i^*$。再接 $x\otimes y\mapsto x v y$ 给出 $h_D(uv)$。迹式由对偶基直接得出。

断言通过第一角有
\[
                Z(\mathcal B)/H(\mathcal B)\cong (E/I)_R .           \tag{5}
\]
对 $a\in J_R$，把它视为只在第一角有分量的元素。任取 $c\in\mathcal B$，$L_aR_c$ 的迹只须在 $E_R,\mathcal Y$ 两块计算。第一块上由 $\alpha(a)=0$ 得零。第二块用 $\mathcal X$ 的对偶，改为在 $\mathcal X$ 上对右乘 $a$ 和左乘 $fcf$ 的复合取迹。$fcf$ 的标量部分用 (2) 得零，张量部分用
\[
                     \operatorname{Tr}_R(x y R_a)
                                =L\,\alpha(y(x)a)=0 .
\]
由 (4)，$e H(\mathcal B)$ 在第一角与 $J_R$ 正交，故在 $I_R$ 中。反过来，中心到 $(E/I)_R$ 的核为秩二自由直和项。模 $\epsilon$ 后，$h_{\mathcal B}(e),h_{\mathcal B}(f)$ 对 $e,f$ 的迹配对矩阵是 $C_B$，行列式 $L$ 非零。故两者已张满该核，证得 (5)。

按开轨道定理 §2 提升对端为 $\mathcal A$，取等价双模提升 $\mathcal N$ 和 $\mathcal M=D_R\mathcal N$。所用的子代数提升仅要求 $\mathcal B$ 对称、在 $R$ 上自由并有这两个幂等元。它不需要 $\mathcal B$ 的单模预先能提升。与前篇 §3 相同，$Z(\mathcal B)$ 满足约化到全中心，故 $\mathcal A$ 交换。由两侧张量的投射误差分解和 (5)，有
\[
              \mathcal A/H(\mathcal A)\cong Z(\mathcal B)/H(\mathcal B)
                                           \cong (E/I)_R .            \tag{6}
\]
这个对应使 $\mathcal N$ 上两个中心作用之差经相对投射双模分解。模 $\epsilon$ 后右侧为原稳定中心，且 $H(\mathcal A)$ 约化到 $\operatorname{soc}A$，后一句也由 (4) 在特殊纤维上计算得到。

## 4. 提升第一点的单模并检测底

用 $S_e$ 记 $B$ 的第一点普通单模，取 $U=S_e\otimes_B N$。由 (6)，$U$ 有一个常值提升 $\mathcal U$，即经 $(E/I)_R$ 作用。这里用 $U$ 无投射项，故被 $\operatorname{soc}A$ 消去，并按 (6) 的约化选择所需的 $E/I$ 结构。

$\mathcal U\otimes_{\mathcal A}\mathcal M$ 的特殊纤维为 $S_e$ 加投射右 $B$-模。把投射项提升为对应的 $e_i\mathcal B$ 的直和，将其特殊纤维的嵌入提升。模 $\epsilon$ 为单射，因而有 $R$-自由余核。用 $\mathcal B$ 的相对内射性也可将该嵌入劈开。得到一个秩一右 $\mathcal B$-模 $\mathcal S$，约化为 $S_e$。于是 $\mathcal S e=\mathcal S,\ \mathcal S f=0$。此时只知 $J$ 在其上按某些 $\epsilon$ 的倍数作用。

因为 $\operatorname{Ext}^1_A(U,U)=0$，有 $\mathcal S\otimes_{\mathcal B}\mathcal N\cong\mathcal U$。两者是同一个 $\mathcal A$ 上同一特殊模的 $R$-自由提升，证明见前篇 §4。

取任意 $a\in J$，选中心元 $z\in Z(\mathcal B)$ 满足 $e z=a$。设 $\tilde a\in\mathcal A$ 对应于它的稳定中心类。则 $\tilde a$ 在 $\mathcal U$ 上的迹为零，因为按 (6) 是 $a\bmod I$ 的常值作用。而 $z$ 在 $\mathcal S$ 上是某个标量 $c_a\in R$。在 $\mathcal S\otimes_{\mathcal B}\mathcal N\cong\mathcal U$ 上，这两种作用之差经自由 $\mathcal A$-模分解。这里用 $\mathcal S$ 的 $R$-自由性，所以与相对投射双模张量后是投射模。

任何经自由模分解的 $\mathcal U$ 自态射的普通 $R$-迹为零。对其中一项 $x y$，$x\in\mathcal U,\ y:\mathcal U\to\mathcal A$，有
\[
        \operatorname{Tr}_R(x y)=\operatorname{Tr}_R(L_{y(x)}\mid\mathcal A)
                            =\lambda_{\mathcal A}(y(x) h_{\mathcal A}(1))=0 .
\]
最后用 (4) 和 $H(\mathcal A)\mathcal U=0$。因此 $c_a\dim_k U=0$，特征零给出 $c_a=0$。

这证明了 $J_R$ 在 $\mathcal S$ 上作用为零。第一角在此秩一模上的作用于是恰为 $\alpha$。但 $y\cdot x$ 经过第二点，在 $\mathcal S$ 上为零。故
\[
                     \alpha(y(x))=0\quad
                  (x\in\mathcal X,\ y\in\mathcal Y).
\]
于是对 $i\in I_R$，$y(xi)=0$ 对全部 $y$ 成立，靠 $\mathcal Y\cong D_R\mathcal X$ 得 $xi=0$。现可用前篇的去底代数刚性，证得 (1)。

**复核要点。** §1 在特殊纤维使用零伦的秩和复合消失，对变形本身只模掉 $J_R$，保留一阶矩阵 $\epsilon G$。§2 用平衡张量积保留整个第二角。§3 由项目的实际双模和迹计算稳定中心。§4 先从特殊的 $U$ 构造 $\mathcal S$，再证明 $\mathcal S$ 在第一角的作用为原增广。只有这之后才对 $\mathcal X$ 使用 $I_R\mathcal X=0$。

**范围。** 仍没有在一般交换局部 Frobenius 代数上排除刚性非投射模。这里的结论依赖给定的实际 Morita 型稳定等价和 Cartan 矩阵，不能仅凭 $X$ 的长度整除性来引用。
