# 特征零完全交上的稳定砖与偏导算子

2026 年 12 月 15 日。目标是得到合冲轨道的结论。这里不使用可光滑化提供的计数，也不假定代数本身有正分次。

**命题。** 设 \(k\) 为特征零代数闭域，\(A\) 为嵌入维数 \(r\ge3\) 的有限维交换局部完全交 \(k\)-代数。若 \(M\) 是不含投射直和项的稳定砖，且对每个 \(N=\Omega^n M\) 都有
\[
                     N\longrightarrow k\longrightarrow N[1]
                         \quad\text{的所有复合为零},                   \tag{1}
\]
则 \(M\cong\Omega^j k\) 对某个 \(j\in\mathbb Z\) 成立。以下证明取嵌入维数 \(r\ge3\)。嵌入维数一直接用单列模，二时[标量扩张篇](稳定AR猜想-用Koszul复形的标量扩张消去收缩.md)给出下面的轨道和扩张结论，暂不在二时引用这里关于 (1) 本身的断言。

**推论。** 对上述任意嵌入维数，有限 weak SMS 和按包含极大的有限稳定正交砖族均恰为 \(\{\Omega^j k\}\)。任何含合冲轨道外稳定砖的有限稳定正交砖族均可继续扩大。没有非投射刚性稳定砖。普通稳定等价保持本端的非投射单模数一，自入射端间的 Morita 型稳定等价在去掉半单块并基本化后，经合冲移位由普通 Morita 等价诱导。

证明的起点是关系空间到 \(M\) 的负一次 Tate 自扩张的一条线性映射。它的核至少有 \(r-1\) 维。每个核方向在 \(\widehat{\operatorname{Ext}}_A^*(M,k)\) 上给出一个偏导算子。这些偏导不必彼此交换，但足以把高次扩张模中的全部关系化到同一变量的幂。最后用三角和稳定砖条件排除这些关系。

## 1. 二次上同调算子和完全分辨率

写
\[
    Q=k[[X_1,\ldots,X_r]],\qquad \mathfrak n=(X_1,\ldots,X_r),
      \qquad A=Q/I,\qquad I=(f_1,\ldots,f_r)\subseteq\mathfrak n^2
\]
为完全交的极小表示。用小写 \(x_i\) 表示 \(X_i\) 的像，\(\mathfrak m=J(A)\)。用 \(P\) 表示 \(M\) 的极小完全自由分辨率，\(P_n\) 的微分 \(d\) 使下标减一，\(\operatorname{coker}d_1=M\)。记 \(T_n=P_n/\mathfrak m P_n\)，
\[
 E(M)=\bigoplus_{n\in\mathbb Z}\widehat{\operatorname{Ext}}_A^n(M,k)
              =\bigoplus_n D_k T_n,\qquad
             D_k=\operatorname{Hom}_k(-,k).
\]
以下对任意无投射项模也使用该记号。取 \(R=\operatorname{Ext}^*_A(k,k)\)，次数非负，按靶上复合给出 \(E(M)\) 的左作用，即 \(a\) 作用于 \(b:M\to k[n]\) 取 \(a[n]b\)。写 \([1]=\Omega^{-1}\)。

将微分矩阵逐项提升到 \(Q\)，写
\[
                       \widetilde d^{\,2}=\sum_j f_j\widetilde t_j .
\]
由于正则列的关系由 Koszul 关系生成，\(t_j=\widetilde t_j\bmod I\) 唯一确定，且比较 \(\widetilde d\) 与其平方的乘积得 \(d t_j=t_j d\)。对任一提升的次数 \(b\) 的链映射 \(F:P\to P'\)，设
\[
              \widetilde d'\widetilde F-(-1)^b\widetilde F\widetilde d
                         =\sum_j f_j \widetilde G_j .
\]
再作用一次映射微分，比较 \(f_j\) 的系数得到
\[
                t'_j F-F t_j=d'G_j+(-1)^b G_j d .
\]
所以 \(t_j\) 的同伦类与提升无关，且在链映射下自然。特别它们相互交换到同伦。对 \(k\) 取其对应的扩张类 \(\chi_j\in R_2\)，则 \(\chi_j\) 在 \(E(M)\) 上的作用就是 \(t_j\bmod\mathfrak m\) 的转置。事实上将扩张代表提升到两条完全分辨率之间的链映射，上式后接 \(P'_0\to k\) 即可。所有 \(t_j\) 的次数是偶数，不产生移位符号。故 \(\chi_j\) 是中心算子。这里采用 Eisenbud 的二次上同调算子构造，背景可参见 [Infinite graded free resolutions](https://library.slmath.org/books/Book67/files/150122-McCullough.pdf)。下面将需要的具体模结构写出。

令 \(y_i\in R_1\) 是 \(x_i\) 的对偶一次扩张，即 \(\mathfrak m\to k\) 在 \(\mathfrak m/\mathfrak m^2\) 的第 \(i\) 个坐标。若
\[
                  d\equiv\sum_i x_i D_i\pmod{\mathfrak m^2},
\]
则 \(y_i\) 在 \(E(M)\) 上的作用是 \(D_i\) 的转置。具体地，用 \(\Omega^n M\to k\) 的顶矩阵提升到 \(P_n\to A\)，限制到 \(\Omega^{n+1}M\) 再取这个坐标即得。这里按逐次用 \(\Omega\) 后复合的约定，不在单个短正合列的移位中另乘符号。

## 2. 多项式子环

令 \(S=k[\chi_1,\ldots,\chi_r]\)，各变量次数二。则 \(R\) 是自由 \(S\)-模，一组基为
\[
               y_{i_1}\cdots y_{i_s}\quad(i_1<\cdots<i_s),           \tag{2}
\]
允许空积。下面同时证明这些变量代数独立。

取 \(f_j=\sum_i X_i a_{ij}\)，其中 \(a_{ij}\in\mathfrak n\)。取 Koszul 复形 \(K=A\otimes\bigwedge U\)，\(\partial e_i=x_i\)，记 \(c_j=\sum_i \bar a_{ij} e_i\)。\(H(K)\) 是以 \([c_j]\) 为生成元的外代数。事实上在 \(Q\) 上将 \(X_i\) 的 Koszul 复形与 \(f_j\) 的 Koszul 复形张量。分别对两个因子用增广，得到到 \(K\) 和到外代数 \(k\otimes K_Q(f)\) 的 dg 代数拟同构。若第二组外生成元为 \(u_j\)，则 \(u_j-\sum a_{ij} e_i\) 是圈，两个像说明了生成元的对应。

在 \(K\) 上添入基元 \(z^{(m)}\)，\(m\in\mathbb N^r\)，次数 \(2\sum m_i\)。令 \(L_j z^{(m)}=z^{(m-e_j)}\)，下标为负时取零。微分取
\[
                      d_k=\partial+\sum_j L_{c_j} L_j ,
\]
\(L_{c_j}\) 是左外乘。按 \(\sum m_i\) 过滤，每个总次数只有有限项。先取 Koszul 同调后，微分为以 \([c_j]\) 外乘再降相应 \(m_j\)，这就是 \(r\) 个单变量复形的张量积，每个仅余零次的一份 \(k\)。故得到 \(k\) 的自由分辨率，且它极小。直接提升到 \(Q\)，有 \(\widetilde d_k^{\,2}=\sum f_j L_j\)，所以 \(\chi_j\) 的作用在对偶基上正是升相应指标。普通分辨率在正次算出的 \(\chi_j\) 与完全分辨率给出的是同一类，因为决定它的 \(P_2\to P_0\) 只涉及前两支正次微分。

在 \(z^{(0)}\) 部分上微分的一次项只有外收缩，故对同一次数将 (2) 限制到 \(z^{(0)}\) 得带号外幂对偶基。含有 \(\chi_j\) 因子的项在该处均为零。由上述升指标作用，逐次对 \(\sum m_i\) 作三角消元，得到全部 \(\chi^m y_{i_1}\cdots y_{i_s}\) 是 \(R\) 的 \(k\)-基，所述断言成立。

对任意有限模 \(M\)，\(E(M)_{\ge0}\) 在 \(S\) 上有限生成。对组成列归纳即可。Tate 长正合列在 \(\chi_j\) 下相容，对每个非负次数只需夹在两个较短对象的相同次数之间，用 \(S\) 是 Noether 环。高于某个固定次数的尾部也有限生成。

## 3. 关系给出的偏导

在稳定端环中，乘 \(x_i\) 是幂零的标量，因而为零。选 \(P\) 上使下标增加一的矩阵 \(h_i\)，满足
\[
                       d h_i+h_i d=x_i\,1 .
\]
这里使用完全分辨率的同伦范畴与稳定范畴的等价。写 \(H_i=h_i\bmod\mathfrak m\)。由 (1) 有
\[
 H_i^2=0,\qquad H_iH_j+H_jH_i=0,\qquad D_iH_j+H_jD_i=\delta_{ij}1 .       \tag{3}
\]
最后一式取一次项。对前两式，因 \(A\) 对称，稳定 Serre 函子是 \(\Omega\)。任一 \(N\to\Omega^2 N\) 后接到 \(k\) 的映射，再与任一 \(k\to\Omega N\) 配对，由 (1) 用于 \(\Omega^2N\) 知结果为零。故后接到 \(k\) 的复合稳定为零，亦即实际为零，因为 \(N\) 无投射项。因此原映射在顶上为零。将这一步用于与 \(d\) 交换的 \(h_i^2\) 和 \((h_i+h_j)^2\)，逐次取余核即得。

写 \(\tau_j=t_j\bmod\mathfrak m\)。有 \(\tau_jH_i=H_i\tau_j\)。事实上
\[
 \widetilde d^{\,2}\widetilde h_i-\widetilde h_i\widetilde d^{\,2}
     =[\widetilde d,\widetilde d\widetilde h_i+\widetilde h_i\widetilde d]
     \equiv 0\pmod{\mathfrak n I},
\]
因为第二个因子模 \(I\) 是标量且 \(\widetilde d\) 极小。比较 \(I/\mathfrak n I\) 中的基即可。特别 \(H_i^\vee\) 在 \(E(M)\) 上是 \(S\)-线性的次数 \(-1\) 算子，这里 \(\vee\) 表示逐次转置。

接下来只用稳定砖条件。矩阵
\[
                      b_j=\sum_i\bar a_{ij} h_i
\]
满足 \(d b_j+b_j d=0\)。它们的同伦类属于
\[
      \widehat{\operatorname{Ext}}^{-1}_A(M,M)
         =\underline{\operatorname{Hom}}_A(M,\Omega M)
         \cong D_k\underline{\operatorname{End}}_A(M)\cong k .
\]
对 \(f_j\) 和相应的系数列 \((a_{ij})_i\) 同时作可逆的 \(k\)-线性换基，可使 \(j\ge2\) 时每个 \(b_j\) 的类都为零。上述 \(t_j,\chi_j\) 一律用新基计算。于是可选下标增加二的 \(q_j\)，满足
\[
                          d q_j-q_j d=b_j \qquad(2\le j\le r).
\]
在 \(Q\) 上计算得
\[
\begin{aligned}
 \widetilde d^{\,2}\widetilde q_j-\widetilde q_j\widetilde d^{\,2}
  &=\widetilde d[\widetilde d,\widetilde q_j]
                  +[\widetilde d,\widetilde q_j]\widetilde d\\
  &\equiv \sum_i a_{ij}
          (\widetilde d\widetilde h_i+\widetilde h_i\widetilde d)
     \equiv f_j\,1 \pmod{\mathfrak n I}.
\end{aligned}
\]
第一次用 \(\widetilde d\) 的条目在 \(\mathfrak n\)，第二次用 \(a_{ij}\in\mathfrak n\)。再比较各 \(f_i\) 的系数，得到
\[
                 [\tau_i,q_j\bmod\mathfrak m]=\delta_{ij}1.
\]
因此在 \(E=E(M)\) 上取 \(\nabla_j=(q_j\bmod\mathfrak m)^\vee\)，有
\[
       \deg\nabla_j=-2,\qquad
       \nabla_j(su)=\frac{\partial s}{\partial\chi_j}u+s\nabla_j(u)
             \quad(s\in S,\ u\in E,\ 2\le j\le r).                      \tag{4}
\]
到这里未用特征零。既不要求这些算子彼此交换，也不要求它们与 \(y_i,H_i^\vee\) 交换。

## 4. 去掉被正次理想的幂消去的部分

令 \(S_+=(\chi_1,\ldots,\chi_r)\)，
\[
         N_0=\{u\in E:S_+^l u=0\text{ 对某个 }l\ge1\},\qquad F=E/N_0 .
\]
由 (4)，若 \(S_+^l u=0\)，则 \(S_+^{l+1}\nabla_j(u)=0\)。故 (4) 下降到 \(F\)，\(y_i,H_i^\vee\) 也下降。\(F\) 中再没有被 \(S_+\) 的幂消去的非零元，因为 \(S_+^l\) 有限生成。由 §2，\(N_{0,\ge0}\) 有限生成，从而为有限维。于是 \(E_n\to F_n\) 在 \(n\) 充分大时是同构。

**引理。** 若 \(\operatorname{char} k=0,\ r\ge3\)，则 \(F\) 是有限生成的分次 \(S\)-模，特别次数有下界。

**证明。** 有单射
\[
                         F\longrightarrow\bigoplus_{i=1}^r F_{\chi_i} .
\]
事实上若每个变量的某个幂消去同一元，则 \(S_+\) 的某个幂也消去它。每个局部化都是 \(F_{\ge0}\) 的相应局部化，因而在 \(S_{\chi_i}\) 上有限生成。式 (4) 用商法则延拓到各个局部化。

记 \(S'=k[\chi_2,\ldots,\chi_r]\)。在每个 \(F_{\chi_i}\) 上都不存在非零的 \(S'\)-挠元。给定 \(0\ne g\in S'\)，被 \(g\) 的某个幂消去的元素组成的子模在所有 \(\nabla_j\) 下稳定，且有限生成，故被 \(g\) 的一个固定幂消去。该子模的零化理想在所有 \(\partial/\partial\chi_j\ (j\ge2)\) 下封闭。对 \(g\) 的这个幂按一个最高次单项式求相应的偏导，在特征零下得到非零常数。因此该子模为零。

同理，每个 \(F_{\chi_i}\) 的 \(S\)-挠子模在各 \(\nabla_j\) 下稳定。它有限生成，故被某个非零的 \(S\) 中多项式消去。把该多项式视作系数在 \(k[\chi_1]\) 中的 \(S'\) 变量的多项式，再按其中一个最高次单项式求偏导，知有非零 \(k[\chi_1]\) 中多项式消去这个挠子模。于是 \(F\) 的 \(S\)-挠子模 \(T'\) 被这 \(r\) 个单变量多项式的积消去，且作为 \(S'\)-模无挠。\(T'\) 是分次子模，可对被消去的元先取最高次项，再逐项相减。特别 \(T'_{\ge0}\) 在 \(S\) 上有限生成，因而在 \(S'\) 上也有限生成。另一方面 \((F/T')_{\ge0}\) 在 \(S\) 上有限生成，且 \(F/T'\) 无 \(S\)-挠元。

对 \((L,B)=(T',S')\) 或 \((F/T',S)\)，现有 \(L\) 在 \(B\) 上无挠，且 \(L_{\ge0}\) 在 \(B\) 上有限生成。将 \(L_{\ge0}\) 嵌入有限秩自由模 \(B^m\)，只需在分式域上取坐标并通分。对每个 \(u\in L\)，乘以足够高的 \(\chi_2\) 幂后落入 \(L_{\ge0}\)，故该嵌入唯一延拓为 \(L\) 到分式域向量空间的嵌入，像在 \(B[\chi_2^{-1}]^m\) 内。用 \(\chi_3\) 同理，故像在
\[
                  B[\chi_2^{-1}]^m\cap B[\chi_3^{-1}]^m=B^m
\]
内。由 Noether 性，两个 \(L\) 都有限生成，从而 \(F\) 有限生成。证毕。

**模结构。** 置
\[
                       Z=\bigcap_{i=1}^r\ker(H_i^\vee:F\to F).
\]
由 (3) 的转置得
\[
                         R\otimes_S Z\xrightarrow{\sim}F,\qquad a\otimes z\longmapsto az.       \tag{5}
\]
事实上先取 \(K_1=\ker H_1^\vee\)，则 \(F=K_1\oplus y_1 K_1\)，因为 \(H_1^\vee y_1\) 在 \(K_1\) 上是恒等。其余 \(H_i^\vee,y_i\) 保持 \(K_1\)，继续即可得到 (2) 中各有序乘积作用在 \(Z\) 上的直和。该分解是 \(S\)-线性的，所示映射依定义是 \(R\)-线性的。

将各 \(\nabla_j\) 限制到 \(Z\) 再按上述直和投影到 \(Z\)，仍满足 (4)。若一个次数有下界的分次模有这样的单个算子 \(\nabla\)，相应变量为 \(\chi\)，则乘法给出
\[
                              k[\chi]\otimes_k\ker\nabla\xrightarrow{\sim} Z .
\]
因为 \(\nabla\) 逐元幂零，若 \(\nabla^{d+1}z=0\)，减去 \(\chi^d\nabla^d z/d!\) 即降低所需幂次。对有限关系取最高阶导数也给唯一性。此分解与其余变量作用相容，故 \(\ker\nabla\) 作为其余变量的模同构于 \(Z/\chi Z\)。其余偏导算子虽未必保持这个核，却能下降到该商模。因此逐个取商，得到 \(Z\) 是一个有限生成分次 \(k[\chi_1]\)-模沿 \(k[\chi_1]\subseteq S\) 的标量扩张。

对一元分次多项式环作初等因子分解，得齐次元 \(z_i\in Z\)，次数记为 \(d_i\)，使
\[
          Z=\bigoplus_{i\in I_0}S z_i
               \ \oplus\!
                  \bigoplus_{i\in I_1}\big(S/(\chi_1^{m_i})\big)z_i ,
                 \qquad m_i\ge1 .                                      \tag{6}
\]
这里两指标集都有限。分次形式也可在齐次表示矩阵上直接得到，每次以最小指数的非零元为主元，消去同行同列的其余单项式。由于齐次性，所需的行列变换均可取为带移位的次数零变换。

## 5. 将关系提升到 Tate 扩张模

对 \(m\ge1\) 考虑次数 \(2m\) 的映射
\[
   \{u\in F:\chi_1^m u=0\}\longrightarrow N_0/\chi_1^m N_0,\qquad
                       u\longmapsto\chi_1^m\widetilde u\bmod\chi_1^m N_0 ,
                                                               \tag{7}
\]
其中 \(\widetilde u\in E\) 是任一提升。该映射良定义且与 \(\nabla_2\) 交换。源上 \(\nabla_2\) 逐元幂零，因为 \(F\) 的次数有下界。靶上 \(\nabla_2\) 单射，因为 \(\chi_2\) 逐元幂零。具体地，若 \(\nabla_2 v=0,\ v\ne0\)，取最小的正整数 \(l\) 使 \(\chi_2^l v=0\)，则
\[
                     0=\nabla_2(\chi_2^l v)=l\chi_2^{l-1}v
\]
与特征零及极小性矛盾。因此 (7) 为零。于是可选齐次提升 \(g_i\in E_{d_i}\) 满足
\[
       g_i\bmod N_0=z_i,\qquad
                        \chi_1^{m_i}g_i=0\quad (i\in I_1).              \tag{8}
\]
事实上从任一提升中减去 \(N_0\) 中的一个适当齐次元即可。这样得到的是稳定范畴中实际为零的复合。

## 6. 用三角排除一元关系

在稳定范畴中取
\[
    L=\bigoplus_{i\in I_0\cup I_1} k[d_i],\qquad
    C=\bigoplus_{i\in I_1} k[e_i],\qquad e_i=d_i+2m_i .
\]
取 \(u:M\to L\) 的分量为 \(g_i\)，取 \(v:L\to C\) 在 \(i\in I_1\) 上的对角分量为 \(\chi_1^{m_i}[d_i]\)，其余为零。由 (8)，\(vu=0\)。

将 \(u\) 补入三角 \(M\to L\xrightarrow{v'} C'\to M[1]\)。有 \(w:C'\to C\) 满足 \(wv'=v\)。对充分大的 \(n\)，由 (5)、(6)、\(E_n=F_n\) 及 \(R\) 在 \(S\) 上自由，有短正合列
\[
 0\to\underline{\operatorname{Hom}}(C,k[n])
   \xrightarrow{v^*}\underline{\operatorname{Hom}}(L,k[n])
   \xrightarrow{u^*}\underline{\operatorname{Hom}}(M,k[n])\to0 .
\]
在 \(n-1\) 次也有满射。由三角的长正合列，以上列中将 \(C,v\) 换为 \(C',v'\) 同样短正合。因此 \(w^*\) 在充分高次是同构。其锥在充分高次到 \(k\) 的扩张均为零，于是锥为零对象。这里用的是极小自由分辨率的顶给出到 \(k\) 的扩张，以及自入射代数上投射维数有限的模必为投射模。故 \(w\) 是同构，从而
\[
                         M\xrightarrow{u} L\xrightarrow{v} C\longrightarrow M[1]        \tag{9}
\]
是三角。

若 \(M\) 在 \(k\) 的合冲轨道外，则任何经过有限个 \(k[p]\) 的直和的稳定自映射均为零，否则稳定砖条件迫使 \(M\) 为该直和的直和项。对 (9) 用 \(\underline{\operatorname{Hom}}(M,-)\)，因而
\[
     \underline{\operatorname{Hom}}(M,L[-1])\longrightarrow
     \underline{\operatorname{Hom}}(M,C[-1])
\]
为满射。若 \(i\in I_1\)，投影到该分量得
\[
                         \chi_1^{m_i} E_{d_i-1}=E_{e_i-1}.
\]
取商到 \(F\) 后，左边在 (5)、(6) 的第 \(i\) 个直和项上的投影为零，右边却含该项的非零元 \(y_1\chi_2^{m_i-1}z_i\)，矛盾。故 \(C=0\)，进而 \(M\cong L\)，这也与轨道外假设矛盾。由无投射项代表的唯一性，命题成立。

## 7. 推论及范围

对 \(r\ge3\)，若 \(M\) 在轨道外，必有某个 \(N=\Omega^n M\) 和非零复合 \(N\to k\to N[1]\)。这已排除刚性。轨道内也不刚性，因为 \(\dim_k\operatorname{Ext}^1_A(k,k)=r\)。对含 \(M\) 的任意有限稳定正交砖族同时作合冲，用[短关系复核 §8.1、§8.2 第一种情形](稳定AR猜想-短关系零化理想复核-综合.md)的线性形变和稳定 Hom 开条件，再移回原族，得到可以添入的稳定砖。该形变只用轨道外稳定砖和上述非零复合。因每个非零无投射项模到 \(k\) 和从 \(k\) 都有非零稳定映射，轨道内的单个对象本身即为双向检测族且不能扩大。这证明了有限 weak SMS 和有限极大族的断言。

当 \(r=2\) 时，直接用[标量扩张篇](稳定AR猜想-用Koszul复形的标量扩张消去收缩.md)对所有嵌入维数二的结论。当 \(r=1\) 时，\(A=k[x]/(x^l)\)，长度 \(s<l\) 的不可分解模的稳定端环维数为 \(\min(s,l-s)\)，故稳定砖只有 \(k,\Omega k\)，二者可能同构。普通稳定等价传递非投射单模的稳定正交性及从非零对象到族中某项的检测性，故对端非投射单模也只有一个。这里对任意有限维对端，非投射不可分解模的任一简单顶商都非投射且商映射稳定非零，否则该简单投射盖会是原模的直和项。给定 Morita 型稳定等价的结论由简单像归一后应用[偶数压缩复核 §2](稳定AR猜想-偶数压缩情形的复核-综合.md)的双模论证。

本篇推论在维数一、二时允许任意特征。在高嵌入维数时，§4 的微分理想、Taylor 展开以及 §5 的单射均用到特征零。正特征中 (4) 对 \(\chi_j^p\) 没有约束，不能逐字照搬。另一个区别是，对一般交换 Gorenstein 代数，虽然仍可比较 \(I/\mathfrak n I\) 中的系数，但 \(t_j\) 未必在 \(A\) 上是链映射，不能直接得到 §2 的有限生成性。
