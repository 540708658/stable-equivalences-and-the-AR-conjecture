# 中心首一关系扩张下有限 weak SMS 的限制

2026 年 12 月 15 日。取任意特征的代数闭域 \(k\)，模均为有限维右模。此处给出[截断多项式篇](稳定AR猜想-截断多项式扩张的有限weak-SMS与分支.md) §§3–4 的一个无分次推广。它与[主记录 §114](../稳定AR猜想-研究记录-2026-11-21.md) 对一般纤维分解矩阵的计数使用不同的假设。

**命题。** 设 \(B\) 是无半单直因子的有限维自入射 \(k\)-代数，\(x\) 是中心不定元。令
\[
        A=B[x]/(f),\qquad f=x^m+\sum_{j=0}^{m-1}c_j x^j,\qquad m\ge2,
           \qquad c_j\in Z(B)\cap J(B).
\]
则 \(A\) 自入射，且与 \(B\) 有相同的简单模。对 \(A\) 的任一有限 weak SMS，限制到 \(B\) 再去掉投射直和项，所得系统仍为有限 weak SMS，项数不变。若原系统扩张生成，则限制后也扩张生成。因此若 \(B\) 的每个有限 weak SMS 都有 \(\ell(B)\) 项，则 \(A\) 也如此。对完整 SMS 亦有相应的传递。

不要求 \(B\) 交换、对称或可分次，不要求 \(c_0\) 属于 \(J(B)^2\)。本文的弱检测取从任何非零稳定对象到系统中某项有非零映射。反方向可取对偶处理。若仅有稳定正交性而无检测假设，则确实可能丢项。

## 1. 伴随及相对二次扩张

写 \(F=\operatorname{Res}^A_B\)，\(G=-\otimes_B A\)。取 \(x^{m-1}\) 的系数给出 \(B\)-双模同态 \(A\to B\)，乘积配对在两侧均完美。用幂基写矩阵，反对角为一，反对角一侧为零。于是 \(G\) 与余诱导同构，两函子正合且互为左右伴随。由此 \(A\) 自入射，因为 \(B_B\) 内射，\(G(B)=A\) 仍内射。两函子保投射，故也在稳定范畴中互为左右伴随。用 \([1]=\Omega^{-1}\)，二者都与移位交换。又
\[
                            F\nu_A\cong\nu_B F ,                           \tag{1}
\]
因 \(D_k A\cong A\otimes_B D_k B\) 作为左 \(A\) 右 \(B\) 双模成立，仍由上述乘积配对得到。这里 \(\nu\) 为 Nakayama 函子。理想 \(J(B)A\) 幂零，模掉后 \(x^m=0\)，所以 \(J(A)=J(B)A+(x)\)，简单模均由 \(B\) 的简单模取 \(x=0\) 给出。

对 \(A\)-模 \(M\) 记 \(d_M\) 为 \(x\) 在 \(FM\) 上的作用，\(X_M=GFM\)，并置 \(c_m=1\)。有正合列
\[
   0\longrightarrow M\xrightarrow{i} X_M\xrightarrow{q}X_M
                        \xrightarrow{\epsilon} M\longrightarrow0,        \tag{2}
\]
其中 \(\epsilon\) 为作用映射，\(q=1\otimes x-d_M\otimes1\)，
\[
               i(y)=\sum_{j=1}^m\sum_{h=0}^{j-1}
                            d_M^h(y)c_j\otimes x^{j-1-h}.
\]
望远镜求和给出 \(qi=0\) 和 \(i(yx)=i(y)x\)。由最高次幂系数 \(y\) 知 \(i\) 单射，模 \(q\) 的像后一切 \(y\otimes x^h\) 均可化到 \(d_M^h(y)\otimes 1\)，故 \(\operatorname{coker}q=M\)，再按维数即得正合性。

在稳定范畴取三角
\[
                      C_M\longrightarrow X_M\xrightarrow{q} X_M
                                    \longrightarrow C_M[1].
\]
把 \(q\) 分成向像的满射及像的包含，分别用 (2) 的两支短正合列，八面体公理给出
\[
                         M\longrightarrow C_M\longrightarrow M[-1]
                                          \longrightarrow M[1].          \tag{3}
\]
特别若 \(FM\) 投射，则 \(X_M\) 投射，故 \(\Omega_A^2 M\cong M\) 稳定成立。

## 2. 正交性

设 \(M,N\) 是 \(A\) 上任意两个稳定砖，允许相同。乘 \(x\) 是幂零的稳定自映射，故在两者上都稳定为零。于是对 \(X_M\) 到任一 \(N[n]\) 的稳定映射，预复合 \(q\) 为零。第一项的作用可移到靶上，第二项则由 \(d_M\) 在 \(B\) 上经投射分解得到。故由第一个三角、伴随性及 (3) 得到
\[
 \begin{aligned}
   &\dim\underline{\operatorname{Hom}}_B(FM,FN[-1])
             +\dim\underline{\operatorname{Hom}}_B(FM,FN)\\
   &\qquad=\dim\underline{\operatorname{Hom}}_A(C_M,N[-1])\\
   &\qquad\le
           \dim\underline{\operatorname{Hom}}_A(M,N[-1])
             +\dim\underline{\operatorname{Hom}}_A(M,N).
 \end{aligned}                                                          \tag{4}
\]
两端的第一项分别等于
\(\dim\underline{\operatorname{Hom}}_B(FN,F\nu_A M)\) 和
\(\dim\underline{\operatorname{Hom}}_A(N,\nu_A M)\)，用的是 (1) 及稳定 Serre 函子 \(\Omega\nu\)。

设 \(\mathcal S\) 为给定有限 weak SMS。它在 \(\nu_A\) 下封闭。这里可用 [Haibo Jin, Theorem 5.3](https://arxiv.org/pdf/1812.03737) 在 \(d=1\) 时的论证。为明确只用到的检测方向，设 \(\mathcal T\) 是该稳定范畴的反范畴，以 \(\Sigma\) 记其悬移、\(S\) 记其 Serre 函子。于是从 \(\mathcal S\) 到每个非零对象有非零映射。固定 \(X\in\mathcal S\)，取非零 \(f:Y\to\Sigma S X\)，\(Y\in\mathcal S\)，补成三角
\[
                           S X\xrightarrow{h}L\to Y\xrightarrow{f}\Sigma S X.
\]
若 \(L\ne0\)，取非零 \(Z\to L,\ Z\in\mathcal S\)。再到 \(Y\) 的复合若非零即同构，与 \(f\ne0\) 矛盾。因此所取映射经 \(h\) 分解。由 Serre 配对，\(\mathcal T(Z,S X)\cong D_k\mathcal T(X,Z)\) 迫使 \(Z\cong X\)。任一非零 \(X\to S X\) 后接没有左逆的 \(h\) 所得复合为零，因它与所有 \(L\to S X\) 的配对都为零，后一映射复合 \(h\) 是砖上的不可逆自映射。这又矛盾。故 \(f\) 为同构，\(\Sigma S\mathcal S\subseteq\mathcal S\)。在反范畴这给 \(\nu_A^{-1}\) 下封闭，有限性完成证明。

现在先丢弃所有 \(FM\) 投射的成员，剩余成员在 \(\nu_A\) 下仍封闭。取 \(M=N\) 用 (4)。若 \(\nu_A M=M\)，左边是稳定端环维数的两倍，右边为二。若 \(\nu_A M\ne M\)，右边为一。两种情形均得 \(FM\) 稳定端环为 \(k\)。取不同的 \(M,N\)，若 \(N\ne\nu_A M\)，(4) 右边为零。若 \(N=\nu_A M\)，右边为一，而左边第一项已为一。故任何两个剩余成员的限制在稳定范畴中正交。

## 3. 限制为投射的成员产生一族未被检测的对象

取 \(\mathcal S\) 中的无投射项代表。若有成员限制后投射，取它的整个 Nakayama 轨道
\[
                    M_0,\ldots,M_{s-1},\qquad M_{i+1}\cong\nu_A M_i
\]
下标模 \(s\) 计算。由 (1) 全部限制均投射，故由 (2) 有 \(\Omega_A^2M_i\cong M_i\)。给每个 \(M_i\) 取简单顶商 \(u_i:M_i\to T_i\)，其稳定类非零，否则 \(M_i\) 会分裂出 \(T_i\) 的投射盖。由稳定 Serre 配对
\[
          D_k\underline{\operatorname{Hom}}_A(M_i,T_i)
             \cong\underline{\operatorname{Hom}}_A(T_i,\Omega\nu_A M_i)
             \cong\operatorname{Ext}^1_A(T_i,M_{i+1})
\]
可选 \(v_i\) 使拉回 \(v_i u_i\in\operatorname{Ext}^1_A(M_i,M_{i+1})\) 非零。

表示 \(v_i\) 的短正合列在 \(B\) 上分裂，因为 \(FM_{i+1}\) 投射且内射。取 \(B\)-线性分裂，\(x\) 的非对角作用为一个 \(B\)-映射 \(a_i:FT_i\to FM_{i+1}\)，因 \(x\) 中心。其像在 \(\operatorname{soc}_B FM_{i+1}\) 内，而这包含在 \((FM_{i+1})J(B)\) 中，因为 \(B\) 无半单直因子。于是
\[
                              u_{i+1}a_i=0 .                              \tag{5}
\]
这里没有要求每个顶点无环箭。

在 \(U=\bigoplus_i M_i\) 上保持 \(B\) 作用不变，令 \(x\) 作用为
\[
                   d+t\,a,\qquad d=\bigoplus_i d_{M_i},\qquad
                   a|_{M_i}=a_i u_i:M_i\to M_{i+1}.
\]
这给出 \(k[t]\) 上的实际 \(A\)-模族。确实，一阶项在每个相邻的位置就是拉回类，因而满足关系的一阶方程。含有两次或更多次 \(a\) 的项均为零，因为 \(a^2=0\) 由 (5) 得到，且 \(a d=0\) 由 \(T_i x=0\) 得到。各 \(c_j\) 与两个算子均交换。此论证也包括 \(s=1,2\)。

记这个族为 \(\mathcal U\)。\(\operatorname{soc} A\subseteq J(B)A\)。事实上在幂基下被右乘 \(J(B)\) 消去迫使各系数属于 \(\operatorname{soc}B_B\subseteq J(B)\)。整个 \(J(B)A\) 的作用在形变中不变，因为 \(a\) 消去 \(UJ(B)\)。故 \(\operatorname{soc} A\) 仍消去全族。于是各纤维均为非零无投射项模。

若 \(Z\in\mathcal S\) 不在所取轨道上，则一般纤维到 \(Z\) 的稳定 Hom 为零，由上半连续性即可。这里普通 Hom 是线性方程组的核，经投射分解的映射空间则是一个矩阵的像，矩阵秩下半连续。具体地，经投射分解的映射由
\[
      \operatorname{Hom}_A(U_t,A)\otimes_k\operatorname{Hom}_A(A,Z)
                              \longrightarrow\operatorname{Hom}_k(U_t,Z)
\]
的像给出。第一项的维数恒定，因为 \(A_A\) 内射且各纤维的组成重数不变，后者由限制到 \(B\) 固定得到。故在每点附近可选基计算秩。

对 \(Z=M_i\)，特殊纤维到它的稳定 Hom 维数为一。若一般纤维该维数仍非零，则普通 Hom 与经投射映射的维数均不变。故投影 \(U\to M_i\) 可提升为形式族到常值 \(M_i\) 的模映射。具体地，在 \(k[[t]]\) 上解普通 Hom 的线性方程组，因特殊和一般秩相同，按一个满秩单位子式消元即可提升任意特殊解。模 \(t^2\) 后该投影沿一阶扩张的推出必分裂，因为映射的 \(t\) 系数正给出改变分裂的零次上链。但所推扩张在 \(M_{i-1}\) 上的限制为 \(v_{i-1}u_{i-1}\ne0\)，矛盾。

因此所有一般纤维到原系统的稳定 Hom 都为零。系统有限，可在这些开集的交中取一个 \(k\) 点。这给出非零稳定对象到原系统无非零映射，与弱检测矛盾。故 §2 中实际不会丢弃任何成员。

## 4. 检测及生成

给定 \(B\) 上非零稳定对象 \(Y\)，\(GY\) 稳定非零，因为 \(FGY\cong Y^{\oplus m}\)。由弱检测及稳定伴随，存在 \(M\in\mathcal S\) 使
\[
               0\ne\underline{\operatorname{Hom}}_A(GY,M)
                    \cong\underline{\operatorname{Hom}}_B(Y,FM) .
\]
若 \(\mathcal S\) 扩张生成，则把 \(GY\) 的生成过程限制到 \(B\)，再取 \(Y\) 为直和项即可。此处不需将 \(Y\) 赋予 \(x=0\) 的 \(A\) 作用，\(c_0\ne0\) 时通常不能那样做。

一般 \(B\) 有半单直因子时，可按块处理。每个半单块给 \(A\) 的一个 Morita 等价于 \(k[x]/(x^m)\) 的块，系统在该块有且仅有一项，它在限制时消失。删去这些块再使用命题即可。
