# 局部自入射代数的导子扭曲与连续两次消失

2026 年 12 月 15 日。项目内推导，尚未作独立复核。底域 \(k\) 代数闭，采用有限维右模。这里用到的是交换完全交上两次连续消失的刚性。改变乘法后，先比较带算子的模的扩张，再由算子的幺幂性回到普通扩张。全文不需要两种普通模范畴等价。

## 1. 一个判据

令 \(D\) 为非负整数分次的交换局部完全交，\(D_0=k\)，\(\dim D<\infty\)，嵌入维数至多二。取正次数 \(h\) 的导子 \(E\)，假设 \(h\) 在 \(k\) 中可逆。取 \(g=(1+E)^{1/h}\)，以下各分数次幂都取幺幂根。对齐次的 \(b\in D_j\)，在 \(D\) 的向量空间上定义
\[
                        a*b=g^{-j}(a)b .                             \tag{1}
\]
延拓为双线性乘法，记所得代数为 \(A\)。用 \(G\) 表示 \(D\) 的 socle 的次数，\(\lambda\) 为最高次系数。假定 \(\lambda E=0\)。

**命题。** 若 \(g\) 在 \(A/\operatorname{soc}A\) 上诱导的自同构在自同构群的单位连通分支中，则 \(A\) 的每个 SMS 恰有一项，故普通稳定等价保持非投射单模数。具有相同 socle 商的基本局部自入射代数也有这一性质。这里取 \(D\ne k\)。

在特征零，关于连通性的条件自动成立，因为 \(g\) 为幺幂自同构，\(g^u\) 对 \(u\in k\) 给出一参数自同构族。正特征下不能单凭幺幂性用同一理由。本篇 §5 给出一个可直接核验条件的例子。乘法 (1) 与特征零中用二元可解 Lie 代数给出的通用形变公式有关，可参阅 [Gräbe–Vlassov](https://www.informatik.uni-leipzig.de/~graebe/ComputerAlgebra/Publications/ogf.pdf)。以下直接验证所需的公式，包括正特征及右模的次序。计数结论及下述扩张比较不归于这个参考文献。

## 2. 乘法与两种附加算子

幺幂算子 \(1+N\) 的 \(r/h\) 次幂用 \(\sum_i\binom{r/h}{i}N^i\) 定义，和有限。特征 \(p>0\) 时，\(r/h\) 是 \(p\) 进整数，每个二项式系数先在 \(\mathbb Z_p\) 中计算再约化。确实，可用非负整数趋近 \(r/h\)，对每个固定的 \(i\)，对应的整数二项式系数趋于所需的系数。这也验证二项式恒等式及幂的合成律。等价地，在固定的有限维空间上可把分母 \(h\) 对一个充分高的 \(p\) 幂求逆。

由导子的 Leibniz 公式，对 \(n\in\mathbb Z\) 有
\[
 g^n(a b)=\sum_{l\ge0}\binom{n/h}{l} g^{n-hl}(a) E^l b .             \tag{2}
\]
这是将 \((1+E)^{n/h}\) 展开并按第二个因子上的导子次数合并。因 \(E^l b\) 为 \(j+hl\) 次，(2) 给出 \(g^n(a*b)=g^n(a)*g^n(b)\)，并对 \(c\in D_i\) 给出
\[
             (a*b)*c=g^{-i}(g^{-j}(a)b)c=a*(b*c).
\]
单位元未变，正次部分为幂零极大理想。按次数从低到高滤过（取所有次数至少为给定值的项），相伴分次乘法为 \(D\) 的乘法。因此沿最低非零次配上互补齐次元，知 \(\lambda\) 仍为 Frobenius 泛函，且 socle 是原来的一维最高次层。

按 \(\lambda(a*b)=\lambda(b*\nu(a))\) 的约定，有
\[
                           \nu=g^{h-G}.                              \tag{3}
\]
取 \(a\in D_i,\ b\in D_j\)。若 \(l=(G-i-j)/h\) 不是非负整数，两边同为零。否则左边是 \(\binom{-j/h}{l}\lambda(E^l a\, b)\)。将 \(b*g^t(a)\) 展开，用 \(\lambda E=0\) 将 \(b\) 上的导子移到 \(a\) 上，右边同一项的系数为
\[
  \sum_{u=0}^l\binom{t/h}{u}(-1)^{l-u}\binom{-i/h-u}{l-u}
                 =\binom{(t+i)/h+l-1}{l}.
\]
取 \(t=h-G\) 即得 (3)。

考虑下列两个阿贝尔范畴，态射都要求与所附算子交换。

* 有限维右 \(D\)-模 \(M\) 带幂零算子 \(P\)，满足 \(P(ma)=P(m)a+mE(a)\)。
* 有限维右 \(A\)-模 \(M\) 带幺幂算子 \(T\)，满足 \(T(m*a)=T(m)*g(a)\)。

两者正合等价。由前者取 \(T=(1+P)^{1/h}\)，规定 \(m*b=T^{-j}(m)b\)。用 (2) 的模版本即得结合律及所要求的相容性。反向规定
\[
                         mb=T^j(m)*b,\qquad P=T^h-1 .
\]
对 \(c\in D_i\)，有
\[
            (mb)c=T^{i+j}(m)*(g^i(b)*c)=T^{i+j}(m)*(bc).
\]
又 \(g^h(b)=b+E(b)\)，故 \(T^h(mb)=T^h(m)b+m E(b)\)。所以反向的算子确实是所需的幂零算子。两种构造互逆。

## 3. 连续两个扩张群的消失

以下比较的是普通模范畴中的扩张。若 \((U,V)\) 是 §2 中 \(A\) 端的一对对象，记 \(U',V'\) 为等价后的一对。则对 \(n\ge2\)，
\[
 \begin{split}
 &\operatorname{Ext}_A^{n-1}(U,V)=\operatorname{Ext}_A^n(U,V)=0\\
 &\hspace{25mm}\Longleftrightarrow
 \operatorname{Ext}_D^{n-1}(U',V')=\operatorname{Ext}_D^n(U',V')=0.   \tag{4}
 \end{split}
\]
只知道等变态射空间相同，尚不足以从中读出 (4)。

分别以 \(R=A,D\) 记底代数。令 \(H\) 为添一个变量 \(z\) 所得的 Ore 扩张，关系分别为
\[
               a z=z g(a),\qquad a z=z a+E(a).
\]
令 \(z\) 在右模上分别作用为 \(T,P\)。这两种扩张的左右两侧都可以用 \(z^i\) 为自由基。§2 中相应的范畴是全体 \(H\)-模中满足 §2 指定的有限维和算子条件的满子范畴，记为 \(\mathcal C\)。它对核、余核和扩张封闭。

对每个 \(U\) 有正合列
\[
 0\longrightarrow U_1\otimes_R H
   \xrightarrow{\partial} U\otimes_R H\longrightarrow U\longrightarrow0,
 \qquad \partial(u\otimes b)=u z\otimes b-u\otimes z b.
\]
在自同构情形 \(U_1\) 的右作用为 \(u\cdot a=u g^{-1}(a)\)，在导子情形 \(U_1=U\)。由上述关系可见映射良定义。取 \(z\) 的最高次说明单性，商中逐次消去 \(z\) 即得正合性。自同构情形用 \(T:U_1\to U\) 作 \(R\)-同构。由诱导和限制的伴随得
\[
  0\to\operatorname{coker}L_{n-1}\to\operatorname{Ext}_H^n(U,V)
           \to\ker L_n\to0 \qquad(n\ge1),                             \tag{5}
\]
其中 \(L_i\) 是 \(\operatorname{Ext}_R^i(U,V)\) 上的幂零算子。

具体地，在标准 bar 分辨率上，自同构情形以 \(T_U\) 作用在首项，以 \(g\) 作用在各个代数因子，所得算子记为 \(\widetilde T\)。导子情形用 \(P_U\) 及各个 \(E\) 逐位置作用再相加，记为 \(\widetilde P\)。它们与微分交换，且分别为幺幂、幂零算子。用同一 \(\partial\) 公式在分辨率上取提升，即得在 Hom 复形上的映射分别为
\[
                    f-T_V f\widetilde T^{-1},\qquad
                    f\widetilde P-P_V f .
\]
前者为恒等减幺幂，后者为两个交换的幂零算子之差，故在每一次上均幂零，诱导的 \(L_i\) 也幂零。

还需说明 (5) 的中项确由 \(\mathcal C\) 决定。一次扩张相同是因为 \(\mathcal C\) 对扩张封闭。对每个 \(V\) 有 \(\mathcal C\) 中的单射
\[
                   V\longrightarrow I=\operatorname{Hom}_k(R,V),
                         \qquad v\longmapsto(a\mapsto va).
\]
这里 \((f b)(a)=f(ba)\)，附加算子分别为 \(T_V f g^{-1}\) 和 \(P_V f-f E\)，所以 \(I\in\mathcal C\)，且 \(I\) 作为 \(R\)-模内射。由 (5)，\(\operatorname{Ext}_H^i(U,I)=0\) 对 \(i\ge2\) 成立。因此全体 \(H\)-模中计算的扩张限制到 \(\mathcal C\) 后，各正次数的扩张类均可通过 \(\mathcal C\) 中的单射消去。一次类用其自身扩张的中项消去即可。由可消去的上同调函子的唯一性，或由 Yoneda 扩张逐次移维，得到 \(\operatorname{Ext}_{\mathcal C}^n(U,V)\cong\operatorname{Ext}_H^n(U,V)\)。

于是 §2 的正合等价保持 (5) 中项的消失。一个有限维空间上幂零算子的核或余核为零，当且仅当该空间为零。对 (5) 两侧使用这点即得 (4)。

## 4. 返回稳定范畴

设 \(\mathcal S\) 是 \(A\) 上的 SMS。任取 \(X\in\mathcal S\) 及任意整数次合冲的无投射项代表 \(M\)。这是 socle 商上的模。由[有限 weak SMS 与 socle 变形 §2](稳定AR猜想-有限weak-SMS与socle变形.md)，它在相应表示簇上的换基轨道开。沿自同构群的单位连通分支改变作用，所得模的同构类不变。事实上每个像点也有开轨道，而连通空间不能分成两个或更多不交非空开集。因此按 \(g\) 扭曲后 \(M\) 与自身同构。按 (3)，Nakayama 函子也固定 \(M\) 的同构类。

可在 \(M\) 上选一个幺幂算子 \(T\) 实现这个 \(g\) 作用。先取任一可逆的交织算子 \(T_0\)。其共轭作用在代数作用矩阵的空间上是幺幂的，因为 \(g\) 幺幂。故 \(T_0\) 的半单部分与全部作用矩阵交换，取幺幂部分即得所需 \(T\)。这一步没有假设在正特征下 \(T\) 与 \(g\) 同阶。

若 \(X,Y\in\mathcal S\) 不同，记 \(\widehat{\operatorname{Ext}}_A^i(X,Y)=\underline{\operatorname{Hom}}_A(\Omega^i X,Y)\)。由稳定正交性及 Serre 函子为 \(\Omega\) 复合 Nakayama 函子，得到
\[
             \widehat{\operatorname{Ext}}_A^{-1}(X,Y)
                =\widehat{\operatorname{Ext}}_A^0(X,Y)=0.
\]
令 \(U=\Omega^{-2}X,\ V=Y\)，各取上段给出的附加算子。于是 \(\operatorname{Ext}_A^1(U,V)=\operatorname{Ext}_A^2(U,V)=0\)。由 (4)，在 \(D\) 上的 \(U',V'\) 的一次及二次扩张群亦为零。令 \(W\) 为 \(V'\) 的向量空间对偶，这等价于 \(\operatorname{Tor}_1^D(U',W)=\operatorname{Tor}_2^D(U',W)=0\)。

由 [Huneke–Jorgensen–Wiegand, Theorem 1.9](https://math.unl.edu/faculty/WiegandR/vanishing.pdf#page=10)，所有正次 Tor 都为零。确实，环维数为零，余维 \(1\le c\le2\)，张量积有限长，两个非零模的 Krull 维数之和为 \(0<c\)，起点一严格大于环的维数。故所有正次扩张群都为零。逐次反用 (4)，得 \(\widehat{\operatorname{Ext}}_A^i(X,Y)=0\) 对所有 \(i\ge-1\) 成立。互换 \(X,Y\) 后再用 Serre 对偶，其余各次也为零。

因此不同成员厚生成的子范畴在所有移位下相互正交。它们的直和为厚子范畴，因 SMS 的扩张生成性而等于整个稳定范畴。唯一单模是不可分解对象，且由组成列知其厚生成整个稳定范畴，故只可能有一个非零因子。由 [Koenig–Liu, Theorem 3.2、Corollary 2.8](https://arxiv.org/pdf/1009.1427) 及[同一 socle 商的传递](稳定AR猜想-有限weak-SMS与socle变形.md) 即得 §1 的结论。事实上对有限 weak SMS，以上论证已经给出不同成员间所有次数的稳定正交，此处最后一步用了完整 SMS。

## 5. 一族具有幺幂 Nakayama 作用的代数

取 \(s\ge4\)，令
\[
 d=\gcd(2,s-1),\qquad h=(s-3)/d,\quad G=2s/d.
\]
考察基本局部自入射代数，其 socle 商具有基
\[
                       1,x,\ldots,x^{s-1},y,xy
\]
及关系
\[
       x^s=0,\quad x^2 y=0,\quad y^2=x^{s-1},\quad
                        yx=xy+b x^{s-1}.                              \tag{6}
\]
其原代数的维数为 \(s+3\)。当 \(b=0\) 时，用交换完全交及同一 socle 商的传递即可。若 \(b\ne0\)，本节证明在
\[
            \operatorname{char}k=0\quad\text{或}\quad
            \operatorname{char}k\nmid ((s-3)/d)((s+3)/d)               \tag{7}
\]
时满足计数。特别地，\(s=4\) 只需排除特征七，\(s=5\) 只需排除特征二。

取交换代数
\[
        D=k[x,y]/(x^2y,\ y^2-x^{s-1}),\qquad
        \deg x=2/d,\qquad \deg y=(s-1)/d .
\]
它有基 \(1,x,\ldots,x^s,y,xy\)。事实上先按 \(y^2=x^{s-1}\) 写成两个自由 \(k[x]\)-直和项，再商去 \(x^2y\) 生成的理想，分别截去 \(x^{s+1}\) 和 \(x^2y\)。故为零维局部完全交，socle 为 \(kx^s\)。取
\[
                         E(x)=y,\qquad E(y)=-2x^{s-2}.
\]
对第一个关系作导子得 \(2xy^2-2x^s=0\)，对第二个关系得 \(-(s+3)x^{s-2}y=0\)。故 \(E\) 良定义，次数为 \(h\)。取 \(x^s\) 的系数为 \(\lambda\)，由 \(E(xy)=-x^{s-1}\) 及 \(E(x^i)=i x^{i-1}y\) 得 \(\lambda E=0\)。

在 (1) 所得代数的 socle 商中，
\[
 \begin{aligned}
       x*y&=xy-\frac{s-1}{s-3}x^{s-1},&
       y*x&=xy+\frac4{s-3}x^{s-1},\\
       y*y&=x^{s-1},&
       x*x&\in x^2+kxy+kx^{s-1}.
 \end{aligned}                                                       \tag{8}
\]
分数均先在有理数域中约去 \(d\) 再按 (7) 在 \(k\) 中取值。为核对高次项，\(E^2 x=-2x^{s-2}\)，\(E^2 y\) 只有 \(s=4\) 时可能非零，此时在 \(kxy\) 中。\(E(x^2)=2xy,\ E(xy)=-x^{s-1}\)，在商中 \(xy,x^{s-1}\) 已消去正次部分。因此 \(x*x*x=x^3\)，更高的幂亦为原幂，且 \((x*x)*y=0\)。式 (8) 给出 (6) 中 \(b=(s+3)/(s-3)\)，按 (7) 非零。以 \(u^{2/d}x,u^{(s-1)/d}y\) 代替 \(x,y\)，新系数是旧系数乘 \(u^{-h}\)，故可取任意非零 \(b\)。

在 (6) 中令 \(W=\langle x^{s-2},xy,x^{s-1}\rangle\)。所有如下形式的换基都给出自同构
\[
                 x\longmapsto x+a y+v,\qquad y\longmapsto y+w,
                  \qquad v,w\in W,\quad a\in k .                       \tag{9}
\]
确实，\(W\) 中的元素与 \(x,y\) 交换，\(Wy=W^2=0,\ xW\subseteq kx^{s-1}\)。代入 (6)，新 \(x\) 的平方与 \(x^2\) 之差在 \(kxy+kx^{s-1}\) 中，三次及更高幂不变，故所有关系均保持。一次生成元的换基可逆。按上面对 \(E\) 的计算，\(g\) 在商上恰有 (9) 的形式，其中 \(xy\) 可换成 \(x*y\)。这组自同构由仿射空间参数化且包含恒等，故连通性成立。§1 的判据给出所需结论。

这里没有由 (8) 推出 (7) 以外的非交换情形。若特征整除 \((s-3)/d\)，§2 的幺幂根未由上述公式给出。若特征整除 \((s+3)/d\)，即使能取根，(8) 也只能给出零交换子。
