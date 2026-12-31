# 用中心元检测单模的合冲轨道

2026 年 12 月 12 日。研究记录。本文只用稳定范畴中的复合、完全投射分辨率和普通限制标量。底域 \(k\) 代数闭，模取右模，\(A\) 是基本自入射代数，\(S\) 是非投射单模，\([1]=\Omega^{-1}\)。记
\[
          \widehat{\operatorname{Ext}}^i(X,Y)
              =\underline{\operatorname{Hom}}_A(X,Y[i]).
\]
在正次上这就是普通 Ext。称 \(U\) 为稳定砖是指其稳定端环为 \(k\)，讨论普通模时取不含投射直和项的代表。

## 1. 一个检测结论

取 \(x_1,\ldots,x_r\in J(A)\cap Z(A)\)，令 \(Q=k[t_1,\ldots,t_r]\) 通过 \(t_j\mapsto x_j\) 作用。限制后 \(S\) 是剩余域 \(k\)。若稳定砖 \(U\) 不属于 \(S\) 的合冲轨道，则对任意 \(n>0\)，
\[
 \boxed{\quad
  S\longrightarrow U[p]\longrightarrow S[n]\quad (p\in\mathbb Z)
       \quad\Longrightarrow\quad
  \text{复合限制到 }\operatorname{Ext}^n_Q(k,k)\text{ 后为零}.\quad}
\]
两个箭均在稳定范畴中，先取复合，再将正次 Ext 类按普通短正合列或长扩张限制标量。没有假定限制标量把 \(A\)-投射模送到 \(Q\)-投射模。结论也适用于有限个这样的复合的线性组合，允许使用不同的 \(U\)。

特别地，设 \(A\) 是交换局部非半单自入射代数，\(\mathfrak m=J(A)\)，\(S=k\)。取 \(x_j\) 提升 \(\mathfrak m/\mathfrak m^2\) 的一组基。限制
\[
               \operatorname{Ext}^1_A(k,k)\longrightarrow
               \operatorname{Ext}^1_Q(k,k)
\]
为同构。因此任何通过 \(U\) 的任意移位分解的 \(k\) 的一次自扩张均为零。在所有正次上，限制是到外代数的满射，因为它保持 Yoneda 乘积且目标由一次生成。若有一个通过实际单模像的移位分解的类在此外代数中非零，则有一个单模像属于 \(k\) 的合冲轨道，整个计数问题在这一对代数上成立。

最后一句的理由是，将全部单模像作同一次移位之后，得到含 \(k\) 的完整稳定正交族。任一其他非零无投射项模均有到 \(k\) 的非零顶商。此顶商不可能经投射分解，否则可提升到投射盖，进而劈出一个投射项。所以这族只有一项。

## 2. 一次的直接证明

可以直接计算经 \(M=U[p]\) 分解的类。取 \(M\) 的无投射项代表以及极小投射盖 \(P\twoheadrightarrow M\)，记其核为 \(K\)。给定 \(u:S\to M\) 和 \(v:K\to S\)，在 \(P\) 中提升 \(u(1)\) 得 \(w\)。因为 \(M\) 不可分解且不为 \(S\)，有 \(w\in PJ(A)\)。限制后的一次扩张在变量 \(t_j\) 上的系数为 \(v(wx_j)\)，这是沿 \(u\) 拉回由 \(v\) 给出的扩张，或直接在二层模上计算得到的。

由于 \(x_j\) 中心且幂零，在稳定砖 \(M\) 上的乘法稳定为零。故存在 \(A\)-映射 \(h:M\to P\)，其后接投射盖为 \(x_j\) 的乘法。记盖为 \(p_0\)。映射
\[
                         z\longmapsto zx_j-hp_0(z)
\]
是 \(P\to K\) 的模映射，故将 \(w\) 送到 \(KJ(A)\)。另一方面，\(h u(S)\) 位于 \(\operatorname{soc}P\) 中且在 \(K\) 内。其在 \(v\) 下的像为零，否则 \(S\) 是不可分解模 \(K\) 的直和项，迫使 \(K\cong S\)。这与不在同一合冲轨道矛盾。于是 \(v(wx_j)=0\)。

在交换局部情形，因 \(K\) 也不可分解且非简单，以上计算还表明
\[
          (K:_P\mathfrak m)\mathfrak m=K\mathfrak m,\qquad
          (K:_P\mathfrak m)=\{w\in P:w\mathfrak m\subseteq K\}.
\]
这里对每个 \(w\) 使用全部 \(v:K\to k\)，而 \(x_j\) 生成 \(\mathfrak m\)。这个等式在 \(U\) 的全部正负合冲上同时成立。

## 3. 高次的证明

对 \(S,U\) 各取一条完全投射分辨率，记为 \(P_X\)，按上标记次数，\(X=\operatorname{coker}(P_X^{-1}\to P_X^0)\)。完全分辨率是双向无界的正合投射复形。在自入射情形，\(\operatorname{Hom}_A^\bullet(P_X,P_Y)\) 的第 \(n\) 次上同调给出 \(\widehat{\operatorname{Ext}}^n(X,Y)\)，复合与移位后的复合对应。可由通常投射比较定理向左提升，再用投射模亦内射向右延拓。零次模映射经投射分解恰好对应零伦。具体地，零伦在余核上给出经过 \(P_X^1\) 的分解，反向则先把经过投射的分解延拓到 \(P_X^1\)，并提升到 \(P_Y^0\)，扣去这一段零伦后在余核上为零，再逐项补足左右两半的零伦。一般次数对移位复形作同样比较。

对 \(x\in J(A)\cap Z(A)\)，因两对象均为稳定砖，各选取次数 \(-1\) 的映射 \(h_X\) 满足
\[
                      dh_X+h_Xd=x\,1_{P_X}.
\]
在 Hom 复形上定义次数减一的运算
\[
              \partial_x(f)=h_Y f-(-1)^{|f|}f h_X .
\]
其与 Hom 微分的反对易子为 \(xf-fx=0\)，所以它作用在上同调上，并满足带符号的 Leibniz 公式。不同的零伦可能给出不同运算，以下只需固定一组选择。令 \(I_U^n\) 为第 \(n\) 次中经 \(U\) 的任意移位分解的复合所张成的子空间，允许各段为任意整数次。则
\[
                   \partial_x(I_U^n)\subseteq I_U^{n-1}.
\]
而 \(I_U^0=0\)，否则 \(S\) 的恒等态射经某个 \(U[p]\) 分解，迫使这两个不可分解对象同构。故在 \(I_U^n\) 上连续作 \(n\) 次这样的运算必为零。

还需把这个运算与普通限制标量联系起来。以 \(S\) 的一维表示为增广 \(\chi:A\to k\)，写 \(\overline A=\ker\chi\)。取 \(P_S\) 的非正次部分为规范化的右 bar 分辨率
\[
                         P_S^{-n}=\overline A^{\otimes n}\otimes A .
\]
记元素为 \([a_1|\cdots|a_n]a\)，令微分中第 \(i\) 个和第 \(i+1\) 个因子相乘的符号为 \((-1)^i\)，末项作用到 \(a\) 上的符号为 \((-1)^n\)。在这些项上取
\[
 h_S([a_1|\cdots|a_n]a)
       =\sum_{i=0}^n(-1)^{i+1}
                  [a_1|\cdots|a_i|x|a_{i+1}|\cdots|a_n]a .
\]
相邻项由中心性消去，仅余右乘 \(x\)。在正一次上令 \(h_S^1=0\)。正一次处的零伦条件可以继续向右求解，因为 \(x\) 消去嵌入于 \(P_S^1\) 的 \(S\)，且各项内射。这样就固定了可供上面使用的一条完整零伦。

若 \(f\) 是次数 \(n>0\) 的上循环，其普通代表为将 \(f^{-n}\) 后接增广所得的 bar 上链 \(\varphi\)。将 \(\partial_x(f)\) 同样后接增广，因 \(h_S^1=0\)，得到
\[
       (-1)^n\sum_{i=0}^{n-1}(-1)^i
             \varphi(a_1,\ldots,a_i,x,a_{i+1},\ldots,a_{n-1}).
\]
在降到零次时，\(S\) 的普通端环到稳定端环是同构。故连续收缩 \(n\) 次所得的标量，仅差整体符号就是 \(\varphi\) 在 \(n\) 个指定中心元上的交错和。

最后，用 \(Q\) 上的 Koszul 分辨率计算限制标量。将 \(e_{j_1}\wedge\cdots\wedge e_{j_n}\) 送到
\[
       \sum_{\tau\in\mathfrak S_n}\operatorname{sgn}(\tau)
          [x_{j_{\tau(1)}}|\cdots|x_{j_{\tau(n)}}]1
\]
并按右 bar 的符号约定在各次乘以必要的整体符号，给出提升 \(k\) 上恒等映射的比较映射。相邻内部乘积因交换而两两消去，末项正是 Koszul 微分。此处可明确取通常 Koszul 微分的第 \(i\) 项符号为 \((-1)^{i-1}\)，将上面第 \(n\) 次的和再乘以 \((-1)^n\)。所以限制类的全部坐标就是上述交错和，只差统一符号。没有除以 \(n!\)，结论在任意特征成立。

## 4. 交换局部情形中迹理想的限制

以下令 \(A\) 为交换局部非半单自入射代数，\(\mathfrak m=J(A)\)。记 \(V=\mathfrak m/\mathfrak m^2\)。先不假定分次。对无投射项的稳定砖 \(M\)，设
\[
                        I=\sum_{h:M\to A} h(M).
\]
在 \(M\) 上每个 \(a\in\mathfrak m\) 的乘法均经有限自由模分解，因而
\[
              \mathfrak m M=IM,\qquad \mathfrak m I=I^2.
\]
第一式的反向包含是因为 \(I\subseteq\mathfrak m\)，否则 \(M\) 有自由直和项。对第一式施加所有 \(h\) 并求和得到第二式。若 \(M\) 不简单，则 \(I\not\subseteq\mathfrak m^2\)，否则由 Nakayama 引理得 \(\mathfrak m M=0\)。

令 \(W=(I+\mathfrak m^2)/\mathfrak m^2\)。在 \(\mathfrak m^2/\mathfrak m^3\) 中必有 \(VW=W^2\)。特别地，假设
\[
                  \operatorname{Sym}^2_k V
                       \longrightarrow \mathfrak m^2/\mathfrak m^3
                     \quad\text{是同构}.                                    \tag{1}
\]
这表示除交换律外没有新的二次关系。则每个不简单的 \(M\) 都满足 \(I=\mathfrak m\)。因为取 \(W\) 的一组基补为 \(V\) 的一组基，若 \(0\ne W\ne V\)，两个不同部分的基向量之积不在 \(W^2\) 内。故 \(W=V\)，再用 Nakayama 引理。

交换 Frobenius 对偶给 \(I^\perp=\operatorname{ann}_A M\)。确实，对各 \(h(m)\) 与 \(a\) 作 Frobenius 配对为零等价于所有 \(h\) 后接泛函均消去 \(ma\)，而这些给出全部对偶泛函。因此在 (1) 下，
\[
           \operatorname{ann}_A M=\operatorname{soc}A,\qquad
           \operatorname{LL}(M)=\operatorname{LL}(A)-1
\]
对每个不简单的稳定砖成立。若 \(U\) 不在 \(k\) 的合冲轨道上，这同时适用于 \(\Omega^n U\) 的全部无投射项代表，\(n\in\mathbb Z\)。第一、二个迹理想等式还可用于 (1) 不成立的代数，只要能从二次乘法排除非零真子空间 \(W\) 满足 \(VW=W^2\)。

## 5. 完全分辨率的线性部分

保留 (1)，取 \(U\) 如上。用下标把它的极小完全自由分辨率写为
\[
      \cdots\longrightarrow P_n\xrightarrow{d_n}P_{n-1}\longrightarrow\cdots,
      \qquad M_n=\operatorname{im} d_n,\quad M_0=U.
\]
设 \(L_n=P_n/\mathfrak m P_n,\ \beta_n=\dim L_n,\ r=\dim V\)。以 \(x_1,\ldots,x_r\) 提升一组基，写
\[
                        d_n\equiv\sum_{j=1}^r x_j D_{j,n}
                                      \pmod{\mathfrak m^2}.
\]
合在一起，\(D_j\) 是 \(\bigoplus_n L_n\) 上次数 \(-1\) 的算子。由 (1) 和 \(d^2=0\)，有
\[
                    D_j^2=0,\qquad D_iD_j+D_jD_i=0\quad(i\ne j).
\]
乘 \(x_j\) 在完全分辨率上零伦。取相应零伦模 \(\mathfrak m\) 得次数 \(1\) 的 \(H_j\)。原零伦等式模 \(\mathfrak m^2\) 给出
\[
                         D_iH_j+H_jD_i=\delta_{ij}1 .
\]
所以，作为 \(D_j\) 作用的分次外代数模，\(\bigoplus_n L_n\) 是自由模，允许无穷多个生成元。这里有一个直接的分解证明。对任意向量 \(u\)，由 \(u=D_1H_1u+H_1D_1u\) 得
\[
           \bigoplus_nL_n=\ker D_1\ \oplus\ H_1(\ker D_1).
\]
直和性来自 \(D_1H_1|_{\ker D_1}=1\)。对 \(j>1\)，\(D_j,H_j\) 都保持 \(\ker D_1\)，且 \(D_j\) 与 \(H_1\) 反对易。逐步分解即可，无须各个 \(H_j\) 互相反对易。

令 \(z_n\) 为 \(\bigcap_j\ker D_j\) 在第 \(n\) 次的维数。对每个非零 \(\lambda\in V^*\)，设
\[
                 p_n(\lambda)=\operatorname{rank}\left(
                   \sum_j\lambda(\bar x_j) D_{j,n}:L_n\to L_{n-1}\right).
\]
由上述分解，\(p_n(\lambda)\) 与 \(\lambda\) 无关，且
\[
      \beta_n=\sum_{a=0}^r\binom ra z_{n-a},
      \qquad
      p_n=\sum_{a=1}^r\binom{r-1}{a-1}z_{n-a},
      \qquad p_n+p_{n+1}=\beta_n.
\]
第二式也可先把 \(\lambda\) 变为第一个坐标，再在分解中数 \(H_1\) 出现的项。因为 \(A\) 内射，从 \(M_n\) 到 \(A\) 的每个映射均能从 \(P_{n-1}\) 上限制得到。故 \(d_n\) 的条目生成 \(M_n\) 的迹理想。按第 4 节，这个理想是 \(\mathfrak m\)，所以每个 \(p_n>0\)。再由 \(\dim M_n+\dim M_{n+1}=\beta_n\dim A\)，有
\[
                  \dim M_n-p_n\dim A
                         =(-1)^n\bigl(\dim U-p_0\dim A\bigr).
\]
这里的交错等式本身不能把右侧的绝对值判定为一。

## 6. 若有错数，二层模的像含有整个正则模

给定一个 Morita 型稳定等价 \(F:\mathrm{mod}\,A\to\mathrm{mod}\,B\)，取与其双伴随的正合张量函子 \(G\)，两端基本且无半单块。仍设 \(A\) 交换局部，\(B\) 有 \(b>1\) 种普通单模 \(S_i\)。写 \(G S_i=U_i\oplus A^{c_i}\)，其中 \(U_i\) 无投射直和项。由第 1 节可知任一 \(U_i\) 均不在 \(k\) 的合冲轨道。

对任意非零 \(\lambda\in V^*\)，令 \(W_\lambda\) 为对应的二层模。取基 \(u,v\)，对 \(x\in\mathfrak m\) 规定 \(ux=\lambda(\bar x)v,\ vx=0\)。在 (1) 下，有
\[
 \boxed{\quad [F(W_\lambda): I_B(S_i)]_{\oplus}
               =2c_i+p_0(U_i)\ \ge1\qquad(1\le i\le b).\quad}
\]
左边是以 \(S_i\) 为 socle 的本原内射在普通张量像中的直和重数。因 \(B\) 自入射，它们也遍历全部本原投射。所以每个 \(F(W_\lambda)\) 都含 \(B_B\) 为直和项，且各投射重数与非零方向无关。

事实上，\(\dim \mathcal P_B(S_i,Y)\) 就是 \(I_B(S_i)\) 的直和重数。任何从简单模到无投射项模的非零映射若经投射分解，则能沿其内射包络延拓，从而劈出一个投射项。伴随 \(G\dashv F\) 在经投射分解的映射空间上也给出同构，故所求重数为
\[
              \dim\mathcal P_A(U_i,W_\lambda)+2c_i .
\]
对第 5 节中 \(U_i\) 的完全分辨率，第一项为
\[
  \operatorname{rank}\bigl(\operatorname{Hom}_A(P_{-1},W_\lambda)
                   \xrightarrow{\,(-)d_0\,}\operatorname{Hom}_A(P_0,W_\lambda)\bigr).
\]
这是因为 \(P_0\) 映满 \(U_i\)，而经投射分解的映射恰是从 \(P_{-1}\) 上限制得到的映射。代入 \(W_\lambda\) 的作用，这个秩正是 \(p_0(\lambda)\)。

较一般地，只要第 4 节的二次乘法检验能排除非零真子空间 \(W\)，就知道上述重数对每个 \(\lambda\ne0\) 都严格为正，虽未必有共同的外代数分解公式。事实上迹理想为 \(\mathfrak m\) 已足以使每个方向的线性矩阵非零。在这个假设下，还有如下简单的数值界。若 \(W_\lambda\) 非投射，则 \(F(W_\lambda)\) 有非投射部分，所以
\[
                          2\dim F(k)>\dim B .
\]
这只是反例必须满足的条件。一般张量像的投射部分没有可用的统一上界，尚不能由此推出矛盾。

## 7. 对端上每个非零一阶方向都是忠实模

沿用第 6 节，令 \(Y=F(k)\)，记 \(I=\operatorname{ann}_B Y\)，
\[
                 T=\{b\in B: bI=Ib=0\}.
\]
本节只需第 6 节的每个 \(F(W_\lambda)\) 含有全部本原投射，不要求 \(Y\) 预先去掉投射项。则
\[
                      I^2=0,\qquad I\subseteq T .
\]
事实上有 \(0\to Y\to F(W_\lambda)\to Y\to0\)。\(I\) 消去两端，所以 \(I^2\) 消去中项。中项含正则模，故忠实，即得结论。较一般地，\(F\) 把每个非半单 \(A\)-模都送到含全部本原投射的模。因为非半单模有一个长度二的非分裂子商，正合函子保子商，而投射内射的子商必为直和项。这里可以在某个非半单本原循环子模中先模掉根基平方，再取根基的一维商来得到所需二层子商。

另外，对每个 \(0\ne x\in I\)，令
\[
           D_\lambda(x):Y\longrightarrow Y,\qquad y\longmapsto \tilde y x
\]
其中 \(\tilde y\) 是 \(y\) 在上述中项中的任意提升，右端取值于子模 \(Y\)。这个 \(k\)-线性映射与提升无关，对 \(x,\lambda\) 分别线性。对 \(\lambda\) 的线性也可从一阶表示看出，或从拉回、推出给出的 Baer 加法看出。它满足
\[
       D_\lambda(bxc)(y)=D_\lambda(x)(yb)c,\qquad
       D_\lambda(x)\ne0\quad(\lambda\ne0,\ x\ne0).
\]
第二式用中项忠实。第一式又给出 \(D_\lambda(x)(YT)=0\)，且像包含于 \(\{z\in Y:zT=0\}\)。

令 \(e_i\) 为 \(B\) 的本原幂等元，\(s_i\in e_iB e_{\pi i}\) 是按右投射 socle 置换选定的 socle 生成元。若 \(Y\) 无投射直和项，则全部 \(s_i\in I\)。此时按 (1) 令
\[
                 h_i=[F(W_\lambda):e_i B]_{\oplus}.
\]
这与第 6 节的内射编号只差 \(\pi\)。在 \(F(W_\lambda)\) 上乘 \(s_i\) 的秩为 \(h_i\)，因为它消去所有无投射项模，在本原投射上只对 \(e_iB\) 有秩一。故 \(\operatorname{rank}D_\lambda(s_i)=h_i\)。若 \(0\ne x\in e_i I e_j\)，从 \(e_iB\) 有简单且本质的 socle 得 \(s_i\in x B\)，从 \(Be_j\) 的左 socle 得 \(s_{\pi^{-1}j}\in Bx\)。因此
\[
                       \operatorname{rank}D_\lambda(x)
                         \ge \max(h_i,h_{\pi^{-1}j})
                         \quad(\lambda\ne0).
\]

以下给出逐角的定量结论。写
\[
   a_i=\dim (Y/YT)e_i,\qquad b_j=\dim\{z\in Ye_j:zT=0\},\qquad
   c_{ij}=\dim e_i I e_j .
\]
若 \(c_{ij}>0\)，则
\[
                c_{ij}+r-1\le(a_i-h+1)(b_j-h+1),                   \tag{2}
\]
其中 \(r=\dim\mathfrak m/\mathfrak m^2\)。始终可以取 \(h=1\)。在 (1) 及 \(Y\) 无投射项的情形，可以取 \(h=\max(h_i,h_{\pi^{-1}j})\)。事实上，上面的双线性映射在
\(\mathbb P(e_i I e_j)\times\mathbb P(V^*)\) 上给出到 \(\mathbb P(\operatorname{Mat}_{b_j\times a_i})\) 的态射。其像的维数是 \(c_{ij}+r-2\)，因为超平面线丛的拉回是 \(\mathcal O(1,1)\)，任何正维射影纤维都会含一条曲线，而这条线丛在每条曲线上的次数都严格为正。像不交于秩小于 \(h\) 的行列式簇，后者余维为 \((a_i-h+1)(b_j-h+1)\)。该余维可在一个非零的 \(h-1\) 阶子式开集上作矩阵消元算出，低秩部分维数更小。由射影维数定理得 (2)。当 \(h=1\) 时，只需用目标射影空间的维数。

若 \(Y\) 无投射项，还有更细的对角检验。\(D_\lambda(s_i)\) 消去 \(YJ(B)\)，像在 \(\operatorname{soc}Y\) 内。令 \(u_i=\dim (\operatorname{top}Y)e_i,\ v_{\pi i}=\dim(\operatorname{soc}Y)e_{\pi i}\)，则相同证明给
\[
                      r\le(u_i-h_i+1)(v_{\pi i}-h_i+1).
\]
在需要时可对原稳定等价逐次复合合冲或余合冲，再取约化双模。只要 \(b>1\)，上面的限制就对这些新的等价分别成立。

## 8. 两个整数向量与环箭可以出现的位置

以下取第 6 节的约化双模，仍假定 (1)。本节结论无需预先知道对端的环箭数。设
\[
 \begin{gathered}
       F=-\otimes_A M,\qquad G=-\otimes_B N,\qquad
       Y=F(k),\qquad U_i=G(S_i),\\
       L=\dim A,\qquad d_i=\dim U_i,\qquad v_i=\dim Ye_i,
       \qquad C_{ij}=\dim e_i B e_j .
 \end{gathered}
\]
用列向量，置 \(p_i=p_0(U_i)\)，并令
\[
                     \delta=d-Lp,\qquad w=v-Cp.
\]
若某个 \(U_i\) 在 \(k\) 的合冲轨道上，计数已经成立。以下假定所有 \(U_i\) 均不在该轨道上。将证明

* \(B\) 对称，\(Lw=C\delta\)，且 \(\delta^{\mathsf T}w\equiv1\pmod L\) 是整数同余。
* 若 \(B\) 有环箭，则所有环箭集中在同一个顶点 \(i\)，其条数至多为 \(r=\dim\mathfrak m/\mathfrak m^2\)。在 \(k\) 中有
\[
                  \delta_i w_i=1,\qquad w_j=0\quad(j\ne i).
\]
* 特别地，在特征零时，有环箭就有 \(\delta_i=w_i=\pm1\)，其余 \(w_j=0\)，且删去 \(i\) 所得的 Cartan 主子矩阵整可逆。

### 8.1. 双模及普通重数

回顾《稳定AR猜想-自入射代数的零根基余中心归约》§2，双模可取为没有投射双模直和项的双伴随代表，且两个张量复合均为相应的正则双模加上投射双模。此时两边单模的像均无投射直和项。以 \(N\) 为例，如 \(S_i\otimes_B N\) 有自由直和项，取其生成元的提升 \(n\in e_iN\)。令 \(s\) 生成 \(\operatorname{soc}A\)。则 \(ns\) 在 \(N/J(B)N\) 中非零。左 \(B\)-投射性表明，用 \(Be_i\) 的左 socle 生成元在左边乘 \(ns\) 仍非零。故由 \(e_i\otimes1\mapsto n\) 所定的双模映射 \(Be_i\otimes_k A\to N\) 在简单 socle 上非零，从而为分裂单射，矛盾。另一方向同理，右边的正则模换为相应本原投射即可。

\(A\) 对称，故 \(N\cong D_kM\)。从
\[
       N\otimes_A M\cong \operatorname{End}_A(M)
\]
看出这个 \(B\)-双模自对偶，这里取左 \(A\)-线性端环，双模作用由 \(M\) 的右作用给出。事实上 \(M\) 在左边自由，矩阵迹后接 \(A\) 的对称化迹给出所需非退化配对。分解中正则双模 \(B\) 没有投射双模直和项，因为这样的直和项必为可分块，而半单块已删去。对偶保投射双模，由 Krull–Schmidt 得 \(D_kB\cong B\)。故 \(B\) 对称，\(C=C^{\mathsf T}\)，第 7 节的 \(\pi\) 是恒等。

由左 \(B\)-投射分解，\(N\cong\bigoplus_j(Be_j)^{d_j}\) 为左模，且 \(e_iN\) 在右边的 \(A\)-秩为 \(v_i\)，后一等式也可由 \(N\cong D_kM\) 看出。逐角取维数有 \(Lv=Cd\)，从而 \(Lw=C\delta\)。在 \(F(k)\) 上作用 \(G\)，按组成列有 \(\dim GF(k)=d^{\mathsf T}v\)，同时这是 \(1\) 加 \(L\) 的一个整数倍。因此
\[
        \delta^{\mathsf T} w
         = d^{\mathsf T}v-2L p^{\mathsf T}v+L p^{\mathsf T}Cp
         \equiv 1\pmod L .
\]
又由稳定 Grothendieck 群，\(|\det C|=L\)。这些全是整数关系，以下的迹则在底域中计算。

### 8.2. 在双模投射盖上比较两端的中心作用

对 \(a\in\mathfrak m\)，可选 \(z=z(a)\in J(B)\cap Z(B)\)，使 \(N\) 上右乘 \(a\) 与左乘 \(z\) 之差经投射双模分解。事实上，在 \(N\otimes_A M\cong B\oplus Q\) 上考察由 \(a\) 所给的双模自同态，取其正则直和项上的分量即得 \(z\)。模去经投射双模分解的映射，张量 \(N\) 后又回到 \(N\) 上的 \(a\) 作用，因为 \(M\otimes_B N\) 在该商中就是 \(A\)。这里张量两侧投射的双模保持经投射双模分解的映射。这个 \(z\) 为根基元，因为其某个幂在正则双模上经投射双模分解，而这种中心元在每个非半单块上都不能是单位。可以按 \(a\) 线性选择 \(z\)。

取双模投射盖及一个分解
\[
        P=\bigoplus_i Be_i\otimes_k A^{\beta_i}
              \xrightarrow{\ \gamma\ } N,
        \qquad H:N\to P,\qquad
        \gamma H=R_a-L_z,\qquad K=H\gamma .
\]
这里 \(\beta_i=\dim\operatorname{top}U_i\)，分解可沿盖提升。因 \(K\) 为双模映射，有
\[
                   K^2=(R_a-L_z)K.                                    \tag{3}
\]
模去两端的根基后 \(K\) 为零。为见这一点，对 \(S_i\otimes_B(-)\) 作约化。此时 \(\gamma\) 成为 \(A\) 上的极小盖 \(P_{i,0}\twoheadrightarrow U_i\)，\(H\) 成为 \(U_i\to P_{i,0}\) 的映射。其像在 \(\mathfrak m P_{i,0}\) 内，否则 \(U_i\) 有自由直和项。

固定 \(\lambda\in V^*\)，将 \(S_i\otimes_B K\) 的矩阵一次项沿 \(\lambda\) 的值记为 \(E_i(\lambda)\)。关键计算是
\[
             E_i(\lambda)^2=\lambda(\bar a)E_i(\lambda),\qquad
             \operatorname{Tr}_k E_i(\lambda)=p_i\lambda(\bar a).      \tag{4}
\]
第一式由 (3) 及 (1) 取二次项。为证第二式，把 \(S_i\otimes_B H\) 延拓到 \(P_{i,-1}\to P_{i,0}\)，这里 \(P_{i,-1}\) 是 \(U_i\) 的内射包。这个延拓就是完全分辨率上乘 \(a\) 的一条零伦在此处的分量。确实，它与微分的复合限制到 \(U_i\) 是乘 \(a\)，向右可由内射性逐项延拓，向左可由投射性逐项提升。用第 5 节的记号，令 \(D=\sum_j\lambda(\bar x_j)D_j\)，以 \(H_0'\) 表示这条零伦模根基后在全部次数上的算子。则
\[
                DH_0'+H_0'D=\lambda(\bar a)1,\qquad
                E_i(\lambda)=(H_0'D)|_{L_0}.
\]
后一个算子消去 \(\ker(D|_{L_0})\)，在其商空间上诱导乘 \(\lambda(\bar a)\)，因为 \(D^2=0\)。商的维数在 \(\lambda\ne0\) 时是 \(p_i\)。这也证明了第二式，包括 \(\lambda=0\)。

### 8.3. 从 \(B\) 到 \(A\) 的迹

写 \(V_B=J(B)/[B,B]\)。如前一记录 §5，两向矩阵迹给出互逆的线性映射
\[
                        t_G:V_B\longrightarrow \mathfrak m,\qquad
                        t_F:\mathfrak m\longrightarrow V_B .
\]
具体地，\(t_G\) 取左乘在右 \(A\)-自由模 \(N\) 上的迹。另一个迹可在左 \(B\)-投射模 \(N\) 上用右乘来算，因为 \(N\cong \operatorname{Hom}_{-B}(M,B)\)，对偶使矩阵转置而不改变对角和的类。

在 \(e_iN\) 上先以 \(R_a-\gamma H\) 代替 \(L_z\)，再把 \(\gamma H\) 的矩阵迹循环换到 \(e_iP\)，得到
\[
              t_G([e_i z(a)])=v_i a-\operatorname{Tr}_{A}(K|_{e_iP}).
\]
一个双模矩阵对角块中 \(e_j B e_j\) 的根基系数在 \(e_i B e_j\) 上右乘的普通迹为零，幂等元系数则贡献因子 \(C_{ij}\)。不同直和项之间的块不贡献迹。故由 (4) 得
\[
                 t_G([e_i z(a)])\equiv w_i a\pmod{\mathfrak m^2}.      \tag{5}
\]
同样，对 \(b\in J(B)\)，\(e_i\) 换成 \(b\) 后，\(P\) 上的每个系数都是在某个 \(Be_j\) 上左乘 \(b\) 再右乘一个元素。两种乘法交换，合成幂零，因而迹为零。故
\[
                      t_G([b z(a)])=a\,t_G([b]).                     \tag{6}
\]
这也表明若某个 \(w_i\) 在 \(k\) 中非零，则 \(V_B\) 可由 \([e_i z(a)]\) 经线性组合及中心乘法生成。事实上，先用 (5) 得到模 \(\mathfrak m^2\) 的全部方向，再由 (6) 逐层提升。

### 8.4. 从 \(A\) 到 \(B\) 的迹与环箭

将 \(V_B\) 投影到 \(\bigoplus_i e_i(J(B)/J(B)^2)e_i\)，记第 \(i\) 分量为 \(\operatorname{pr}_i\)。再令 \(z_i(a)=\operatorname{pr}_i[e_i z(a)]\)。断言
\[
                     \operatorname{pr}_i t_F(a)=\delta_i z_i(a).     \tag{7}
\]
如 8.3 那样取迹，这次对左 \(B\)-投射模计算，得
\[
                t_F(a)=\sum_j d_j[e_j z(a)]
                   + L\,\operatorname{tr}_{B}(K\bmod \mathfrak m).
\]
这里 \(\operatorname{tr}_{B}\) 是左投射模的矩阵对角和模交换子。最后一项之所以有因子 \(L\)，是因为在 \(A\) 上乘任意根基元的普通迹为零，单位的迹为 \(L\)。

固定顶点 \(i\) 和该顶点环箭空间上的任一泛函 \(\mu\)。在 (3) 中，把 \(B\) 作用换成该点对应的双数表示，根基元 \(b\) 的像为 \(\epsilon\mu(\operatorname{pr}_i[b])\)。同时把 \(A\) 换成由 \(\lambda\) 给出的双数表示，变量另记为 \(t\)。由于 \(K\) 的常数项为零，所得矩阵可写成
\[
                  tE_i(\lambda)+\epsilon D+t\epsilon D',
                    \qquad t^2=\epsilon^2=0.
\]
这里 \(D\) 的迹就是 \(\mu\) 作用于 \(\operatorname{pr}_i\operatorname{tr}_{B}(K\bmod\mathfrak m)\) 的结果。先设 \(\bar a\ne0\)，取 \(\lambda(\bar a)=1\)，写 \(E=E_i(\lambda)\)。比较 (3) 的混合项，得
\[
                   ED+DE=D-\mu(z_i(a)) E .
\]
由 (4)，\(E^2=E\)。在 \(\operatorname{im}E\oplus\ker E\) 下比较两个对角块，可知 \(D\) 在这两个对角块分别为 \(-\mu(z_i(a))1\) 和零。因此
\[
                   \operatorname{Tr}D=-p_i\mu(z_i(a)).
\]
不必除以二。代回即得 (7)。由线性也可包括 \(a\in\mathfrak m^2\)，将其写成两个不在 \(\mathfrak m^2\) 中的元素之差即可。

由 (6) 和 \(t_F=t_G^{-1}\)，\(t_F(\mathfrak m^2)\) 位于 \(J(B)^2\) 在余中心中的像内。现在假设 \(i\) 处有环箭。由 \(t_F\) 满和 (7)，有 \(\delta_i\ne0\) 于 \(k\)，且 \(z_i\) 诱导 \(V\) 到该点环箭空间的满射。对 (5) 施 \(t_F\) 和 \(\operatorname{pr}_i\)，得到
\[
             \mathbf 1_{i=j}\,z_i(a)=w_j\delta_i z_i(a)
                         \qquad(\text{全部 }a\in\mathfrak m).
\]
这就证明了 8 节开头关于环箭的结论。在特征零，\(\delta_i,w_i\) 是互逆的整数，因而同为 \(1\) 或同为 \(-1\)。由 \(C\delta=Lw\) 得 \((C^{-1})_{ii}=1/L\)，结合 \(|\det C|=L\) 即得余下主子矩阵的行列式为 \(\pm1\)。

证明只给出 \(z_i\) 的满性，未证明它在 \(V\) 上单射。特别不能将环箭条数的上界当作等式。若 \(B\) 无环箭，(7) 本身也不给出某个 \(w_i\) 为零。

## 9. 根基幂与低幂零指数

若 \(s\ge3\) 且
\[
            A/\mathfrak m^s\cong
                 k[x_1,\ldots,x_r]/(x_1,\ldots,x_r)^s ,
\]
则对任意 \(b\in B\) 及 \(1\le h<s\)，有
\[
            b^h=0\quad\Longrightarrow\quad
                 t_G([b])\in\mathfrak m^2.                           \tag{8}
\]
这里也可对 \(B\) 全部元素定义矩阵迹，不只在根基上定义。更一般地，对任一在 \(A\) 侧自由的 \(B\)-\(A\) 双模均有这个结论。假设 (1) 就对应 \(s=3\)，可以处理全部平方零元，不要求它们消去 \(Y\)。

证明如下。任取 \(\lambda\in V^*\)，沿 \(x_j\mapsto\lambda(\bar x_j)t\) 取值到 \(k[t]/(t^s)\)。将左乘 \(b\) 的矩阵任意提升到 \(k[[t]]\) 上的矩阵 \(D\)。于是 \(D^h\) 的每个条目被 \(t^s\) 整除。在 \(k((t))\) 的一个分裂域中取延拓的 \(t\)-进赋值。每个特征值 \(\alpha\) 都满足 \(v_t(\alpha)\ge s/h\)，因为 \(\alpha^h/t^s\) 是整矩阵 \(t^{-s}D^h\) 的特征值，故对赋值环整。也可直接在首一特征方程中比较最低赋值项。因此 \(\operatorname{Tr}D\) 的赋值严格大于一。其一次项为零，而 \(\lambda\) 任意，故得 (8)。

对第 8 节的等价，设 \(J(B)^n=0\)，取任意 \(m\ge1\) 满足 \(m(s-1)\ge n\)。则 \(t_G\) 诱导满射
\[
                 J(B)/([B,B]+J(B)^m)\twoheadrightarrow V.
\]
这由 (8) 对每个 \(b\in J(B)^m\) 使用 \(h=s-1\) 得到。特别地，若 \(J(B)^{2(s-1)}=0\)，则 \(B\) 的环箭总数至少为 \(r\)，从而按第 8 节，恰为 \(r\) 且全部集中在一个顶点。此时 (5) 和 (7) 在一次商上是互逆计算。无环箭时必有 \(\operatorname{LL}(B)>2(s-1)\)。

还有一项与 \(s\) 无关的观察。在 (1) 下，若 \(b^2=0\)，则 \(b\) 在所有环箭空间中的投影都为零。事实上 \(b\) 幂零故在分裂基本代数的根基中，由 (8) 及 \(t_F(\mathfrak m^2)\subseteq (J(B)^2+[B,B])/[B,B]\) 可知 \([b]\) 没有环箭分量。在第 7 节的情形，对每个 \(i\) 特别有 \(e_i I e_i\subseteq J(B)^2\)。这些结论不禁止不同顶点间的平方零箭。

## 10. 一个本原角的维数下界与等长投射的情形

本节将 (7) 从环箭商加强到 \(V_B\) 中的一个较小的商。即使对端没有环箭，也能得到有用的限制。保留第 8 节的记号和假设。断言
\[
 \boxed{\quad \delta^{\mathsf T}w=1\text{ 在 } k \text{ 中成立},
             \qquad \max_i \dim e_i B e_i\ \ge\ \dim A .\quad}       \tag{10}
\]
第一个等式不是整数等式的断言。第二个不等式涉及实际维数，在任意特征成立。

### 10.1. 保留整个 \(B\) 作用的计算

取 \(a\notin\mathfrak m^2\)，这里及以下 \(a\in\mathfrak m\)。选 \(\lambda(\bar a)=1\)。在 8.2 的双模投射盖上，仅把 \(A\) 通过 \(\lambda\) 换成 \(k[t]/(t^2)\)，不改变 \(B\)。记
\[
     P^0=P/P\mathfrak m=\bigoplus_i (Be_i)^{\beta_i},\qquad
     K(t)=K_0+tK_1,\qquad K_j\in\operatorname{End}_B(P^0).
\]
由 (3) 的一次项
\[
                K_0 K_1+K_1 K_0-K_0=-z(a)K_1 .                      \tag{11}
\]
在左 \(B\)-模的顶上，\(K_1\) 的第 \(i\) 个矩阵是 (4) 的 \(E_i(\lambda)\)，为秩 \(p_i\) 的幂等矩阵。这里的秩为整数 \(p_i\)，因为在 8.2 中它消去 \(\ker D\) 并在其商上诱导恒等。故 \(K_1^2-K_1\) 属于端环根基，因而幂零。将 \(P^0\) 分成 \(K_1\) 的广义特征空间
\[
                          P^0=P^{(1)}\oplus P^{(0)} .
\]
这是左 \(B\)-模的分解，且 \(P^{(1)}\cong\bigoplus_i(Be_i)^{p_i}\)，由顶上的幂等分解即可读出。\(z(a)\) 的左乘因中心性保持两项。

在一个对角块上把 \(K_1\) 记为 \(E\)，\(K_0\) 的相应对角块记为 \(D'\)。在此块上算子 \(T\mapsto TE+ET-T\) 可逆，因为它是 \(1\) 或 \(-1\) 乘恒等加上两个交换幂零算子的和。因此 (11) 有唯一解
\[
                     D'=-z(a)E(2E-1)^{-1}.
\]
这在特征二同样成立。因为 \(E\) 模端环根基为 \(1\) 或 \(0\)，所以 \(D'\) 在第一块上等于 \(-z(a)\) 乘恒等再加 \(z(a)\) 乘一个根基自映射，在第二块上仅有后一项。端环根基中的自映射在左投射模上的矩阵迹属于 \(V_B\)。于是
\[
             \operatorname{tr}_B K_0
                     \equiv-\sum_i p_i[e_i z(a)]
                                  \pmod {z(a)V_B}.
\]
由 8.4 的第一个迹公式，
\[
               t_F(a)\equiv \sum_i\delta_i[e_i z(a)]
                                  \pmod {z(a)V_B}.                   \tag{12}
\]
再施 \(t_G\)，由 (6) 余项属于 \(a\mathfrak m\subseteq\mathfrak m^2\)。在一次商上用 (5) 得 \(\bar a=(\delta^{\mathsf T}w)\bar a\)。这证明 (10) 中的第一个断言。特别是当特征不整除 \(L\) 时，这项信息不能直接由 8.1 的整数同余读出。

### 10.2. 哪些角足够大

对任何在 \(k\) 中满足 \(w_i\ne0\) 的顶点 \(i\)，有更具体的结论
\[
             t_G\big(\{[e_i z]:z\in J(B)\cap Z(B)\}\big)
                          =\mathfrak m .                             \tag{13}
\]
事实上，等号左边是 \(\mathfrak m\) 的一个子理想。对根基元 \(a\) 的乘法只须由 (6) 在中括号内乘 \(z(a)\)，所得仍在同一子空间。(5) 表明左边模 \(\mathfrak m^2\) 已满，故由 Nakayama 引理得到 (13)。因此 \(e_i J(B)e_i\) 至少有 \(L-1\) 维，另有 \(e_i\) 本身。由 (10) 的第一式，至少有一个这样的顶点。 (13) 的证明只在 \(V_B\) 下使用根基元，未把中心提升当成真实代数同态。

由此得到一项等数结论。设 \(A\) 为交换局部非半单自入射代数，满足 (1)。若 \(B\) 与 \(A\) 有 Morita 型稳定等价，且去掉半单块后各不可分解投射 \(B\)-模的组成长度相同，则 \(B\) 也恰有一种非投射单模。这里对 \(B\) 要求自入射，均可取基本代数。

为证，假设 \(b>1\)，则第 6 至 10 节适用。\(B\) 连通，因为非零稳定范畴由 \(Y=F(k)\) 厚生成而 \(Y\) 不可分解，若有另一个非半单块，则该块不可能由 \(Y\) 生成。各投射的共同组成长度 \(n\) 就是 \(C\) 的公共行和。\(n\) 是整数特征值，故整除 \(|\det C|=L\)，由整系数特征多项式除以 \(X-n\) 即见。另一方面 (10) 给出 \(C_{ii}\ge L\) 的顶点。因 \(B\) 连通、对称且 \(b>1\)，这行还有严格正的非对角条目。所以 \(n>L\)，矛盾。

较一般地，在 (1) 下，只要能验证对端每个本原角的根基维数均严格小于 \(L-1\)，就能排除 \(b>1\)。尚不能从任一稳定等价自动推出这一上界或各投射等长。

## 11. 去掉二次关系假设

**结论。** 设 \(A\) 为代数闭域上任意交换局部非半单自入射代数，\(B\) 基本自入射、无半单块，给定两者之间的 Morita 型稳定等价。若 \(b=\ell(B)>1\)，则
\[
       \max_i \dim e_i B e_i\ge L=\dim A,\qquad
       \max_i\dim e_iB>L.                                             \tag{14}
\]
所以只要对端各不可分解投射模的组成长度相同，就有 \(b=1\)。此外，若有环箭，它们仍集中在一个顶点，总数至多为 \(\dim\mathfrak m/\mathfrak m^2\)。这里不再有 (1) 或任何特征限制。

本节的要点是改用零伦的一次分量的秩。第 5 节由 (1) 推出线性微分的平方为零。现在只须证明**零伦模根基以后的平方为零**。这一步用到 \(U_i\) 确实是对端普通单模的稳定像。

### 11.1. 两个方向的一次扩张

继续取第 8 节的约化双模。由第 1 节及 \(b>1\)，对全部 \(i\) 和 \(j\in\mathbb Z\)，\(M=\Omega^j U_i\) 均不在 \(k\) 的合冲轨道中。除第 1 节已证的 \(k\to M\to k[1]\) 的复合为零之外，还有
\[
                  M\longrightarrow k\longrightarrow M[1]
                     \quad\text{的复合必为零}.                       \tag{15}
\]
其实把 \(k\) 换成任意 \(k[t]\) 也成立，这里的方括号表示移位。

用《综合方向研究记录-2026-12-03》和《Hochschild运算与单模计数-研究记录》中一阶表示迹的循环公式即可。为使这里的使用独立于悬移与 Yoneda 扩张之间的符号约定，先同时移位，再用稳定等价，把 (15) 中第一、二个对象变成 \(B\) 的普通单模 \(S_i\) 和某个模 \(Z\)。记两支箭为 \(u:S_i\to Z,\ v:Z\to S_i[1]\)。由第 1 节，\((u[1])v:Z\to Z[1]\) 为零。取 \(u\) 的普通模映射代表，用底空间的一次分裂将 \(v\) 写成短正合列的非对角作用 \(d(c):Z\to S_i\)，\(c\in B\)。沿 \(u\) 拉回和推出的两个非对角作用分别为 \(d(c)u,\ ud(c)\)，故逐个 \(c\) 的迹相同。推出扩张分裂，非对角作用为交换子，迹为零。拉回是 \(S_i\) 的自扩张，作用空间一维，非对角元就是迹本身。因此拉回扩张也分裂。这一论证只用迹的循环性，没有从两个一阶迹子空间的交推断分解。

### 11.2. 稳定态射在顶上的作用

对 \(M=\Omega^j U_i\) 的任意稳定态射 \(\eta:M\to\Omega^2 M\)，有
\[
               f\eta=0\quad\big(f:\Omega^2 M\to k\big)
                         \quad\text{在稳定范畴中}.                     \tag{16}
\]
因为对任意 \(g:k\to\Omega M\)，复合 \(gf\) 是 \(\Omega^2M\) 的经 \(k\) 分解的一次自扩张，由 (15) 为零。所以 \(f\eta\) 与所有这样的 \(g\) 在 Serre 配对下为零。\(A\) 对称，Serre 函子为 \(\Omega\)，故 (16) 成立。在无投射项代表上，到 \(k\) 的普通映射若经投射分解必为零，故 (16) 还表明 \(\eta\) 的每个代表在顶上诱导零映射。

令 \(h\) 为完全分辨率上乘 \(a\in\mathfrak m\) 的任意零伦，仍按下标，\(dh+hd=a1\)。则 \(dh^2=h^2d\)。于是 \(h^2\) 在第 \(n\) 个余核 \(P_n/\operatorname{im}d_{n+1}\) 上给出到第 \(n+2\) 个余核的模映射，而它们是 \(M_n\) 和 \(\Omega^2 M_n\)。由 (16) 这个映射在顶上为零。分辨率极小，两个余核的顶就是 \(L_n,L_{n+2}\)。因此若把 \(h\) 模根基后的算子记为 \(H'\)，有
\[
                           (H')^2=0 .                                \tag{17}
\]
对不同的零伦及其和作同一计算还得到它们模根基后两两反对易。

### 11.3. 新的重数

第 8.2 节取 \(z(a)\) 及 \(H(a)\) 时都按 \(a\) 线性选择，后者只须在线性基上分别选一次分解。对 \(a\in\mathfrak m\) 和 \(\lambda\in V^*\) 满足 \(\lambda(\bar a)=1\)，沿用 8.2 的记号，在每个 \(U_i\) 的分辨率上有
\[
             DH'+H'D=1,\qquad E_i(a,\lambda)=(H'D)|_{L_0}.
\]
第一个等式只用一次项。由 (17) 得 \(H'DH'=H'\)，故 \(E_i(a,\lambda)\) 是幂等矩阵，其像恰是 \(H'(L_{-1})\)。这里用 8.2 中延拓 \(S_i\otimes_B H(a)\) 得到的零伦。\(E_i\) 本身就是 \(S_i\otimes_B K\) 的一次项在 \(\lambda\) 上的值，故对所选参数多项式地变化，不依赖额外延拓。

参数空间 \(\{(a,\lambda):\lambda(\bar a)=1\}\) 不可约。它在 \(\mathfrak m\setminus\mathfrak m^2\) 上局部是平凡仿射空间丛，按任一非零坐标解出一个 \(\lambda\) 坐标即可。幂等矩阵的秩局部常数，因为矩阵及其补幂等的秩都下半连续且和恒定。因此可记
\[
                       p_i'=\operatorname{rank} E_i(a,\lambda)
\]
为与参数无关的非负整数。这里没有根据底域中的迹来恢复整数秩。在 (1) 下它与原来的 \(p_i\) 相同。一般地，直接由 \(\operatorname{im}(H'D)=H'(L_{-1})\) 得
\[
       0<p_i'\le\operatorname{rank}(D:L_0\to L_{-1})
                                      \qquad(\lambda\ne0).             \tag{18}
\]
只须解释严格正性。若 \(p_i'=0\)，则每个 \(a\notin\mathfrak m^2\) 的零伦在 \(P_{-1}\to P_0\) 处模根基为零。\(U_i\) 嵌入于 \(\mathfrak m P_{-1}\)，故其限制的像在 \(\mathfrak m^2P_0\) 内。后接投射盖得到 \(aU_i\subseteq\mathfrak m^2U_i\)。让 \(a\) 遍历根基生成元，即得 \(\mathfrak m U_i=\mathfrak m^2U_i\)，迫使 \(U_i\) 半单，矛盾。

### 11.4. 回到角的维数

现在以 \(p'\) 代替 \(p\)，并置 \(\delta=d-Lp'\)，\(w=v-Cp'\)。在 (4) 的证明中，改用 11.3 的幂等矩阵及其秩，得到 \(\operatorname{Tr} E_i(a,\lambda)=p_i'\lambda(\bar a)\)。先在 \(\lambda(\bar a)\ne0\) 的稠密开集上用缩放，再由多项式恒等延拓。于是 (5) 与 (6) 仍成立。(11) 的两个广义特征空间只用这个顶上的幂等矩阵及其秩，故 (12)、(10)、(13) 及 10.2 的证明都不变。这就证明 (14) 和等长投射的结论。(12) 模去 \(J(B)^2\) 给 (7)，照 8.4 还得到关于环箭的全部结论。

此外，由 (18) 及第 6 节的秩计算，
\[
               [F(W_\lambda):e_iB]_\oplus\ \ge\ p_i'\ \ge1
               \qquad(\lambda\ne0).
\]
于是第 7 节的忠实性和平方零理想结论仍然成立，秩界中的 \(h_i\) 可以取统一下界 \(p_i'\)。第 5 节中 \(d_0\) 的条目生成迹理想，(18) 表明其一次项张满 \(V\)，故每个 \(U_i\) 的迹理想仍是 \(\mathfrak m\)，其零化理想仍是 \(\operatorname{soc}A\)。对任一移位同理，因为 (15) 至 (18) 中的论证对全部移位同时成立。这里未声称在没有 (1) 时，实际的投射重数在所有方向相同。

第 9 节用到的高阶截断条件与上述证明不同。不能仅凭 (17) 推出第 9 节的幂零迹估计。
