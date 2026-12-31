# 从 socle 商的分次到 tame 自入射代数的计数

2026 年 12 月 13 日。项目内推导。底域 \(k\) 代数闭，特征任意。代数均为有限维基本代数，去掉半单直因子，采用右模。记 \(s(A)\) 为非投射单模同构类数，\(\operatorname{soc}(e_iA)\cong S_{\pi i}\)。

## 1. 结论

设 \(A\) 自入射，\(C=A/\operatorname{soc}A=E\oplus J\)，其中 \(E=\prod_i ke_i\)，\(J=\operatorname{rad} C\)。

**定理。** 若 \(A\) 是 tame，且 \(C\) 有正分次，即 \(E\) 在零次而 \(J\) 全在正次数，则 \(A\) 的稳定模范畴中每个有限 weak SMS 都是 SMS，且恰有 \(s(A)\) 项。特别地，若 Artin 代数 \(\Lambda\) 与 \(A\) 普通稳定等价，则 \(s(\Lambda)=s(A)\)。

这里 SMS 要求扩张生成。从有限 weak SMS 到 SMS 用[有限 weak SMS 的生成性](稳定AR猜想-tame自入射代数的有限weak-SMS.md)。没有要求 \(A\) 本身有分次，没有要求 \(A\) 弱对称，也没有要求普通稳定等价为三角等价。下文第 2 至 5 节的代数构造不需 tame 性。最后的计数使用项目中关于完整 SMS 的实现与 tame 情形的分次计数。

这包括 \(J(A)^4=0\) 的所有 tame 自入射代数。事实上 \(J(A)^3\subseteq\operatorname{soc} A\)，故 \(J^3=0\)。在 \(J\) 中取 \(J^2\) 的逐角补空间为一次，\(J^2\) 为二次即可。也包括 \(C\) 的关系关于某组正箭权齐次的情形，箭权不必相同。

## 2. 更一般的条件

取 \(J\) 作为 \(C\)-双模的一个不可分解直和分解。它的各项为双边理想，不同项之间的乘积为零。将平方为零的项并为 \(Z\)，其余项记为 \(I_\alpha\)，于是
\[
            J=Z\oplus\bigoplus_{\alpha} I_\alpha,\qquad I_\alpha^2\ne0 .
\]
由于 \(JZ=ZJ=0\)，构成 \(Z\) 的各项都是简单双模。对于有整数分次的有限维空间 \(V\)，记 \(w(V)=\sum_d d\dim_k V_d\)。

以下两个条件等价。

1. 存在自入射代数 \(A'\)，socle 商同为 \(C\)，在此标记下的置换仍为 \(\pi\)，且 \(A'\) 有一个整数分次和一个集中在非零次数的 Frobenius 泛函。
2. 对某个上述分解，每个 \(E\oplus I_\alpha\) 都有一个整数分次，使 \(E\) 在零次，\(I_\alpha\) 为分次理想，且 \(w(I_\alpha)\ne0\)。各项的分次可以独立选取。

第 1 节的定理在条件 2 下仍成立。**条件 2 不涉及 \(\pi\)。** 因而只要同一个商 \(C\) 存在任意一种自入射实现有非零次数的齐次 Frobenius 泛函，那么每一种 tame 自入射实现都满足计数结论。具体做法是先用前者从条件 1 推出 2，再用后者的置换从 2 推出 1。这样没有把不同置换的两端的合冲或系统直接等同。若 \(C\) 有正分次，则可以取各项上的正分次，所得 \(A'\) 也有正分次。若只有某些 \(I_\alpha\) 能分次，则须对其余非零平方的项另作检查。

先说明任给 \(C\) 的整数分次且 \(E\) 在零次，可取由分次理想组成的上述分解。乘法群 \(k^\times\) 的分次缩放在 \(J\) 的普通不可分解双模直和项的有限个同构类上作用。因 \(k^\times\) 可除，此作用平凡。因此每个直和项在 \(C\otimes_k C^{\mathrm{op}}\) 的相应分次下都可分次。具体地，可用[重复范畴提升论证 §2](稳定AR猜想-Euclidean型与tubular型的有限weak-SMS.md) 中的广义特征空间构造，只需所有分次缩放均保持模的同构类。对于某一项的分裂映射 \(i,p\)，有 \(1=\sum_d p_{-d} i_d\)。由普通自同态环的局部性，某个 \(p_{-d} i_d\) 可逆。故可劈出该项的一个分次平移，分次补空间上继续归纳即可。

## 3. 配对在各直和项上的限制

写 \(L=\operatorname{soc}A=\bigoplus_i ks_i\)，其中 \(s_i\in e_i L e_{\pi i}\)。将顶点提升到 \(A\)，并取逐角线性截面 \(J\to\operatorname{rad} A,\ x\mapsto\widetilde x\)。在 \(A\) 上取各 \(s_i\) 系数之和为 \(\lambda\)，令它在 \(E\) 和截面上为零。由于每个非零右理想包含某个 \(ks_i\)，这是 Frobenius 泛函。于是
\[
           b(x,y)=\lambda(\widetilde x\widetilde y),\qquad x,y\in J
\]
为完美配对。若 \(b(x,J)=0\)，则右理想 \(\widetilde x\operatorname{rad} A\) 在 \(\ker\lambda\) 内，故为零，从而 \(x=0\)。此外
\[
 b(xc,y)=b(x,cy)\quad(c\in C),\qquad
 b(e_iJe_j,e_hJe_l)=0\ \text{除非 } j=h,\ l=\pi i.               \tag{1}
\]
令 \(\nu\) 为 \(\lambda\) 的 Nakayama 自同构在 \(C\) 上诱导的自同构，约定 \(\lambda(rs)=\lambda(s\nu(r))\)。逐角选取的 \(\lambda\) 给出 \(\nu(e_i)=e_{\pi i}\)。因 \(b(cx,y)=b(x,y\nu(c))\)，有 \(C\)-双模同构
\[
             J\longrightarrow D(J_\nu),\qquad x\longmapsto b(x,-),
\]
其中 \(D=\operatorname{Hom}_k(-,k)\)，下标表示右作用扭曲。

对 \(I=I_\alpha\)，\(b|_{I\times I}\) 非退化。事实上把上面同构在 \(I\) 上的限制按靶的直和分解投影，再同逆同构的相应分量复合，所得自同态之和为 \(1_I\)。投向 \(D(K_\nu)\) 的分量在 \(K\ne I\) 时杀掉 \(I^2\)，因为 \(b(I^2,K)=b(I,IK)=0\)。故这些复合都不可逆。由局部性，经 \(D(I_\nu)\) 的复合可逆，两侧维数相等即得断言。此处 \(I_\nu\) 的底向量空间为 \(I\)，无需事先知道 \(\nu(I)=I\)。

同样 \(b|_{Z\times Z}\) 非退化。令 \(W=\{x\in J:xJ=0\}\)。它也是 \(\{x\in J:Jx=0\}\)，因为在 \(A\) 中这两个条件分别等价于从左、从右零化根基平方，而根基平方在 Nakayama 自同构下不变。由结合律和非退化性，\(W\) 在两个方向的正交空间都是 \(J^2\)。每个 \(W\cap I_\alpha\) 包含在 \(I_\alpha^2\) 内，否则可逐角劈出一个不在平方内且被根基双侧零化的简单双模直和项。这与不可分解性矛盾。因此 \(W=Z\oplus(W\cap J^2)\)，由 \(W\) 上配对的根基恰为 \(W\cap J^2\) 即得结论。

这已经证明条件 1 推出条件 2。对 \(A'\) 取齐次顶点及齐次截面，原泛函的次数记为 \(g\ne0\)。根基和 socle 都是分次理想，半单商 \(k^n\) 在零次，故可在零次部分提升顶点，必要时用内自同构将商中的顶点调为指定的一组。每个 \(s_i\) 上的泛函值都非零，故它们都在次数 \(g\)。可改取上述系数泛函，仍齐次。对第 2 节给出的分次直和分解限制配对可得 \(2w(I_\alpha)=g\dim I_\alpha\)。

## 4. 使配对齐次

现在设条件 2 成立，固定 \(I=I_\alpha,\ R=E\oplus I\)。限制在 \(I\) 上的完美配对给出可逆线性变换 \(\theta\)，满足
\[
                 b(x,y)=b(y,\theta(x))\qquad(x,y\in I).
\]
由 \(b(xx',y)=b(x,x'y)=b(x'y,\theta(x))=b(y,\theta(x)\theta(x'))\)，它保持乘法。由 (1) 得 \(\theta(e_i I e_j)=e_{\pi i} I e_{\pi j}\)，故令 \(\theta(e_i)=e_{\pi i}\) 可延拓为 \(R\) 的自同构。因而 \(I\cong D(I_\theta)\) 作为 \(R\)-双模。\(I\) 仍为不可分解 \(R\)-双模，因为其余各项在它上面的作用为零。

下面要同时选一个分次和一个置换顶点如 \(\theta\) 的自同构 \(\sigma\)，使 \(\sigma\) 保次数，且 \(I\cong D(I_\sigma)\)。并不要求原来的 \(\theta\) 保次数。

令 \(H\) 为 \(R\) 的逐个固定 \(e_i\) 的代数自同构群，令
\[
      K=\{h\in H:I_h\cong I\ \text{作为 }R\text{-双模}\}.
\]
\(K\) 是闭正规子群。闭性也可从代数群
\[
 \{(h,u)\in H\times\operatorname{GL}(I):
            u(a x c)=a u(x)h(c)\ \text{对所有 }a,c\in R,\ x\in I\}
\]
投影到 \(H\) 的像得到。代数群同态的像是闭子群。用 \(h\) 同时变换左右作用即得正规性。对 \(h\in H\)，将配对的两个变量同时用 \(h^{-1}\) 变换，得 \(I\cong D(I_{h\theta h^{-1}})\)。与 \(I\cong D(I_\theta)\) 比较，再将右作用同时扭回，得
\[
                     h\theta h^{-1}\theta^{-1}\in K.              \tag{2}
\]

设 \(\gamma:k^\times\to H\) 给出条件 2 的分次。取含 \(\gamma(k^\times)\) 的极大环面 \(T\)。因为 \(\theta\) 置换顶点，它正规化 \(H\)。由 (2)，\(T\) 和 \(\theta T\theta^{-1}\) 都是 \((KT)^\circ\) 中的极大环面。由[极大环面的共轭性，Milne, Theorem 17.10](https://www.jmilne.org/math/Books/iAG2022.pdf)，可取 \(u\in K\)，使 \(\sigma=u\theta\) 正规化 \(T\)。确实，将一个共轭元写为 \(tu\) 后可去掉 \(t\in T\)。因 \(I_u\cong I\)，有 \(I_\sigma\cong I_\theta\)。

共轭作用 \(\sigma|_T\) 有有限阶 \(a\)，因为它置换 \(T\) 在忠实表示 \(R\) 上的有限个权。取
\[
           \gamma'(t)=\prod_{j=0}^{a-1}\sigma^j\gamma(t)\sigma^{-j}.
\]
各因子均在 \(T\) 内，故乘积是一参数子群，并且与 \(\sigma\) 交换。行列式表明新的总权重为 \(a w(I)\ne0\)。若原来所有权均为正，则这些可同时对角化的因子在 \(I\) 上的权仍全为正，故新分次也为正。

现在 \(I\) 与 \(D(I_\sigma)\) 都是分次双模。将一个普通双模同构及其逆按次数分解，由自同态环局部，同构的某个齐次分量仍是同构。它给出一个完美配对 \(b_\alpha\)，满足 (1)，并且仅在两个新次数之和为某个整数 \(d_\alpha\) 时取非零值。由维数配对，
\[
                   d_\alpha\dim I=2a w(I)\ne0 .
\]
必要时反转次数，便可令所有 \(d_\alpha>0\)。

## 5. 重作 socle 中的乘法

取所有 \(d_\alpha\) 和 \(2\) 的一个正公倍数 \(g\)。将 \(I_\alpha\) 的分次乘上 \(g/d_\alpha\)，令 \(Z\) 全在次数 \(g/2\)。不同理想间乘积为零，这给出 \(C\) 的一个分次。取各 \(b_\alpha\) 与 \(b|_{Z\times Z}\) 的正交直和为 \(b'\)。它满足 (1)，非退化且齐次，次数为 \(g\)。

在 \(E\oplus J\oplus L\) 上保留 \(E\) 的作用，令 \(LJ=JL=L^2=0\)。对 \(x\in e_iJ e_j,\ y\in e_jJ e_h\)，规定
\[
          x*y=xy+b'(x,y)s_i ,
\]
右侧 \(xy\) 在 \(C\) 中计算。其余不相接的乘积为零。(1) 保证顶点相容性和结合律。令 \(L\) 集中在次数 \(g\)，所得代数 \(A'\) 就是分次代数。各 \(s_i\) 系数之和在 \(E,L\) 间及 \(J,J\) 间都给出完美配对，故为次数 \(g\) 的 Frobenius 泛函。于是 \(A'\) 自入射，socle 为 \(L\)，置换为 \(\pi\)。这也包含 \(J=0\) 的情形。

## 6. 传回原代数

若 \(A\) 是 tame，则其商 \(C\) tame，\(A'\) 也 tame。事实上 \(A'\) 的不可分解模除了有限个投射模以外，恰为 \(C\) 的不可分解模。由[有限 weak SMS 与 socle 变形 §§2–4](稳定AR猜想-有限weak-SMS与socle变形.md)，两端在普通 \(C\)-模上有相同的有限 weak SMS，也有相同的 SMS。给定 \(A\) 的一个有限 weak SMS，先用[生成性定理](稳定AR猜想-tame自入射代数的有限weak-SMS.md) 得到一个 SMS。将它放在 \(A'\) 上后，由[项目的分次计数 §9](SMS方向研究记录.md) 及[SMS 实现论证 §1](稳定AR猜想-自入射代数的零根基余中心归约.md)，项数为 \(s(A')=s(A)\)。[Koenig–Liu, Theorem 3.2 和 Corollary 2.8](https://arxiv.org/pdf/1009.1427) 给出普通稳定等价下对端非投射单模的像所需的生成性。因而无需假设给定等价为 Morita 型，也无需证明 \(A,A'\) 稳定等价。

若 \(C\) 由零次和一次生成，还有一个[不使用代数群共轭性的直接构造](稳定AR猜想-socle商按根基层分次的tame自入射代数.md)。两个构造均不要求把原乘法本身做成齐次乘法。

## 7. 直接从分次 SMS 出发复核计数

这里给出第 6 节所需的分次计数的另一种证明。只将给定的 SMS 和投射模提升，不需要为伙伴代数或等价双模选分次。只用一次有限覆盖。仍使用[项目的 SMS 实现论证 §1](稳定AR猜想-自入射代数的零根基余中心归约.md)，用它的地方是第 8 节计算无分次逆矩阵的一个主块。

暂记上面的 \(A'\) 为 \(R\)，其 Frobenius 泛函支撑在次数 \(g>0\)。记普通 Nakayama 函子为 \(N\)，它由保次数的 Nakayama 自同构扭曲给出。保次数扭曲记作 \(N^0\)，分次 Nakayama 函子为 \(N^0\langle-g\rangle\)，其中 \(\langle b\rangle\) 将支撑提高 \(b\)。设 \(\mathcal S=\{X_1,\ldots,X_t\}\) 为 SMS。由[开轨道及分次提升](稳定AR猜想-Euclidean型与tubular型的有限weak-SMS.md) 可取每个 \(X_j\) 的分次提升，最低次数归零。由 [Jin, Theorem 5.3](https://arxiv.org/pdf/1812.03737) 及稳定 Serre 函子为 \(\Omega N\)，\(N\) 置换 \(\mathcal S\)。无投射项代表的稳定同构是普通同构。由齐次分量和局部性，最低次数归零后 \(N^0\) 也按相同置换作用在这些提升上，无额外平移。普通不可分解投射模也如此，这里把生成元放在零次。将两组上的置换统记为 \(\rho\)。

取 \(m\) 是 \(\rho\) 阶的正倍数，令 \(q=gm\)，作 \(q\) 层覆盖 \(R'\)。第 \((r,s)\) 块为所有 \(R_d\) 满足 \(d\equiv s-r\pmod q\) 的直和，层号模 \(q\) 取值。写 \(\bar r\) 为 \(r\) 除以 \(g\) 的最小非负余数。给这块中原次数为 \(d\) 的元赋新次数
\[
                  (\bar r+d-\bar s)/g .
\]
这是乘法可加的整数。在 \((r,r+g)\) 块上取原泛函并对 \(r\) 求和，即得支撑在新次数一的 Frobenius 泛函。原次数 \(d\) 的 \((r,s)\) 块与原次数 \(g-d\) 的 \((s,r+g)\) 块完美配对。此覆盖是平衡的 Galois 覆盖，故 \(R'\) tame，见 [de la Peña–Redondo, Theorem 0.2(b)](https://arxiv.org/pdf/0803.4442)。覆盖不要求特征与 \(q\) 互素。

对上述每个分次模 \(T\)，取 \(q\) 个模 \(T^{(r)}\)。把原次数 \(d\) 的部分放在 \(s=r+d\bmod q\) 层，赋新次数 \((\bar r+d-\bar s)/g\)。各投射模的这些提升正是 \(R'\) 的全部不可分解投射模。各 \(X_j\) 的这些提升构成 \(R'\) 的 SMS，记为 \(\mathcal X\)。事实上，忘掉层号后，稳定 Hom 按模 \(q\) 的次数分解，故正交性成立。对任一带层号的模，忘掉层号后的非零稳定对象可在 \(R\) 上用 \(\mathcal S\) 作长度为 \(n\) 的扩张滤过。取到某一项的非零稳定映射的一个非零齐次分量，提升为到相应 \(X_j^{(r)}\) 的映射。其纤维忘掉层号后有长度至多 \(n-1\) 的滤过，见 [Dugas, Lemmas 2.6–2.7](https://arxiv.org/pdf/1207.7338)。由此归纳，零对象的情形用稳定 Hom 分解即可。覆盖上保新次数的 Nakayama 扭曲置换这两组提升，作用为
\[
                         (r,T)\longmapsto(r-g,\rho T).
\]
确实，覆盖代数的 Nakayama 自同构把块移到 \((r+g,s+g)\) 并对元素施加原来的自同构。因 \(\overline{r-g}=\bar r\)，扭曲后的分次没有附加平移。所有轨道的长度恰为 \(m\)。故两组上的轨道数分别是 \(g\,s(R)\) 和 \(g\,t\)。

## 8. 比较两个不动空间的维数

以下都在 \(R'\) 上。依次列出上节两组分次模 \(T_i\)，先投射模，后 \(\mathcal X\)。用 \(\mathcal P\) 表示经投射模分解的映射，约定次数 \(d\) 的映射将模的次数提高 \(d\)。置
\[
 w_T(Y)_i=\sum_d\dim_k\mathcal P(T_i,Y)_d z^d,\qquad
 H(z)_{ij}=w_T(T_j)_i .
\]
设 \(P\) 为上节末尾的置换矩阵，按列作用。则
\[
       H(z^{-1})^{\mathsf T}=z^{-1} H(z)P,\qquad PH(z)=H(z)P.       \tag{3}
\]
事实上，若 \(P_X\to X\to I_X\) 由投射盖和内射包络给出，则 \(\dim\mathcal P(X,Y)_d\) 为 \(\operatorname{Hom}(I_X,Y)_d\to\operatorname{Hom}(P_X,Y)_d\) 的秩。取投射 Nakayama 对偶，得到 \(\operatorname{Hom}(Y,N^0P_X)_{1-d}\to\operatorname{Hom}(Y,N^0 I_X)_{1-d}\) 的秩。它等于 \(\dim\mathcal P(Y,N^0X)_{1-d}\)。同时扭曲源和靶保次数，故也有第二式。

**Laurent 矩阵可逆。** 对任一分次短正合列 \(0\to U\to V\to W\to0\)，有
\[
  w_T(V)-w_T(U)-w_T(W)
    =\left(\operatorname{Hilb}\ker\big(
          \underline{\operatorname{Hom}}(T_i,U)
             \longrightarrow\underline{\operatorname{Hom}}(T_i,V)\big)\right)_i . \tag{4}
\]
对普通 Hom 和稳定 Hom 分别取长正合列，比较到 \(\operatorname{Ext}^1(T_i,U)\) 的相同像即得。对每个分次 \(Y\)，\(w_T(Y)\) 属于 \(H(z)\) 的 Laurent 列模。若 \(Y\) 非零稳定，取某个 \(X\in\mathcal X\) 到 \(Y\) 的非零齐次稳定映射，适当平移 \(X\)。可取这样的映射，因为 SMS 给出扩张滤过，取最短滤过的首项即可。添入分次投射内射项使它成为单射。由正交性，(4) 的右侧为零，由 [Dugas, Lemma 2.6](https://arxiv.org/pdf/1207.7338) 的对偶，余核的无分次滤过长度严格下降。归纳即得所需结论，投射模的情形由定义成立。

现在对每个 \(X\in\mathcal X\) 取 \(0\to X\to I_X\to\Omega^{-1}X\to0\)。由 (4) 得所有下部标准基都在列模中。再取各个顶点单模的 \(w_T\)，上部正好是各个标准基，扣除下部即可。因此 \(H(z)\) 在 \(\mathbb Z[z,z^{-1}]\) 上可逆。

**无分次的逆矩阵。** 由[SMS 实现论证 §1](稳定AR猜想-自入射代数的零根基余中心归约.md)，有一个无半单块的基本自入射代数 \(B\) 及正合函子 \(G:\mathrm{mod}\,B\to\mathrm{mod}\,R'\)，它保持投射、诱导三角稳定等价，且将 \(B\) 的单模 \(S_j\) 送到无投射项的 \(X_j'\in\mathcal X\)。本处只用这些性质。稳定等价交换 Serre 函子和悬移，所以 \(P\) 在下部对应 \(B\) 的 Nakayama 函子对单模的置换。由 [Krause](https://ems.press/journals/cmh/articles/193)，\(B\) 仍 tame。

把 (4) 在 \(z=1\) 时分别用于 \(B\) 上的短正合列及其 \(G\) 像。上部对投射源可加，下部的右侧由稳定等价逐项相同。因此沿组成列归纳，得
\[
 w_T(GY)|_{z=1}-\sum_j[Y:S_j]w_T(GS_j)|_{z=1}
       =\binom{0}{(\dim_k\mathcal P_B(S_i,Y))_i}.
\]
取 \(Y\) 为各个不可分解投射模。设 \(C_B\) 按列记录投射模的组成重数，\(\Pi_B\) 按列记录投射模的 socle 置换，\(L_G\) 按列记录各投射模像的投射重数。则
\[
       H(1)\binom{L_G}{-C_B}=\binom{0}{\Pi_B}.
\]
所以 \(H(1)^{-1}\) 的右下块为 \(-C_B\Pi_B^{-1}\)。

**Tame 性及签名。** 任何 tame 自入射代数的 Cartan 型在 Nakayama 不动空间上半正定。这里用 [Asai–Iyama, Proposition 6.5(b)](https://arxiv.org/pdf/2112.14908) 的 \(E\)-tame 性。具体地，对整数不动向量 \(v=[P^+]-[P^-]\)，取无公共项的两项投射模。它们在 Nakayama 函子 \(N\) 下各自不变至同构。在从 \(P^-\) 到 \(P^+\) 的呈示空间中取一般的一对 \(f,h\)，对应两项复形 \(T_f,T_h\)。可同时令
\[
 \operatorname{Hom}_{K^b}(T_f,T_h[1])=0,\qquad
 \operatorname{Hom}_{K^b}(T_h,NT_f[1])=0 ,
\]
因为第二个条件是第一个稠密开条件在 \((f,h)\mapsto(h,Nf)\) 下的逆像。第二个空间对偶于 \(\operatorname{Hom}_{K^b}(T_f,T_h[-1])\)。故 \(v^{\mathsf T}Cv=\chi(T_f,T_h)=\dim\operatorname{Hom}_{K^b}(T_f,T_h)\ge0\)。再由有理缩放和连续性即得实数情形。

记 \(V=V_1\oplus V_2\) 为 \(P\) 在上、下坐标上的实不动空间的直和，取通常实内积。由 (3) 及可逆性，
\[
     e^{-i\theta/2}H(e^{i\theta})\big|_{V_{\mathbb C}},
                      \qquad 0\le\theta\le2\pi
\]
为连续非退化 Hermitian 矩阵族。首尾互为负，故 \(H(1)|_V\) 的正负惯性指数相同，记为 \(s,s\)。在 \(V_1\) 上它给出 \(R'\) 的 Cartan 限制型，因而半正定。\(V_1\) 关于该型的正交补为 \(H(1)^{-1}(0,V_2)\)，在 \(V_2\) 参数下其限制型为 \(-C_B\) 的不动限制，因为 \(\Pi_B\) 在 \(V_2\) 上恒等。故正交补半负定。这样 \(\dim V_1,\dim V_2\) 各至多为 \(s\)，而两者之和为 \(2s\)。由第 7 节得到
\[
                   g\,s(R)=\dim V_1=\dim V_2=g\,t .
\]
这证明了计数。论证允许两端的 Cartan 矩阵奇异。
