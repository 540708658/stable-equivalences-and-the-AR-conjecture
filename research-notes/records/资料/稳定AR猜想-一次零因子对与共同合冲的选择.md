# 一次零因子对与共同合冲的选择

2026 年 12 月 13 日。设 \(A\) 是代数闭域 \(k\) 上的交换局部自入射代数，Hilbert 函数为 \((1,r,r,1)\)，\(r\ge3\)。令 \(V=\mathfrak m/\mathfrak m^2,\ W=\mathfrak m^2/\mathfrak m^3\)，\(\mu:V\otimes V\to W\) 为乘法。由 Frobenius 对偶，\((0:_A\mathfrak m^2)=\mathfrak m^2\)。设有无投射直和项的完整 SMS，记其成员为 \(U_i\)，假设成员数 \(b>1\)。记
\[
  M_{n,i}=\Omega^n U_i,\qquad T_{n,i}=\operatorname{top}M_{n,i},\quad
  L_{n,i}=\mathfrak mM_{n,i}/\operatorname{soc}M_{n,i},\quad
  S_{n,i}=\operatorname{soc}M_{n,i}.
\]
这三个空间的维数记为 \(t_{n,i},\ell_{n,i},s_{n,i}\)。\(u_{n,i}\) 记录顶中可由被 \(\mathfrak m^2\) 消去的代表给出的子空间的维数，\(v_{n,i}=\dim S_{n,i}/\mathfrak m^2M_{n,i}\)。使用[三层模记录](稳定AR猜想-交换局部代数的三层模与投射分解.md) §§1、4、6、7，尤其全组的缺陷次序及同一标号处的 \(u_{n+1,i}v_{n,i}=0\)。

## 1. 一次元的两个乘法

取 \(\mathcal X\) 为所有满足
\[
    ([x],[y])\in\mathbb P(V)\times\mathbb P(V),\qquad
       \ker\mu(x,-)=ky,\qquad \ker\mu(y,-)=kx                         \tag{1}
\]
的点。下文假设 \(\mathcal X\) 无限。[交换局部端的分裂与三次型 §4](稳定AR猜想-交换局部端的分裂与三次型.md) 所取的一般情形满足这个条件。事实上其中有开集由 \(r\) 个双线性方程和秩的开条件给出，所在分量的维数至少为 \(2(r-1)-r=r-2\)。取 \(x,y\) 的提升时可以使 \(xy=0\) 在 \(A\) 内严格成立。原乘积属于 \(\operatorname{soc}A\)，在 \(y\) 的提升上加一个二次元即可消去，因为 \(x\mathfrak m^2=\mathfrak m^3\)。两理想 \(xA,yA\) 的长度都为 \(r+1\)，从而 \((0:x)=yA,\ (0:y)=xA\)。标准分次时可直接用齐次提升。

记一次元给出的相邻层间映射为
\[
              a_{n,i,x}:T_{n,i}\to L_{n,i},\qquad
              b_{n,i,x}:L_{n,i}\to S_{n,i}.
\]
这两支映射都只依赖一次项。下一条有限性结论不需要分次，也允许改变点 \(([x],[y])\)。

**命题。** 固定 \(n,i\)。若所有 \(p\le n\) 都有 \(u_{p,i}=0\)，则
\[
            \sum_{([x],[y])\in\mathcal X}
                       \dim\ker a_{n,i,x}\ \le\ t_{n,i}.              \tag{2}
\]
若所有 \(p\ge n\) 都有 \(v_{p,i}=0\)，则
\[
            \sum_{([x],[y])\in\mathcal X}
                       \dim\operatorname{coker}b_{n,i,x}
                      \ \le\ s_{n,i}.                                 \tag{3}
\]
和可以理解为对一切有限子集取上确界。故每一式涉及的例外点都只有有限多个。

**证明。** 略去 \(i\)。在极小完全分辨率中，取微分的一次项
\[
                   D_p:T_p\longrightarrow V\otimes T_{p-1}.
\]
按三层模记录 §7，\(\dim\ker D_p=u_p\)。把 \(M_p\) 嵌入上一步的自由模，其 socle 就是该自由模的 socle，\(L_p\) 嵌入该自由模的二次根基层 \(W\otimes T_{p-1}\)。因而
\[
             \ker a_{p,x}=\ker\big((\mu(x,-)\otimes1)D_p\big).
\]
若 \(w\in\ker a_{p,x}\)，则 \(D_p w=y\otimes w'\)。微分相邻复合为零，取二次项得到 \((\mu(y,-)\otimes1)D_{p-1}w'=0\)，即 \(w'\in\ker a_{p-1,y}\)。由 (1) 可继续交换 \(x,y\)。若 \(p\le n\)，\(D_p\) 单射。因此对任意正整数 \(m\)，沿 \(2m\) 步所得的固定单射
\[
     T_n\longrightarrow V^{\otimes 2m}\otimes T_{n-2m}
\]
把 \(\ker a_{n,x}\) 送入
\[
                         k(y\otimes x)^{\otimes m}\otimes T_{n-2m}.    \tag{4}
\]
这是在向量空间中逐次张量一次项得到的映射，不在 \(A\) 内将这些一次项相乘。

对 \(\mathcal X\) 的任意 \(d\) 个不同点，相应的 \(k(y\otimes x)\) 是不同的直线。只要 \(m\ge d-1\)，这些直线的 \(m\) 次张量幂就线性无关。确实，针对其中一点，对其余每一点取一个在该点消失且在目标点不消失的线性泛函，再取这些泛函的张量积，必要时补足到 \(m\) 个因子即可。这一证明在小特征也成立。因此 (4) 中对应的子空间构成直和，原来的各个核也构成直和，得到 (2)。

对偶 \(D_k M_{n,i}\) 的顶为 \(D_k S_{n,i}\)，中层为 \(D_k L_{n,i}\)，相应的 \(a_x\) 就是 \(b_x\) 的转置。对偶交换 \(u,v\) 并反转合冲方向。故 (2) 对对偶模给出 (3)。

## 2. 可以在两个相邻的次数内选取代表

对每个 \(i\) 都可以选 \(n_i\)，使
\[
      u_{p,i}=0\ (p\le n_i),\qquad v_{p,i}=0\ (p\ge n_i),\qquad
                          \max_i n_i-\min_i n_i\le1 .                 \tag{5}
\]
事实上，全组出现 \(v\ne0\) 的所有次数都严格小于出现 \(u\ne0\) 的所有次数。两边各自在相应一端有界。若一边为空，可由三层模记录 §4 的非负整数递推得到所需的界。例如 \(u\) 全为空时，每个 \((R_n)_{ii}\) 每步减少 \(2t_{n,i}v_{n,i}\)，因此 \(v\) 在正端最终为零。若两边都非空，令 \(c\) 为最后出现 \(v\ne0\) 的次数，\(f\) 为最先出现 \(u\ne0\) 的次数。若 \(f\ge c+2\)，在中间选一个共同的次数即可。若 \(f=c+1\)，对 \(v_{c,i}\ne0\) 的项取 \(n_i=c+1\)，对其余项取 \(n_i=c\)。由 \(u_{c+1,i}v_{c,i}=0\) 得 (5)。这里不能从同一标号的乘积为零推出不同标号的乘积为零。

固定满足 (5) 的选择，略去次数 \(n_i\)。由 (2)、(3)，对除有限多个点外的全部 \(([x],[y])\in\mathcal X\)，全组同时满足
\[
                 a_{i,x},a_{i,y}\ \text{单射},\qquad
                 b_{i,x},b_{i,y}\ \text{满射}.
\]
这里也去掉了将有限例外集交换两个坐标所得到的点。因为 \(b_{i,x}a_{i,y}=b_{i,y}a_{i,x}=0\)，得到
\[
                \boxed{\qquad \ell_i\ge t_i+s_i .\qquad}             \tag{6}
\]
代数的三次 socle 消去各非投射不可分解模，所以用 \(xy\in\mathfrak m^3\) 已足以得到这两个复合为零。若各 \(n_i\) 不全相同，本节没有把所取的代表称为新的稳定正交组。

## 3. 不等式的差及其不变性

取上面一个非例外点，并用 §1 的提升使 \(xy=0\)。置 \(X=A/xA,\ X'=A/yA\)。极小投射分辨率以乘 \(x,y\) 交替，且 \(\Omega X\cong X'\)、\(\Omega X'\cong X\)。对任意有限模 \(M\) 有
\[
          \underline{\operatorname{Hom}}_A(X,M)
               \cong (0:_M x)/My ,
   \qquad \dim\underline{\operatorname{Hom}}_A(X,M)
              =\dim M-\operatorname{rank}_M x-\operatorname{rank}_M y .
                                                                        \tag{7}
\]
因为从 \(X\) 到 \(A\) 的映射的像在 \(yA\) 内，经自由模分解的部分恰对应于 \(My\)。同一维数公式交换 \(x,y\) 后不变。由合冲为稳定自等价可知 (7) 的维数不随 \(M\) 的合冲次数而变。由 Serre 对偶及二周期性，反向稳定 Hom 的维数也相同。

对 \(M=M_{n_i,i}\)，乘 \(x\) 的秩恰为 \(t_i+s_i\)。在中层上由顶贡献 \(t_i\) 维，从根基到 socle 又贡献全部 \(s_i\) 维。乘 \(y\) 同理。因此
\[
       h_i:=\dim\underline{\operatorname{Hom}}_A(X,U_i)
              =\ell_i-t_i-s_i,\qquad
              \dim M_{n_i,i}=2(t_i+s_i)+h_i .                         \tag{8}
\]
设这些 \(U_i\) 是 \(F^{-1}S_i^B\)，\(F:\underline{\mathrm{mod}}\,A\to\underline{\mathrm{mod}}\,B\) 为三角稳定等价。则 \(F(X),F(X')\) 的无投射项代表的顶和 socle 都有同一个重数列 \(h=(h_i)_i\)。特别地 \(h\ne0\)，故 (6) 至少有一处严格。若 \(C_{ij}=\dim e_i B e_j\)，两模的组成列之和等于 \(C^{\mathsf T}h\)，因为它们互为合冲。

还有一个不涉及所选非例外点的表达式。恢复任意整数下标 \(p\)，令 \(a'_{p,i}=t_{p,i}+s_{p,i}-\ell_{p,i}\)。三层模记录 §6 的递推给出
\[
     a'_{p+1,i}-a'_{p,i}=2(u_{p+1,i}-v_{p,i}).
\]
将 (8) 以及 (5) 代入，得到
\[
        \min_{p\in\mathbb Z} a'_{p,i}=-h_i,\qquad
        a'_{p,i}=-h_i+
        \begin{cases}
           2\sum_{n_i<q\le p}u_{q,i},&p\ge n_i,\\
           2\sum_{p\le q<n_i}v_{q,i},&p<n_i .
        \end{cases}                                                   \tag{9}
\]
因此每个 \(h_i\) 从全部合冲的三层维数就可读出，也与选择的非例外点无关。

## 4. 中心元零伦的秩

设 \(B\) 如上，采用[中心元与合冲轨道的检测 §11](稳定AR猜想-中心元与合冲轨道的检测.md) 的设定。取 \(0\ne x\in V\) 的提升，取乘 \(x\) 在 \(U_i\) 的极小完全分辨率上的零伦。写 \(p_{n,i}\) 为零伦从 \(T_{n-1,i}\) 到 \(T_{n,i}\) 的秩，\(d_{n,i}=\dim M_{n,i}\)。定义
\[
              \delta_i=d_{0,i}-(2r+2)p_{0,i}.
\]
则有以下整数不等式及整除性
\[
             \boxed{\qquad |\delta_i|\le h_i,\qquad
                                 \delta_i\equiv h_i\pmod2 .\qquad}     \tag{10}
\]
特别地，若对一般点的 \(X=A/xA\) 有 \(\underline{\operatorname{Hom}}_A(X,U_i)=0\)，则 \(d_{0,i}\) 是 \(2r+2\) 的倍数。于是该点的单模类在 \(B\) 的稳定 Grothendieck 群中为零。这里只用 \(F^{-1}\) 将它送到 \([U_i]\) 及 \(A\) 的稳定 Grothendieck 群为 \(\mathbb Z/(2r+2)\)。

**证明。** 先说明零伦的选择。按中心元记录 §11.2，零伦在全部顶上的算子 \(H\) 满足 \(H^2=0\)。取 \(\lambda\in V^*\) 使 \(\lambda(x)=1\)，一次微分相应系数 \(\partial\) 满足 \(\partial H+H\partial=1\)。于是
\[
         p_{n,i}+p_{n+1,i}=t_{n,i},\qquad
         d_{n,i}-(2r+2)p_{n,i}=(-1)^n\delta_i .
\]
同一个 \(x\) 的两种零伦在顶上的差为零。事实上它们的差是提升次数一的链映射，诱导 \(M_{n-1,i}\to M_{n,i}\)。由 Serre 对偶，源是稳定砖时此空间一维，后接到 \(k\) 的模映射后必为零，因为 \(M_{n,i}\) 非单不可分解，任何到 \(k\) 的映射都不是截面。这和路径代数商记录 §4 的 Serre 配对论证相同。故差在顶上为零。各非零 \(x\) 所得整数秩相同，见中心元记录 §11.3 的幂等矩阵论证。也可以先线性选择一次元的提升和相应零伦，将同一论证逐个次数应用。

现固定 (5) 中的 \(n_i\)，取使 §2 的四个秩条件都满足的点 \(([x],[y])\)。将 \(t_i,s_i,\ell_i,p_{n_i,i}\) 简记为 \(t,s,\ell,p\)，\(T,L,S\) 记相应三层。取固定的 \(W\cong V^*\) 使乘法 \(V\otimes W\to k\) 为求值。记
\[
       D:T\to V\otimes S,\qquad H:S\to T,\qquad I=\operatorname{im}H .
\]
来自完全分辨率的两个等式为
\[
 \begin{aligned}
        & (1\otimes H)D H=x\otimes H,\\
        & a\,(1\otimes H)D=a_x,\qquad
                      a:V\otimes T\twoheadrightarrow L,\quad
                      a(v\otimes w)=a_v(w).                           \tag{11}
 \end{aligned}
\]
第一式由 \(H\partial_\lambda H=\lambda(x)H\) 得到。第二式可由乘 \(x\) 在 \(M_{n_i,i}\) 上的分解读出。将 \(M_{n_i,i}\) 嵌入自由内射包，再施零伦后接投射盖，所得为乘 \(x\)。在相邻层上只保留了零伦的常数矩阵 \(H\)。把 \(L\) 嵌入 \(W\otimes S\) 后，\(a(v\otimes w)\) 的表达式为 \((\mu(v,-)\otimes1)D w\)，而 \(b_z\) 是在 \(z\) 处求值。所有这些陈述对对偶模也成立，所用的 \(D,H\) 分别转置。事实上内射包和投射盖在对偶时交换，用对称化迹把自由模的对偶写成自由模，盖到包的复合及零伦因而都转置。

由 \(a_x\) 单射和 (11)，\((1\otimes H)D\) 单射，且它将 \(I\) 映到 \(kx\otimes I\) 并在这两个空间间给出同构。因此
\[
             \big((1\otimes H)D\big)^{-1}(kx\otimes I)=I .            \tag{12}
\]
由 \(b_x\) 满射，对偶模也满足相同的单射条件，故有 (12) 的转置版本。

在 \(L\) 中考虑 \(P=a(V\otimes I)\)。首先 \(a\) 在 \(V\otimes I\) 上单射。若 \(w\in V\otimes I\) 在核中，先将 \(a(w)\) 写在 \(W\otimes S\) 内再施 \(1\otimes H\)，由 (11) 第一式得到 \((\mu(x,-)\otimes1)w=0\)。故 \(w\in ky\otimes I\)，再用 \(a_y\) 单射即得 \(w=0\)。所以 \(\dim P=rp\)。对偶模同样给出 \(L^*\) 中维数为 \(rp\) 的子空间 \(P'\)。由求值配对及 (11) 第一式，\(P\) 与 \(P'\) 之间的配对为
\[
       (v\otimes i,\ z\otimes H^{\mathsf T}\theta)
                          \longmapsto T_A(v,z,x)\,\theta(i),
\]
其中 \(i\in I,\ \theta\in T^*\)，\(T_A\) 是三重乘积给出的三线性型。右边的 \(\theta|_I\) 恰由 \(H^{\mathsf T}\theta\) 决定。由 (1)，此配对秩为 \((r-1)p\)，因此
\[
               \ell\ge rp+rp-(r-1)p=(r+1)p .                          \tag{13}
\]

再看 \(b_y:P\to S\)。其像在 \(S^*\) 中的零化子由下式给出
\[
    \{\eta\in S^*: (1\otimes H^{\mathsf T})D^{\mathsf T}\eta
                                \in kx\otimes\operatorname{im}H^{\mathsf T}\}.
\]
事实上，对 \(a(v\otimes Hs')\) 施 \(b_y\) 再与 \(\eta\) 配对，对所有 \(v,s'\) 取零，等价于这个张量的 \(V\) 分量都在 \(\ker\mu(y,-)=kx\) 内。由对偶的 (12)，该零化子恰是 \(\operatorname{im}H^{\mathsf T}\)，维数为 \(p\)。故 \(b_y|_P\) 的秩为 \(s-p\)。而 (11) 给出 \(a_x(T)\subseteq P\)，它又包含在 \(b_y\) 的核内。因此
\[
                     t\le rp-(s-p),\qquad t+s\le(r+1)p .              \tag{14}
\]
合并 (13)、(14) 及 (8) 得
\[
  \begin{aligned}
      \frac{h_i-(-1)^{n_i}\delta_i}{2}&=(r+1)p-t-s\ge0,\\
      \frac{h_i+(-1)^{n_i}\delta_i}{2}&=\ell-(r+1)p\ge0 .
  \end{aligned}
\]
这就给出 (10)。

## 5. 分次版本

若 \(A\) 有 §1 所用的标准分次，各 \(U_i\) 也有分次提升，则 §§2、4 中的秩界可分别用于每个次数。固定 \(M=M_{n_i,i}\) 的分次提升，按
\[
   T_j=(\operatorname{top}M)_j,\qquad
   L_j=(\mathfrak m M/\operatorname{soc}M)_{j+1},\qquad
   S_j=(\operatorname{soc}M)_{j+2}
\]
取分量。这一节的下标 \(j\) 是内部次数。一次元诱导的 \(a,b\) 各自保持这个下标，\(D:T_j\to V\otimes S_j\) 亦然。对于一次齐次元 \(x\)，完全分辨率上的零伦可取齐次次数一，因为逐项取该次的分量仍满足零伦等式。嵌入自由内射包时，\(S_j\) 对应的自由生成元在 \(j-1\) 次，所以 \(H:S_j\to T_j\)。记其秩为 \(p_j\)。同一幂等矩阵论证逐次适用。把 (13)、(14) 分别用于这些空间，得
\[
         t_j+s_j\le(r+1)p_j\le\ell_j,\qquad
         h_j=\ell_j-t_j-s_j\ge0,\qquad \sum_j h_j=h_i .               \tag{15}
\]
其中 \(t_j,s_j,\ell_j\) 分别为所写三个空间的维数。若 \(h_i=0\)，则每一非空组都满足 \(t_j+s_j=\ell_j=(r+1)p_j\)。这些是相邻层间的等式，未要求 \(M\) 是仅保留相邻层间作用的分次模的直和。

对齐次 \(X=A/xA\)，按映射的实际次数计，\(\underline{\operatorname{Hom}}_A(X,M)\) 的 Hilbert 级数为 \(\sum_j h_j z^{j+1}\)。事实上在 (7) 中核包含于根基，socle 包含于 \(My\)，在中层上得到 \(\ker b_x/\operatorname{im}a_y\)。所以该次数的稳定 Hom 也分别给出 (15) 的差值。

## 6. 三项复形及零化理想

以下假设有对称代数间的 Morita 型稳定等价，\(U_i\) 为另一端全部单模 \(S_i^B\) 的逆像。仍记 \(Y_n=F(k[n])\)，所有稳定像均取无投射项代表。对每个固定次数 \(n\)，取实现 \(F\circ[n]\) 的约化正合张量函子及其双伴随 \(G\)。暂将这个普通张量函子写作 \(F_n\)，于是
\[
                   F_n(k)=Y_n,\qquad G(S_i^B)=M_{n,i}.
\]
选择的 \(F_n\) 只需在稳定范畴实现相应移位，不把移位本身当成普通模范畴的正合函子。

先假设 (5) 中所有 \(n_i\) 可取同一个 \(n\)。对上面任一非例外点及 \(X=A/xA\)，令 \(Z\) 为 \(F_n(X)\) 的无投射项部分。则存在普通模复形
\[
            0\longrightarrow Y_{n-1}
             \longrightarrow Y_n^{\,r-1}
             \longrightarrow Y_{n+1}\longrightarrow0                  \tag{16}
\]
在左右两端正合，中间同调同构于 \(Z\)。将 \(X\) 换为 \(X'\) 也成立。特别地，\(J_n=\operatorname{ann}_B Y_n\) 同时消去 (16) 的全部模和这两个中间同调。

**证明。** 令 \(E=\mathfrak m X\)。\(X\) 的 Hilbert 函数为 \((1,r-1,1)\)，且 socle 恰为二次层。事实上二次层是 \(\mathfrak m^2/(xA\cap\mathfrak m^2)\) 的一维商，乘法配对在一次层上由 \(T_A(y,-,-)\) 降到 \(V/kx\) 给出，按 (1) 非退化。用到两个短正合列
\[
             0\to k\to E\to k^{\,r-1}\to0,\qquad
             0\to E\to X\to k\to0 .
\]
对 \(M=M_{n,i}\)，从 \(M\) 到 \(E\) 的投射分解映射恰是从顶到 socle 的全部映射。包含于此空间是因为 \(M\to A\) 的像在 \(\mathfrak m\) 中，\(\mathfrak m^2 E=0\)。反向只要验证这些映射在顶上没有共同的非零核向量。若 \(w\in T\) 被它们消去，使用内射包上任意坐标投影再将 \(1\) 送到 \(E\) 中一次层任意元素，由上述非退化性得到 \(D w\in kx\otimes S\)。于是 \(a_y(w)=0\)，故 \(w=0\)。

双伴随在经投射模分解的映射空间上也给出同构。因此 \(F_n(E)\) 中 \(e_iB\) 的投射直和项重数为 \(t_i\)，并且 \(Y_n\to F_n(E)\) 在 socle 上的像正好是这些投射项的全部 socle。这里使用 \(B\) 对称，从单模到无投射项模的映射若经投射分解就为零。因而可写 \(F_n(E)=P\oplus K\)，其中 \(P\) 是 \(Y_n\) 的内射包，\(K\) 无投射项，而且 \(Y_n\to P\) 为本质单射。由第一列得到
\[
                        0\to K\to Y_n^{\,r-1}\to Y_{n+1}\to0 .
\]

再看 \(F_n(X)\) 中的投射重数。由 (7) 或直接算 \(\mathcal P_A(X,M)=My\)，重数恰为 \(t_i+s_i\)。第二列中先把 \(P\) 的包含劈出。所得短正合列为
\[
                 0\to K\longrightarrow Z\oplus P'
                            \xrightarrow{q}Y_n\to0 ,
\]
其中 \(P'\) 的第 \(i\) 种重数为 \(s_i\)。对任意 \(Y_n\to S_i^B\)，沿 \(q\) 拉回所得的映射经投射模分解。事实上在原列中由伴随计算，对应于 \(X\to k\to M_{n,i}\)，像在 \(\operatorname{soc}M_{n,i}\subseteq M_{n,i}y\)，故由 (7) 确实经投射分解。因而 \(q\) 在 \(Z\) 上的限制落在 \(\operatorname{rad}Y_n\) 内。于是 \(P'\to Y_n\) 满，按各重数知为投射盖。将 \(K\) 投影至 \(Z\) 便得
\[
                     0\to Y_{n-1}\to K\to Z\to0 .
\]
与上一个含 \(K\) 的短正合列合起来得到 (16)。这里分别用到了两次投射重数的计算，未假定一个注入和一个满射可以在任意给定的投射项分解中同时化为标准形。

## 7. 两端的零化理想

不要求统一选择次数。对 \(Y_n\) 的零化理想仍记 \(J_n\)，有
\[
          v_n=0\Longrightarrow J_n\subseteq J_{n-1},\qquad
          u_n=0\Longrightarrow J_n\subseteq J_{n+1}.                 \tag{17}
\]
取 \(\operatorname{Ext}^1_A(k,k)=V^*\) 的一组基。移位并用 \(F\) 送到 \(B\) 端，取普通代表，组成 \(Y_{n-1}\to Y_n^r\)。它在第 \(i\) 种 socle 上是
\[
       T_{n-1,i}^*\longrightarrow (T_{n,i}^*)^r,
\]
即 \(D_{n,i}\) 的各系数转置排成一列。这是因为从顶到 \(k\) 的映射先取一次合冲再接 \(\mathfrak m\to k\)，正好读取微分的一次项。故 \(v_n=0\) 时它在 socle 上单射，进而是单射。对 \(Y_n^r\to Y_{n+1}\) 用同一组一次扩张。在顶上取对偶后，由 Serre 配对，所求单射等价于各 \(D_{n,i}\) 单射。确切地说，\(\underline{\operatorname{Hom}}(Y_{n+1},S_i^B)\) 对偶于 \(\underline{\operatorname{Hom}}(S_i^B,Y_n)\)，所以前合成的对偶就是刚才的后合成排成一行。故 \(u_n=0\) 时第二个普通模映射为满射。这证明了 (17)。

若 \(u_n=v_n=0\) 对全部 \(n\) 成立，则全部 \(J_n\) 相等。若只有有限多个次数有非零缺陷，两个方向上各自最终相等。按 §2 中的次序，只要 \(u_n=v_{n+1}=0\) 就有 \(J_n=J_{n+1}\)，特别包括 \(f=c+1,\ n=c\) 这种不能用统一次数的情形。

## 8. 统一次数失败时确有可检测的箭

设 §2 的 \(f=c+1\)，令 \(n=c\)。选 \(i,j\) 使 \(u_{n+1,i}>0,\ v_{n,j}>0\)。必有 \(i\ne j\)。记 \(M=M_{n+1,i},\ N=M_{n,j}\)。在 \(\operatorname{top}M\) 中取由被 \(\mathfrak m^2\) 消去的代表给出的子空间 \(U\)，在 \(\operatorname{soc}N\) 中取 \(\mathfrak m^2N\) 的补空间 \(V'\)。选顶到 \(U\) 的线性收缩。于是每个 \(\psi:U\to V'\) 给出一个 \(M\to N\) 的映射，它通过若干个 \(k\) 的直和分解。

对除有限例外点外的 (1) 中所有点，这些映射诱导的作用
\[
 \operatorname{Hom}_k(U,V')\longrightarrow
 \operatorname{Hom}_k\bigl(\underline{\operatorname{Hom}}_A(X,M),
                            \underline{\operatorname{Hom}}_A(X,N)\bigr)
                                                                        \tag{18}
\]
是单射。确实，由 (3) 及 \(p\ge n+1\) 时 \(v_p=0\)，\(b_{n+1,i,x}\) 满。给 \(U\) 中向量取代表 \(m\)，则 \(mx\) 在 socle 内，故可减去一个根基元使其被 \(x\) 消去。因 \(My\subseteq\mathfrak m M\)，(7) 的源可映满 \(U\)（使用上述收缩）。另一方面，由 (2) 及 \(p\le n\) 时 \(u_p=0\)，\(a_{n,j,y}\) 单射。因此 \(Ny\cap\operatorname{soc}N\subseteq\mathfrak m^2N\)，使 \(V'\) 在 (7) 的靶中单射。二者合起来就是 (18)。

所以[路径代数商记录](稳定AR猜想-单模像的子模与路径代数商.md) 中 \(E^{n+1}_{ij}\) 至少有 \(u_{n+1,i}v_{n,j}\) 维，而且在这一个子空间上，二周期模能检测所有非零箭。尤其 \(h_i\ge u_{n+1,i},\ h_j\ge v_{n,j}\)。这些箭方向为 \(i\to j\)，仅由此构造不能形成有向圈，因为两端标号集不交。

这还说明 §6 的零化结论不能原样用于相邻次数的选择。令 \(Z=F(X[n+1])\)，则 (18) 就是沿相应的箭从 \(\underline{\operatorname{Hom}}_B(Z,S_i^B)\) 到 \(\underline{\operatorname{Hom}}_B(Z,S_j^B[1])\) 的非零作用。把任一非零箭取进路径代数商记录 §1 所选的箭基，记该商的核为 \(K\)。若 \(\operatorname{tr}_B(\Omega Z)\) 包含于这个商的核，则 \(Z\) 的投射盖模去该核后仍在此商上给出投射模 \(Z/ZK\)。于是沿这个箭的二层模 \(E\to S_i^B\)，所有 \(Z\to S_i^B\) 都可提升，矛盾。所以 \(\operatorname{tr}_B(\Omega Z)\) 不包含于该核。此核包含 \(\operatorname{tr}_B Y_n\)，由对称性取正交补知 \(J_n\) 不包含于 \(\operatorname{ann}_B\Omega Z\)。用 \(X'\) 也能作同样的论证。这里的对照是条件性的，尚未构造真正的错数例子。
