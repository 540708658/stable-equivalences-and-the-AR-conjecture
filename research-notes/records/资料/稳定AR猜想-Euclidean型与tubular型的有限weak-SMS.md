# Euclidean 型与 tubular 型自入射代数的有限 weak SMS

2026 年 12 月 13 日。以下是项目内的证明。沿用 weak SMS 稿件（finite-weak-sms-biserial-261213.tex，包外引用） 的定义。与[主记录 §§14、18、23](../稳定AR猜想-研究记录-2026-11-21.md) 的区别是从有限 weak SMS 出发，用复形的形变排除有向扩张圈，同时证明项数和扩张生成性。这个证明适用于任意分段遗传代数的如下轨道代数。这里不使用普通稳定等价的三角提升，也不需要把系统实现为 Morita 型稳定等价下的单模像。

## 1. 结论

设 \(k\) 为任意域，采用有限维右模。记 \(s(A)\) 为非投射单模同构类数。设 \(B\) 是基本连通的有限维 \(k\)-代数，整体维数有限，且有 \(k\)-线性三角等价
\[
 D^b(\mathrm{mod}\, B)\simeq D^b(\mathcal H),
\]
其中 \(\mathcal H\) 为遗传 Abel 范畴。令 \(G=\langle g\rangle\) 为重复范畴 \(\widehat B\) 的一个 admissible 无限循环 \(k\)-线性自同构群。即 \(G\) 在顶点上自由作用且轨道数有限。令 \(A=\widehat B/G\)。

**定理。** \(\underline{\mathrm{mod}}\, A\) 的每个有限 weak SMS 都是 SMS，且恰有 \(s(A)\) 项。若 \(B\) split，则各项的稳定端环均为 \(k\)。特别地，只要一个 Artin 代数 \(\Lambda\) 的稳定模范畴与 \(\underline{\mathrm{mod}}\, A\) 加性等价，就有 \(s(\Lambda)=s(A)\)。

这里 weak SMS 是正交稳定砖组 \(\mathcal S\)，稳定端环允许为除环，要求每个非零稳定对象都有到其中某一项的非零稳定态射。SMS 要求 \(\mathcal S\) 的扩张闭包为整个稳定范畴。使用同构类，取无投射项代表。定理按块适用并在 Morita 等价下保持。下列类型对应、第 8 节所用分类及第 9 节的几何论证取 \(k\) 代数闭。

对 Euclidean 型，\(B\) 可取 Euclidean 型倾斜代数，它与相应的遗传代数导出等价。对 \(\widetilde A\) 取定向的两个箭数参数 \(p,q\)，相应的加权射影直线为 \((p,q)\)，允许权一。经源汇反射可取从同一源到同一汇的两条有向路。对 \(\widetilde D,\widetilde E\) 取相应的 domestic 权型 \((2,2,n),(2,3,3),(2,3,4),(2,3,5)\)。对 tubular 型取 Ringel 的 tubular 代数，对应 \((2,2,2,2),(3,3,3),(2,4,4),(2,3,6)\)，保留参数。可对照 [Geigle–Lenzing, §3](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/geiglenz.pdf)、[Lenzing, Theorem 6.12 和 Definition 6.17](https://webusers.imj-prg.fr/~bernhard.keller/ictp2006/lecturenotes/lenzing2.pdf) 及 [Białkowski 对 Ringel 的倾斜描述的整理](https://www.math.nagoya-u.ac.jp/~iyama/Yamagata65/Bialkowski.pdf)。

此处按无限循环轨道代数的定义使用 Euclidean 型、tubular 型。没有加入存在单连通 Galois 覆盖的假设。尤其不能再把 Euclidean 型和 standard 无条件等同，见 [Asashiba, Theorem A, arXiv:2610.34119v2](https://arxiv.org/pdf/2610.34119)。以下证明不需要那个等同。

## 2. 提升到重复范畴

每个 \(G\)-轨道取一个顶点代表。将从代表 \(x\) 到 \(g^d y\) 的态射赋次数 \(d\)，得到 \(A\) 的整数分次。有限支撑 \(\widehat B\)-模范畴等价于有限维分次 \(A\)-模范畴，下推是忘掉分次。记下推为 \(p\)。它保持投射并诱导稳定范畴的三角函子。

每个 \(X\in\mathcal S\) 都可分次。事实上，分次缩放 \(a_d\mapsto t^da_d\) 保持 socle。这里可直接看重复范畴中投射模的 socle，它在下推后仍是单的且齐次。由[一参数族引理 §2](稳定AR猜想-有限weak-SMS与socle变形.md)，在 \(t=1\) 处考虑扭曲族可知，\(X\) 和这个扭曲在 \(k(t)\) 上同构。若 \(k\) 代数闭，也可用开轨道和 [Rouquier, Proposition 5.1](https://arxiv.org/pdf/1008.1971)。

在 \(\overline k^\times\) 中选取同构和逆可同时特化的一点 \(\lambda\)，使 \(\lambda^i\ne1\) 对 \(1\le i\le D\dim_k X\) 成立，这里 \(D\) 是 \(A\) 所有非零分量的次数绝对值的最大值。在某个有限扩域 \(E/k\) 上取已分裂的可逆线性变换 \(f\) 满足 \(f(xa_d)=\lambda^d f(x)a_d\)。于是广义特征空间 \(X_\alpha\) 满足 \(X_\alpha A_d\subseteq X_{\lambda^d\alpha}\)。对每个非零的此类乘积画一条权为 \(d\) 的边，反向走取负权。每个简单闭路的权和绝对值至多为 \(D\dim_k X\)，且 \(\lambda\) 的相应幂为一，故权和为零。逐个连通分支沿路累加即可给广义特征空间赋整数次。

限制标量得到 \(X^{[E:k]}\) 的分次。取它的一个不可分解分次直和项 \(Y\)，它忘掉分次后仍不可分解。为此，写 \(L=\operatorname{End}_A(Y)\) 并按次数分解。\(L_0\) 局部，任一非零次齐次元都幂零，故 \(L_d L_{-d}\subseteq\operatorname{rad}L_0\) 对 \(d\ne0\) 成立。因而 \(\operatorname{rad}L_0\oplus\bigoplus_{d\ne0}L_d\) 为理想，且幂零。确实，若一串此理想中的齐次元之积非零，则各前缀的次数都在 \(L\) 的有限支撑中。足够长时，某个次数反复出现，其间连续几段都是 \(\operatorname{rad}L_0\) 的元素，段数可超过其幂零指数，矛盾。故 \(L\) 局部。由 Krull–Schmidt 定理，忘掉分次的 \(Y\) 同构于 \(X\)。

取每一项的一个提升及其全部 \(g\)-平移，所得集合记为 \(\mathcal O\)。对有限支撑模有
\[
 \underline{\operatorname{Hom}}_A(pM,pN)
   \cong\bigoplus_{d\in\mathbb Z}
      \underline{\operatorname{Hom}}_{\widehat B}(M,g^dN).
\]
普通态射按次数分解。经投射分解的态射可经可分次的自由模分解，将两段逐次分解即得稳定版。由此可见，非零稳定对象下推仍非零。一个提升的稳定端环下推后为有限维分次除环，故只在零次非零，因为非零次齐次元幂零。因此 \(\mathcal O\) 正交，每项的端环就是原来的除环，每个非零稳定对象都向 \(\mathcal O\) 有非零态射。特别地，一个提升的不同平移互不同构。

用 [Happel 等价](https://webusers.imj-prg.fr/~bernhard.keller/publ/HappelKellerReiten07.pdf) 写
\[
 \underline{\mathrm{mod}}\,\widehat B\simeq
    \mathcal D=D^b(\mathcal H)\simeq K^b(\mathrm{proj}\,B).
\]
设 \(\mathbb S\) 为 Serre 函子，\(F=\mathbb S[1]\)。由 [Jin, Definition 5.1 和 Theorem 5.3](https://arxiv.org/pdf/1812.03737) 取 \(d=1\)，有 \(F\mathcal O=\mathcal O\)。这里允许 \(\mathcal O\) 无限。两侧的检测条件由 Serre 对偶等价。在重复范畴的稳定模范畴中 \(F\) 为 Nakayama 函子，因为稳定 Serre 函子为 \(\Omega\nu\)。它将模的支撑整体移动一层。

Jin 的定义用端环 \(k\)。为说明除环情形，取任意 \(X\in\mathcal O\) 及非零 \(Y\to FX,\ Y\in\mathcal O\)，作三角 \(\mathbb S X\to L\to Y\to FX\)。任意从 \(Z\in\mathcal O\) 到 \(L\) 的映射与 \(L\to Y\) 复合为零，否则复合是同构，与连结映射非零矛盾。故该映射来自 \(Z\to\mathbb S X\)，只有 \(Z=X\) 才可能非零。又 \(\operatorname{Hom}(L,\mathbb S X)\to\operatorname{End}(\mathbb S X)\) 为零，因为 \(\mathbb S X\to L\) 不是分裂单射，而 \(\operatorname{End}(\mathbb S X)\) 为除环。取 Serre 对偶得 \(\operatorname{Hom}(X,\mathbb S X)\to\operatorname{Hom}(X,L)\) 也为零。因此 \(L=0\)，即 \(FX\cong Y\)。在反范畴作同样论证得反向包含。

## 3. 两种轨道的数目

记 \(n\) 为 \(B\) 的顶点数。重复范畴的顶点写为 \((i,t)\)，其中 \(1\le i\le n,\ t\in\mathbb Z\)。按 Nakayama 函子在支撑上的作用选取层号方向。任一自同构在顶点上与这个平移交换，因为投射的 socle 由范畴决定。因此有 \(a>0\)，使得
\[
 g^a(i,t)=(i,t+b_i).
\]
若 \(i,j\) 由一支箭相连，则原来同层的非零态射在 \(g^{ah}\) 下对每个整数 \(h\) 仍非零。重复范畴只有同层或相邻层可有非零态射，故 \(b_i=b_j\)。由连通性得到公共的 \(b\ne0\)，必要时将生成元换成其逆使 \(b>0\)。顶点上 \(g^a\) 的轨道数为
\[
                   a\,s(A)=b\,n .
\]
这里每个顶点给出非投射单模，因为重复范畴的不可分解投射下推到对应不可分解投射，且长度至少为二。

按无投射项的不可分解代表的最低支撑层计数。\(g^a\) 将该层加 \(b\)，\(F\) 将其加一。两者均置换 \(\mathcal O\)。故最低层在 \(0,\ldots,b-1\) 内的项恰好代表每条 \(g^a\)-轨道一次，同时代表每条 \(F\)-轨道 \(b\) 次。从而
\[
                   a|\mathcal S|=b\,|\mathcal O/F|.
\]
特别地，右侧的轨道数有限。这里只比较支撑层，不要求 \(g^a\) 与 \(F^b\) 在模或态射上相同。

## 4. 相邻两层中的对象

因 \(\mathcal H\) 遗传，每个不可分解对象都在唯一一层 \(\mathcal H[m]\) 内。对不可分解 \(X\in\mathcal H\)，写 \(\mathbb S X=Y[j]\)。由 \(\operatorname{Hom}_{\mathcal D}(Y[j],\mathbb S X)\cong D\operatorname{Hom}_{\mathcal D}(X,Y[j])\ne0\)，有 \(j=0,1\)。\(j=0\) 当且仅当 \(X\) 投射，此时 \(Y\) 内射。事实上 \(j=0\) 时由 Serre 对偶得到这两种消失，\(j=1\) 时 \(\operatorname{Ext}^1(X,Y)\ne0\)。反过来，每个不可分解内射都是某个投射在 \(\mathbb S\) 下的像，由本质满性及同一论证可得。故 \(F\) 将投射提高一层并送到内射，将非投射提高两层并送到非内射。

取
\[
 \mathcal U=\mathcal O\cap\mathcal H,\qquad
 \mathcal V=\{V\in\mathcal H:V[1]\in\mathcal O,\ V\text{ 非内射}\}.
\]
\(\mathcal U\cup\mathcal V[1]\) 恰好每条 \(F\)-轨道取一次。事实上，取该轨道在非负层中的第一项，若不在第零层，则在第一层且非内射。故这两组有限，每一层与 \(\mathcal O\) 的交也有限。每组内部是两两 Hom 正交的砖。对 \(U\in\mathcal U,V\in\mathcal V\)，
\[
 \operatorname{Ext}^1(U,V)=0,\qquad
 D\operatorname{Hom}(U,V)\cong
       \operatorname{Hom}_{\mathcal D}(V[1],FU)=0.
\]
于是 \(\operatorname{Hom}_{\mathcal D}(U,V[j])=0\) 对所有 \(j\) 成立。

任取非零 \(M\in\mathcal H\)。从 \(M[1]\) 到 \(\mathcal O\) 的非零态射只能以 \(V[1]\) 或 \(FU\) 为靶。第一层的内射来自第零层的投射，第二层的非内射来自第零层的非投射，第二层的内射收不到这种非零态射。由 Serre 对偶，得到
\[
  \operatorname{Hom}(\mathcal U,M)\ne0
          \quad\text{或}\quad\operatorname{Hom}(M,\mathcal V)\ne0 . \tag{1}
\]
以下只要用这条检测条件就能完成项数比较。

## 5. 用复形的形变排除扩张圈

在 \(\mathcal O\) 上，以 \(\operatorname{Hom}_{\mathcal D}(X,Y[1])\ne0\) 规定箭 \(X\to Y\)。每条箭都在同层或下降一层。若有简单有向圈，包括自环，则圈上所有项均在同一层。写成 \(E_1,\ldots,E_c\)，指标模 \(c\) 计算。取 \(W=\bigoplus_i E_i\)。于是
\[
          \operatorname{Hom}_{\mathcal D}(W,W[2])=
          \operatorname{Hom}_{\mathcal D}(W,W[-1])=0 .
\]
各取非零 \(\xi_i:E_i\to E_{i+1}[1]\)，令 \(\xi:W\to W[1]\) 只有这些矩阵分量。对每个投影 \(p_i:W\to E_i\) 均有 \(p_i[1]\xi\ne0\)。下面构造一个非零对象，它到 \(\mathcal O\) 的 Hom 全为零。

在 \(K^b(\mathrm{proj}\, B)\) 中把 \(W\) 写成投射复形 \((P^\bullet,d)\)。取代表 \(\xi\) 的一次闭元 \(a_1\)，并在 \(k[[t]]\) 上取
\[
                  d(t)=d+t a_1+t^2a_2+\cdots,\qquad d(t)^2=0 .
\]
确实，设已使平方模 \(t^r\) 为零，则平方的 \(r\) 次系数在自同态复形中是二次闭元，这由 \(d(t)d(t)^2=d(t)^2d(t)\) 的相应系数给出。因二次上同调为零，可取 \(a_r\) 消去它。这样逐次得到所需微分。

令 \(K=k((t))\)，记泛纤维为 \(P_K\)。它不可能零伦。否则取恒等的收缩同伦，若有负幂，则最低负幂的系数为原自同态复形的负一次闭元。负一次上同调为零，故可减去相应次数的边界来消去这一项。有限次后同伦在 \(k[[t]]\) 上有定义，模 \(t\) 给出原复形的收缩同伦，矛盾。

对 \(Y\in\mathcal O\) 取投射复形 \(Q\) 代表它。若泛纤维到 \(Q_K\) 的零次同伦范畴 Hom 非零，则存在 \(k[[t]]\) 上的链映射 \(f(t)\)，其模 \(t\) 的同伦类非零。事实上，Hom 复形的零次上同调是有限生成的 \(k[[t]]\)-模，泛纤维非零则模 \(t\) 非零，该商由乘 \(t\) 的短正合列嵌入特殊纤维的零次上同调。由正交性，必有 \(Y=E_i\) 且 \([f(0)]=u p_i\)，其中 \(u\) 是 \(E_i\) 的自同构。但链映射等式的一次项为
\[
                 d_Q f_1-f_1d=f(0)a_1 .
\]
故 \(p_i[1]\xi=0\)，矛盾。

最后需在原域上同时实现上述消失。对于任一固定对象 \(Z\) 只有有限个 \(Y\in\mathcal O\) 可能使 \(\operatorname{Hom}(Z,Y)\ne0\)。这是因为在重复范畴中各模支撑有限，且 \(\mathcal O\) 只有有限条 \(g\)-轨道，第 3 节的 \(g^a\) 在支撑上平移 \(b\) 层。将这点用于有限个 \(P^j[-j]\)，由复形的截断三角及 Hom 的平坦扩域可知，在固定各项 \(P^j\) 后，对于所有微分只需检验同一个有限的靶集合。考虑这些投射项上的微分簇，方程为微分平方为零。对各固定靶，零次 Hom 的消失是开条件。非零伦性等价于自同态复形的零次上同调非零，也是矩阵的秩条件。这个有限型可构造集已有 \(K\)-点，故有某个有限扩域 \(E/k\) 上的点。对应的有界投射复形限制回 \(B\) 后仍为有界投射复形，且上同调非零，因为有界正合投射复形必零伦。由限制与余诱导的伴随及 \(D_k E\cong E\)，它到全部 \(Y\in\mathcal O\) 的同伦范畴 Hom 仍为零。这与检测性矛盾。

因此整个扩张箭图没有有向圈，尤其 \(\mathcal U,\mathcal V\) 各自的扩张箭图均无有向圈。这里没有使用 Euler 二次型半正定性。第 9 节另给出 domestic、tubular 情形的几何证明。

## 6. 项数

在每组中沿扩张箭图取拓扑序，将 \(\mathcal V\) 放在 \(\mathcal U\) 之前。由第 4、5 节，这给出例外序列
\[
              V_1,\ldots,V_v,U_1,\ldots,U_u .
\]
这里例外对象允许端环是除环。其 Euler 矩阵是上三角矩阵，对角元是相应除环的 \(k\)-维数，故这些类线性无关。

为证生成，任取 \(Z\in\mathcal D\)。从 \(U_u\) 到 \(U_1\) 依次以评价映射
\[
 \bigoplus_j U_i[j]^{\,\dim_{\operatorname{End}(U_i)}
                   \operatorname{Hom}_{\mathcal D}(U_i[j],Z)}\longrightarrow Z
\]
的锥代替 \(Z\)。取右除环基，每次直和均有限。因 \(U_i\) 例外，新的对象从 \(U_i\) 的全部移位收到的态射均为零。例外序列的次序保证此前得到的消失仍然成立。然后从 \(V_1\) 到 \(V_v\)，取左除环基，依次以
\[
 Z\longrightarrow \bigoplus_j V_i[j]^{\,\dim_{\operatorname{End}(V_i)}
                                     \operatorname{Hom}_{\mathcal D}(Z,V_i[j])}
\]
的锥左移一次代替 \(Z\)。这消去到各 \(V_i[j]\) 的态射，并保留从全部 \(U_i[j]\) 出发的消失。最后所得对象若非零，它有某个不可分解直和项 \(M[d]\)，由上述消失得 \(\operatorname{Hom}(\mathcal U,M)=0=\operatorname{Hom}(M,\mathcal V)\)，违反 (1)。

故该序列是满的，且由构造时的三角，所列的类整生成 \(K_0(\mathcal D)\)。从而
\[
 |\mathcal O/F|=|\mathcal U|+|\mathcal V|
            =\operatorname{rank}K_0(\mathcal D)=n .
\]
代入第 3 节的两个轨道计数式得 \(|\mathcal S|=s(A)\)。若 \(B\) split，投射模与单模对 Euler 型给出两组整对偶基，故该型的行列式绝对值为一。由这里得到的整基，全部对角元的乘积为一，故每个除环都等于 \(k\)。由 \(F\)-轨道和第 2 节的端环比较，\(\mathcal S\) 的各项也有这个性质。这部分没有用到接下来的扩张生成性。

## 7. 弱生成推出扩张生成

任意 \(m\in\mathbb Z\)，令 \(\mathcal R_m\) 为 \(\mathcal O\) 在 \(\mathcal H[m]\) 与 \(\mathcal H[m+1]\) 两层中的全体成员。由第 4、5 节，\(\mathcal R_m\) 有限，其扩张箭图无圈。

对 \(X\in\mathcal H[m]\)，按 \(\mathcal R_m\) 的扩张箭图的拓扑序，依次对每个成员 \(R\) 作三角
\[
       X'\longrightarrow X\longrightarrow
        R^{\,\dim_{\operatorname{End}(R)}\operatorname{Hom}_{\mathcal D}(X,R)}
        \longrightarrow X'[1],
\]
中间箭取一组左除环基，然后以 \(X'\) 代替 \(X\)。每一步都消去到当前 \(R\) 的 Hom。事实上，对 \(R\) 应用反变 Hom 时，基映射给出满射，且 \(\operatorname{Hom}(R,R[1])=0\)。对已处理的 \(R'\) 有 \(\operatorname{Hom}(R,R'[1])=0\)，故不会重新产生到 \(R'\) 的 Hom。

设一轮结束时所得对象为 \(Y\)。原对象记为 \(X_0\)。由八面体公理，得到三角
\[
             Y\longrightarrow X_0\longrightarrow L\longrightarrow Y[1],
               \qquad L\in\operatorname{Filt}(\mathcal R_m).
\]
因为 \(L\) 只在第 \(m,m+1\) 层有分量，三角 \(L[-1]\to Y\to X_0\to L\) 表明 \(Y\) 只有第 \(m-1,m\) 层的分量。任何第 \(m\) 层对象到 \(\mathcal O\) 的态射都只能落到 \(\mathcal R_m\)。弱生成与 \(\operatorname{Hom}(Y,\mathcal R_m)=0\) 排除第 \(m\) 层的非零直和项，故 \(Y\in\mathcal H[m-1]\)。

对 \(Y\) 再作一轮，得到 \(Z\to Y\to L'\to Z[1]\)，其中 \(Z\in\mathcal H[m-2]\)，\(L'\in\operatorname{Filt}(\mathcal R_{m-1})\)。由遗传性，复合 \(Z\to Y\to X_0\) 为零。再由八面体公理，
\[
             L'\longrightarrow X_0\oplus Z[1]\longrightarrow L
                \longrightarrow L'[1]
\]
为一个三角。故 \(X_0\) 是一个由 \(\mathcal O\) 扩张所得对象的直和项。下推后对 \(\mathcal S\) 用 [Dugas, Lemmas 2.6–2.7](https://arxiv.org/pdf/1207.7338) 的直和项封闭性，得 \(pX_0\in\operatorname{Filt}(\mathcal S)\)。每个 \(A\)-单模可提升，故所有单模以及整个稳定范畴都在该扩张闭包内。此处无需假定每个普通模均可提升。

## 8. 普通稳定等价与 socle 变形

对任意 Artin 代数 \(\Lambda\)，其非投射单模构成有限 weak SMS。非零的无投射项模取任一单商，该商不能投射。商映射若经投射分解，就可提升到该单模的投射盖，提升因在顶上满而为满射，导致原模有投射直和项。单模间的正交性及除环条件也成立。因此任何加性稳定等价都将这些单模送成有限 weak SMS。定理给出 \(s(\Lambda)=s(A)\)，不要求 \(\Lambda\) 自入射、tame 或给定等价为三角等价。

由[有限 weak SMS 与 socle 变形](稳定AR猜想-有限weak-SMS与socle变形.md)，相同结论包括有限 weak SMS 的扩张生成性可传给任何有相同 socle 商且顶点标记下有相同 Nakayama 置换的自入射代数。特别地，在 tubular 情形没有额外的置换条件。由 [Białkowski–Skowroński, §1 和 §2](https://projecteuclid.org/journals/journal-of-the-mathematical-society-of-japan/volume-56/issue-3/Socle-deformations-of-selfinjective-algebras-of-tubular-type/10.2969/jmsj/1191334081.pdf) 或 [Białkowski–Erdmann–Skowroński, §3](https://arxiv.org/pdf/1711.09743)，稳定 AR 箭图全由稳定管组成，故置换可从商中恢复。

对 Euclidean 型的 socle 变形，[Bocian–Skowroński, Theorem 1.1](https://doi.org/10.1080/00927870600877902) 给出的名单是 Euclidean 型轨道代数和一圈为环的 \(\Omega(T)\)。这里仅使用名单的覆盖性，不用两类互斥的断言。具体的 \(\Omega(T)\) 是 biserial。其表示中除了特殊环箭 \(\alpha\) 与相邻的路 \(\beta_1\cdots\beta_r\) 外，是普通 Brauer 图的两组循环。特殊处有 \(\beta_r\beta_1=0\) 及 \(\alpha^2=\alpha\beta_1\cdots\beta_r=-\beta_1\cdots\beta_r\alpha\)。该共同值同时右乘 \(\alpha,\beta_1\) 为零，故进 socle。模 socle 后，特殊处仅沿 \(\alpha\beta_1\cdots\beta_r\) 及其循环平移延伸，其余处也仅沿指定循环延伸。各个完整循环已在 socle，叶端可能消失的环箭直接去掉。因此商为 string algebra。也可按每支箭生成的模逐一看，两边的投射模根基模 socle 都是至多两个单列模的直和。于是可用项目的 biserial 计数证明（sms-cardinality.tex，包外引用） 和 有限 weak SMS 的生成性（finite-weak-sms-biserial-261213.tex，包外引用）。

以上直接证明只需要所述轨道代数的结构。若采用 Skowroński 关于所有 polynomial growth 自入射代数的结构定理，则表示无限情形归入上述两类的 socle 变形。引用该总分类时应另列其来源和证明状态。本论证不以该总分类证明两个指定的轨道代数情形，也不以“两代数 socle 等价则稳定等价”为前提。

## 9. Domestic、tubular 情形排除扩张圈的另一个证明

取 \(\mathcal H=\operatorname{coh}\mathbb X\)，此时 \(\mathbb S=\tau[1]\)，其中 \(\tau\) 是 \(\mathcal H\) 的正合自等价。下面只用第 4 节的检测条件和 Euler 型。对任意两层，可将 \(\mathcal O\) 整体移位后应用同一证明。

对每一组，以 \(\operatorname{Ext}^1(E,E')\ne0\) 规定箭 \(E\to E'\)。要排除的圈包括自环。令
\[
  \langle X,Y\rangle=\dim_k\operatorname{Hom}(X,Y)
                     -\dim_k\operatorname{Ext}^1(X,Y)
\]
为 \(\mathcal H\) 的 Euler 型。它非退化，且 \(q(x)=\langle x,x\rangle\ge0\)。

为核实后一点，可用典范倾斜丛将 Euler 型写到 canonical algebra 上。设权为 \(p_1,\ldots,p_t\)，不足两条臂时补权一。第 \(i\) 条臂的坐标写成 \(z_{i,0}=u,\ldots,z_{i,p_i}=v\)。箭图的 \(t-2\) 个关系均从共同源点到共同汇点。由顶点单模的投射分解得
\[
  2q(z)=\sum_{i=1}^t\sum_{j=1}^{p_i}(z_{i,j}-z_{i,j-1})^2
                 +(2-t)(u-v)^2
       \ \ge\ \left(2-t+\sum_i\frac1{p_i}\right)(u-v)^2\ge0 .
\]
最后一个系数为 \(\chi_{\mathbb X}\)。Euler 矩阵非退化也可从投射模和单模的对偶基直接看出。

若某一组有简单有向圈，取圈上互异成员的类之和 \(x\)。因每项对角普通 Hom 维数为一，圈上扩张至少有同样多，得 \(q(x)\le0\)。故 \(q(x)=0\)，且
\[
 \langle x,y\rangle+\langle y,x\rangle=0\quad\text{对所有 }y .
\]
由 \(\langle x,y\rangle=-\langle y,\tau x\rangle\) 和非退化性得 \(\tau x=x\) 于 \(K_0(\mathcal H)\)。对同一组的成员 \(E\)，两数 \(\langle x,E\rangle,\langle E,x\rangle\) 均不大于零。若 \(E\) 在圈上，其入箭和出箭分别抵消对角项。若不在圈上，Hom 部分为零。因两数之和为零，两数都为零。对另一组的成员，第 4 节给出一个方向为零，反向也为零。因此
\[
             \langle x,E\rangle=0
                      \qquad(E\in\mathcal U\cup\mathcal V).       \tag{2}
\]

记 \(p=\operatorname{lcm}(p_i)\)，采用普通点的简单挠层次数为一的归一化。由 [Lenzing, §6.3, Lemma 6.3 和 Proposition 6.4](https://webusers.imj-prg.fr/~bernhard.keller/ictp2006/lecturenotes/lenzing2.pdf) 的加权 Riemann–Roch 公式及 \(\tau x=x\)，有
\[
 \langle x,y\rangle=\frac1p\sum_{a=0}^{p-1}\langle\tau^a x,y\rangle
    =\frac{\chi_{\mathbb X}}2\operatorname{rk}x\operatorname{rk}y
       +\operatorname{rk}x\deg y-\deg x\operatorname{rk}y .
\]
若 \(\chi_{\mathbb X}>0\)，令 \(y=x\) 即得 \(\operatorname{rk}x=0\)。凡 \(\operatorname{rk}x=0\) 的情形，\(x\) 都是非零挠层的类，故 \(\deg x>0\)。由 (2) 全部成员都是挠层。在其支撑外取普通点简单层便违反 (1)。

剩下 \(\chi_{\mathbb X}=0,\ \operatorname{rk}x>0\)。由 (2) 所有成员都有同一有限斜率 \(\deg x/\operatorname{rk}x\)。在 tubular 情形，每个不可分解层半稳定，每一有理斜率上的半稳定层范畴是由射影直线参数化的管的直和，见 [Lenzing, Theorem 6.16](https://webusers.imj-prg.fr/~bernhard.keller/ictp2006/lecturenotes/lenzing2.pdf)。在该斜率取一个不含所列有限多个成员的管，取其中任一非零层作 \(M\)，仍违反 (1)。这就排除了有向圈。

## 10. 另一条适用于 tame 重复轨道代数的路线

此处取代数闭域。设 \(B\) 只是基本连通有限维代数，群 \(G\) 在 \(\widehat B\) 的顶点上自由作用，顶点轨道数有限。若 \(A=\widehat B/G\) 是 tame，则每个有限 weak SMS 都是 SMS，且恰有 \(s(A)\) 项。这一步不要求 \(B\) 的整体维数有限或分段遗传，也不要求 \(G\) 是循环群。

把重复范畴的层号方向选成投射 socle 的置换 \(\nu(i,t)=(i,t+1)\)，这里按顶点标记投射。任一 \(h\in G\) 作用为
\[
           (i,t)\longmapsto(\sigma_h i,t+a_{h,i})
\]
因为它在顶点上与 \(\nu\) 交换。由于 \(a_{h_1h_2,i}=a_{h_2,i}+a_{h_1,\sigma_{h_2}i}\)，求和得到
\[
                  \chi(h)=\sum_i a_{h,i}
\]
为整数值群同态。只用这一特征即可在轨道代数上分次。用从左到右的路序，即将顶点 \(x,y\) 对应的角 \(e_x\widehat B e_y\) 看成从 \(x\) 到 \(y\) 的态射空间。对轨道代表 \(x,y\)，将 \(e_x\widehat B e_{hy}\) 中的元赋次数 \(\chi(h)\)。每个投射的 socle 都齐次，其次数按从顶到 socle 的方向计算。

写 \(n=|B_0|\)，设 \(\pi\) 是商顶点上的投射 socle 置换，\(x_i\) 为商顶点 \(i\) 的代表，取 \(h_i\in G\) 使 \(\nu x_i=h_i x_{\pi i}\)，记相应 socle 次数 \(d_i=\chi(h_i)\)。沿任一长度 \(l\) 的 \(\pi\)-轨道，乘积 \(h=h_i h_{\pi i}\cdots h_{\pi^{l-1}i}\) 把 \(x_i\) 移到 \(\nu^l x_i\)。取 \(N\) 是 \(\sigma_h\) 的阶。由第 3 节同层非零态射的论证，\(h^N\) 在所有顶点上作同一个平移，因而是 \(Nl\) 层。于是
\[
                 \sum_{j=0}^{l-1} d_{\pi^j i}
                      =\chi(h)=nl.
\]
按各轨道选整数 \(u_i\)，使 \(d_i+u_{\pi i}-u_i=n\)。将 \(e_i A e_j\) 中元素的次数加 \(u_j-u_i\)，得到相容的新分次，全部投射 socle 都在次数 \(n\)。在这一分量上取不消去任一投射 socle 的泛函，其余次数取零，即为齐次 Frobenius 泛函。

由[有限 weak SMS 的生成性](稳定AR猜想-tame自入射代数的有限weak-SMS.md) 和[分次计数 §§7–8](稳定AR猜想-从socle商的分次到tame自入射代数的计数.md) 得到断言。亦可用完美域的结论（稳定AR猜想-完美域与有限weak-SMS上的置换.md，包外引用），允许只在代数闭包上具备这种描述。

**任意 socle 变形。** 若 \(A_1\) 是与上述 \(A\) 有相同 socle 商的自入射代数，则同一计数和生成性成立，不需要额外核对 Nakayama 置换。首先 \(A_1\) 仍 tame。其次，[分次记录 §2](稳定AR猜想-从socle商的分次到tame自入射代数的计数.md) 的条件 2 只依赖共同的商 \(C\)，与投射 socle 置换无关。由 \(A\) 的齐次 Frobenius 泛函得到条件 2，再以 \(A_1\) 自身的置换反向应用，得到与 \(A_1\) 置换相同的可分次代表。此时可在它与 \(A_1\) 之间传递有限 weak SMS。因此对代数闭域上 Euclidean 型与 tubular 型的任意 socle 变形，无须通过第 8 节的分类名单也可直接证明计数。若要比较两端具体哪些 \(C\)-模组成系统，仍须另看置换。
