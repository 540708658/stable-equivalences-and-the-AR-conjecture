# 单模像中的子模与路径代数商

2026 年 12 月 13 日。底域 \(k\) 代数闭，特征任意。取右模，矩阵在行向量的右边作用，路径从左向右相接。记 \(J=J(B)\)，\([1]=\Omega^{-1}\)。下面给出一个从短正合列的分裂直接构造子模的方法。与《综合方向研究记录-2026-12-03》中“从整组短正合列构造对端的普通代数商”一节相比，这里同时指定了商的零化理想条件及单模像中的子模。

## 1. 所用的分裂条件

设 \(B\) 为基本自入射代数，无半单块，\(e_i\) 为一组完全本原正交幂等元，\(S_i\) 为相应的单模。设 \(Y\) 是无投射直和项的右模，每个 \(S_i\) 都嵌入 \(Y\)，且对任何 \(i\) 及任何两支稳定态射有
\[
          Y\xrightarrow{d}S_i[1]\xrightarrow{a[1]}Y[1],
                  \qquad a[1]d=0.                                  \tag{1}
\]
令
\[
 E_{ij}(Y)=\operatorname{span}_k
     \{\,d a:S_i\xrightarrow{a}Y\xrightarrow{d}S_j[1]\,\}
                 \subseteq\operatorname{Ext}^1_B(S_i,S_j).
\]
由 \(S_i\to Y\) 可取普通映射代表，\(d\) 可取短正合列代表。取箭图 \(Q\)，在 \(i\to j\) 处取 \(\dim E_{ij}(Y)\) 支箭。对每对顶点都能从上述复合本身选一组基。

**命题。** \(Q\) 无有向圈。存在满同态
\[
                 \pi:B/\operatorname{ann}_B Y\longrightarrow kQ       \tag{2}
\]
保持顶点，沿 \(\pi\) 限制的箭扩张正是所选基。将 \(kQ\) 的模也沿此同态看成 \(B\)-模，则
\[
        \bigoplus_j D(kQ e_j)^{s_j}\ \lhook\joinrel\longrightarrow\ Y,
              \qquad s_j=\dim_k\operatorname{Hom}_B(S_j,Y),           \tag{3}
\]
其中 \(D=\operatorname{Hom}_k(-,k)\)。此嵌入在 socle 上为同构。特别地，若 \(s=(s_i)_i\) 是列向量，\(N_{ij}=\dim E_{ij}(Y)\)，则对全部 \(n\ge0\) 有
\[
      \left[\operatorname{soc}^{n+1}Y/\operatorname{soc}^{n}Y:S_i\right]
                 \ \ge\ (N^n s)_i .                                 \tag{4}
\]

## 2. 证明

写 \(\rho\) 为 \(Y\) 的表示，\(\sigma_i\) 为 \(S_i\) 的表示。把 \(B/J\) 提升为 \(B\) 中由 \(e_i\) 张成的子代数。对每支箭 \(\alpha:i\to j\) 选择 \(a_\alpha:S_i\to Y\) 和 \(d_\alpha:Y\to S_j[1]\)。将后者取成扩张的非对角块 \(d_\alpha(c):Y\to S_j\)，在各 \(e_l\) 上为零。于是
\[
 d_\alpha(bc)=\rho(b)d_\alpha(c)+d_\alpha(b)\sigma_j(c).
\]
以下公式均按矩阵相乘，故 \(a_\alpha d_\alpha(c)\) 表示先作用 \(a_\alpha\)。对任意 \(a:S_j\to Y\)，由 (1) 沿 \(a\) 推出的扩张分裂，故有线性算子 \(h_{\alpha,a}\) 满足
\[
       h_{\alpha,a}\rho(c)-\rho(c)h_{\alpha,a}=d_\alpha(c)a.          \tag{5}
\]
可以按所选分裂截面的符号取这个等式。它蕴含 \(h_{\alpha,a}\) 与全部 \(\rho(e_i)\) 交换。取非零 \(a\) 即得 \(d_\alpha(\operatorname{ann}_B Y)=0\)。记 \(h_{\alpha,\beta}=h_{\alpha,a_\beta}\)，其中箭 \(\alpha,\beta\) 相接。

对长 \(n\ge1\) 的路径 \(\gamma=\alpha_1\cdots\alpha_n\)，定义
\[
    \pi_\gamma(c)=a_{\alpha_1}
        h_{\alpha_1,\alpha_2}\cdots h_{\alpha_{n-1},\alpha_n}
        d_{\alpha_n}(c).
\]
平凡路径的系数取 \(\sigma_i\)。把 \(d_{\alpha_n}(bc)\) 展开，并用 (5) 将 \(\rho(b)\) 逐次移向左边，得到
\[
                    \pi_\gamma(bc)
                  =\sum_{\gamma=\xi\eta}\pi_\xi(b)\pi_\eta(c).
\]
对任意 \(m\ge2\) 保留长小于 \(m\) 的路径就得到从 \(B/\operatorname{ann}_B Y\) 到 \(kQ/J_Q^m\) 的含幺同态。这里 \(J_Q\) 是箭理想。各顶点保持，箭系数所给的泛函在对应的一次根基层上线性无关。故在一次根基层上满，由相乘依次在每层上满。这些同态全都满射。因源维数有限，\(Q\) 不能有圈。取充分大的 \(m\) 得 (2)。

在每个 \(\operatorname{Hom}_B(S_j,Y)\) 中固定一组基。对其中的 \(a\) 和终点为 \(j\) 的路径 \(\gamma\)，取行向量
\[
   v_{\gamma,a}=a_{\alpha_1} h_{\alpha_1,\alpha_2}\cdots
                     h_{\alpha_{n-1},\alpha_n} h_{\alpha_n,a}.
\]
长零时取 \(a\) 的像向量。再用 (5)，有
\[
                v_{\gamma,a}\rho(c)
                     =\sum_{\gamma=\xi\eta}\pi_\xi(c)v_{\eta,a}.
\]
这正是 (3) 左边相应路径对偶基的右作用。所得模映射在 socle 上为同构，因而单射。子模的第 \(n\) 层 socle 滤过由与大模相应项取交得到，故每一层的商仍单射，得到 (4)。

## 3. 同一个商上的投射模

令 \(C=kQ,\ K=\ker(B\to C)\)，\(P\twoheadrightarrow Y\) 为投射盖，\(W=\Omega Y\) 为其核。则
\[
        (0:_Y K)\cong\bigoplus_j D(Ce_j)^{s_j},\qquad
          W/WK\cong\bigoplus_i(e_i C)^{t_i},
            \quad t_i=[\operatorname{top}W:S_i].                      \tag{6}
\]
第一式由 (3) 及左边作为 \(C\)-模的 socle 恰为 \(\operatorname{soc}_B Y\) 得到，因为右边内射。第二式需要保证用的是同一个 \(\pi\)。

对任意 \(d_0:Y\to S_i[1]\)，仍用 \(d_0(c)\) 记正规化后的非对角块。它可提升到 \(Y\to(e_i C)[1]\)。事实上，令 \(\beta(c):Y\to e_i C\) 的平凡路径分量为 \(d_0(c)\)，按从 \(i\) 出发的路径取其余分量
\[
        \beta_{\alpha_1\cdots\alpha_n}(c)
         =h_{0,\alpha_1}h_{\alpha_1,\alpha_2}\cdots
                      h_{\alpha_{n-1},\alpha_n}d_{\alpha_n}(c).
\]
这里 \(h_{0,\alpha_1}\) 用 (1) 对 \(d_0,a_{\alpha_1}\) 取得。与第 2 节相同的展开给出
\[
            \beta(bc)=\rho(b)\beta(c)+\beta(b)\pi(c).
\]
故它确实给出一个扩张。将 \(P\to Y\) 提升到这个扩张的中项，限制到 \(W\) 得到 \(\varphi:W\to e_i C\)。其顶商给出原来 \(d_0\) 对应的 \(W\to S_i\)。由于 \(W\subseteq PJ\)，后一个映射没有选择上的歧义。对各 \(i\) 的一组基一起提升，得到 \(W/WK\) 到 (6) 右边的满射。它在顶上同构且目标投射，所以是同构。

记 \(\operatorname{tr}_B X=\sum_{f:X\to B}f(X)\)，这是双边理想。若 \(B\) 对称，则 (6) 蕴含
\[
               \operatorname{tr}_B(\Omega^2 Y)
                +\operatorname{tr}_B(\Omega^{-1}Y)\subseteq K .        \tag{7}
\]
具体说，取 \(P'\to W\) 为投射盖。由 (6) 第二式，\(P'/P'K\to W/WK\) 为同构，故 \(\Omega W\subseteq P'K\)。因 \(B\) 自入射，\(\Omega W\to B\) 的任一映射都从 \(P'\) 限制得到。由此得到 \(\operatorname{tr}_B(\Omega^2 Y)\subseteq K\)。另一方面，令 \(I\) 为 \(Y\) 的内射包。由 (6) 第一式，\((0:_I K)=(0:_Y K)\)。对称性给出 \(I\) 到任一投射模的映射若在 \((0:_I K)\) 上消失，其全部矩阵条目都在 \(K\) 内。事实上，对正则模，\(K\) 的左零化子、右零化子和相对于对称化迹的正交补一致，再取一次正交补得 \(K\)。将此用于 \(I\twoheadrightarrow \Omega^{-1}Y\) 后接到 \(B\) 的映射，得到 \(\operatorname{tr}_B(\Omega^{-1}Y)\subseteq K\)。

## 4. 四个相邻的模

再假设 \(B\) 对称，\(\underline{\operatorname{End}}_B(Y)=k\)，且 \(W=\Omega Y\) 的顶和 socle 各自至少含两种单模。则
\[
            \boxed{\quad \sum_{q=-1}^{2}\operatorname{tr}_B(\Omega^qY)
                            \ \subseteq\ K .\quad}                    \tag{8}
\]
由 (7) 只须处理中间两项。下面保留第 2 节所选的同态 \(\pi\)。两项的证明都按 \(\pi\) 中最短的非零路径系数进行，并且都用到 \(Y\) 和 \(W\) 不含投射直和项，从而各自的迹理想都包含于 \(J\)。

**先处理 \(W\)。** 假设在 \(\pi(\operatorname{tr}_B W)\) 中最短的非零路径系数的长度为 \(n\ge1\)。取 \(\gamma=\alpha_1\cdots\alpha_n\)，始点为 \(i\)，有 \(f:W\to e_i B,\ w\in W\) 使 \(\pi_\gamma(f(w))\ne0\)。令
\[
             v=a_{\alpha_1}h_{\alpha_1,\alpha_2}\cdots
                                    h_{\alpha_{n-1},\alpha_n}\in Ye_i .
\]
这是第 2 节按长 \(n-1\) 的前缀和最后的 \(a_{\alpha_n}\) 得到的向量。故它被 \(\operatorname{tr}_B W\) 消去，理由是该理想的像包含于 \(J_C^n\)，而前缀长度严格小于 \(n\)。

在 \(P e_i\) 内提升 \(v\) 为 \(\tilde v\)。则 \(w'\mapsto\tilde v f(w')\) 取值于 \(W\)，这是 \(W\) 的一个自同态。它不可能可逆，否则 \(f\) 单射，而 \(W\) 的 socle 至少有两种单模，不能嵌入 \(e_i B\)。所以此自同态在稳定范畴中为零。这里用到 \(W\) 是无投射项的不可分解稳定砖，非单位在其稳定端环中的像为零。故它后接任何 \(W\to S_j\) 均为零。

把 \(P\to Y\) 提升到 \(d_{\alpha_n}\) 的扩张中项。其在 \(W\) 上的限制记为 \(\varphi:W\to S_{t(\alpha_n)}\)。对 \(c=f(w)\in J\)，计算提升映射在 \(\tilde v c\) 上的值，得到
\[
                \pi_\gamma(c)=v d_{\alpha_n}(c)
                            =\varphi(\tilde v c)=0 ,
\]
矛盾。

**再处理 \(Y\)。** 假设在 \(\pi(\operatorname{tr}_B Y)\) 中最短的非零路径系数的长度为 \(n\ge1\)。取这样的 \(\gamma=\alpha_1\cdots\alpha_n\)、\(f:Y\to e_iB\) 和 \(y\in Y\)。在 \(P e_i\) 中提升 \(a_{\alpha_1}(1)\) 为 \(u\)。因该向量在 socle 内，\(g:y'\mapsto u f(y')\) 给出 \(Y\to W\) 的模同态。对第 3 节的提升取 \(d_0=d_{\alpha_1}\)，其目标为 \(e_j C\)，其中 \(j=t(\alpha_1)\)。由 \(\beta\) 的公式，此时 \(\pi_\gamma(f(y))\) 正是 \(\varphi g(y)\) 在后缀 \(\alpha_2\cdots\alpha_n\) 上的系数。事实上，计算在扩张中项中 \(u\) 的像右乘 \(f(y)\) 的结果，除了 \(a_{\alpha_1}\beta(f(y))\) 外还有一项在 \((e_j C)\pi(f(y))\subseteq J_C^n\) 中，不影响长 \(n-1\) 的系数。

由于 \(B\) 对称，稳定范畴的 Serre 函子是 \(\Omega\)。\(\underline{\operatorname{Hom}}_B(Y,W)\) 对偶于 \(\underline{\operatorname{End}}_B(W)=k\)。任一 \(Y\to W\) 后接非截面 \(W\to Z\) 都稳定为零。确实，再后接任一 \(Z\to W\) 得到的 \(W\to W\) 不是单位，其稳定类为零，用 Serre 配对即得。这里的 \(\varphi:W\to e_j C\) 不是截面，因为后者的顶是单模，而 \(W\) 的顶至少含两种单模。故 \(\varphi g\) 经投射模分解，其像在
\[
                (e_j C)\pi(\operatorname{tr}_B Y)
                            \ \subseteq\ J_C^n
\]
内。后缀的系数为零，矛盾。这就证明了 (8)。

## 5. 对交换局部端的应用及相邻移位

设 \(A\) 为交换局部非半单自入射代数，\(B\) 基本对称、无半单块，有 \(b>1\) 个单模。取两者之间的三角稳定等价 \(F:\underline{\mathrm{mod}}\,A\to\underline{\mathrm{mod}}\,B\)，尤其可取 Morita 型稳定等价。写
\[
       U_i=F^{-1}S_i,\quad M_{l,i}=\Omega^l U_i,\quad Y_l=F(k[l]).
\]
普通代表总去掉投射直和项。没有 \(U_i\) 属于 \(k\) 的合冲轨道，否则将全组移位后，另一非零成员到 \(k\) 的顶商就违背稳定正交。由《稳定AR猜想-中心元与合冲轨道的检测》§§1–2，
\[
                 k\longrightarrow M_{l,i}\longrightarrow k[1]
                   \quad\text{的复合为零。}
\]
故每个 \(Y_l\) 满足 (1)。它的 socle 和顶的第 \(i\) 个重数分别为
\[
    \dim\operatorname{top} M_{l,i},\qquad \dim\operatorname{soc}M_{l,i},
\]
因为在无投射项代表与单模之间普通 Hom 等于稳定 Hom。它们均非零，而且 \(Y_l\) 是稳定砖。第 1 至 4 节全都适用。记 \(E^l_{ij}=E_{ij}(Y_l)\)。对应的基在 \(A\) 端取自 \(M_{l,i}\to k\to M_{l,j}[1]\) 的复合。

**三次相邻的消失。** 固定 \(l\) 所得的商 \(C\) 和核 \(K\)。由 (8)，若 \(l-1\le m\le l+1\)，则对任一沿 \(\pi\) 限制的 \(C\)-模 \(Z\) 有
\[
       \underline{\operatorname{Hom}}_B(Y_m,Z)
         =\operatorname{Hom}_B(Y_m,Z)
         \cong\operatorname{Hom}_C(Y_m/Y_mK,Z),
\]
而 \(Y_m/Y_mK\) 为 \(C\)-投射模。确实，第一式用 \(\operatorname{tr}_B Y_m\subseteq K\)，后一断言用 \(\operatorname{tr}_B(\Omega Y_m)\subseteq K\) 作用于投射盖的核。故这个函子在 \(\mathrm{mod}\,C\) 上正合。将此用于箭代表的二层模，知道对任一 \(\xi\in E^l_{ij}\)，都有
\[
             Y_m\longrightarrow S_i\xrightarrow{\xi} S_j[1]
                       \quad\text{复合为零}\qquad (|m-l|\le1).        \tag{9}
\]
沿 \(F^{-1}\) 运输后，这说的是相应的 \(\Omega^m\xi:M_{m,i}\to M_{m-1,j}\) 在 socle 上为零。更准确地说，这里的 \(\xi\) 在 \(A\) 端指 \(F^{-1}\xi\)。在 (9) 中取 Serre 对偶，所得映射为从 \(\underline{\operatorname{Hom}}(S_j[1],Y_{m-1})\) 到 \(\underline{\operatorname{Hom}}(S_i,Y_{m-1})\) 的前合成。故 \(\Omega^{m-1}\xi:M_{m-1,i}\to M_{m-2,j}\) 在顶上为零。

**相邻移位的路径可以合并计秩。** 对整数 \(p,q\) 满足 \(q=p\) 或 \(q=p-1\)，任一复合
\[
                 Y_p\longrightarrow S_i[1]\longrightarrow Y_q[1]
\]
为零。第一种由 (1)，第二种因 \(Y_p\) 是稳定砖且不与 \(S_i[1]\) 同构。因此第 2 节的 (5) 允许源为 \(Y_p\)、靶为 \(Y_q\)，左右两个 \(\rho\) 要分别取靶和源的作用矩阵。

具体地，固定 \(l,n,i,j\)，\(n\ge1\)。在沿 \(i=i_0,\ldots,i_n=j\) 对所有
\[
   \operatorname{Ext}^1_B(S_{i_0},S_{i_1})\otimes\cdots\otimes
   \operatorname{Ext}^1_B(S_{i_{n-1}},S_{i_n})
\]
取直和的空间中，令 \(V^l_{ij,n}\) 为各
\[
     E^{p_1}_{i_0i_1}\otimes E^{p_2}_{i_1i_2}\otimes\cdots\otimes
     E^{p_n}_{i_{n-1}i_n}
     \quad\bigl(p_{n+1}=l,\ p_a-p_{a+1}\in\{0,1\}\bigr)
\]
之和。则
\[
    [\operatorname{soc}^{n+1}Y_l/\operatorname{soc}^nY_l:S_i]
           \ \ge\ \sum_j \dim V^l_{ij,n}\,[\operatorname{soc}Y_l:S_j].
                                                                        \tag{10}
\]
事实上从构造中的纯张量中挑一组基，对每个张量再任取终点 \(S_j\to Y_l\) 的一组基。使用第 2 节 \(v_{\gamma,a}\) 的公式，将 \(h\) 取为相应两个移位之间的线性映射。各所得向量被 \(J^{n+1}\) 消去。用 \(c_1,\ldots,c_n\in J\) 依次作用时，(5) 每次至少消去一个 \(h\)，恰有 \(n\) 个因子时只有每次消去一个的项保留。结果是所选纯张量在 \((\bar c_1,\ldots,\bar c_n)\) 上的值乘终点的 socle 向量。故在第 \(n+1\) 层上这些向量线性无关。这里不同移位的箭类可能重合，必须取子空间之和的维数。

特别是 \(E^l_{ij}+E^{l+1}_{ij}\) 可在同一层使用。若存在任意长的非零箭列，沿该列的移位保持或每次下降一，则与 (10) 及 \(J\) 的幂零性矛盾。只对每个 \(l\) 单独知道无圈不能排除各图都很小或全空。还没有证明错数会迫使这种长路径存在。

## 6. 用一次微分比较各个箭空间

在第 5 节的假设下再设 \(A\) 的 Hilbert 函数为 \((1,r,r,1)\)。沿用[三层模的记录](稳定AR猜想-交换局部代数的三层模与投射分解.md) §§4–7 的 \(u_n,v_n\)，令 \(T_{n,i}=\operatorname{top}M_{n,i}\)。记 \(D_{n,i}:T_{n,i}\to (\mathfrak m/\mathfrak m^2)\otimes T_{n-1,i}\) 为完全分辨率的一次微分。其各个系数矩阵的共同核维数为 \(u_{n,i}\)，各像之和的余维为 \(v_{n,i}\)。记 \(D^l_{ij}\) 为三层模记录 §5 中由顶到底的一次扩张像空间，这里取空间本身而非其维数。则
\[
 \begin{aligned}
       &D^l_{ij}\subseteq E^l_{ij}\cap E^{l+1}_{ij},\\
       &u_{l+1,i}=0\quad\Longrightarrow\quad D^l_{ij}=E^{l+1}_{ij},\\
       &v_{l-1,j}=0\quad\Longrightarrow\quad D^l_{ij}=E^l_{ij}.         \tag{11}
 \end{aligned}
\]

说明下标及证明。给定 \(\xi:S_i\to S_j[1]\)，将其 Serre 对偶的自变量记为 \(\eta:S_j\to\Omega^2 S_i\)，在 \(A\) 端记取完全分辨率后顶上的映射为 \(H_p:T_{p,j}\to T_{p+2,i}\)。这里 \(H_p\) 只指该映射，不是中心元的零伦。它们和各个一次微分系数交换。对 \(E^l_{ij}\) 中的复合 \(M_{l,i}\xrightarrow{a}k\xrightarrow{d}M_{l-1,j}\)，Serre 配对考察的是
\[
          k\xrightarrow{d}M_{l-1,j}\xrightarrow{\Omega^{l-1}\eta}
                    M_{l+1,i}\xrightarrow{\Omega a}\Omega k .
\]
对一切 \(d\) 配对为零，当且仅当后两支复合稳定为零。去一次合冲并让 \(a\) 遍历全部顶商，得到
\[
            (E^l_{ij})^\perp=\{\eta:H_{l-2}=0\}.
\]
对 \(D^l_{ij}\) 则再将 \(d\) 写成 \(k\to k[1]\to M_{l-1,j}\)，其中后者来自 \(k\to M_{l,j}\)。故在取顶的计算中还要沿一次扩张作用一次，即
\[
    (D^l_{ij})^\perp
       =\{\eta: D_{l+1,i}H_{l-1}
                   =(1\otimes H_{l-2})D_{l-1,j}=0\}.
\]
这里对 \(M_{l+1,i}\to M_{l,i}\) 所用的意思是取微分的一次系数。具体地，取顶商 \(a:M_{l,i}\to k\)，将 \(\Omega a:M_{l+1,i}\to\mathfrak m\) 后接任意 \(\mathfrak m/\mathfrak m^2\to k\)，所得顶商就是 \(a\) 接在相应一次系数之后。这也直接验证了上式。两式取正交补得到 (11)。

例如，若全组从某次起 \(u_n=v_n=0\)，在这一端 \(E^l_{ij}=D^l_{ij}=E^{l+1}_{ij}\) 最终是固定的子空间。若对所有整数 \(n\) 都有 \(u_n=v_n=0\)，则任一从某次通过 \(k\) 分解的一次扩张，在全部次数上均通过 \(k\) 分解。由 (9)，它在完全分辨率的全部顶和 socle 上的作用都为零。此时同一个 \(kQ\) 作为抽象路径代数，可在每次分别按第 2 节实现为商。没有证明这些不同次数上的同态 \(\pi\) 相等。

这里还可直接跟踪 (9) 中的映射。若 \(\Omega^p\xi:M_{p,i}\to M_{p-1,j}\) 在顶上为零，则 \(u_{p,j}=0\) 时其下一次合冲也在顶上为零，\(v_{p,i}=0\) 时其前一次合冲也在顶上为零。这两个断言分别由与微分交换及相应的单射、满射条件得到。
