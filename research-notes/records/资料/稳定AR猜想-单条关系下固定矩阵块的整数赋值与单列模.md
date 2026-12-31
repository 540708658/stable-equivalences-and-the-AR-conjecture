# 单条关系下固定矩阵块的整数赋值与单列模

2026 年 12 月 26 日。接[两条正则关系篇](稳定AR猜想-两条正则关系的中心形变与稳定等价计数.md)及[一般投影篇](稳定AR猜想-嵌入形变的一般投影与各分支上的换位.md)。以下“单列”指子模全序的 uniserial 模。先单独给出离散赋值环上的计算。本篇为了便于把矩阵作用在列向量上，在这一计算中使用左模。

## 1. 离散赋值环上的假设

设 \(O=k[[t]]\)，\(K=k((t))\)，\(k\) 为代数闭域，\(L\) 是有限自由 Frobenius \(O\)-代数，\(B=L/tL\) 基本，\(e_i\) 是从 \(B\) 提升的一组完全本原正交幂等元。设 \(L_K\) 有一个分裂矩阵块
\[
            F=\varepsilon L_K=\operatorname{End}_K(V),
             \qquad v_i=\dim_K e_i V,\quad r=\sum_i v_i .
\]
记其投影为 \(\rho\)，\(C=\rho(L)\)，\(I=L\cap F\)，视 \(I\) 为 \(C\) 内的双边理想。写 \(\tau\) 为 \(L\) 的 Nakayama 自同构以及它在 \(B\) 的顶点置换，即 \(\lambda(xy)=\lambda(y\tau(x))\)。假设

* \(\varepsilon\notin L\)。
* 有 \(z\in Z^{\rm pr}(L)\) 在 \(F\) 上的标量恰有赋值一。投射中心相对于 \(O\) 取。
* \(B\) 无半单块，且从几何一般纤维到闭纤维的分解矩阵 \(d_L\) 在整数上满射。其行由 \(e_i\) 标号，列由几何一般单模 \(X\) 标号，条目为 \(\dim e_i X\)。

则 \(V\) 有一个 \(L\)-稳定的 \(O\)-格 \(P\)，使 \(P/tP\) 为单列模，且非零的 \(v_i\) 均为一。其全部组成因子均由 Nakayama 置换固定。可使任一个出现的因子位于顶。对这样的格有
\[
       \operatorname{End}_B(P/tP)=k,\qquad
       \underline{\operatorname{End}}_L(P)=k,\qquad
                         \operatorname{Ext}^1_L(P,P)=0 .             \tag{1}
\]
格的稳定映射模去经 \(L\)-投射格分解的映射。这个 \(P\) 还与其 Nakayama 扭转同构。

## 2. 行列式赋值

在 \(F\) 上写 \(\lambda(X)=\operatorname{Tr}(W X)\)，则 \(W\) 可逆，\(\tau\) 限制为 \(\operatorname{Ad}(W)\)。记 \(a=W^{-1}\)。\(a\) 规范化 \(C\)。因 \(\lambda\) 在 \(L\) 上完美，
\[
        I=\{Y\in F:\operatorname{Tr}(W Y C)\subseteq O\}.             \tag{2}
\]
取任一 \(L\)-稳定满格 \(P_0\subset V\)，例如用 \(C\) 生成一组基，令 \(M=\operatorname{End}_O(P_0)\)。则
\[
                        aM\subseteq I\subseteq C\subseteq M .
\]
特别 \(a\in M\)。不能仅由 \(a\) 在 \(M\) 中有单位条目推出它是单位。

投射中心在该块上的标量均形如 \(\operatorname{Tr}(b a)\)，\(b\in C\)。为此把经投射双模的分解提升到乘法 \(L\otimes_O L\to L\)，可将中心元写成一个外侧中心化张量的乘积。对偶基 \(p_i,q_i\) 满足 \(x=\sum_i p_i\lambda(q_i x)\)。用 \(\sum x_j\otimes y_j\mapsto (v\mapsto\sum x_j\lambda(y_jv))\) 将此类张量写成左 \(L\)-线性自映射，即右乘一个元素。因此张量形如 \(\sum_i p_i b'\otimes q_i\)，\(b'\in L\)。在 \(F\) 上取对偶基 \(E_{ij},a E_{ji}\)，得到所述标量，\(b=\rho(b')\)。

置 \(\delta=\operatorname{val}(\det a)/r\)。任意 \(q\in\mathbb Z\) 时，\(a^q\) 在 \(P_0\) 上的初等因子指数的最大值与最小值之差有统一上界。事实上 \(t^dM\subseteq C\) 对某个固定 \(d\) 成立，故
\[
                         a^q(t^d M)a^{-q}\subseteq M .
\]
左右用整可逆矩阵化为对角形，再取矩阵单位，得差至多 \(d\)。故各指数均在 \(q\delta\pm d\) 内。

若 \(\delta=0\)，由 \(a\in M\) 得 \(aM=M\)，与 \(\varepsilon\notin L\) 矛盾。若 \(\delta>1\)，则对每个 \(b\in C\)，\((t^{-1}ba)^q\) 在 \(q\to+\infty\) 时趋零，因为它属于 \(t^{-q}C a^q\)。其特征值的赋值均为正，故 \(\operatorname{Tr}(ba)\) 赋值严格大于一，仍矛盾。由此 \(0<\delta\le1\)。

下面从第三条假设得到 \(I\subseteq J(L)\)。否则 \(I\) 中含有某个 \(e_i\)。具体地，若 \(I\) 在半单商的第 \(i\) 个分量非零，将某个这样的元素以 \(e_i\) 两面相乘便在局部角中可逆。于是 \(d_L\) 的第 \(i\) 行仅在 \(F\) 的一列可能非零。整满性迫使 \(v_i=1\)，并且这样的行只能有一行。Nakayama 自同构固定中心幂等元，故该顶点固定。而 \(e_i L e_i\) 在 \(O\) 上秩一，故 \(e_i B e_i\) 一维。一个 Nakayama 固定的非单本原投射模的顶和底同构，故此角维数至少为二，矛盾。

因此 \(\operatorname{Tr}(I)\subseteq tO\)，因 \(I\) 在 \(P_0/tP_0\) 上作用于根基。由 (2) 归纳有
\[
                          t^{1-q}a^q\in I\quad(q\ge1).
\]
首步已证。若 \(Y=t^{1-q}a^q\in I\)，则 \(\operatorname{Tr}(YC)\subseteq tO\)，用 (2) 得 \(t^{-1}aY\in I\)。所以 \(a^q\) 的各初等因子指数至少为 \(q-1\)，令 \(q\to\infty\) 得 \(\delta\ge1\)。合起来
\[
                               \delta=1 .                              \tag{3}
\]

令 \(T=t^{-1}a\)。所有 \(T^qP_0\) 都包含于 \(t^{-d}P_0\)，故 \(P=\sum_{q\in\mathbb Z}T^qP_0\) 是满格，被 \(C\) 保持，且 \(TP=P\)。在该格上 \(T\) 实现逆 Nakayama 扭转，故格的同构类为 Nakayama 扭转所固定。

## 3. 约化矩阵的正交补

改用 \(M=\operatorname{End}_O(P)\)，此时 \(T\in M^\times\)。由 (2)，有
\[
               t M\subseteq I\subseteq C\subseteq M .
\]
将 \(U=P/tP\)，\(C_0=C/t M\subseteq \operatorname{End}_k(U)\)。以下的横线均为模 \(t\)。仍由 (2) 得
\[
 C_0^\perp=\{X:\operatorname{Tr}(\bar T^{-1}X C_0)=0\}
                         = I/t M\subseteq C_0.                        \tag{4}
\]
按 \(U\) 作为 \(C_0\)-模的根基滤过选基，约定所保持的矩阵为上分块三角。其全体记为 \(\mathfrak p\)，严格上分块记为 \(\mathfrak n\)。由于 \(T\) 规范化 \(C\)，\(\bar T\) 及其逆均保持这一滤过。因此 \(\mathfrak n\subseteq C_0^\perp\subseteq C_0\)。且 \(\mathfrak n=J(C_0)\)，因其为幂零理想，反过来 \(J(C_0)\) 必严格降低此滤过。

由 \(I\subseteq J(L)\)，(4) 还给出 \(C_0^\perp\subseteq J(C_0)=\mathfrak n\)。故 \(C_0^\perp=\mathfrak n\)。在全部矩阵上的配对非退化，维数比较得 \(C_0=\mathfrak p\)。但 \(C_0\) 是基本代数 \(B\) 的商，所以 \(\mathfrak p\) 的每个对角块只能有一维。不同对角位置给出不同单模。于是 \(C_0\) 是全部上三角矩阵，\(U\) 为单列模，\(v_i=\dim e_i U\) 不是零就是一。因 \(\bar T\) 保持每一根基层，出现的各标号均由 Nakayama 置换固定。

这还确定了 \(C\) 和 \(I\) 本身。用 \(P\) 的基提升上述基，便有
\[
 C=\{(c_{ij})\in M_r(O):c_{ij}\in tO\ (i>j)\},\qquad
 I=J(C)=\{c\in C:c_{ii}\in tO\}.
                                                                    \tag{5}
\]
两式均由模 \(t M\) 的像确定，第二式中的理想取商后半单且其 \(r\) 次幂落入 \(t M\)，故为根基。对 \(0\le l<r\)，将 \(P\) 最后 \(l\) 个基向量乘以 \(t\)，其余保持，得到仍被 \(C\) 保持的格。把这最后 \(l\) 个基向量移到最前面，即又有 (5)，对角标号按循环移动。这说明每个出现的因子均可取作顶。此时 \(T,T^{-1}\in C\) 也保持新格。

## 4. 格的端环

\(P/tP\) 的端环是全部上三角矩阵的中心化子，即 \(k\)。其任一顶点的投射盖都不是这个单列模，因为对应单模由 Nakayama 固定，投射盖含有至少两次该单模。故 \(P/tP\) 非投射。\(P\) 的端环在 \(K\) 上是标量，保持一个满格的标量恰为 \(O\)。作用在 \(P\) 上的 \(z\) 是 \(t\) 乘一个单位，且经投射格分解。确实可将定义中的双模分解与 \(P\) 张量，\(P\) 在 \(O\) 上自由。因 \(P\) 非投射，稳定端环为 \(k\)。再对
\[
                         0\longrightarrow P\xrightarrow{t}P
                              \longrightarrow P/tP\longrightarrow0
\]
作 \(\operatorname{Hom}_L(P,-)\)。到 \(\operatorname{End}_B(P/tP)=k\) 的约化满，故 \(t\) 在 \(\operatorname{Ext}^1_L(P,P)\) 上单射。但此群在 \(O\) 上有限生成，并且到 \(K\) 上为零，故原来就为零。这证明了 (1)。

## 5. 分解矩阵满射在这里的作用

第三条假设只在排除 \(I\) 中的本原幂等元时用到。若改成 \(I\subseteq J(L)\)，其余证明照用。另一种仅证明 (3) 的办法是，设有 \(\tau\) 不变的整数向量 \(w\) 满足 \(w^{\mathsf t}v=1\)。将 \(\tau\) 复合内自同构使它实际置换选定的 \(e_i\)。若 \(\tau'=\operatorname{Ad}(u)\tau\)，改用 \(\lambda'(x)=\lambda(xu)\)，此时 \(W\) 改为 \(\rho(u)W\)，\(\delta\) 不变。对顶点的每条轨道 \(J\)，\(a\) 与 \(e_J=\sum_{i\in J}e_i\) 交换。其在 \(e_J V\) 上的行列式赋值恰为 \(\delta\sum_{i\in J}v_i\)。事实上初等因子指数的统一界也限制到这个直和项，可取 \(q\) 次幂的行列式再除以 \(q\)。故这些数均为整数，用 \(w\) 线性组合得 \(\delta\in\mathbb Z\)，由 §2 前半得 (3)。但只用这个整数性时，(4) 中并没有自动给出 \(C_0^\perp\subseteq J(C_0)\)。

## 6. 闭纤维上的理想

记 \(L'=(1-\varepsilon)L\)，\(I'=\ker(L\to C)\)，视为 \(L'\) 中的理想。两个商 \(C/I\) 和 \(L'/I'\) 都与 \(L/(I\oplus I')\) 同构，故
\[
                        L=C\times_{k^r} L'.                            \tag{6}
\]
这是普通环的纤维积，因为两个分量的提升相差 \(I+I'\) 时可改成同一个提升。由 (5)，\(t\varepsilon\in I\)。两个理想 \(I,I'\) 是饱和的，故 \(I/tI,I'/tI'\) 均嵌入 \(B\)。记其像分别为 \(U,U'\)。它们的积双向为零。又有
\[
 \begin{split}
     B/U'&\cong C/t C,\qquad U\cong J(C)/tJ(C),\\
     U\cap U'&\cong t C/tJ(C)\cong k^r,\qquad
           J(B)=U+(U'\cap J(B)).
 \end{split}                                                         \tag{7}
\]
最后一式因为 \(J(B)\) 映到 \(C/t C\) 的根基，而这个根基已由 \(U\) 映满。交的像是 \(U\to C/t C\) 的核，故得中间的式子。此交被 \(J(B)\) 左右消去，正是标号出现的各顶点的 socle 之和，每处一维。这里利用 \(B\) 为基本 Frobenius 代数。

相对于 (5) 的有序基，可以再使 \(e_i\) 在 \(C\) 上投到相应对角矩阵单位或零。事实上它们已在 \(C/J(C)\) 上如此，模根基相同的两组正交幂等元可在 \(C\) 内共轭。用普通矩阵乘法，\(U\) 是一个有向 \(r\) 圈上所有长度从一至 \(r\) 的路径所张成的无单位代数。取生成元
\[
            E_{12},E_{23},\ldots,E_{r-1,r},tE_{r1}
\]
在 \(J(C)/tJ(C)\) 中的像，绕一周从第 \(j\) 点开始得 \(tE_{jj}\)，再乘任何生成元皆为零。这些路径给出 \(r^2\) 个基向量。若 \(r\ge2\)，各生成元在 \(J(B)/J(B)^2\) 中独立，因投到 \(C/t C\) 后仍如此。所有其余根基生成元可选在 \(U'\) 内，故与这些箭的乘积双向为零。特别，若不同固定矩阵块都满足 §1 的条件，所得各理想亦双向零积，因为来自互斥的一般块。

若 \(r=1\)，\(U=k\,\overline{t\varepsilon}\) 只给出一个 socle，不能无条件说有一条额外环箭。这个边界在使用 (7) 时须单列。
