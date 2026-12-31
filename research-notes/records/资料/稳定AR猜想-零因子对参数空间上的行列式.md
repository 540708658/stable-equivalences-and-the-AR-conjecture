# 零因子对参数空间上的行列式

2026 年 12 月 13 日。以下 \(k\) 代数闭，特征任意，\(r\ge5\)。设 \(A\) 是标准分次交换局部自入射代数，Hilbert 函数为 \((1,r,r,1)\)，一次元空间为 \(V\)，乘法取一般对称三线性型 \(T_A\)。一般性只需本文及[二周期稳定 Hom 记录 §7](稳定AR猜想-二周期稳定Hom的两个直和项.md) 的开条件。考虑假设有 \(b>1\) 个标号的完整 SMS。对其中任一标号，在[一次零因子对记录 (5)](稳定AR猜想-一次零因子对与共同合冲的选择.md) 所取的次数上工作，取无投射项代表 \(M\)。

## 1. 射影参数空间中要去掉的两个除子

记 \(\mu_x:V\to V^*\) 为 \(T_A(x,-,-)\)，令
\[
 \mathcal X=\{([x],[y])\in\mathbb P(V)\times\mathbb P(V):
                                     T_A(x,y,-)=0\}.
\]
注意本文的 \(\mathcal X\) 包括高余秩的点。由二周期稳定 Hom 记录 §7，它是维数 \(r-2\) 的光滑不可约完全交，没有 \(x,y\) 共线的点。以 \(H_1,H_2\) 记两个超平面类在其上的限制。置
\[
        D_x=\{\operatorname{corank}\mu_x\ge2\},\qquad
        D_y=\{\operatorname{corank}\mu_y\ge2\}.
\]
则 \(D_x,D_y\) 是两个不同的不可约除子，按约化结构计，其类为
\[
       [D_x]=(r-1)H_1-2H_2,\qquad [D_y]=-2H_1+(r-1)H_2.              \tag{1}
\]

**证明。** 在 \(\mathcal X\) 上，将平凡丛 \(V\) 除以第二坐标的直线得到秩 \(r-1\) 的丛 \(Q\)。由于 \(\mu_x\) 对称且消去 \(y\)，它给出 \(Q\to Q^*(1,0)\)。其行列式是 \(\mathcal O(r-1,-2)\) 的一个截面，且在某点非零。两种超平面类在有理数上数值独立。事实上，分别乘以 \(H_1^{r-3},H_2^{r-3}\) 再取次数给出的矩阵，对角元为 \(r\)，非对角元为 \(\binom r2\)，这是在环境空间乘以 \((H_1+H_2)^r\) 得到的。矩阵非奇异。因此上述截面必有零点。先把它的零概形记为 \(D\)。

对固定 \(x\)，从对称三线性型到 \(\mu_x\) 的线性映射满射，取 \(x\) 为第一个基向量即可。余秩恰为 \(m\) 的对称矩阵集余维为 \(m(m+1)/2\)，可先选择核，再选商上的非退化对称型。这对特征二也成立。因此对一般 \(T_A\)，\(\mathcal X\) 上相应部分的维数至多
\[
        r-1-\frac{m(m+1)}2+(m-1)=r-2-\frac{m(m-1)}2.
\]
这里最后加的是选择 \([y]\) 的维数。有限个 \(m\) 的上界可同时取得。余秩至少三的部分在 \(D\) 中余维至少二。

在余秩恰为二处，写 \(L=\ker\mu_x=\langle y,z\rangle\)。对一般 \(T_A\)，所有这样的 \(L\) 上都满足
\[
          T_A(y,y,-),\quad T_A(y,z,-),\quad T_A(z,z,-)
                                      \quad\text{线性无关}.            \tag{2}
\]
事实上 \(x\notin L\)。固定 \(([x],L)\) 时，\(T_A(x,L,V)=0\) 是 \(2r-1\) 个独立条件。在 \(V/kx\) 的一个补空间模型上其余三线性型可任取。给定 \(0\ne q\in\operatorname{Sym}^2 L\)，要求它与余下每个向量的乘积被三线性型消去，给出 \(r-1\) 个独立条件。理由是对称代数内乘以 \(q\) 为单射。让 \([q]\) 变动至多补回二维，而 \(([x],L)\) 的参数维数为 \(r-1+2(r-2)=3r-5\)。总维数比三线性型全空间至多多出
\[
                  (3r-5)-(2r-1)-(r-1)+2=-1.
\]
故得 (2)。

在 \(\mathcal X\) 的切空间中，允许的一次变化 \(\dot x\) 恰满足
\(T_A(\dot x,y,y)=T_A(\dot x,y,z)=0\)，因为要解出
\(\mu_x\dot y=-\mu_{\dot x}y\)。上述行列式在余秩二处的微分，差一个非零因子即为 \(T_A(\dot x,z,z)\)。可取 \(z\) 的像为商空间中一维核的基，换动代表引入的项都被 \(\mu_x z=0\) 消去。(2) 表明此微分非零，故 \(D\) 在这部分光滑。

最后证明 \(D\) 连通。用 \(\mathcal X\) 的 Koszul 分辨率计算
\(H^1(\mathcal X,\mathcal O(1-r,2))\)。环境空间中第 \(-j\) 项由 \(\mathcal O(1-r-j,2-j)\) 构成。只有 \(j=1,2\) 才可能有上同调，且其总次数分别是 \(r-2,r-3\)，均至少二。故所求一次上同调为零。由除子正合列得 \(H^0(D,\mathcal O_D)=k\)。一个光滑簇中的有效 Cartier 除子没有嵌入分支，且此处每个分支一般点光滑，所以 \(D\) 约化。若有两个分支相交，交集在 \(D\) 中至多余维一，这与非光滑部分的余维矛盾。连通性遂给出不可约性。对 \(D_y\) 同理，(1) 以及 \(H_1,H_2\) 的数值独立性说明两个除子确实不同。

因此，若在去掉 \(D_x,D_y\) 和有限多个点的开集上 \(\mathcal O(a,b)\) 平凡，则
\[
 (a,b)\in\mathbb Z(r-1,-2)+\mathbb Z(-2,r-1).                          \tag{3}
\]
只要把平凡化看成有理截面，其除子只能支撑在这两个除子上，再用数值独立性即可。不需要求出整个 Picard 群。将格子条件展开，等价于
\[
        m=\frac{a-b}{r+1}\in\mathbb Z,\qquad
                             b+2m\equiv0\pmod{r-3}.                    \tag{4}
\]

## 2. 两个秩的检验

在所取次数设 \(T=\operatorname{top} M,\ L=J M/\operatorname{soc}M,\ S=\operatorname{soc}M\)，维数为 \(t,\ell,s\)。如一次零因子对记录 §4，\(H_x:S\to T\) 为乘 \(x\) 的零伦在该处的常数矩阵。它对 \(x\) 线性，所有 \(x\ne0\) 时秩为同一正整数 \(p\)。在 \(\mathbb P(V)\) 上定义
\[
  \mathcal I=\operatorname{im}\big(S\otimes\mathcal O(-1)
                 \xrightarrow{H_x} T\otimes\mathcal O\big),\qquad
          \det\mathcal I=\mathcal O(-q).
\]
这是秩 \(p\) 的丛，\(0\le q\le p\)，因为它是平凡丛的子丛，而 \(\mathcal I(1)\) 由全局截面生成。下文仍用 \(\mathcal I\) 表示按 \(x\) 拉回的丛。置
\[
                h_+=\ell-(r+1)p,\qquad h_-=(r+1)p-t-s .
\]
在本次合冲的记号下，这是二周期稳定 Hom 两项的维数。按一次零因子对记录 §§3–4 及二周期稳定 Hom 记录 §3，均非负，其和为 \(\ell-t-s\)。

有如下必要条件。
\[
 \boxed{\begin{aligned}
     h_+=0&\ \Longrightarrow\quad p-2q\equiv0\pmod{r-3},\\
     h_-=0&\ \Longrightarrow\quad 3p-s-2q\equiv0\pmod{r-3}.
 \end{aligned}}                                                       \tag{5}
\]
特别地，若一般 \(X=A/xA\) 到该成员的稳定 Hom 为零，则
\[
                       s\equiv t\equiv 2p\pmod{r-3}.                 \tag{6}
\]
这里在 \(\mathcal X\setminus(D_x\cup D_y)\) 上取一般点。

**证明。** 再去掉一次零因子对记录 §2 的有限例外点。在所得开集上，记 \(a:V\otimes T\to L\) 与 \(b_y:L\to S\) 为相邻层的乘法。由该记录 §4 及二周期稳定 Hom 记录 (6)，
\[
 \begin{gathered}
       A_0: V\otimes\mathcal I\longrightarrow L\otimes\mathcal O
                 \quad\text{单射},\\
       \pi:L\otimes\mathcal O\longrightarrow V^*\otimes\mathcal I(1,0)
                 \quad\text{满射}.
 \end{gathered}
\]
第一支是 \(a\) 的限制，第二支是 \(L\subseteq V^*\otimes S\) 后施 \(1\otimes H_x\)。复合为 \(\mu_x\) 张量 \(\mathcal I\)，因为 \((1\otimes H_x)D H_x=x\otimes H_x\)，其中 \(D\) 是完全分辨率在这一步的一次微分。故 \(\ker\pi\) 包含 \(\mathcal I(0,-1)\) 在 \(A_0\) 下的像。若 \(h_+=0\)，两者秩都是 \(p\)，且逐纤维相等，得到短正合列
\[
  0\to\mathcal I(0,-1)\longrightarrow L\otimes\mathcal O
       \longrightarrow V^*\otimes\mathcal I(1,0)\to0.
\]
行列式给出 \(\mathcal O((r+1)q-rp,p)\) 在此开集上平凡。代入 (4)，此时 \(m=q-p\)，得到第一式。

若 \(h_-=0\)，令 \(\mathcal K=\ker(S\otimes\mathcal O\to\mathcal I(1,0))\)。有短正合列
\[
   0\to T\otimes\mathcal O(-1,0)\xrightarrow{(1\otimes H_x)D}
      V\otimes\mathcal I\xrightarrow{b_y a} \mathcal K(0,1)\to0.
\]
第一支与 \(A_0\) 复合就是 \(a_x\)，故单射。第二支的像在指定核中，因为 \(T_A(x,y,-)=0\)，且秩为 \(s-p\)，见一次零因子对记录 (14) 前的计算。两支复合为零。以 \(h_-=0\) 比较维数即得正合。行列式给出 \(\mathcal O(p-(r+1)q+t,p-s)\) 平凡。此时 \(m=p-q\)，得到第二式。合并两式及 \(t+s=(r+1)p\) 得 (6)。

\(q\) 可以沿合冲递推。写 \(\mathcal I_n\) 为各次的相应像丛。由于顶上的零伦平方为零且有收缩算子，存在短正合列
\[
     0\to\mathcal I_n(-1)\to T_n\otimes\mathcal O(-1)
                              \to\mathcal I_{n+1}\to0.
\]
所以 \(q_{n+1}=p_{n+1}-q_n\)。又由 \(\mathcal I_n\) 的构造，若 \(M\) 分次，\(H_x\) 可取齐次，上述两个短正合列可按一次零因子对记录的层次逐内次数分别计算。具体地，依[一次微分配对记录 §3](稳定AR猜想-一次微分上的矩阵配对.md) 把 \(T_a,L_a,S_a\) 的实际次数取为 \(a,a+1,a+2\)，则每个非空块都满足 \(h_{+,a},h_{-,a}\ge0\) 及 (5) 的相应蕴含式。这里按块应用的是各映射本来就分块以及逐纤维的单满性，不假定单个块也是 SMS 成员。

## 3. 余维二的障碍

若想把第一式加强成 \(p=2q\)，只排除 \(\mu_x\) 余秩至少二的点还不够。在第一坐标的射影空间中，被排除的这一部分余维至少三。但 \(D_y\) 也要去掉，其第一投影在一般点处 \(\mu_x\) 余秩为一，\([y]\) 唯一，故该像维数为 \(r-3\)，即余维二。上面证明 \(A_0\) 单、\(\pi\) 满时使用了 \(a_y\) 和 \(b_y\) 的秩条件。未证明它们在这第二部分上仍成立，因此不能直接在一般射影平面上忽略相应的退化而比较二阶陈类。(5) 只使用已核对的开集。
