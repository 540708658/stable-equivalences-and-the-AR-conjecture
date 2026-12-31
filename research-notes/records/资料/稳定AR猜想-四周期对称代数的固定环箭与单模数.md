# 四周期对称代数的固定环箭与单模数

2026 年 12 月 14 日，项目内推导。底域 \(k\) 代数闭，特征任意。取基本连通非半单代数，采用右模，路从左到右相乘。\(s(A)\) 是非投射单模同构类数，在这里也是顶点数。

## 1. 结论和范围

令 \(\mathcal C\) 包含下列代数及所有与它们导出等价的代数。

* Gabriel 箭图是 biregular、至少有三个顶点的 generalized quaternion type 代数。这里 biregular 指在每个顶点，入度和出度同时为一或同时为二。generalized quaternion type 要求 tame、对称、表示无限，且每个单模的极小周期是四。此处不要求 Cartan 矩阵非奇异。
* [Skowroński–Skowyrski, Generalized weighted surface algebras, Theorems 1–2](https://arxiv.org/pdf/2106.15218) 中的 weighted generalized triangulation 代数，采用该文的例外约定。至少三个顶点时，这由其 Theorem 2 归入上一项。包括有关文献中的 virtual mutations。

**定理。** 若 \(A,B\in\mathcal C\)，且 \(\underline{\mathrm{mod}}\,A\) 与 \(\underline{\mathrm{mod}}\,B\) 加性等价，则 \(s(A)=s(B)\)。不要求给定等价是三角等价、Morita 型或 \(k\)-线性。第 8 节还说明如何包括小箭图。

这里是双侧命题。相应的单侧判据如下。若 \(A\in\mathcal C\)，且 \(\mathcal S\) 是其有限 weak SMS，若 \(\mathcal S\) 的一次扩张箭图是 biregular 且至少有三个顶点，则 \(|\mathcal S|=s(A)\)。第 8 节列出放宽条件的情况。这里的箭数由 \(\dim_k\operatorname{Hom}(X,Y[1])\) 给出。

[项目主记录 §78](../稳定AR猜想-研究记录-2026-11-21.md) 的模二秩在三角箭图上给出 \(s(A)+h\)，其中 \(h\) 为 \(f\) 的不动箭数。以下用中心商的根基幂和 Cartan 余核的挠部单独恢复 \(h\)。不能把 \(h\) 直接换成 Gabriel 箭图的环箭总数，因为可能还有 \(g\) 的不动箭。中心商的思路可对照项目 BGA 分类稿中关于中心的计算（classification-of-BGA-under-stm-20260821.tex，包外引用）。这里要另查三角形乘法及虚箭头。

## 2. 在 Morita 型稳定等价下可用的量

令 \(R\) 为基本连通对称代数，\(J=\operatorname{rad}R,\ L=\operatorname{soc}R\)，后者是双边 socle。令
\[
       \mathcal Z_R=Z(R)/L,\qquad
       d_i(R)=\dim_k (\operatorname{rad}\mathcal Z_R)^i\quad(i\ge1),\qquad
       t(R)=|\operatorname{tors}(\operatorname{coker}_{\mathbb Z} C_R)|
\]
其中 \(C_R\) 是 Cartan 矩阵。因为 \(L\) 在每个顶点只有一条对角 socle 线且被 \(J\) 从两侧零化，故 \(L\subseteq Z(R)\)，是 Reynolds 理想。\(t(R)\) 由稳定 Grothendieck 群给出，三角稳定等价保持它。下证 \(\mathcal Z_R\) 在 Morita 型稳定等价下为不变量。证明适用于任意特征，不要求四周期性。可对照 [Zhou–Zimmermann，刊本 Proposition 1.6 和 Theorem 1.7](https://doi.org/10.1016/j.jpaa.2011.04.017)。这里不使用该文的分类或具体中心表示。

记 \(V_R=J/[R,R]\)，其中交换子取线性包，基本性保证交换子都在 \(J\) 内。\(Z(R)\) 在 \(V_R\) 上的零化子正好是 \(L\)。事实上，若 \(zJ\subseteq[R,R]\)，取对称化迹 \(\lambda\)，则 \(\lambda(zJ)=0\)，由 \(J\) 为理想及非退化性得 \(zJ=0\)。反向显然。

设 \({}_R M_D,{}_D N_R\) 给出 Morita 型稳定等价。对左乘 \(a\) 在 \(M_D\) 上取 Hattori–Stallings 迹，记所得余中心转移为 \(t_M\)。它把 \(V_R\) 映到 \(V_D\)，因为根基元诱导的顶上矩阵幂零。转移对直和相加，按张量复合，这两点可将投射模写成各本原投射模的直和，逐个对角块取迹得到。对投射双模 \(Re_i\otimes_k e_jD\)，根基元的转移为零，因为它在 \(Re_i\) 上的普通迹为零。故 \(t_M,t_N\) 在这两个子空间上互逆。

对任意 \(z\in Z(R)\)，在 \(N\otimes_R M=D\oplus Q\) 上取 \(1_N\otimes \ell_z\)，其中 \(\ell_z\) 代表左乘，\(Q\) 是投射双模。它的 \(D,D\) 块由某个 \(z'\in Z(D)\) 给出，故整个映射与右乘 \(z'\) 的差经投射双模分解。左侧再张量 \(M\)，利用 \(M\otimes_D N=R\oplus P\) 的 \(R\) 项，得到 \(M\) 上 \(\ell_z-r_{z'}\) 经投射双模分解。因为 \(M\) 在两侧投射，以上张量保持这里用到的投射双模。

对 \(a\in J\) 有 \(t_M([za])=z't_M([a])\)。确实，差项按迹的循环性可在所经投射双模上计算，成为左乘 \(a\) 后复合一个双模自同态的迹。在 \(Re_i\otimes e_jD\) 的对角块上，双模自同态为若干右乘 \(x\) 与左乘 \(y\) 的张量之和。其第一因子中 \(\ell_a r_x\) 幂零，普通迹为零，故所有贡献均为零。交换 \(M,N\) 得反向包含。于是 \(t_M\) 共轭这两个中心的作用像，给出代数同构 \(\mathcal Z_R\cong\mathcal Z_D\)。

还有两个方便的等式。写 \(C=R/L\)，则
\[
    \mathcal Z_R\cong Z(C),\qquad
    \operatorname{rad}\mathcal Z_R\ \cong\
           D_k\big(\operatorname{rad} C/[C,C]\big) .                \tag{1}
\]
第二式用 \(\lambda(zp)\) 作配对，其中 \(z,p\) 提升到 \(J\)，并对中心变量取中心提升。对于第一式，把 \(C\) 中的中心元逐个对角提升。与非环箭的交换子在非对角的 socle 角里，必为零。与环箭的交换子在一维顶点 socle 中，迹为零，故也为零。对于第二式，迹配对给出 \(Z(R)\cong D_k(R/[R,R])\)。在 \(V_R\) 上限制后核为 \(L\)，而 \(L\) 在 \(V_R\) 中的像为一维，因为中心元在所有顶点上的标量相同且对称化迹不消去 socle。该像的零化子正是中心商的根基。这就得到 (1)。

## 3. Weighted surface 代数的三个公式

使用 [Erdmann–Skowroński 的定义与基](https://arxiv.org/pdf/1902.04063) 以及[关于虚箭头的更正](https://arxiv.org/pdf/2005.05731) 和[含边界项的版本](https://arxiv.org/pdf/2006.12923)。假设 \(R\) 是非例外的 weighted surface 代数，允许边界函数，且 \(n=|Q_0|\ge3\)。用 \(Q\) 表示定义用的二正则箭图，\(f^3=1,\ g(\alpha)=\overline{f(\alpha)}\)。记 \(h=|\{\alpha:f(\alpha)=\alpha\}|\)，以 \(O\) 表示 \(g\)-轨道，\(n_O=|O|,\ L_O=m_O n_O\ge2\)。沿 \(O\) 从 \(\alpha\) 出发绕一周的路为 \(p_\alpha\)，写 \(B_\alpha=p_\alpha^{m_O}\)，去末箭得 \(A_\alpha\)。对于 \(R\) 及其边界变形，\(C=R/\operatorname{soc}R\) 相同，Cartan 矩阵相同。由 (1)，计算时可取边界函数为零。

定义四项配对及其模二秩
\[
   E(X,Y)=\sum_{j=0}^3(-1)^j
           \dim_k\underline{\operatorname{Hom}}_R(X,Y[j]),\qquad
   r_2(R)=\max_{(X_i),(Y_j)}\operatorname{rank}_{\mathbb F_2}
                    \big(E(X_i,Y_j)\bmod 2\big).
\]
这里用两列任意有限个对象。要用的数值公式是
\[
 \begin{split}
           n+h &=3+3r_2(R)/2,\\
           t(R)&=4\prod_O m_O,\\
           d_1(R)&=h+\sum_O(m_O-1),\qquad
           d_j(R)=\sum_O(m_O-j)_+\quad(j\ge2).
 \end{split}                                                       \tag{2}
\]
\((a)_+=\max(a,0)\)。下面只在
\[
                     \sum_O 1/m_O\ne |Q_1|/3                     \tag{3}
\]
时证明第三行。若两端中有一端不满足 (3)，[hybrid 记录 §§1–3](稳定AR猜想-hybrid代数与weighted-surface代数的角代数.md) 已经单侧证明计数，所以无需第三行。

前两行不需要 (3)。先说明第一行。因为四周期，\(E\) 对三角双加性。将长正合列的交错和截成 \(a\) 个周期，其边界误差一致有界，除以 \(a\) 后取极限即得。故最大秩在普通单模上达到。Serre 函子为 \(\Omega\)，结合四周期，单模上的模二矩阵正是 Gabriel 箭图的邻接矩阵加其转置。删去虚环箭或一对相反的虚箭不改变此矩阵。取矩阵 \(H\) 以 \(f\)-轨道为行、顶点为列，数每个顶点在该轨道中的出现次数。每列有两个出现，故这是一个无向连通图的无符号关联矩阵，允许环和重边。每个三角对两条不同列的贡献为出现次数的乘积模二，固定环箭没有非对角贡献。因而所求矩阵是 \(H^{\mathsf T}H\pmod2\)。设行数为 \(F\)，有 \(3F-2h=2n\)，所以 \(F\) 偶。模二像是坐标和为零的超平面，其点积的根基是一维，得到 \(r_2=F-2\)。

再看第二行。用 \(g\)-轨道代替 \(f\)-轨道得到整数关联矩阵 \(N\)。由不可分解投射模的路径基
\[
                    C_R=N^{\mathsf T}\operatorname{diag}(m_O)N .
\]
确实，两条从顶点出发的 \(g\)-路按重数走满，所得两条最长路的重复计数正好补入平凡路径。这个关联图连通，且非二部。沿任一三角的三个顶点可走一个长三的闭步，固定环箭则给环。于是 \(N\) 在整数格上的像为坐标和偶的子格。沿奇闭步交错相加得两倍顶点，沿路可得各差向量，反向由列和为二即得。其指数为二，且 \(\ker C_R=\ker N\)。取整基将这个本原核分离出来，余下非退化 Gram 矩阵的行列式为 \(2^2\prod_O m_O\)，正是整数余核的挠部阶。

## 4. Socle 商的余中心

现假设 (3)。先把写法统一为无边界项的 \(C\)。取整数箭权使 \(B_\alpha\) 全有次数 \(D\)，而每个 \(\alpha f(\alpha)f^2(\alpha)\) 的次数为同一整数 \(a<D\)。确实，由[二分图上的求和论证](稳定AR猜想-hybrid代数与weighted-surface代数的角代数.md)，只须
\[
                    D\sum_O 1/m_O=a|Q_1|/3.
\]
因 (3) 可选 \(D\) 的符号使 \(a<D\)，再同乘正公分母即可。于是在 \(C\) 中，将任何 \(\alpha f(\alpha)\) 换成 \(c_{\bar\alpha}A_{\bar\alpha}\) 都严格增加权，因为后者的末端所缺的是 \(f^2(\alpha)\)。主张
\[
   \operatorname{rad} C/[C,C]\quad\text{有基}\quad
   [p_\alpha^r]\quad(\alpha\text{ 每个 }O\text{ 取一个},\ 1\le r<m_O),
   \qquad [\beta]\quad(f(\beta)=\beta).                           \tag{4}
\]
其中交换子取线性包。非闭路在余中心中消失。闭路循环换位不变，若长度至少二且有一次 \(f\)-转向，包括首尾间的转向，就先旋转再作上面的替换。因箭头理想幂零，非零路径的权只有有限个可能，故过程必停。余下的闭路每次均按 \(g\) 续行，包括首尾，因而为某个 \(p_\alpha\) 的幂。长一的环箭必被 \(g\) 或 \(f\) 固定。每个 \(B_\alpha\) 在 \(C\) 中为零。于是 (4) 张成。

为证独立性，给出每个基向量的对偶迹。在路径代数中，一个循环词的所有循环平移上取一，其余词取零，所得线性泛函为迹，重复的平移只算一次。若指定的词是 \(p_\alpha^r\)，且 \(rn_O\le L_O-2\)，则它没有 \(f\)-转向，也不含任何 \(A_\delta\) 或 \(B_\delta\) 作为子词。因而迹消去全部定义关系和它们左右乘路径所得的元。这里和下文都用到额外的零关系含有 \(f\)-转向。若指定的词是 \(f\)-不动箭 \(\beta\)，同样成立，因为此时 \(n_\beta\ge3\)，故 \(\beta\) 不会是长一的 \(A_\delta\)。确实 \(g(\beta)=\bar\beta\)，若其轨道只有两支箭，则两支箭都是同一点处的环箭。

剩下 \(g(x)=x,\ m_x\ge2,\ r=m_x-1\) 的情形。写 \(\beta=\bar x,\ \delta=f(\beta)\)，则 \(f=(x\,\beta\,\delta)\) 在这三支箭上循环，\(g(\delta)=\beta\)，且 \(\beta,\delta\) 反向连接两个不同顶点。它们的 \(g\)-轨道长度至少为四。事实上 \(g(\beta)\ne\delta\)，若长度为三则 \(g(\beta)\) 为另一个顶点上的环箭，两顶点的所有入、出箭已用完，与 \(n\ge3\) 矛盾。现在将 \(x^{m_x-1}\) 的循环词迹加上 \(c_x\) 倍的 \(\beta\delta\) 的循环词迹。它正好消去 \(\beta\delta-c_x x^{m_x-1}\)。\(\delta\beta\) 是一条 \(g\)-路，且 \(\beta,\delta\) 都不虚，它们的 \(A\)-路长度至少为三。故其它关系及带非平凡上下文的关系也被消去。特别地，\(m_x=2\) 时 \(x\) 可以是虚环箭，这个修正不可省去。至此得到所需全部对偶迹。由 (1)、(4) 即得 \(d_1\)。

## 5. 中心商的根基幂

记 \(U=\operatorname{rad}C/[C,C],\ \mathfrak z=\operatorname{rad}Z(C)\)。\(Z(C)\) 自然作用在 \(U\) 上，(1) 中的对偶与此作用相容。先证对 \(z\in\mathfrak z\) 有
\[
 \begin{aligned}
 z[p_\alpha^r]&\in\operatorname{span}\{[p_\alpha^s]:r<s<m_O\},\\
 z[\beta]&=0\quad(f(\beta)=\beta).
 \end{aligned}                                                     \tag{5}
\]
将 \(z\) 表成正长度路径的线性组合。按第 4 节的对偶迹，第一式中可能检出的纯循环词必在同一 \(g\)-轨道，且严格变长。修正迹的附加两条长度二的路不含环箭，不能由一个正长度词乘上述基向量得到。

第二式中，若某个纯循环词的迹在 \(z\beta\) 上非零，只可能是 \(\beta\) 所在轨道 \(O\) 的 \(s\) 周，其中 \(1\le s<m_O,\ n_O\ge3\)。考察表示
\[
 C\longrightarrow M_{n_O}(k[t]/(t^{L_O-1})),\qquad
                   g^i(\beta)\longmapsto t E_{i,i+1}
\]
下标按 \(n_O\) 循环，其它箭取零，顶点取以它为起点的轨道位置的对角元之和。它保持关系，因为含 \(f\)-转向的路及各 \(A_\delta,B_\delta\) 均取零。中心元的矩阵在 \(t^b\) 的系数对 \(b\le L_O-3\) 必须与所有 \(E_{i,i+1}\) 交换，故是标量矩阵。取 \(b=sn_O-1\le L_O-3\)，此时矩阵只能支撑在非对角位置，因而为零。它记录的正是可能与 \(\beta\) 组成该循环词的那些路径的系数。于是第二式成立。

由 (5)，\(j\ge2\) 时，\(\mathfrak z^j\) 作为 \(U\) 上的泛函消去全部 \([\beta]\) 和全部满足 \(r+j-1\ge m_O\) 的 \([p_\alpha^r]\)。所以 \(d_j\le\sum_O(m_O-j)_+\)。

为证反向不等式，按第 4 节的箭权在 \(C\) 上取降滤过，\(F^bC\) 由权至少为 \(b\) 的路径张成。尽管允许负箭权，非零路径仅有有限条，故滤过有限。关联分次中 \(\alpha f(\alpha)=0,\ B_\alpha=0\)。而这两个关系定义的单项式代数 \(C_0\) 的基是顶点和所有 \(B_\alpha\) 的非空真前段，数目恰为 \(\dim C\)，由 [weighted surface 代数投射模的基，Proposition 4.13 的证明](https://arxiv.org/pdf/1902.04063) 及[更正](https://arxiv.org/pdf/2005.05731) 得出。因此 \(\operatorname{gr}C=C_0\)。

在 \(C_0\) 中，中心除单位外由以下元给出。
\[
  z_{O,r}=\sum_{\alpha\in O}p_\alpha^r\quad(1\le r<m_O),\qquad
  q_\beta=\text{从 }g(\beta)\text{ 开始、长 }L_\beta-1
                          \text{ 的 }g\text{-路}\quad(f(\beta)=\beta).
\]
的确，交换顶点后只留闭路。闭路若非整周且还能在末端沿 \(g\) 延长，与这支续箭交换时无法在另一侧得到同一路，故其系数必须为零。不能延长的非整周闭路所缺末箭是个环箭，且不被 \(g\) 固定，所以恰是上述 \(q_\beta\)。整周的各循环移位系数由与下一支箭交换而相同，因为此时整周路径与最长可留路径的长度差为 \(n_O-1\)，只有 \(n_O=1\) 时不可延长，而那时也没有要比较的不同移位。所列各元反过来都在中心。不同轨道的正次生成元乘积为零，同一轨道上按幂相乘至 \(m_O\) 截断，各 \(q_\beta\) 被整个根基零化。

有包含 \(\operatorname{gr}Z(C)\subseteq Z(\operatorname{gr}C)\)，由 (4) 和刚才的维数计算知取等。于是 \(\operatorname{gr}\mathfrak z=\operatorname{rad}Z(C_0)\)，因为左边是余维一的幂零理想。由 \((\operatorname{gr}\mathfrak z)^j\subseteq\operatorname{gr}(\mathfrak z^j)\)，得到 \(d_j\ge\sum_O(m_O-j)_+\) 对 \(j\ge2\) 成立。于是 (2) 的第三行证毕。

## 6. 两个例外族

对非奇异 higher tetrahedral algebra \(\Lambda(m,\lambda)\)，其中 \(m\ge2,\ \lambda\ne0\)，(2) 的数值公式仍成立，取 \(n=6,\ h=0\)，把重数列取成 \((m,1,1,1)\)。这里只说数值相同。其 Gabriel 箭图是四面体箭图，故 \(r_2=2\)。按 [Higher spherical algebras, Proposition 3.2](https://arxiv.org/pdf/1905.03205)，Cartan 矩阵关于型 \(\operatorname{diag}(m,1,1,1)\) 为六个向量 \(e_0+e_j,e_0-e_j\ (1\le j\le3)\) 的 Gram 矩阵。它们张成坐标和偶的子格，得 \(t=4m\)。

按 [Higher tetrahedral algebras, §4，Lemma 4.5 之后的基及 Corollary 4.6](https://arxiv.org/pdf/1706.04477)，在每个顶点 \(i\) 有长三的回路 \(X_i\)。模掉 socle 后每个顶点所对应的空间 \(e_i(\Lambda/\operatorname{soc}\Lambda)e_i\) 的基为 \(e_i,X_i,\ldots,X_i^{m-1}\)。若 \(\alpha:i\to j\) 是箭且 \(1\le r<m\)，两条路 \(X_i^r\alpha,\alpha X_j^r\) 相等且非零。事实上它们长度同为 \(3r+1\)，介于四和 \(3m-1\) 间，起点、终点相同，该文的基在这个长度和这对端点上只有一个元素，且同长度的路都有该标准形。故中心元各次的系数在相邻顶点相同，反过来这也足够。由 (1)，\(\mathcal Z_\Lambda\cong k[x]/(x^m)\)。

[Higher spherical algebras, Theorem 3](https://arxiv.org/pdf/1905.03205) 把非奇异 higher spherical algebra 导出等价到相应 higher tetrahedral algebra。因此它也满足同样的数值公式。这里用到导出等价保持单模数，而自入射代数间的导出等价给出 Morita 型稳定等价，见 [Rickard 的结论及相关说明](https://arxiv.org/pdf/1305.2576)。

## 7. 比较两端

先设两端是第 3、6 节的代数，且给定 Morita 型稳定等价。若其中一个 weighted surface 代数不满足 (3)，即 \(\sum_O 1/m_O=|Q_1|/3\)，已由分次证明计数。否则两端均有 (2)，且 \(d_j,t,r_2\) 逐项相同。令 \(u_i\) 为重数 \(i\) 的出现次数。对 \(i\ge3\)，
\[
                u_i=d_{i-1}-2d_i+d_{i+1}.
\]
再由
\[
       2^{u_2}=\frac{t}{4\prod_{i\ge3}i^{u_i}},\qquad
       h=d_1-\sum_{i\ge2}(i-1)u_i,\qquad
       n=3+3r_2/2-h
\]
先后恢复 \(u_2,h,n\)。所以单模数相同。这里 \(t\) 是整数余核挠部的阶，特征二时不能约化到基域计算这个数。

再取第 1 节中的 \(A\) 和一个有限 weak SMS \(\mathcal S\)，并先假设 \(A\) 有至少三个顶点。由[一般 tame 生成性](稳定AR猜想-tame自入射代数的有限weak-SMS.md) 它是 SMS。由[项目的实现论证 §§1–2](稳定AR猜想-自入射代数的零根基余中心归约.md) 得到基本自入射代数 \(D\) 及一个 Morita 型稳定等价，使 \(D\) 的所有单模恰好送到 \(\mathcal S\) 的各项。去掉半单块，\(D\) 连通，因为 \(A\) 的单模沿 Gabriel 箭图由一次扩张相连且生成其稳定范畴，故该三角范畴不能非平凡地分解。由 [Liu, Corollary 2.4](https://doi.org/10.1080/00927870802160560) 和 [Krause](https://ems.press/journals/cmh/articles/193)，它是对称的、tame 且表示无限。

由 [Algebras of generalized quaternion type: biregular case, Main Theorem 及 Theorem 3.1](https://arxiv.org/pdf/2603.15086) 和 [Generalized weighted surface algebras, Theorem 2](https://arxiv.org/pdf/2106.15218)，\(A\) 导出等价于第 3 或 6 节的代数。因此 \(\Omega^4\) 在其稳定对象上保持同构类。\(D\) 同样如此。任一 \(D\)-单模 \(S\) 的极小周期恰为四。若 \(\Omega^2 S\simeq S\)，则 \(\operatorname{rad}P(S)\simeq P(S)/\operatorname{soc}P(S)\)，因为两边分别为 \(\Omega S,\Omega^{-1}S\)。于是该顶点只有一支出箭，且为环箭。对称性保证每支箭都在一条有向闭路上，故连通性迫使只有这个顶点，代数为单列的，违反表示无限。

现在若 \(\mathcal S\) 的一次扩张箭图 biregular 且有至少三个顶点，它就是 \(D\) 的 Gabriel 箭图。由上述 biregular 分类，\(D\) 同样在第 3 或 6 节中。于是前面已经证明的 Morita 型结论给出 \(|\mathcal S|=s(D)=s(A)\)。

最后设 \(A,B\in\mathcal C\) 只给了加性稳定等价。可先将 \(B\) 用导出等价换成有 biregular Gabriel 箭图的代表。取 \(B\) 的非投射单模在 \(A\) 端的像作为 \(\mathcal S\)。这些像是有限 weak SMS，且一次扩张箭图与 \(B\) 的 Gabriel 箭图相同。理由是两端对称，\(\Omega\) 为 Serre 函子，其在不可分解对象上的作用仅由加性范畴决定。的确，对不可分解 \(X\)，\(\Omega X\) 是唯一的不可分解 \(Y\)，使有非零 \(X\to Y\) 被每个从 \(Y\) 出发的非截面后复合杀掉。由 Serre 对偶取消去端环根基的泛函得存在性，反向由完美配对取 \(Y\to\Omega X\) 使复合非零，故该箭分裂单，得唯一性。对不可分解的靶，稳定 Hom 的 \(k\)-维数等于其作为靶端环模的组成长度，因此加性等价保持这些维数。于是 \(\dim\operatorname{Ext}^1\) 也相同。由上一段得 \(s(B)=|\mathcal S|=s(A)\)。没有对原加性等价直接应用第 2 节。

## 8. 小箭图和范围的补充

这里 TSP4 指 tame 对称且作为双模的极小周期为四，考虑表示无限情形。以下引文使用 [Tame Symmetric Algebras of Period Four with Small Gabriel Quivers 的刊本](https://www.mdpi.com/2073-8994/18/8/1407) 和[预印本 §6](https://arxiv.org/pdf/2603.25581)。

* 局部情形直接见[局部 tame 记录](稳定AR猜想-tame局部自入射代数与三种tame型.md)。两个顶点的 TSP4 代数由上述小箭图论文 §6.2 的分类是经典 quaternion 型，Cartan 矩阵非奇异，同一记录已给出单侧计数。所用三种型的[独立计数证明](稳定AR猜想-Zhou和Zimmermann两篇论文的计数结论复核.md)只用本篇 §2 的一般不变量，不调用本节或小顶点数的结论。
* 三至五个顶点的 TSP4 代数均导出等价于 biregular 的代表。为避免从 socle 等价直接推导出等价，使用刊本 §6.3 的证明。三个顶点时本来就是 biregular。四、五个顶点的非 biregular 情形中，Propositions 7–8 的证明直接作了一次倾斜变异得到 weighted surface 代数。Proposition 9 的证明先变异到 \(Q^{(13)}\)，再用 Proposition 8。这里用的是变异产生的实际导出等价。原文在末尾反向描述代数时才涉及相差 socle 变形。
* 因此第 1 节的双侧命题中，每一端都可允许为至多五个单模的 TSP4 代数。关于 \(\mathcal S\) 的单侧判据也可改成其一次扩张箭图 biregular，或者 \(|\mathcal S|\le5\)。在第二种情况下，要用到第 7 节中构造的 \(D\) 是 TSP4。说明如下。将 \(A\) 的四周期双模分辨率左右张量上实现等价的两个双模，仍然正合且中间各项为投射 \(D\)-双模，两端都是 \(D\) 加投射双模。故 \(\Omega^4_{D^e}D\) 稳定同构于 \(D\)，由极小性及无半单块得普通同构。单模周期恰为四，故双模周期也是四。对 \(A\) 本来只有一、两个单模的情形直接用上一项的单侧计数。

还可将第 1 节的单侧判据改成实现出的 \(D\) 有一个导出等价的 biregular 代表。[模二秩不超过四的记录](稳定AR猜想-模二秩不超过四的tame四周期对称代数.md) 已用有限枚举处理了秩不超过四的情形，特别包括至多六个顶点的 TSP4 代数。本文没有证明所有 TSP4 代数都有这种代表，也没有从一端为 weighted surface 代数推出任意稳定等价伙伴具备这种代表。闭穿孔曲面满足 (T3) 的若干单侧结果见[项目主记录 §§80–82、91–92、96](../稳定AR猜想-研究记录-2026-11-21.md)。
