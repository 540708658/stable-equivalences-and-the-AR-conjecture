# Zhou 和 Zimmermann 两篇论文中所用计数结论的复核

2026 年 12 月 15 日。取代数闭域 \(k\)，特征任意。代数有限维，取基本代数，去掉半单直因子。用右模，路径从左到右相乘。记 \(s(A)\) 为非投射单模的同构类数。以下只核查稳定 AR 项目实际用到的结论。

## 1. 哪一步需要替换

[Zhou–Zimmermann，tame blocks 刊本](https://doi.org/10.1016/j.jpaa.2011.04.017) 的 Theorem 1.9 将两个命题写在一起。若一端是 special biserial，普通稳定等价保持 \(s\)，这一命题有 [Antipov–Zvonareva，Theorem 2](https://arxiv.org/pdf/1711.05021) 的证明。另一命题涉及 special biserial 性本身的保持。Pogorzały 的论证把 stably biserial 与自入射 special biserial 等同，这一步有反例。Antipov–Zvonareva 的相应封闭性结论给出 stably biserial。这里不用 Pogorzały 的 Theorem 7.3。两类不相同这一事实本身也没有给出一对稳定等价的代数。

刊本 Theorem 7.1 第一项来自 Proposition 2.1，第二项来自 Corollaries 4.6、6.3。问题集中在 §4 对 dihedral 型的处理。尤其在特征二，不能用上述封闭性论证区分 \(D(2B)^{k,s}(0)\) 与 \(D(2B)^{k,s}(1)\)。二者本来都有两个单模。另见 [Chen–Li–Liu–Xing，Theorems 1.1、1.4](https://arxiv.org/pdf/2608.14253) 在对称端及 Morita 型情形关于 Brauer 图代数的结论。下面重新证明所需计数，不用这些封闭性结论，也不需要决定各标量是否给出不同的稳定等价类。

## 2. 保持类型和两个不变量

**命题。** 设 \(A,B\) 连通，且 Morita 型稳定等价。若 \(A\) 按 Erdmann 的定义是 dihedral、semidihedral、quaternion 三种型之一，则 \(B\) 属于同一型，且 \(s(A)=s(B)\)。这里要求整数 Cartan 矩阵的行列式非零。

由 [Liu，Corollary 2.4](https://doi.org/10.1080/00927870802160560) 和 [Krause](https://ems.press/journals/cmh/articles/193)，对称性和 tame 性传递。两端的稳定范畴三角等价，因而 AR 三角、平移和稳定 AR 箭图保持。对自入射代数 \(R\)，稳定范畴的 Grothendieck 群是 \(\operatorname{coker}_{\mathbb Z} C_R\)，因为由模范畴的 Grothendieck 群再模去所有投射类即可。故 Cartan 非奇异性保持，以上给出定义中所有条件。此时单模全都非投射。设
\[
       \Delta_R=|\det C_R|,\qquad
       \mathcal Z_R=Z(R)/\operatorname{soc} R.
\]
前者为稳定 Grothendieck 群的阶。后者作为代数保持，且 \(\mathcal Z_R\cong Z(R/\operatorname{soc} R)\)，见[四周期记录 §2](稳定AR猜想-四周期对称代数的固定环箭与单模数.md)。那里的论证只用基本对称代数和 Morita 型双模。具体地，双模迹在 \(J(R)/[R,R]\) 上给出互逆转移，且共轭两个中心的作用像。对称化迹的非退化性给出作用的核恰是 socle。中心商的同构不要求四周期，也不要求 \(\det C_R\) 在 \(k\) 中非零。

计算时可逐端换为导出等价的自入射代表。导出等价保持单模数，且自入射代数的导出等价给出 Morita 型稳定等价。下文用 Erdmann，*Blocks of Tame Representation Type and Related Algebras*，Chapters III、VI–VIII（blocks-of-tame-representation-type-and-related-algebras.pdf，包外引用） 的至多三点结论和局部表示，以及 [Holm，§§3–5](https://doi.org/10.1006/jabr.1998.7544) 的代表、关系和 Cartan 数据。只用名单的覆盖性。

## 3. Dihedral 型

若两端都只有一点，结论成立。若某端有三点，由 Holm 的 Theorem 3.4 可取 \(D(3K)^{a,b,c}\) 或 \(D(3R)^{k,s,t,u}\)。两者都是 special biserial。前者沿三对反向箭作交替路，后者沿定向三角形及各点的环箭作循环路，跨循环的长二路均为零。指数为一时先用关系消去相应的冗余箭。故由 Antipov–Zvonareva 的 Theorem 2 直接计数。也可用项目的 split 自入射 biserial 计数稿（sms-cardinality.tex，包外引用）。

剩下只须排除一点和两点的比较。两点端由 Holm 的 Proposition 3.1 取 \(D(2B)^{m,n}(c)\)，\(m\ge n\ge1\)。其 Cartan 矩阵为
\[
       \begin{pmatrix}4m&2m\\2m&m+n\end{pmatrix}.
\]
由下文 §5，\(\dim\mathcal Z=m+n\)，与 \(c\) 无关。也可直接看它的 socle 商。环箭 \(\alpha\) 的关系为 \(\alpha^2=c(\alpha\beta\gamma)^m\)，右端在 socle，故两个标量给出同一个商。

若一点端与之 Morita 型稳定等价，则一点端的维数为 \(4mn\)。按 Erdmann，VI.7 及 III.1(a)–(c')，交换情形的中心商维数为 \(4mn-1\)。非交换情形为两支环箭交替相乘的代数，中心商维数为 \(mn+2\)，见 §4 的局部计算。二者均严格大于 \(m+n\)，后一差为 \((m-1)(n-1)+1\)。故一点与两点不能等价。这一比较也包含特征二的 socle 变形。

## 4. Semidihedral 和 quaternion 型的计数公式

设
\[
       H(u,v,w)=k[X,Y,Z]/(X^u,Y^v,Z^w,XY,XZ,YZ).
\]
允许参数为一。下表的每一行均有 \(\mathcal Z_R\cong H(u,v,w)\)。

| 单模数 | 代表 | \((u,v,w)\) | \(\Delta_R\) |
|---|---|---|---|
| 1 | Erdmann III.1(d)、(d')、(e)、(e') | \((l,2,2)\) | \(4l\) |
| 2 | \(SD(2B)_1^{m,n},SD(2B)_2^{m,n},Q(2B)_1^{m,n}\) | \((m,n,2)\) | \(4mn\) |
| 3 | \(SD(3K)^{a,b,c},Q(3K)^{a,b,c}\) | \((a,b,c)\) | \(4abc\) |
| 3 | \(Q(3A)_1^{a,b}(d)\) | \((a,b,1)\) | \(4ab\) |

代表由 Erdmann VII.6、VIII.3 和 Holm 的 Theorems 4.3、4.8、5.1、5.9 给出。\(Q(3K)\) 的一个参数为一时，按 Holm 的 Lemmas 5.13、5.14 及其中的边界约定可改用最后一行。该行还包括 \(a=b=2,\ d\notin\{0,1\}\) 的例外。下面给出所需的中心商计算，避免从完整中心的表示推断商时漏掉小参数。

记 \(\mathfrak m=\operatorname{rad}\mathcal Z_R\)。对 \(j\ge1\)，\(\dim_k \mathfrak m^j/\mathfrak m^{j+1}\) 等于三个带重数的参数中大于 \(j\) 的个数。故可恢复三个参数的多重集，缺位补一。由表中各行得到同一个公式
\[
               \frac{\Delta_R}{uvw}=2^{s(R)-1}.
\]
左侧两个量均由 Morita 型稳定等价保持。这就给出所需计数。作为核对，ZZ 刊本 Theorem 6.2(1c) 的证明中 \(a=l,\ b=c=2\) 给出 \(4abc=16l\)，原文写成 \(8l\)。修正后仍与 \(4l\) 不同。

**局部计算。** 令 \(x,y\) 为两支环箭。\((xy)^l=(yx)^l\) 张成 socle，商的基为单位和长 \(1,\ldots,2l-1\) 的各两条交替字。\(x^2,y^2\) 在商中为零或长 \(2l-1\) 的交替字，后一种再乘任一箭为零。这个基也适用于 §3 的非交换局部代数。将一般元素分别与 \(x,y\) 交换，长度小于 \(2l-1\) 的奇数次字的系数为零，同一偶数长度的两个系数相等。故中心由
\[
               xy+yx,\qquad (xy)^{l-1}x,\qquad (yx)^{l-1}y
\]
及单位生成，三者的非零正幂和单位恰为一组基，所得即 \(H(l,2,2)\)。

## 5. 两点代表的计算

写 \(\alpha,\eta\) 为 \(0,1\) 上的环箭，\(\beta:0\to1,\ \gamma:1\to0\)。置
\[
 b=\beta\gamma,\quad w=\gamma\alpha\beta,\quad
 X=(\alpha b)^{m-1}\alpha,\quad T=(b\alpha)^{m-1}b.
\]
按 Holm §§3.1、4.1、5.1 的表示，四个族的关系可统一写成下表中的形式。表中 \(\epsilon=0\) 时 \(\gamma\beta=\beta\eta=\eta\gamma=0\)，\(\epsilon=1\) 时
\[
 \gamma\beta=\eta^{n-1},\qquad \beta\eta=X\beta,\qquad
 \eta\gamma=\gamma X.
\]
记 \(\omega_0=(\alpha b)^m=(b\alpha)^m,\ \omega_1=w^m=\eta^n\)。另有 \(\alpha^2=hT+c\omega_0\)。

| 族 | \(\epsilon\) | \(h\) |
|---|---|---|
| \(D(2B)\) | 0 | 0 |
| \(SD(2B)_1\) | 0 | 1 |
| \(SD(2B)_2\) | 1 | 0 |
| \(Q(2B)_1\) | 1 | 非零参数 |

这里仍取原各族允许的参数。特别地，\(\epsilon=1\) 时 \(n\ge2\)，若还满足 \(m=1\)，则 \(n\ge3\)。下列计算在原代数中进行。对 \(\epsilon=0\)，两个顶次等式为定义关系，且 \(b\beta=\gamma b=0\)。对 \(\epsilon=1\)，两种方式计算 \(\beta\eta\gamma\) 得到 \(\omega_0\)，计算 \(\gamma\beta\eta\) 得到 \(\omega_1\)。在 \(SD(2B)_2\) 中有 \(\beta\eta^2=\eta^2\gamma=0\)，故 \(\omega_0\beta=\gamma\omega_0=0\)，进而 \(\alpha^2\beta=\gamma\alpha^2=0\)。在 \(Q(2B)_1\) 中，由后两个零关系反过来得到 \(X^2\beta=\gamma X^2=0\)，即前两个零关系。因此各族均有
\[
 \alpha^2\beta=\gamma\alpha^2=0,\qquad w\eta=\eta w=0,\qquad
 b^2=
 \begin{cases}
 \omega_0&\epsilon=1,\ n=2,\\
 0&\text{其余情形}.
 \end{cases}
\]
特别地，\(\omega_i\) 均被根基零化。消去 \(\beta\eta^j\gamma\) 并约化 \(\alpha,b\) 的重复字母，在 \(0\) 的对角角空间得到单位、长 \(1,\ldots,2m-1\) 的交替字及 \(\omega_0\)。在 \(1\) 的对角角空间得到单位、\(w^i\ (1\le i<m)\) 及 \(\eta^j\ (1\le j\le n)\)。从 \(0\) 到 \(1\) 的角空间由
\[
             (b\alpha)^i\beta,\quad(\alpha b)^i\alpha\beta
                     \qquad(0\le i<m)
\]
张成，反向取反序并交换 \(\beta,\gamma\)。这些张成组的大小恰为 Holm 的 Cartan 矩阵 \(\left(\begin{smallmatrix}4m&2m\\2m&m+n\end{smallmatrix}\right)\) 的相应元素，故都是基。特别地，两条 \(\omega_i\) 正好张成 socle。

模 socle 计算中心。与 \(\alpha,b\) 交换给出 \(0\) 处的分量
\[
     \lambda e_0+\sum_{1\le i<m} a_i\big((\alpha b)^i+(b\alpha)^i\big)+pX+qT .
\]
再与 \(\beta,\gamma\) 交换，\(1\) 处必须为
\[
     \lambda e_1+\sum_{1\le i<m}a_i w^i+\sum_{1\le j<n} b_j\eta^j,\qquad
     p=\epsilon b_1
\]
（\(n=1\) 时取 \(b_1=0\)）。事实上 \(T\beta=0,\ \gamma T=0\)，而 \(X\beta,\gamma X\) 分别是上述两个异点角基中的末项。反过来这些条件也充分。由此得到三个生成元
\[
               \alpha b+b\alpha+w,\qquad \eta+\epsilon X,\qquad T .
\]
两两乘积为零。它们的幂指数依次为 \(m,n,2\)，指数一表示生成元已为零。若 \(m=1,\epsilon=1\)，第二个生成元的平方在商中为 \(\eta^2+hT\)，由于 \(n\ge3\) 且 \(T\) 与其乘积为零，幂指数不变。单位和所列生成元的非零正幂构成一组基。故中心商为 \(H(m,n,2)\)，维数为 \(m+n\)。

## 6. 三点代表的计算

**三角形。** 对 \(SD(3K)\) 和三个参数都至少为二的 \(Q(3K)\)，将三点按模三编号。记 \(x_i:i\to i+1,\ y_i:i+1\to i\)，边的参数为 \(m_i\)，其多重集为 \(\{a,b,c\}\)。Holm §§4.2、5.2 的关系给出
\[
 x_i x_{i+1}=(y_{i+2}x_{i+2})^{m_{i+2}-1}y_{i+2}.
\]
反向两箭的积在 \(SD\) 中为零，在 \(Q\) 中满足反向的同一公式。

每点的投射模有如下基。取平凡路，沿该点相邻的每条边 \(e\) 往返的长 \(1,\ldots,2m_e-1\) 的路，以及一个公用的顶次元。两条长 \(2m_e\) 的往返路都等于从该点起的正向三角圈，这是在三角圈中分别代入前两箭和后两箭的关系。若三箭中恰有一对相邻箭原路折返，则积为零。在 \(SD\) 中用正向关系后出现反向两箭。在 \(Q\) 中替换换边处的两箭，所得词更长且仍含一段只有一次折返的三箭，因为替入的往返词长至少三。反复替入，由根基幂零得零。因此顶次元再乘箭时，选另一条边的表示就得到零。以上说明所列路张成。

也可直接验证独立性。在以所列符号为基的空间上让箭从右作用。同边延长至顶次元为止，长至少二的往返词换边时取零，单箭换边时按上式及其反向规则取值。两箭关系在平凡路上按定义成立。在一支前置箭上，形成三角圈时两边都给顶次元（\(SD\) 的反向圈均为零），其余两边均为零。在长至少二的词上，两边或换边，或超过顶次长度，均为零。\(Q\) 的附加三箭零关系也由一次折返的规则得到。故这给出右模，从平凡路得到全部基向量，证明独立性。

于是 Cartan 矩阵为 \(\sum_e m_e v_e v_e^{\mathsf T}\)，其中 \(v_e\) 在该边的两端取一，其余为零。三列 \(v_e\) 的行列式绝对值为二，故 \(\Delta=4abc\)。模 socle 的对角路只有平凡路和各边往返路的幂。与 \(x_i,y_i\) 交换恰好要求沿同一边的两端同次幂系数相同，且三点的常数相同。不同边的正次幂相乘为零，故中心商为 \(H(a,b,c)\)。

**直线。** 对 \(Q(3A)_1^{a,b}(d)\)，取 \(\beta:0\to1,\ \gamma:1\to0,\ \delta:1\to2,\ \eta:2\to1\)。令 \(p=\beta\gamma,\ u=\gamma\beta,\ v=\delta\eta,\ q=\eta\delta\)。这里 \(a,b\ge2\)。当 \(a=b=2\) 时 \(d\notin\{0,1\}\)，其余情形 \(d=1\)。由定义关系有
\[
 \beta v=\beta u^{a-1},\quad v\gamma=u^{a-1}\gamma,\quad
 u\delta=d v^{b-1}\delta,\quad \eta u=d\eta v^{b-1},\qquad
 uv=vu=u^a=dv^b .
\]
由 \(\beta v\delta=\eta u\gamma=0\)，中点的 \(uv\) 在 socle 中，因而 \(p^a,q^b\) 也在 socle 中。各对角角空间由相应幂张成，中点两个顶次幂只算一次。由 Cartan 数据，它们是基且三个顶次元非零。按中、左、右排序，Cartan 矩阵为
\[
       \begin{pmatrix}a+b&a&b\\a&a+1&1\\b&1&b+1\end{pmatrix},
       \qquad \Delta=4ab.
\]
模 socle 的中心由中点投影单射到中点角。确实，中点分量为零时，两端分量与相邻箭的乘积为零，故只能来自 socle。中点的 \(u,v\) 分别有中心提升
\[
                   u+p+dq^{b-1},\qquad v+q+p^{a-1}.
\]
直接代入四个箭关系即得。故投影满，中心商为 \(H(a,b,1)\)，包括 \(a=b=2\) 的情形。至此 §2 的命题证毕。

## 7. \(Q(3A)_1^{2,2}(d)\) 的中心及原文的错误

[ZZ 预印本 Lemma 5.8](https://arxiv.org/pdf/1005.0222) 即[刊本 Lemma 5.6](https://doi.org/10.1016/j.jpaa.2011.04.017) 中，\(R=Q(3A)_1^{2,2}(d)\) 的完整中心表示有误。这个错误与 Pogorzały 无关。对每个 \(d\in k\setminus\{0,1\}\)，正确结果为
\[
     Z(R)\cong k[X,Y]/(X,Y)^3,\qquad
     \big(\operatorname{rad} Z(R)\big)^2=\operatorname{soc}R,\qquad
     \mathcal Z_R\cong k[X,Y]/(X,Y)^2 .
\]

沿用 §6 的箭和原文的参数约定，令
\[
       U=p+u+dq,\quad V=p+v+q,\quad
       L=p^2,\quad M=u^2=dv^2,\quad N=q^2 .
\] \(U,V\) 正是原文证明中指定的两个生成元。为使这一处勘误不依赖任何中心表或 Cartan 表，可直接从齐次关系
\[
   \beta v=\beta u,\qquad v\gamma=u\gamma,\qquad
   \eta u=d\eta v,\qquad u\delta=dv\delta,\qquad
   \beta v\delta=0,\qquad \eta u\gamma=0
\]
读出四次各角空间。左、右两端的闭路分别只受 \(\beta u\gamma=\beta v\gamma\) 和 \(\eta u\delta=d\eta v\delta\) 约束。中点的关系为 \(u^2=uv=vu=dv^2\)。这些是将每个三次关系左乘或右乘一支箭时在相应闭路空间得到的全部关系。两个四次零关系消去异点四次路，因为 \(\beta u\delta=\beta v\delta=0\) 且 \(\eta v\gamma=d^{-1}\eta u\gamma=0\)。故 \(L,M,N\) 各自非零且线性无关。中点的 \(M\) 左右乘箭均为零，从而 \(L,N\) 也如此。五次及以上全为零。

中心只含对角分量。零次只有标量，二次元 \(x p+y u+z v+t q\) 与四支箭交换当且仅当 \(x=y+z,\ t=dy+z\)。四次的三条闭路均已在中心。于是 \(1,U,V,L,M,N\) 为中心的一组基，直接乘得
\[
 \begin{aligned}
        U^2 &= L+M+d^2 N,\\
        UV  &= L+M+d N,\\
        V^2 &= L+d^{-1} M+N .
 \end{aligned}
\]
原文的零乘积关系在左端点就已失败，因为 \(e_0 UV e_0=L\ne0\)。而且 \(U^2-UV=d(d-1)N\)，再由 \(V^2-UV\) 得到 \(M\)，最后得到 \(L\)。所以三个二次积线性无关，所有三次积为零，给出所述同构。原文表示中根基平方至多二维，因为只有两个生成元的平方可能非零，其余两两乘积均为零。因此也不能通过换生成元得到原文的表示。取模 \(\operatorname{soc}R\) 后恰为 \(H(2,2,1)\)，故 §4 的计数不受影响。对这个例外只沿用参数 \((2,2,1)\) 的中心商与 Cartan 数据，不沿用完整中心。

另作了有限域验算。以四个三次关系和两个四次零关系为输入，在各次数取关系的所有左右路径倍数作行消元，再对顶点、箭的交换方程求核。对 \(\mathbb F_3,\mathbb F_4,\mathbb F_5,\mathbb F_7,\mathbb F_{11},\mathbb F_{101}\) 中全部 \(d\ne0,1\) 共 119 组，零至五次的维数均为 \(3,4,6,4,3,0\)，中心维数为六，中心根基平方维数为三。任意特征的结论用上面的乘法证明。

## 8. 对项目中其余结论的影响

**有限 weak SMS、局部和四周期。** 在[三种型记录 §2](稳定AR猜想-tame局部自入射代数与三种tame型.md) 中，先由 tame 情形的生成性和项目的 SMS 实现论证得到一个 Morita 型稳定等价，再用本文 §2 的命题。任意给定的普通稳定等价只用于得到有限 weak SMS。局部记录 §4 的最后一族 \(Q^l(0,0)\) 由该记录 §5 独立验证四周期性，随后适用本命题。这样不必引用 ZZ 的局部对称推论（预印本 Corollary 7.3，刊本 Corollary 7.4）。[四周期记录 §8](稳定AR猜想-四周期对称代数的固定环箭与单模数.md) 中对一、两点端的调用也随之保留。这里没有反过来用小点数四周期结论证明 quaternion 型的计数。

**Domestic 和 polynomial growth。** 以下编号按[多项式增长论文的 arXiv 版本](https://arxiv.org/pdf/1005.1150)。Lemma 2.7 最后用 Pogorzały 排除 \(A(1,n)\) 与 \(\Omega(n)\) 的稳定等价。Proposition 2.8、Theorem 2.9 的证明也调用了该封闭性。故不能照抄这条证明链来支持 Corollary 2.11。不过 \(A(1,n)\) 与 \(\Omega(n)\) 各有 \(n\) 个单模，且前者是 special biserial。仅为计数，完全不必排除这对代数之间的等价。Theorem 3.8(1) 的非 domestic 部分走的是 §3 的分类和不变量比较，没有经由 Lemma 2.7。

项目只比较非投射单模数。表示有限情形另行处理。若把表示有限端也包括在 domestic 中，不能将 Corollary 2.11 的措辞无条件读作普通稳定等价保持全部单模数。例如 \(k[x]/(x^2)\) 与 \(k(1\to2)\) 的稳定范畴都只有一个不可分解对象且其端环为 \(k\)，故加性等价。原代数分别有一个、两个单模，但各有一个非投射单模。

项目所需的单侧计数有以下替代论证。对表示无限自入射端，若它是 tame 重复范畴轨道代数或其自入射 socle 变形，[轨道代数记录 §10](稳定AR猜想-Euclidean型与tubular型的有限weak-SMS.md) 用重复范畴的层平移给出整数分次，使轨道代数各投射 socle 的次数相同且非零。再用[分次记录 §§2、7–8](稳定AR猜想-从socle商的分次到tame自入射代数的计数.md) 计数。传到 socle 变形时用的是共同的 socle 商，不需要假定变形前后稳定等价。

* 对 standard domestic 自入射端，用 [Skowroński，§1.5](https://doi.org/10.1007/BF01443513) 从 standard 且表示无限 domestic 推出 Euclidean 轨道表示。只用这一方向，参见 [Asashiba，Theorem A 之后的说明](https://arxiv.org/pdf/2610.34119)。也不用奇异 Cartan 情形下弱对称必对称这一已被[反例](https://arxiv.org/pdf/2610.15517)否定的断言。standard 且非 domestic 的多项式增长自入射端同样使用 tubular 轨道表示。
* 对非标准 domestic 的具体代表 \(\Omega(T)\)，[轨道代数记录 §8](稳定AR猜想-Euclidean型与tubular型的有限weak-SMS.md) 已由关系直接得到 biserial 计数。若引用 [Bocian–Holm–Skowroński，Theorem 2.1](https://arxiv.org/pdf/math/0507433) 的名单覆盖性，就包括全部非标准表示无限 domestic 自入射端。这里只取每个这样的代数都在名单内这一方向。
* 对非标准且非 domestic 的多项式增长端，若已知它是 tubular 型的 socle 变形，上述论证可直接应用。具体名单见 [Białkowski–Holm–Skowroński，Theorem 1.1](https://www.impan.pl/shop/en/publication/transaction/download/product/87493)。该定理的假设和结论涉及 socle 等价，不能单凭它从多项式增长推出名单穷尽。若端点另有双模周期性，可用 [Białkowski–Erdmann–Skowroński，Theorem 3.1](https://arxiv.org/pdf/1711.09743)。

**分类输入的限度。** Skowroński 综述（selfinjective_algebras_finite_and_tame_type.pdf，包外引用） §§4.14、5.16 的非标准部分分别引用 [Sk6]、[Sk7]，两项在该文参考文献中都标为准备中。§6.2 给出总结构陈述。接受相应覆盖性就得到汇总表所列的 domestic 对称端和所有多项式增长对称端的计数，推导与 ZZ、Pogorzały 的封闭性无关。本次未独立核实这两处穷尽性证明。因此将文献中的陈述与项目已直接处理的代数类分开。没有据此否定这些代数类上的 AR 猜想。

**周期模。** [主记录 §§79–82](../稳定AR猜想-研究记录-2026-11-21.md) 没有使用该预印本 Theorem 3.9(3) 推出计数。其证明所用的三分法被 [Valdivieso-Díaz，Remark 2.11](https://arxiv.org/pdf/1309.2708) 指出不完备。故仍只保留有独立证明的子类。这里没有得到全部 tame 对称且模周期代数的计数定理。

**另外两种引用。** Liu–Zhou–Zimmermann 关于 Higman 理想和稳定余中心的论文与上述两篇不同。项目在对称情形所用的 \(\dim Z(R)-s(R)\) 恰是 \(\dim\mathcal Z_R\)，已由 §2 独立得到。主记录 §79 中用到的 \(HH^1\) 不变性也可直接证明。对称代数的包络代数自入射，故 \(HH^1(R)\cong\underline{\operatorname{Hom}}_{R^e}(\Omega R,R)\)。在两侧均投射的双模范畴中，以实现等价的两个双模从两边张量，复合的误差项均为包络代数投射模。这是因为误差至少有一个投射双模因子，其余因子在各自两侧投射。故在相应稳定范畴上得到交换合冲、把正则双模送到正则双模的等价，从而给出所需同构。不涉及 1994 年的 special biserial 断言。

## 9. 原汇总表的对应行

下表按原汇总表（稳定AR猜想-代数类与已知情况.xlsx，包外引用）的记录编号列出复核意见。原表的“已知”表示找到了相应的文献陈述。以后判断证明状态按下表。

| 记录 | 等价类型 | 复核结果 |
|---|---|---|
| 1-07 | 普通 | standard 弱对称 domestic 端可走轨道表示。对称 domestic 端的非标准部分需注明 §8 的名单输入。 |
| 1-20 | 普通 | tame 局部自入射端保留。最后的 quaternion 型用本文命题。 |
| 1-22 | 普通 | 三种型保留。先用项目的生成性与实现，再用 §§2–6。 |
| 3-01 | Morita 型 | 多项式增长对称端的文献陈述保留。项目独立覆盖轨道代数及其 socle 变形，非标准部分的穷尽性按 §8 注明。 |
| 3-02 | Morita 型 | 三种型及 tame 局部对称端保留。不引用 ZZ 的完整分类或有误的中心表示。 |

原表 1-08、1-18 引用的是 Pogorzały 1998 年关于 polynomial growth 的另一篇论文，非上述 1994 年 Theorem 7.3。本次没有把它列为已重新核实的证明。
