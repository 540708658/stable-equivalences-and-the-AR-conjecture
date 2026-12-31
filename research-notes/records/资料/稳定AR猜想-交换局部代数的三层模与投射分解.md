# 交换局部代数的三层模与投射分解

2026 年 12 月 12 日。取代数闭域 \(k\)，特征任意。设 \(A\) 为非半单的交换局部有限维自入射代数，\(\mathfrak m=J(A)\)，\(\mathfrak m^4=0\)，\(L=\dim_k A\)。下文使用右模。对有 \(b>1\) 个成员的完整 SMS，给出每次共同合冲上的必要条件。结论之一是每次都能在某两个成员之间的经投射模分解的映射空间中找到 \(k\) 作为 \(A\)-模直和项，允许取同一成员。另一结论是当 \(A\) 有 Hilbert 函数 \((1,r,r,1)\) 时，这些 \(k\) 的重数矩阵沿全部合冲满足一个只涉及普通顶和 socle 的递推。

## 1. 投射分解空间中 \(k\) 的重数

记完整 SMS 的无投射项代表为 \(M_1,\ldots,M_b\)。假设 \(b>1\)。按《稳定AR猜想-自入射代数的零根基余中心归约》§1，可将它们实现为自入射代数 \(B\) 在 Morita 型稳定等价下的全部单模像。两端取基本代数且无半单块。由《稳定AR猜想-中心元与合冲轨道的检测》§§1、11，每个 \(M_i\) 非单，迹理想等于 \(\mathfrak m\)，且 \(\operatorname{ann}_A M_i=\operatorname{soc}A\)。全组同时施加任意次合冲时这些性质仍成立。若 \(\mathfrak m^3\ne0\)，每一项恰有三层。

取列向量
\[
     t_i=\dim\operatorname{top}M_i,\quad s_i=\dim\operatorname{soc}M_i,
     \quad d_i=\dim M_i,
\]
记 \(P_{ij}=\mathcal P_A(M_i,M_j)\)，\(Q_{ij}=\dim_k P_{ij}\)。因 \(A\) 交换，\(P_{ij}\) 自然是一个 \(A\)-模。记它的 \(k\) 直和项重数为 \(R_{ij}\)。则有整数矩阵等式和秩下界
\[
 \boxed{\qquad Q=t s^{\mathsf T}+s t^{\mathsf T}-R,\quad
              R=R^{\mathsf T},\quad
              \operatorname{rank}_{\mathbb Q}R\ge b-2 .\qquad}         \tag{1}
\]
此外，\(R\ne0\)，包括 \(b=2\) 的情形。

先证等式。记 \(T_{ij}\) 为经半单模分解的全部映射，它同构于从 \(M_i\) 的顶到 \(M_j\) 的 socle 的全部线性映射空间。不同标号之间有稳定正交性，同一标号上这些映射平方为零，因为 \(\operatorname{soc}M_i\subseteq\mathfrak m M_i\)。由于稳定端环是域，总有 \(T_{ij}\subseteq P_{ij}\)。又因
\(\mathfrak m^3 M_j=0\)，而经投射分解的映射的像落在 \(\mathfrak m M_j\)，有
\[
           \mathfrak m^2 P_{ij}=0,\qquad
           \operatorname{soc}P_{ij}=T_{ij}.
\]
第二式使用一个映射被 \(\mathfrak m\) 消去当且仅当其像在 socle 内。对被 \(\mathfrak m^2\) 消去的有限模，简单直和项重数恰是 socle 的维数减去根基的维数。事实上取 socle 中根基的补空间，它在顶上单射，取顶上的线性收缩便得分裂。

另一方面 \(P_{ij},P_{ji}\) 之间有完美的 \(A\)-平衡配对。取 Frobenius 泛函 \(\lambda:A\to k\)，把 \(f\in P_{ij}\) 写为 \(f(u)=\sum_l y_l h_l(u)\)，其中 \(h_l:M_i\to A,\ y_l\in M_j\)。则
\[
        (f,g)=\lambda\Bigl(\sum_l h_l(g(y_l))\Bigr)
                        \qquad(g\in P_{ji}).
\]
把 \(g\) 同样展开，交换两组求和，知这个式子不依赖分解且对称。若 \(g\ne0\)，可以选 \(y\) 使 \(g(y)\ne0\)，再由 Frobenius 对偶选 \(h\) 使 \(\lambda h(g(y))\ne0\)，故配对完美。于是
\[
   \dim\operatorname{top}P_{ij}=\dim T_{ji}=t_j s_i,\qquad
   \dim\operatorname{soc}P_{ij}=t_i s_j .
\]
由此得 (1) 中的两个等式。也可从 \(T_{ji}^{\perp}=\mathfrak m P_{ij}\) 看出，\(R_{ij}\) 正是上述配对限制在 \(T_{ij}\times T_{ji}\) 上的秩。这说明项目《SMS方向研究记录》§32 的相应下界在这里取等。

## 2. 满秩与非零条件

设 \(C_{ij}=\dim e_i B e_j\)。如《稳定AR猜想-中心元与合冲轨道的检测》§8.1，\(B\) 对称，有 \(|\det C|=L\)。从《稳定AR猜想-Hall乘法中的逆与求和次序》§1 的三角不变量 \(g\) 直接得到
\[
          C^{-1}=\frac{d d^{\mathsf T}}{L}-Q .
\]
计算在有理数域上，与 \(k\) 的特征无关。写 \(v_i\) 为 \(k\) 在反向约化张量函子下的普通像中第 \(i\) 种单模的重数，则 \(C d=L v\)，且 \(d^{\mathsf T}v\equiv1\bmod L\)。因为非零的 \(v\) 有非负整数分量，所有 \(d_i\ge2\)，故 \(d^{\mathsf T}v>1\)。于是
\[
      Q C=d v^{\mathsf T}-I_b,\qquad
      \left|\det\begin{pmatrix}L&d^{\mathsf T}\\ d&Q\end{pmatrix}\right|=1.
                                                                         \tag{2}
\]
第二式直接对 \(L\) 作 Schur 补。第一式说明 \(Q\) 可逆，故 (1) 中的秩界成立。

若 \(L\) 偶且 \(b=2\)，假设 \(R=0\)，则 (2) 中的三阶整对称矩阵在模二后是交替矩阵，因其对角条目为 \(L,2t_1s_1,2t_2s_2\)。奇数阶交替矩阵的行列式为零，与 (2) 矛盾。

还可给出各对角线的下界。置
\[
      c=\dim_k\frac{\operatorname{ann}_A(\mathfrak m^2)\cap\mathfrak m}
                            {\mathfrak m^2},\qquad
      \boxed{\quad R_{ii}\ge c\quad(1\le i\le b).\quad}                 \tag{3}
\]
事实上 \(x\in\operatorname{ann}_A(\mathfrak m^2)\cap\mathfrak m\) 在 \(M_i\) 上的作用属于 \(P_{ii}\)，且其像在 socle 中。最后一点用到 \(x\mathfrak m\subseteq\operatorname{soc} A\)。如果 \(x\) 在 \(M_i\) 上的作用属于 \(\mathfrak m P_{ii}\)，它就有分解
\[
               M_i\longrightarrow \mathfrak m^2 A^{t_i}
                             \lhook\joinrel\longrightarrow A^{t_i}
                             \longrightarrow M_i,
\]
最后一支取投射盖。这是因为经自由模分解的映射均能沿该盖提升，其在自由模中的像已在根基中。将首箭延拓为 \(M_i\) 的内射包 \(A^{s_i}\) 到 \(A^{t_i}\) 的映射时，还需控制延拓在顶上的作用，单凭这个分解不能直接断言延拓模根基为零。

这里可直接用迹理想改写分解。把 \(x1_{M_i}\in\mathfrak m P_{ii}\) 写成 \(\sum_l a_l y_l h_l(-)\)，其中 \(a_l\in\mathfrak m\)，\(h_l:M_i\to A\)。把每个 \(h_l\) 延拓到 \(A^{s_i}\)，将 \(y_l\) 提升到 \(A^{t_i}\)，仍保留外边的因子 \(a_l\)。如此得到 \(A^{s_i}\to A^{t_i}\) 的延拓，矩阵的全部条目在根基中。它作为完全分辨率上的一段零伦可向两边延拓。于是《稳定AR猜想-中心元与合冲轨道的检测》§11.3 中 \(H'|_{L_{-1}}=0\)。为说明这不可能只须考虑此处固定的 \(x\notin\mathfrak m^2\)。任意两条零伦之差是次数一的链映射，诱导 \(M_{-1}\to\Omega M_{-1}\)。该映射在顶上为零，原因见下一段。故这里的秩与该篇 (18) 中的正整数相同，矛盾。反过来，若 \(x\in\mathfrak m^2\)，因 \(\mathfrak m\) 的作用在 \(P_{ii}\) 内，自有 \(x1_{M_i}\in\mathfrak m P_{ii}\)。由此得 (3)。

确实，令 \(M=M_{-1}\)，则 \(M\) 是非单的稳定砖。对 \(u:M\to\Omega M\)，任何 \(\Omega M\to k\) 的映射 \(f\)，及任何 \(g:k\to\Omega M\)，有 \(gf=0\) 在稳定范畴中成立，因 \(gf\) 经 \(k\) 分解且 \(\Omega M\) 也是非单稳定砖。于是 \(fu\) 与 \(g\) 的 Serre 配对恒为零，故 \(fu=0\) 在稳定范畴中成立。到 \(k\) 的映射没有非零投射分解项，故普通意义下也有 \(fu=0\)。这证明所用的顶上消失。

若 \(c=0\) 且 \(\mathfrak m^2\ne0\)，则 \(\operatorname{ann}_A(\mathfrak m^2)=\mathfrak m^2\)。由 Frobenius 对偶，\(L=2\dim \mathfrak m^2\) 为偶数。若 \(\mathfrak m^2=0\)，非半单交换局部自入射性给 \(L=2\)。所以 (3) 和上述奇偶性检验覆盖全部 \(L\)，即证 \(R\ne0\)。

## 3. 一个与分次有关的推论

设 \(A\) 正分次，\(A_0=k\)，由一次部分生成，\(\operatorname{soc} A=A_3\)。如果某次共同合冲后的所有标号都能各自取分次提升，使顶集中在零次，socle 集中在二次，则 \(b=1\)。

证明可反设 \(b>1\)。在上述分次提升中，\(T_{ij}\) 的次数为二。取三次的 Frobenius 泛函。第 1 节的配对在两个次数之和不为三时为零，因齐次投射分解可逐内次数取出，矩阵迹保持总次数。故 \(R=0\)，与第 2 节矛盾。这个推论只对单模像取分次，没有要求张量双模可分次。

## 4. 不依赖分次的递推

再设 \(\mathfrak m^3\ne0\)，\(\operatorname{ann}_A(\mathfrak m^2)=\mathfrak m^2\)。则 \(A\) 的 Hilbert 函数为 \((1,r,r,1)\)，其中 \(r=\dim\mathfrak m/\mathfrak m^2\)。用下标 \(n\) 表示全组同时取 \(\Omega^n\) 的无投射项代表。对 \(M=M_{n,i}\) 置
\[
 \ell_{n,i}=\dim \mathfrak m M/\operatorname{soc}M,\quad
 u_{n,i}=\dim\frac{\{m\in M:m\mathfrak m^2=0\}}{\mathfrak m M},\quad
 v_{n,i}=\dim\frac{\operatorname{soc}M}{\mathfrak m^2 M}.
\]
这里的 \(v_n\) 与第 2 节的反向组成向量分开使用。则
\[
 \begin{gathered}
       u_n=0\quad\text{或}\quad v_n=0,                                \tag{4}\\
       R_{n+1}-R_n=t_n(u_{n+1}-v_n)^{\mathsf T}
                              +(u_{n+1}-v_n)t_n^{\mathsf T}.            \tag{5}
 \end{gathered}
\]
(4) 是同一次移位上整组的择一条件。若 \(u_{n,i}\ne0,\ v_{n,j}\ne0\)，可选取一个 \(M_{n,i}\) 顶上的向量，有被 \(\mathfrak m^2\) 消去的代表，再将其送到 \(M_{n,j}\) 的 socle 中不属于 \(\mathfrak m^2 M_{n,j}\) 的向量。这样得到的经 \(k\) 分解的映射不可能经自由模分解，因为该代表到自由模的像一定属于它的根基平方。与 \(T_{ij}\subseteq P_{ij}\) 矛盾。

取 \(M\) 的投射盖，用根基中各层的维数得
\[
  s_{n+1}=t_n,\qquad d_{n+1}=L t_n-d_n,\qquad
  t_{n+1}=r t_n-\ell_n-v_n+u_{n+1}.
\]
第一式用到盖的核含自由模的整个 socle，因 \(\operatorname{soc}A\) 消去 \(M\)。第三式中，合冲模在盖的一次层上的像维数是 \(r t_{n,i}-\dim(\mathfrak m M/\mathfrak m^2M)\)，而与盖的二次根基的交正是合冲模中被 \(\mathfrak m^2\) 消去的子模。故还须加上 \(u_{n+1,i}\)。由第 2 节，\(d_n d_n^{\mathsf T}/L-Q_n=C^{-1}\) 在所有次数都相同。代入 (1) 及 \(d_n=t_n+s_n+\ell_n\)，用 \(L=2r+2\)，即得 (5)。

例如，若从某一项起所有 \(u_n\) 为零，则在该端从某一项起所有 \(v_n\) 也为零，且 \(R_n\) 为同一个非零矩阵。这是因为每个对角项以 \(2t_{n,i}v_{n,i}\) 的步长下降，且非负，\(t_{n,i}\ge1\)。反向交换两端有对偶说法。递推没有排除这样的非零常值，也未证明一定存在这样的单侧区间。

## 5. 两组线性箭作用给出的维数等式

仍设 \(\mathfrak m^3\ne0\)，本节不需要 \(\operatorname{ann}(\mathfrak m^2)=\mathfrak m^2\)。选取 \(\mathfrak m/\mathfrak m^2\) 的基的提升 \(x_1,\ldots,x_r\)。固定一次共同合冲，暂略下标 \(n\)。置
\[
    T_i=\operatorname{top} M_i,\quad L_i=\mathfrak m M_i/\operatorname{soc} M_i,
      \quad S_i=\operatorname{soc} M_i .
\]
三者维数为 \(t_i,\ell_i,s_i\)。取线性分裂后，\(x\) 在三层上的作用由
\[
 a_{i,x}:T_i\to L_i,\qquad b_{i,x}:L_i\to S_i,\qquad
 h_{i,x}:T_i\to S_i
\]
给出。记 \(G_i=(T_i,L_i,S_i;a_i,b_i)\)，即保留相邻层间的作用，将三层放在 \(0,1,2\) 次。这里中层已经除去了整个 socle，不必等于通常根基分次模的中层。

记 \(E_{ij}\) 为 \(G_i\to G_j\) 的保次同态空间的维数，\(D_{ij}\) 为
\[
 \operatorname{Ext}^1_A(T_i,S_j)\longrightarrow\operatorname{Ext}^1_A(M_i,M_j)
\]
的像的维数。则有
\[
 \boxed{\quad
 r t_i s_j+s_i t_j-\ell_i s_j-t_i\ell_j
        =R_{ij}+E_{ij}-\delta_{ij}+D_{ij} .\quad}                      \tag{6}
\]
\(D\) 在同时排列行列后严格上三角。特别地，
\[
       (r+1)t_i s_i-(t_i+s_i)\ell_i=R_{ii}+E_{ii}-1\ge R_{ii}.       \tag{7}
\]
这些等式对一切共同合冲成立。

先证关于 \(D\) 的断言。这里用项目《SMS方向研究记录》§2 的论证，将它写成适合当前局部代数的形式。若 \(D\) 的有向图有圈，可沿圈依次取非零的扩张像。各次扩张由一组新箭块给出，源经过顶，像在前项的 socle。沿圈不断接长，得带滤过的模 \(Y_m\)，向量空间是前 \(m\) 项的直和，只在相邻两项之间加入上述箭块。含有一个新块的任何长度至少二的乘积均为零，因每项的 socle 在根基内。因此关系仍成立，且 \(\operatorname{soc} A\) 消去整个模。每个 \(Y_m\) 都没有自由直和项。

用三角的长正合列归纳，\(Y_m\) 到系统各项的稳定 Hom 仅在目标为末商时非零，由末商满射生成。归纳中沿 \(Y_m\) 到末商的满射将下一次扩张推出，恰得所选的非零扩张，故连接映射在这条一维空间上单射。于是每个包含 \(Y_m\to Y_{m+1}\) 被所有反变函子 \(\underline{\operatorname{Hom}}_A(-,M_i)\) 消去。这样的映射有统一的复合幂零界。事实上每个对象经稳定等价对应于一个 \(B\)-模，其根基滤过至多有 \(B\) 的 Loewy 长度那么多层。对这个滤过用三角的长正合列归纳即可。可是包含的任意长复合仍在 socle 上单射，而到无投射项模的投射分解映射消去源的 socle，矛盾。

为证 (6)，考虑线性映射
\[
 \begin{aligned}
  \operatorname{Hom}_k(T_i,L_j)\oplus\operatorname{Hom}_k(L_i,S_j)
     &\longrightarrow\bigoplus_{x=x_1,\ldots,x_r}\operatorname{Hom}_k(T_i,S_j),\\
  (p,q)&\longmapsto (q a_{i,x}-b_{j,x}p)_x .
 \end{aligned}                                                        \tag{8}
\]
它的核再加上任意的 \(T_i\to S_j\)，正是严格提高三层滤过的模同态。每个投射分解映射都如此，因为它的像在根基内，在根基上的像在 \(\mathfrak m^2 M_j\) 内，并且消去 socle。反过来，稳定正交性及稳定砖性质说明所有这样的同态均经投射分解。故 (8) 的核维数为
\[
                       Q_{ij}-t_i s_j=s_i t_j-R_{ij}.
\]

从顶到 socle 的任意一组箭块给出一个扩张。它分裂时，分裂截面在向量空间直和下可写成 \((f,1)\)，且 \(f\) 保持三层滤过。确实，中项的根基为两项根基的直和，socle 也为两项 socle 的直和。后一断言可先投影到商的 socle，再用新箭块消去它。比较相邻层的作用可知 \(f\) 的三块对角项给出一个保次同态 \(g:G_i\to G_j\)。再比较顶到底的作用，得到箭块族模 (8) 的像恰属于
\[
             g\longmapsto (g_S h_{i,x}-h_{j,x} g_T)_x
                              \pmod{\operatorname{im}(8)}
\]
的像。反过来有这种表示即可取分裂截面。这个映射的核恰是可提升为普通模同态的保次同态，故由刚才对严格提高滤过的同态的描述，核维数为 \(\delta_{ij}\)。计算两次余核的维数即得 (6)。

设
\[
         c_{ij}=r t_i s_j+s_i t_j-\ell_i s_j-t_i\ell_j,\qquad
         a_i'=t_i+s_i-\ell_i .
\]
在 \(L=2r+2\) 的情形，合并 (1) 与第 2 节的逆矩阵公式，还可写成
\[
   L(C^{-1})_{ij}=a_i'a_j'-2(c_{ij}+c_{ji})+L R_{ij}.                 \tag{9}
\]
这里 \(a_i'\) 只是三层维数的交错和，不要求 \(M_i\) 本身可分次。特别地，\(c_{ij}\ge R_{ij}\)，且相对于 (9) 固定的 \(C^{-1}\)，所有合冲的 \(R,E,D\) 都要满足 (6)。

## 6. 对角上的两个相邻次数

回到第 4 节的假设，固定一个标号 \(i\)。暂用 \(R_n,E_n\) 记两个矩阵在 \(i,i\) 处的条目，其余下标也略去 \(i\)。置 \(h_n=u_{n+1}-v_n\)。有
\[
 \begin{gathered}
         u_{n+1}v_n=0,\qquad
         R_{n+1}-R_n=2t_n h_n,\qquad
         E_{n+1}-E_n=(s_n+t_{n+1})h_n,                                \tag{10}\\
         R_n\ge 2(s_nu_n+t_nv_n),\qquad
         E_n\ge 1+t_nu_n+s_nv_n.                                     \tag{11}
 \end{gathered}
\]
因而 \(R_n\) 与 \(E_n\) 在每一步同时严格增加、同时严格减少或同时不变。两者中任一项在某一端最终为常数，当且仅当在这一端 \(u_n,v_n\) 都最终为零。

第一式用《稳定AR猜想-中心元与合冲轨道的检测》§11.1 的 (15)。从 \(M_{n+1}\) 到 \(M_n\) 的任何经 \(k\) 分解的映射都在稳定范畴为零。与 (4) 的证明相同，若 \(u_{n+1}v_n>0\)，可以给出一个不经自由模分解的这种映射，矛盾。第二式是 (5)。又有
\[
    (t_{n+1},\ell_{n+1},s_{n+1})
       =(r t_n-\ell_n+h_n,\ r t_n-s_n-h_n,\ t_n).
\]
代入 (7)，两边相减得到 \(E_n\) 的公式。

说明 (11)。把投射盖与内射包复合，记为
\[
              A^t\longrightarrow M\longrightarrow A^s .
\]
其矩阵 \(D\) 的条目都在 \(\mathfrak m\) 内。投射分解映射恰是由矩阵 \(H:A^s\to A^t\) 先限制到 \(M\) 再投影回 \(M\) 所得。将复合写在盖与内射包之间，就是 \(DHD\)。因此模去 \(\mathfrak m P_{ii}\) 后，常数矩阵 \(H\in\operatorname{Mat}_{t\times s}(k)\) 给出满射，且两侧维数同为 \(ts\)，故为同构。这个空间中满足
\[
              DHD\equiv 0\pmod{\mathfrak m^3}                        \tag{12}
\]
的子空间就是 \(T_{ii}/\mathfrak m P_{ii}\)，维数为 \(R_n\)。这里 \(\mathfrak m^3=\operatorname{soc} A\)，在内射包的 socle 中取到的模同态自动消去源的根基。配对在这个子空间上的表达式为
\[
                        (H,H')=\lambda\operatorname{Tr}(D H D H')
\]
且非退化，由第 1 节的限制配对得到。

若 \(u_n>0\)，取 \(T_i\) 内被 \(\mathfrak m^2\) 消去的代表给出的 \(u_n\) 维子空间。令 \(H\) 的像落在这里，则 \(DH\) 的条目均在 \(\mathfrak m^2\)，因为自由模中 \(\mathfrak m^2\) 的零化子正是其二次根基。这些 \(H\) 满足 (12)，并形成维数 \(s_nu_n\) 的全迷向子空间。故 \(R_n\ge2s_nu_n\)。对偶模的相应两个维数 \(u,v\) 恰互换，给出 \(R_n\ge2t_nv_n\)。同一标号处两者的乘积为零，所以得到 (11) 的第一式。

在 \(G_i\) 上，顶中上述 \(u_n\) 维子空间是所有 \(a_{i,x}\) 的共同核。这是因为 \(x m\) 对每个 \(x\) 都在 socle 中，等价于 \(m\) 被 \(\mathfrak m^2\) 消去。从整个顶到这个子空间的任意线性映射在另外两层取零，给出保次自同态。对偶地，在 socle 上取消去 \(\mathfrak m^2 M\) 的任意自映射也可。两者与恒等映射线性独立，因为中层非零。这给出 (11) 的第二式。

## 7. 两种缺陷在全部合冲上的先后次序

**命题。** 若 \(A\) 的 Hilbert 函数是 \((1,r,r,1)\)，则在整个标号集上有
\[
       \boxed{\quad u_n\ne0\ \Longrightarrow\
                   v_l=0\quad\text{对所有 }l\ge n .\quad}              \tag{13}
\]
因而在正向无限的区间上 \(v_l\) 最终为零，在反向无限的区间上 \(u_l\) 最终为零。更准确地，所有出现 \(v\ne0\) 的次数都严格小于所有出现 \(u\ne0\) 的次数，允许其中一边或两边为空。这个结论不要求 \(A\) 分次，也不要求 \(k\) 的特征不等于二。

当 \(r=1\) 时 \(A=k[x]/(x^4)\)。不可分解模由单个幂零 Jordan 块给出，三层的模都同构于 \(\Omega k\)，与 \(b>1\) 矛盾。以下取 \(r\ge2\)。

**极小完全分辨率的一次项。** 对每个标号 \(i\)，写
\[
   \cdots\longrightarrow P_{l,i}\xrightarrow{d_{l,i}}P_{l-1,i}
         \longrightarrow\cdots,\qquad \operatorname{im}d_{l,i}=M_{l,i}.
\]
令 \(T_{l,i}=\operatorname{top}P_{l,i}\)，\(V=\mathfrak m/\mathfrak m^2,\ W=\mathfrak m^2/\mathfrak m^3\)，以 \(\mu:V\otimes V\to W\) 表示乘法。\(d_{l,i}\) 的一次项记为 \(D_{l,i}\)。它是一个 \(V\) 中元素组成的矩阵。记
\[
       D_{l,i}:T_{l,i}\longrightarrow V\otimes T_{l-1,i},
       \qquad
       D_{l,i}^{\mathsf T}:T_{l-1,i}^*\longrightarrow V\otimes T_{l,i}^*
\]
为矩阵本身和转置所给的线性映射。这里星号用作向量空间对偶。以下相邻两个一次矩阵相乘，约定用 \(\mu\) 取二次项，故 \(D_{l,i}D_{l+1,i}=0\)。

有
\[
     \dim\ker D_{l,i}=u_{l,i},\qquad
     \dim\ker D_{l,i}^{\mathsf T}=v_{l,i}.                              \tag{14}
\]
第一式由 \(\operatorname{ann}(\mathfrak m^2)=\mathfrak m^2\) 得到。第二式因 \(V,W\) 乘到 \(\mathfrak m^3\) 的配对完美，\(D_{l,i}\) 的全部系数向量张成的空间正对应于 \(\mathfrak m^2 M_{l,i}\subseteq \operatorname{soc}P_{l-1,i}\)。特别地，\(v_{l,i}=0\) 时，常数矩阵 \(Z\) 满足 \(Z D_{l,i}=0\) 即有 \(Z=0\)。

还要用两个提升条件。略去标号 \(i\)。若 \(v_l=0\)，则
\[
       T_{l+1}\xrightarrow{D_{l+1}} V\otimes T_l
              \xrightarrow{D_l} W\otimes T_{l-1}                      \tag{15}
\]
在中间正合。第二支为一次矩阵在一次层到二次层上的作用，秩是 \(\ell_l\)，因为 \(\mathfrak m M_l\) 在自由模二次层的像恰是 \(\mathfrak m M_l/\operatorname{soc} M_l\)。第一支秩由第 4 节的递推得 \(r t_l-\ell_l-v_l\)，所以得到正合性。对偶地，若 \(u_l=0\)，则
\[
       T_{l-2}^*\xrightarrow{D_{l-1}^{\mathsf T}} V\otimes T_{l-1}^*
               \xrightarrow{D_l^{\mathsf T}} W\otimes T_l^*            \tag{16}
\]
在中间正合。这也可以将 (15) 用于对偶完全分辨率，因 \(D_k M_l\) 的 \(v\) 正是 \(M_l\) 的 \(u\)。

**证明 (13)。** 反设有某个 \(u\ne0\) 以后又出现 \(v\ne0\)。由 (4) 可取 \(n\le m\) 且
\[
       u_n\ne0,\qquad v_{m+1}\ne0,\qquad
       v_l=0\ (n\le l\le m),\qquad u_l=0\ (n+1\le l\le m+1).
\]
在两种缺陷之间取最短间距即可。取标号 \(i,j\)，使有非零的
\[
          \lambda_m\in\ker D_{m+1,i}^{\mathsf T},\qquad
          w\in\ker D_{n,j}.
\]
由 \(r\ge2\) 且 \(\dim V=\dim W=r\)，可以取非零的 \(x,y\in V\) 满足 \(xy=0\) 于 \(W\)。事实上左乘 \(x:V\to W\) 的行列式是正次齐次多项式，在代数闭域上有非零零点，再取其核中的 \(y\)。令 \(x_n,\ldots,x_m\) 交替取 \(x,y\)。

由 (16) 逐步向下取非零的 \(\lambda_l\in T_{l,i}^*\)，使
\[
            \lambda_{l-1} D_{l,i}=x_l\lambda_l\qquad(n\le l\le m).     \tag{17}
\]
在第一步 \(x_m\lambda_m\) 被 \(D_{m+1,i}^{\mathsf T}\) 消去。其后每一步用 \(x_l x_{l+1}=0\) 即知右边被 \(D_{l+1,i}^{\mathsf T}\) 消去，且 \(u_{l+1,i}=0\)，所以提升存在。右边作为一次项非零，故每次得到的行向量都非零。

现在取常数矩阵 \(H=w\lambda_{n-1}:T_{n-1,i}\to T_{n,j}\)。因 \(D_{n,j}w=0\)，有
\[
        d_{n,j}H d_{n,i}\equiv0\pmod{\mathfrak m^3}.
\]
第 6 节 (12) 的描述对两个不同标号也成立。的确，常数矩阵给出 \(P_{ij}/\mathfrak m P_{ij}\) 的满射，维数同为 \(s_i t_j\)，所以为同构。因此 \(H\) 给出 \(T_{ij}/\mathfrak m P_{ij}\) 中的非零元。这里 \(P_{ij},T_{ij}\) 都在第 \(n\) 次合冲上取。

取任一反向矩阵 \(H_n':T_{n-1,j}\to T_{n,i}\)，满足
\[
                       D_{n,i} H_n' D_{n,j}=0.
\]
由 (15) 可以向上延拓到 \(H_{m+1}'\)，满足
\[
         D_{l+1,i}H_{l+1}'= H_l'D_{l,j}\qquad(n\le l\le m).           \tag{18}
\]
第一步用刚才的二次等式，其后每一步用 \(D_{l-1,j}D_{l,j}=0\)。这些次数上 \(v_{l,i}=0\)，故每次提升存在。

由 \(\lambda_m D_{m+1,i}=0\) 和 (18)，有
\(\lambda_m H_m'D_{m,j}=0\)。因 \(v_{m,j}=0\)，得 \(\lambda_m H_m'=0\)。再向下归纳，由
\[
       \lambda_l H_l'D_{l,j}
         =\lambda_l D_{l+1,i}H_{l+1}'
         =x_{l+1}\lambda_{l+1}H_{l+1}'=0
\]
和 \(v_{l,j}=0\)，得 \(\lambda_l H_l'=0\)，直至 \(l=n\)。特别地 \(\lambda_{n-1}D_{n,i}H_n'=0\)。此时
\[
       \operatorname{Tr}(d_{n,j} H d_{n,i} H_n')
             =\lambda_{n-1}d_{n,i}H_n' d_{n,j}w=0,
\]
因为 \(\lambda_{n-1}d_{n,i}H_n'\) 和 \(d_{n,j}w\) 均在二次根基内。这与第 1 节的非退化配对矛盾，即证 (13)。

最后，若 \(u_l\) 从某处起始终为零，用第 4 节末的单调性得到正向 \(v_l\) 最终为零。若某次 \(u_l\ne0\)，用 (13) 得到同样的结论。对偶即得负向结论。

## 8. 不限根基幂零指数的相邻次数限制

本节去掉 \(\mathfrak m^4=0\) 的假设。保留交换局部自入射性、\(b>1\) 及 \(r=\dim\mathfrak m/\mathfrak m^2\)。仍记 \(T_{n,j}\) 为完全分辨率第 \(n\) 项的顶，\(d_{n,j}\) 是微分，\(D_{n,j}\) 是它的一次项。本节将 \(u_n,v_n\) 换成如下两个数：
\[
 \begin{aligned}
     a_{n,j}
       &=\dim_k\operatorname{im}\bigl(\{w\in P_{n,j}:
          d_{n,j}w\in(\mathfrak m^2\cap\operatorname{ann}\mathfrak m^2)P_{n-1,j}\}
                                      \longrightarrow T_{n,j}\bigr),\\
     b_{n,i}'&=\dim_k\ker D_{n,i}^{\mathsf T}.
 \end{aligned}
\]
在第 7 节的情形这就是 \(u_{n,j},v_{n,i}\)。一般地，若 \(\operatorname{ann}\mathfrak m^2\subseteq\mathfrak m^2\)，则 \(a_{n,j}\) 测量顶中有代表被 \(\mathfrak m^2\) 消去的向量空间的维数。在任一情形，\(b_{m+1,i}'\) 测量 \(M_{m,i}\to A/\mathfrak m^2\) 的映射在顶上能给出的线性泛函空间的维数。

取 \(m=n+d\)，其中 \(d\ge0\)。有
\[
 \boxed{\quad
     \dim_k\underline{\operatorname{Hom}}_A(\Omega^{d-p}M_i,M_j)
        \ \ge\ {r\choose p}\, b_{m+1,i}' a_{n,j}
                \qquad (0\le p\le r).
      \quad}                                                         \tag{19}
\]
这里 \(M_i\) 指原来的第零次代表，允许 \(d-p<0\)。尤其
\[
      \boxed{\quad a_{n,j}>0\quad\Longrightarrow\quad
           b_{n+1,i}'=\cdots=b_{n+r+1,i}'=0
                                  \quad\text{对所有 }i .\quad}        \tag{20}
\]
故即使根基幂零指数较高，也有由嵌入维数控制的共同区间。

**证明。** 在两个完全分辨率上，分别为 \(x_1,\ldots,x_r\) 的乘法选取零伦，同一个模使用同一组选取。零伦存在是因为这些模都是稳定砖，根基的乘法在稳定范畴中为零。记零伦模根基后的算子为 \(H_l\)，一次微分沿 \(x_l\) 方向的系数为 \(\partial_l\)，仍略去标号。两者在同调下标上的次数为 \(1,-1\)，并满足
\[
             \partial_l H_h+H_h\partial_l=\delta_{lh}1.              \tag{21}
\]
在两个分辨率之间，若 \(F\) 是降低下标 \(d\) 的齐次链映射，即 \(d_{\rm tar} F=(-1)^d Fd_{\rm src}\)，则用实际零伦 \(h_l\) 作
\[
               \nabla_l F=h_{l,\rm tar}F-(-1)^d Fh_{l,\rm src}.
\]
这是降低下标 \(d-1\) 的链映射，因为零伦的边界是同一中心元的乘法。计算只在选定的链映射上进行。完全分辨率的比较见《稳定AR猜想-中心元与合冲轨道的检测》§3。特别地，零伦的链映射必在各次顶上为零。

取上面 \(a_{n,j}\) 所指空间的一组基及提升 \(w\)，再取 \(\ker D_{m+1,i}^{\mathsf T}\) 的一组基及常数行提升 \(\lambda\)。对每一对基向量，由
\[
        d_{n,j}w\lambda d_{m+1,i}=0
\]
知矩阵 \(w\lambda:P_{m,i}\to P_{n,j}\) 诱导 \(M_{m,i}\to M_{n,j}\) 的映射。向两边延拓为降低下标 \(d\) 的链映射 \(F\)，按次数加上符号并使第 \(m\) 次分量仍为 \(w\lambda\)。记其顶上算子为 \(\bar F\)，则
\[
   \bar F_m=\bar w\bar\lambda,\qquad
   \partial_l\bar F_m=0,\qquad \bar F_m\partial_l=0
                                 \quad(1\le l\le r).                 \tag{22}
\]
这些 \(\bar F_m\) 在线性映射空间内线性无关。

对每个大小为 \(p\) 的子集 \(I=\{i_1<\cdots<i_p\}\)，取
\(\nabla_{i_p}\cdots\nabla_{i_1}F\)。为区分它们，再取一列 \(j_1,\ldots,j_p\)，在靶的顶上后接 \(p\) 次一次微分系数。按使同序子集取正号的次序，有
\[
   \partial_{j_1}\cdots\partial_{j_p}
       \bigl(\overline{\nabla_{i_p}\cdots\nabla_{i_1}F}\bigr)_m
       =\det(\delta_{j_a i_b})_{a,b=1}^p\,\bar F_m.                   \tag{23}
\]
为核对它，将左边展开，若有 \(h>0\) 个 \(H\) 在 \(\bar F\) 右边，左边只有 \(p-h\) 个。由 (21)，移过这 \(p-h\) 个 \(H\) 后还剩至少 \(h\) 个 \(\partial\)。将其中最靠近 \(\bar F\) 的 \(h\) 个按链映射关系移到右边，就出现 \(\bar F_m\partial_l\)，由 (22) 为零。若全部 \(H\) 都在左边，任何没有把全部 \(\partial\) 与 \(H\) 配完的项都由 \(\partial_l\bar F_m=0\) 消去，其余恰是行列式展开。该论证不要求不同的 \(\partial_l\) 反对易，也没有除以阶乘。

令 \(j_1<\cdots<j_p\) 遍历各子集，得这些链映射在模去零伦后仍线性无关。余核上的映射为 \(M_{m,i}\to M_{n+p,j}\)，同时去掉 \(n+p\) 次合冲，即得 (19)。

若 \(a_{n,j}>0\)，反设存在 \(0\le d\le r\) 及某个 \(i\) 使 \(b'_{n+d+1,i}>0\)，取最小的 \(d\)。在 (19) 中用 \(p=d\)，稳定正交性给 \(i=j\)。若 \(d<r\)，则偏导 \(d\) 次所得链映射是零次自映射，在稳定范畴中为标量。对同一条分辨率再作一次 \(\nabla_l\)，顶上为零，因为标量与 \(H_l\) 交换。这与 (23) 中取 \(p=d+1\) 矛盾。

若 \(d=r\)，取一个 \(F\) 并作全部 \(r\) 次运算。由 (23)，所得链映射在稳定范畴中为非零标量，因而在每个顶上均为该标量。再次使用 (23)，允许 \(j_1,\ldots,j_r\) 重复，知所有从 \(T_{n+r,i}\) 到 \(T_{n,i}\) 的 \(r\) 个一次系数的复合的像都落在 \(k\bar w\) 中。然而由 \(d\) 的最小性，\(b'_{l,i}=0\) 对 \(n+1\le l\le n+r\) 成立，故各步一次系数的像之和均为全部靶空间。于是 \(T_{n,i}=k\bar w\)，由 (22) 有 \(D_{n,i}=0\)。这与《稳定AR猜想-中心元与合冲轨道的检测》§11.3 所证全部移位的迹理想为 \(\mathfrak m\) 矛盾。这就证明了 (20)。
