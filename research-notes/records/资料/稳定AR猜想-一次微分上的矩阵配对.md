# 一次微分上的矩阵配对

2026 年 12 月 13 日。设 \(A=k\oplus V\oplus V^*\oplus k\sigma\) 是标准分次交换局部自入射代数，Hilbert 函数为 \((1,r,r,1)\)，\(\sigma\) 为 socle 基向量。一次与二次相乘用求值，乘法均在 \(A\) 内进行。设 \(M\) 是有多于一个成员的完整 SMS 中某成员的任意次合冲，无投射项。使用[三层模记录](稳定AR猜想-交换局部代数的三层模与投射分解.md) 及[中心元记录 §11](稳定AR猜想-中心元与合冲轨道的检测.md) 的结果。

取顶 \(T\)、中层 \(L=\mathfrak m M/\operatorname{soc}M\) 和 \(S=\operatorname{soc}M\)，各维数为 \(t,\ell,s\)。将投射盖到内射包的复合按次数写为
\[
             d:A\otimes T\longrightarrow A\otimes S,\qquad
             d=D+B+\text{三次项}.
\]
其中 \(D,B\) 的条目分别在 \(V,V^*\) 中。对三次齐次方阵的迹，用 \(\tau\) 表示取迹后读 \(\sigma\) 的系数。以下不要求 \(M\) 有分次提升。

## 1. 三个矩阵空间

取
\[
\begin{aligned}
  E&=\{(g_T,g_S):Dg_T=g_S D\},\\
  \mathcal R&=\{P:S\to T:DPD=0\},\\
  \mathcal Z&=\{Z\in V\otimes\operatorname{Hom}_k(S,T):DZ=ZD=0\}.
\end{aligned}
\]
第一、二行的未知矩阵为常数矩阵，第三行的未知矩阵为一次矩阵。注意 \(DPD=0\) 是在 \(A_2\) 内的等式。

\(E\) 正是保留相邻层间作用所得的分次模 \(G\) 的保次端环。事实上 \(L\) 可写成 \(V\otimes T\) 经 \(D\) 映到 \(V^*\otimes S\) 的像。故满足第一行等式的两个矩阵给出唯一的中层映射。反过来，对合成 \(T\xrightarrow{a_x}L\xrightarrow{b_y}S\) 施保次同态，因 \(xy\) 张成 \(V^*\)，得到第一行等式。三层模记录 §§1、6 证明了 \(\dim\mathcal R=R_{ii}\)，并且
\[
       \mathcal B(P,Q)=\tau\big(B(PDQ+QDP)\big)                       \tag{1}
\]
是 \(\mathcal R\) 上的非退化对称双线性型。这就是取 \(dPdQ\) 的三次部分的迹，二次部分为零。

还有同构
\[
 \mathcal Z\xrightarrow{\ \sim\ } (E/k1)^*,\qquad
    Z\longmapsto\big[g\longmapsto\tau\big((Bg_T-g_S B)Z\big)\big].
                                                                        \tag{2}
\]
为证 (2)，从顶到底的箭作用的改变可由任意二次矩阵 \(B'\) 给出，对 \(x\in V\) 读 \(xB'\) 的 socle 系数即可。原模的这组作用可取为 \(B\) 给出的作用。具体地，在内射包中用 \(d\) 的列提升顶，乘 \(x\) 后减去其二次部分所得的三次项恰为 \(xB\)。这里可以把 \(L\) 的原样二次向量取作根基中的代表，因为整个自由模的 socle 都属于 \(M\)。

三层模记录 (8) 中改变分裂得到的空间对应于
\[
                 D U+W D
\]
的全部取值，\(U,W\) 分别为作用在 \(T,S\) 上的一次方阵。事实上 \(T\to L\) 可沿 \(V\otimes T\to L\) 提升，\(L\to S\) 可沿 \(L\subseteq V^*\otimes S\) 延拓。用求值即得表达式，符号可吸收到矩阵内。该空间在二次与一次矩阵的迹配对下的零化子正是 \(\mathcal Z\)。由三层模记录 §5，对同一标号，所有从顶到底的自扩张均分裂，故
\[
             g\longmapsto Bg_T-g_S B\bmod\{DU+WD\}
\]
满射，核为 \(k1\)。对偶即得 (2)。

## 2. 中心乘法的限制

取 \(x\in V\)，记相应乘法零伦在该处的常数矩阵为 \(H_x:S\to T\)，可按 \(x\) 线性选择。以下简写 \(H=H_x\)。有
\[
                     DHD=xD,\qquad HDH=xH .                            \tag{3}
\]
第一式取 \(d h_x d=xd\) 的二次项，第二式由顶上的零伦平方为零及一次微分的反对易公式得到。定义
\[
 \begin{aligned}
     \alpha_x:E/k1&\longrightarrow\mathcal R,&
                 g&\longmapsto g_T H-Hg_S,\\
     \beta_x:\mathcal R&\longrightarrow\mathcal Z,&
                 P&\longmapsto PDH+HDP-xP .
 \end{aligned}                                                         \tag{4}
\]
由 (3) 及 \(Dg_T=g_SD\)，两式确实取值于相应空间，并且
\[
          \beta_x\alpha_x=0,\qquad
          \mathcal B(\alpha_xg,P)=
                       \tau\big((Bg_T-g_S B)\beta_x P\big).            \tag{5}
\]
第一式展开即得，两个中间项相消，余下 \(g_T(HDH-xH)-(HDH-xH)g_S\)。

为证第二式，先注意对 \(P\in\mathcal R\) 总有 \(\tau(B\beta_x P)=0\)。事实上 \(d h_x d=xd\) 的三次项是
\[
                 BHD+DHB+D h'_x D=x B ,
\]
其中 \(h'_x\) 是零伦的一次项。乘 \(P\) 后取迹，用 \(DPD=0\) 即得。又 \(g_TP-Pg_S\) 属于 \(\mathcal R\)，而
\[
  g_T(\beta_xP)-(\beta_xP)g_S
     =\beta_x(g_TP-Pg_S)+(\alpha_xg)DP+PD(\alpha_xg).
\]
对上式左乘 \(B\) 后取迹，即得 (5)。

于是有
\[
  \boxed{\quad
       \ker\beta_x=(\operatorname{im}\alpha_x)^\perp,\qquad
       R_{ii}\ge2\operatorname{rank}\alpha_x
                   =2\operatorname{rank}\beta_x .
       \quad}                                                         \tag{6}
\]
这里用 (1)、(2) 的非退化性及 \(\operatorname{im}\alpha_x\subseteq\ker\beta_x\)。特别地，若 \(R_{ii}\le1\)，则每一个 \(H_x\) 都与 \(E\) 的作用相容，且对全部 \(P\in\mathcal R\) 有 \(PDH_x+H_xDP=xP\)。仅有 \(E\) 很大还不能推出 (6) 的右端很大。

## 3. 按内次数分别计算

现在 \(M\) 有分次提升。按 \(T_a=T_{\mathrm{deg}\,a},\ L_a=L_{\mathrm{deg}\,(a+1)},\ S_a=S_{\mathrm{deg}\,(a+2)}\) 写，维数分别记为 \(t_a,\ell_a,s_a\)。在这些下标下 \(D\) 保持下标，\(B\) 降低一次。取齐次的 \(H_x\)，它保持下标。对 \(E,\mathcal R,\mathcal Z\) 分别以下标 \(j\) 表示矩阵将下标增加 \(j\) 的部分，系数环中条目的次数不计入此 \(j\)。分别写维数为 \(e_j,\rho_j,z_j\)。由 (1)、(2)、(5) 立即得到
\[
   \rho_j=\rho_{1-j},\qquad z_j=e_{1-j}-\mathbf1_{j=1},\qquad
   \operatorname{rank}\big(\beta_x|_{\mathcal R_j}\big)
           =\operatorname{rank}\big(\alpha_x|_{(E/k1)_{1-j}}\big).
                                                                    \tag{7}
\]
确实，(1) 和 (2) 中取迹时都恰出现一个 \(B\)，其余一次微分保持下标。因此只有两个未知矩阵的下标增量之和为一时才可有非零配对。特别地 \(R_{ii}\) 为偶数，不论底域的特征。

记 \(\mathcal R_{a,b}\) 为只从 \(S_a\) 到 \(T_b\) 的块，\(\mathcal Z_{b,a}\) 为只从 \(S_b\) 到 \(T_a\) 的块。则
\[
 \begin{aligned}
      c_{a,b}&:=r t_a s_b+s_a t_b-\ell_a s_b-t_a\ell_b
                   =\dim\mathcal R_{a,b}+\dim\mathcal Z_{b,a},\\
      \sum_a c_{a,a+j}&=\rho_j+e_{1+j}-\mathbf1_{j=-1}.               \tag{8}
 \end{aligned}
\]
第一式是三层模记录 (8) 的线性代数逐块应用。具体地，作用在 \((T_a,L_a,S_a)\) 到 \((T_b,L_b,S_b)\) 之间的那一块，核维数是 \(s_a t_b-\dim\mathcal R_{a,b}\)。这是因为严格提高三层滤过的同态均经投射模分解，去掉从顶到底的部分后，恰由 \(D_b P D_a\) 给出。其余核的对偶就是 \(\mathcal Z_{b,a}\)，见 §1。第二式由第一式和 (7) 得到。

若非空的下标从 \(a_0\) 到 \(a_1\)，令 \(w=a_1-a_0\)。则
\[
         \rho_{-w}=z_{-w}=0,\qquad
         c_{a_1,a_0}=e_{1-w}-\mathbf1_{w=1}.
\]
若 \(w=1\)，还得到
\[
   \boxed{\quad c_{a_1,a_0}=e_0-1,\qquad
   c_{a_0,a_1}=\rho_1=\rho_0,\qquad
   c_{a_0,a_0}+c_{a_1,a_1}=c_{a_0,a_1}+e_1.\quad}                     \tag{9}
\]
此时 \(e_{-1}=0\)。事实上 \(E_{-1}\) 的元素与 \(B\) 的两个乘积都为零，由 (2) 必为标量，且其下标增量非零。相同理由给出任意 \(w>0\) 时 \(e_{-w}=0\)。

这里只限制一次矩阵及其二次修正的相互关系。特别是 (9) 仍允许两个相邻的非空下标，未推出所有成员能同时取 \(w=0\)。
