# Hybrid 代数与 weighted surface 代数的角代数

2026 年 12 月 14 日，项目内推导。底域代数闭，特征任意。本文 \(s(A)\) 只数非投射单模。去掉半单直因子。路径从左到右相乘。

## 1. 结论

令 \(H=H_{\mathcal T}(Q,f,m_\bullet,c_\bullet)\) 为 [Erdmann–Skowroński, Hybrid algebras, 2024, Definition 3.3 和 Assumption 3.4](https://link.springer.com/article/10.1007/s00209-024-03451-6) 意义下的连通 hybrid 代数。以下任一条件足够。

1. \(\mathcal T\ne Q_1\)。
2. \(\mathcal T=Q_1\)，且
\[
               \sum_{O\in Q_1/\langle g\rangle}\frac1{m_O}
                     =\frac{|Q_1|}{3}.                            \tag{1}
\]

则每个有限 weak SMS 都是 SMS，且恰有 \(s(H)\) 项。与 \(H\) 普通加性稳定等价的任意 Artin 代数有同样多的非投射单模。结论也适用于与 \(H\) 具有相同 socle 商的任意自入射代数。

**推论。** 若 \(\Lambda\) 是上述文献中连通的基本 weighted surface 代数，\(e\) 是非零真幂等元，则 \(e\Lambda e\) 的每个块都满足同一结论。对 \(\Lambda\) 没有 (1) 的要求。任意这样的 \(\Lambda\) 的弱对称 socle 变形也有同一角代数结论。

第一个条件允许混合出现的三角形与其它 \(f\)-轨道。证明使用有正负号的整数箭权，不能要求每支箭的次数都正。纯 weighted surface 代数的情形有一个总和约束。这里没有用这个分次论证处理总和不等的纯情形。

## 2. 求整数箭权

\(Q\) 是定义代数所用的二正则箭图，可以含虚箭头。记 \(\bar\alpha\) 为与 \(\alpha\) 同起点的另一支箭，\(g(\alpha)=\overline{f(\alpha)}\)。\(B_\alpha\) 是从 \(\alpha\) 开始绕相应 \(g\)-轨道 \(m_\alpha\) 次的路，\(A_\alpha\) 删去其末箭。\(\mathcal T\) 是若干 \(f\)-轨道的并，这些轨道的长度为一或三。要求 \(B_\alpha\) 全有次数 \(D>0\)，并要求 \(\alpha f(\alpha)f^2(\alpha)\) 对每个 \(\alpha\in\mathcal T\) 也有次数 \(D\)。先按 \(D=1\) 求有理解 \(w_\alpha\)。方程是
\[
 \sum_{\alpha\in O} w_\alpha=\frac1{m_O}\quad(O\text{ 为 }g\text{-轨道}),\qquad
 \sum_{\alpha\in F} w_\alpha=\frac{|F|}{3}\quad(F\text{ 为 }\mathcal T\text{ 中的 }f\text{-轨道}).
\]
特别地，指定的不动环箭满足 \(3w_\alpha=1\)，此处的线性方程在 \(\mathbb Q\) 上求解，与底域特征无关。

造二分多重图，顶点为两种轨道，每支箭给出连接所属两个轨道的边。此图连通。事实上 \(f,g\) 生成的群含有 \(\alpha\mapsto\bar\alpha\)，故可在同一起点的两箭之间移动，也可沿箭移动到靶点，再利用 \(Q\) 的连通性。给定两侧各顶点的边权和，有解当且仅当两侧的总和相等。取一棵生成树，树外的边权为零，逐次删去叶子并从相邻顶点的指定和中减去所确定的边权，最后剩下的一个方程就是总和相等。

若 \(\mathcal T\ne Q_1\)，至少一个 \(f\)-轨道的和未指定，故可以补足。若 \(\mathcal T=Q_1\)，恰得 (1)。同乘一个正公分母，得到所求整数箭权及 \(D\)。

## 3. 分次及 socle

对每支 \(\alpha\in\mathcal T\)，\(B_{\bar\alpha}\) 的末箭是 \(g^{-1}(\bar\alpha)=f^{-1}(\alpha)=f^2(\alpha)\)。所以
\[
                \deg(\alpha f(\alpha))
                   =D-\deg f^2(\alpha)=\deg A_{\bar\alpha}.
\]
这给出关系 \(\alpha f(\alpha)-c_{\bar\alpha}A_{\bar\alpha}\) 的齐次性。另一个二项式关系 \(c_\alpha B_\alpha-c_{\bar\alpha}B_{\bar\alpha}\) 的两项都是 \(D\) 次。其余关系全为单项式，Definition 3.3 中关于虚箭头和 critical arrows 的例外只影响保留哪些单项式零关系。即使有箭头在 Gabriel 箭图中消去，以上仍是定义代数的齐次表示。

说明这里所用的 socle 事实。对 weighted surface 代数，\(c_\alpha B_\alpha\) 张成相应不可分解投射的 socle，见 [Weighted surface algebras: general version, Corollary 4.12 及 Proposition 4.13 的证明](https://arxiv.org/pdf/1902.04063) 和[关于虚箭头例外的更正，特别是 §3](https://arxiv.org/pdf/2005.05731)。对于 \(\mathcal T\ne Q_1\)，[Hybrid algebras, §5.2 和 Theorem 5.4 的证明](https://link.springer.com/article/10.1007/s00209-024-03451-6) 的星号构造保留指定箭头，把其它每支 \(\alpha\) 变为 \(\alpha'\alpha''\)。相应 \(g\)-圈按此替换，重数和参数保留。角代数的同构把这样的整圈幂送到 \(B_\alpha\)。对称代数 \(\Lambda\) 有 \(\operatorname{soc}(e\Lambda e)=e(\operatorname{soc}\Lambda)e\)，因为右侧被角代数的根基杀死且在每个保留顶点上已有一个 socle 单模，角代数仍对称。因此这些整圈幂确实给出了 \(H\) 的非零投射 socle。局部情形亦可直接用[局部 tame 结论](稳定AR猜想-tame局部自入射代数与三种tame型.md)。

按 [Hybrid algebras, Lemma 5.7](https://link.springer.com/article/10.1007/s00209-024-03451-6)，\(H\) 对称且 tame。取对称化迹在 \(D\) 次的分量，它仍为迹，且在每个不可分解投射的 socle 上非零，故非退化。于是[分次计数 §§7–8](稳定AR猜想-从socle商的分次到tame自入射代数的计数.md) 和[有限 weak SMS 的生成性](稳定AR猜想-tame自入射代数的有限weak-SMS.md) 给出结论。对于同 socle 商的弱对称代数，socle 置换均为恒等，使用[有限 weak SMS 的传递](稳定AR猜想-有限weak-SMS与socle变形.md)。若另一端自入射但置换不同，用[分次记录 §2 的条件 2](稳定AR猜想-从socle商的分次到tame自入射代数的计数.md)。该条件只涉及公共的商，由已构造的齐次 Frobenius 泛函可知它成立，再以另一端的置换重作 socle 乘法。普通稳定等价只用来把另一端的非投射单模送成有限 weak SMS。

## 4. 真角代数

按 [Hybrid algebras, Theorem 1.1(i)、Proposition 2.7 和 Theorem 5.1 的证明](https://link.springer.com/article/10.1007/s00209-024-03451-6)，将 \(e\) 共轭成某一顶点子集 \(\Gamma\) 所对应的幂等元。收缩每条从保留顶点出发，沿 \(g\) 走到下一个保留顶点的最短正长度路径。所得定义箭图上，指定三角形只来自原来完整保留的三角形。这里采用 Theorem 1.1(i) 所说的相差 socle 变形，不能略去这一点，原文 §5.1.1 就给出了这样的例子。

若某个连通分量的全部箭都被指定，则从它的任一顶点发出的两支原箭都在某个完整保留的三角形中，因而靶点也在该分量。这样该非空顶点集对原箭的后继封闭。由二正则性，在此集合内数入度、出度知也没有从外面进来的箭。原箭图连通，矛盾。原文 §5.1 单列的两个小情形中，真角代数是局部代数或 Brauer graph 代数，亦已覆盖。故对每个块都可以应用第 1 节的结论。

最后，若 \(\Lambda'\) 为弱对称自入射代数且有相同的 socle 商，取对应幂等元 \(e'\)。角代数 \(e'\Lambda'e'\) 仍弱对称自入射。确实，可取使顶点幂等元在 Nakayama 自同构下固定的 Frobenius 泛函，其在该角上的限制仍非退化。也可直接对每个保留顶点的右投射模与对应左投射模取对偶。于是投射 socle 都保留，角代数的 socle 商是原 socle 商的对应角，故最后的结论由同一个传递引理得到。
