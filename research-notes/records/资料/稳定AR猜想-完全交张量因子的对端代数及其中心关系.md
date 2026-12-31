# 完全交张量因子的对端代数及其中心关系

2026 年 12 月 26 日。接[稳定映射维数的比较](稳定AR猜想-完全交张量因子下稳定映射维数的比较.md)及[首一关系扩张的对端结构](稳定AR猜想-中心首一关系扩张的对端结构和完整SMS的项数.md)。本篇给出对端本身的代数结构，包括特征整除张量因子维数的情形。

## 1. 结论

取任意特征的代数闭域 \(k\)，\(D\) 为无半单块的基本有限维自入射代数，\(E\ne k\) 为交换局部有限维完全交，\(n=\dim_k E\)，\(A=D\otimes_k E\)。

设 \(\Gamma\) 为无半单块的基本有限维自入射代数，\({}_\Gamma N_A\) 两侧投射且诱导稳定等价。则有无半单块的基本有限维自入射代数 \(\Delta\) 及两侧投射双模 \({}_\Delta L_D\) 诱导稳定等价，使
\[
                             \Gamma\simeq\Delta\otimes_k E .          \tag{1}
\]
沿此式中的 \(\Delta\) 限制再用 \(L\) 的稳定函子，与先用 \(N\) 再限制到 \(D\) 的稳定函子自然同构。相应单模按限制一一配对。给定 \(A\) 上的完整 SMS，也可将其和限制后的系统分别用 \(N,L\) 实现，结论对这样选定的两项实现成立。

不要求 \(D\) 对称。未断言 \(N\) 由 \(L\) 直接张量 \(E\) 得到。后者一般连给出 Morita 型稳定等价所需的双模分解都不能由 \(L\) 的相应分解直接推出。对普通稳定等价，这里只在其单模像给出的完整系统上使用实现，不把所给函子改称为张量函子。

## 2. 先把对端写成由中心元生成的自由扩张

记 \(E=Q/(f_1,\ldots,f_r)\)，其中 \(Q=k[[X_1,\ldots,X_r]]\)，各 \(f_j\) 在极大理想的平方内，\(x_i\) 为 \(X_i\) 在 \(E\) 的像。令 \(S_i\) 为 \(\Gamma\) 的单模，按右模约定。\(S_i\otimes_\Gamma N\) 去投射项后为完整 SMS。由维数比较篇 §7，其限制去投射项后为 \(D\) 上同样多项的完整系统。若 \(r=1\)，改用首一关系限制篇。按[局部形变篇 §1](稳定AR猜想-局部形变中由一般纤维的SMS得到特殊纤维的计数.md)实现第二个系统，取 \(\Delta,L\) 及 \(\Delta\) 的单模 \(U_i\)。

首一关系对端篇 §§1–2 只用到上述限制性质和 \({}_D A_D\simeq D^n\)。因此可原样得到含单位嵌入 \(\Delta\subseteq\Gamma\)，其诱导的限制将 \(S_i\) 送到 \(U_i\)，且给出 §1 的自然同构。具体地，令 \(L^r\) 表示右伴随双模。由 \(N_D\otimes_D L^r\) 分去单模像中的投射项所对应的投射双模，所余作为左 \(\Gamma\)-模恰为 \(\Gamma\)，右作用给所需嵌入。与左伴随复合给出
\[
                      {}_\Delta\Gamma_\Delta\simeq\Delta^n\oplus P   \tag{2}
\]
其中 \(P\) 为投射双模。

取伴随单位与其双模收缩
\[
 \Gamma\xrightarrow{\eta}N\otimes_A N^r\xrightarrow{\pi}\Gamma ,
 \qquad \pi\eta=1,\qquad 1-\eta\pi\text{ 经投射双模分解}.
\]
把 \(x_l\) 在 \(N\) 上的右乘记作 \(R_l\)，取
\[
                       y_l=\pi(R_l\otimes1)\eta(1)\in Z(\Gamma).
\]
由伴随，\(W\) 上的 \(y_l\) 作用经 \(N\) 送到稳定范畴后就是 \(x_l\) 的作用。特别地 \(y_l\in J(\Gamma)\)。还可在双模层面插入 \(\eta\pi\) 得
\[
                 f_j(y_1,\ldots,y_r)\in Z_{\mathrm{pr}}(\Gamma),       \tag{3}
\]
这里投射中心指乘法映射经投射双模分解的中心元。事实上乘积与对乘积一次转移之差经投射双模分解。而两端变量幂零，形式级数都可先在同一足够高阶截断。

若两个单模之间的一次扩张在 \(\Delta\) 上分裂且中项被全部 \(y_l\) 消去，则用 \(N\) 后的扩张在 \(D\) 上分裂，因再用 \(L^r\) 后分裂，且 \(L^r\) 在一次扩张上诱导同构。各 \(x_l\) 在中项上稳定为零。维数比较篇 §6 的一次检测给出原扩张分裂。若 \(r=1\)，使用首一关系对端篇 §3 即可。

于是对共同的一组本原幂等元 \(e_i\)，有
\[
            J(\Gamma)=J(\Delta)+\sum_{i,l} k e_i y_l+J(\Gamma)^2.
\]
否则某条箭空间上有非零线性泛函消去等号右侧，给出上段所排除的非分裂扩张。因此 \(\Gamma=\Delta[y_1,\ldots,y_r]\)。有限个中心单项式就给出若干正则双模 \(\Delta\) 之和到 \(\Gamma\) 的满射。若 (2) 的 \(P\ne0\)，投到它后分裂，与 \(\Delta\) 无半单块矛盾。所以
\[
                       {}_\Delta\Gamma_\Delta\simeq \Delta^n.         \tag{4}
\]

## 3. 投射中心

先对任一 Frobenius 代数 \(H\) 说明所用的公式。取 Frobenius 泛函 \(\lambda\)，令 \(\lambda(xb)=\lambda(b\nu(x))\)，取对偶基使 \(\sum_i u_i\lambda(v_i z)=z\)。则投射中心由
\[
                         \tau(a)=\sum_i u_i a v_i,\qquad a\in H
\]
给出。事实上用 \(H\otimes_k H\to\operatorname{End}_k(H)\)，\(u\otimes v\mapsto(z\mapsto u\lambda(vz))\)，双模映射 \(H\to H\otimes_k H\) 在 \(1\) 的值恰对应左 \(H\)-线性自映射，即右乘某元。再复合任意双模映射到 \(H\) 即得该式。直接计算
\[
                \lambda(\tau(a)b)
                 =\operatorname{Tr}_k(z\longmapsto b\nu(z)\nu(a)).     \tag{5}
\]
若 \(a\) 或 \(b\) 在根基内，该算子严格增加根基幂，迹为零。故 \(\tau\) 消去根基，值在双侧底内。此处没有用对称性。

回到 \(\Gamma\)。记 \(J=J(\Delta)\)。由中心生成，\(J\Gamma=\Gamma J\) 为幂零理想。由 (4) 模去它后在每个点有 \(n\) 维。由 (3)、(5)，各关系值被 \(J\) 消去，故按 (4) 展开的系数在 \(\operatorname{soc}\Delta\subseteq J\) 内。因此存在满射
\[
                  (\Delta/J)\otimes E\longrightarrow\Gamma/J\Gamma .
\]
两边等维，故同构。任取 \(E\) 的单项式基 \(w_1=1,\ldots,w_n\)，其在 \(y\) 的值 \(v_b=w_b(y)\) 给出 \(\Gamma\) 的左 \(\Delta\)-基，由中心性也给右基。乘法结构常数属于 \(Z(\Delta)\)，模 \(J\) 就是 \(E\) 相应的结构常数。

取 \(\Delta,E\) 上的 Frobenius 泛函 \(\lambda_\Delta,\mu\)。令
\[
          \ell\Big(\sum_b a_b v_b\Big)=\sum_b a_b\mu(w_b),\qquad
          \lambda_\Gamma=\lambda_\Delta\ell .
\]
矩阵 \((\ell(v_b v_c))\) 的项在 \(Z(\Delta)\)，模 \(J\) 可逆，故可逆。这就说明 \(\lambda_\Gamma\) 非退化。由双模性及中心性有
\[
                     \nu_\Gamma(a_b v_b)=\nu_\Delta(a_b)v_b.
\]
算 (5) 时因根基上的消失，可将 \(a,b\) 都取在 \(\Delta\) 中。对应线性变换在 \(n\) 份 \(\Delta\) 上相同。于是
\[
                   n=0\text{ 于 }k\quad\Longrightarrow\quad
                            Z_{\mathrm{pr}}(\Gamma)=0 .              \tag{6}
\]
特别地此时 \(f_j(y)=0\)，由维数即得 (1)。仅用 Cartan 矩阵的整除性不能直接代替这里对 Nakayama 作用的核查。

## 4. 特征不整除 \(n\) 时修正生成元

令 \(I=Z(\Delta)\cap\operatorname{soc}\Delta\)，则 \(I J=0,\ I^2=0\)。用基 \(v_b\) 可把 \(I\Gamma\) 写成 \(I\otimes_k E\)，其中 \(y_l\) 的作用就是 \(x_l\)。由 (3)、(5)，各 \(f_j(y)\) 的系数在 \(I\) 内，且被全部 \(y_l\) 消去。故若 \(s\) 是 \(E\) 的一个底生成元，则
\[
                             f_j(y)\in I\otimes k s .
\]

令 \(J_f=(\partial f_j/\partial X_l)(x)\)。所需事实是
\[
                   (ks)^r\subseteq J_f E^r\quad\text{若 } n\ne0
                        \text{ 于 } k.                              \tag{7}
\]
这里给出证明。先说明 \(\det J_f\ne0\)。在 \(E\otimes E\) 中用差商
\[
          f_j(X)-f_j(Y)=\sum_l b_{jl}(X,Y)(X_l-Y_l)
\]
组成的行列式 \(c=\det b(X,Y)\) 被所有 \(X_l-Y_l\) 消去，由伴随矩阵公式即得。它在 \(Y=0\) 的值是 \(E\) 的非零底元。事实上 \(f_j=\sum_l b_{jl}(X,0) X_l\) 给出从 \(f\) 的 Koszul 分辨率到 \(X\) 的 Koszul 分辨率的比较，提升 \(E\to k\)。施以 \(\operatorname{Ext}^r_Q(-,Q)\)，所得从 \(k\) 到 \(E\) 的映射将 \(1\) 送到该行列式，且是单射。因为在有限长度模上其余次数均为零，可从 \(k\) 的 Koszul 分辨率沿组成列归纳。

用 §3 的对偶基公式于 \(E\)。被对角差理想消去的元素全为 \(c_0(a\otimes1)\)，其中 \(c_0=\sum u_i\otimes v_i\)。由于 \(c(X,0)\ne0\)，这里的 \(a\) 必为单位，否则 \(c_0(a\otimes1)=c_0(1\otimes a)\) 专门化为零。乘法映射把 \(c_0\) 送到 \(\tau(1)\)，其 Frobenius 泛函值由 (5) 为 \(n\)。把 \(c\) 送到 \(\det J_f\)，因为沿对角线差商成为偏导。故该行列式非零。

对 \(v\in\ker J_f^{\mathsf T}\)，若某个分量为单位，则行列式为零。故核包含在 \((\operatorname{rad} E)^r\) 内。用 \(E\) 上的 Frobenius 配对逐坐标取正交补，得到 (7)。

由 (7) 在 \(I\otimes E\) 中解
\[
                             J_f h=-f(y).
\]
各 \(h_l\in I\Gamma\) 中心，且两两乘积为零。因此 \(y'_l=y_l+h_l\) 满足 \(f_j(y')=0\)。修正不改变模 \(J\Gamma\) 的生成性，故 \(\Delta\otimes E\to\Gamma\)，\(1\otimes x_l\mapsto y'_l\)，为满射。由 (4) 等维，得 (1)。没有要求修正后的 \(y'_l\) 代表原来指定的稳定中心类。嵌入 \(\Delta\subseteq\Gamma\) 始终不动。

## 5. 计数与范围

由 (1) 有 \(C_\Gamma=nC_\Delta,\ C_A=n C_D\)。两边的稳定 Grothendieck 群同构，模任一整除 \(n\) 的素数取商后，维数分别为 \(\ell(\Gamma)\) 和 \(\ell(D)\)，所以相等。这也再次给出完整 SMS 的计数。普通稳定等价的非投射单模像给出完整系统的证明可用首一关系对端篇 §5。这里对普通等价未要求其给出 (1) 的原始双模。

§§3–4 还说明一个局部问题。在有中心生成、(3) 与 (4) 的情形，若 \(E\) 只是交换局部 Gorenstein 且 \(n=0\) 于 \(k\)，同样可直接得到 (1)。这里 (3) 按任意一组关系理解。若 \(n\ne0\)，需对所有关系的相容误差求一次修正，§4 的正方形 Jacobi 矩阵使用了完全交。一般因子还未取得 §2 的限制及一次检测结论。

**自检要点。** (5) 保留了 \(\nu\)，所以 (6) 用的是特定泛函下 \(\nu_\Gamma\) 的作用。修正时只对 \(I\Gamma\) 用剩余乘法，其平方为零。极端情形 \(E=k[X]/X^n\) 时，非零误差是 \(I X^{n-1}\) 中的一项，(7) 正是可用 \(nX^{n-1}\) 消去它。特征整除 \(n\) 时由 (6) 直接消失，不需除以 \(n\)。
