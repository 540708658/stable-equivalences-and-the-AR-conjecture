# 稳定 AR 猜想中的对称角扩张与最小中心

2026 年 12 月 12 日。独立研究记录。本文考虑有限维对称代数之间的 Morita 型稳定等价，尚未证明一般的稳定 AR 猜想。

## 结论

设 \(k\) 为代数闭域，\(A,B\) 为基本、连通、非半单的有限维对称 \(k\)-代数，用有限维右模。记 \(\ell(A)\) 为普通单模同构类数。给定从 \(A\) 到 \(B\) 的 Morita 型稳定等价，可以同时加上有限个顶点，得到对称代数 \(R,R'\) 之间的 Morita 型稳定等价，使得

- 原代数分别为 \(R,R'\) 的角代数，两边各加同样多个顶点。新单模逐一匹配，\(\ell(R)-\ell(R')=\ell(A)-\ell(B)\)。
- 两张 Gabriel 箭图各有一个指定顶点，每支箭恰有一端是这个顶点。这两个顶点的单模互相对应。允许重箭。
- 特征零时可以同时做到 \(Z(R)=k1_R\oplus\operatorname{soc}R\) 和 \(Z(R')=k1_{R'}\oplus\operatorname{soc}R'\)。因此在特征零，对称代数的 Morita 型计数问题归结为上述星形箭图且中心维数为单模数加一的情形。
- 特征 \(p>0\) 时可以使两端根基在余中心中的像都是一条 Frobenius 链。第 5 节给出保留给定角时的最小维数，特别说明了何时也能做到中心维数为单模数加一。

出发点是项目《三维砖与正交约化》§149 中稳定砖的构造。这里容许任意无投射直和项的模，须先除去一个零化理想。第 2、3 节直接构造等价双模，第 4 节用幂零矩阵控制余中心，所以不需要假设给定稳定等价来自导出等价，也不需要对代数作分次。

## 1. 加一个顶点

给 \(A\) 取一个对称化迹 \(t\)，给定非零、无投射直和项的右模 \(X\)。记
\[
 X^*=\operatorname{Hom}_A(X,A),\qquad L=X\otimes_A X^*,\qquad
 \theta(x\otimes h)(y)=x h(y),\qquad \lambda(x\otimes h)=t(h(x)).
\]
令 \(\mathcal P_A(V,W)\) 表示经投射模分解的映射空间。则 \(\operatorname{im}\theta=\mathcal P_A(X,X)\)。在 \(L\) 中规定
\[
 (x\otimes h)(y\otimes g)=x h(y)\otimes g .
\]
这是结合乘法，有 \(uv=\theta(u)v=u\theta(v)\)，其中右边第二个作用为预合成。故 \(\ker\theta\) 从两侧消去 \(L\)。令
\[
 \bar L=L/(\ker\theta\cap\ker\lambda),\qquad
 R=R_t(A,X)=
 \begin{pmatrix}
 kf\oplus\bar L& X\\
 X^*&A
 \end{pmatrix}.
\]
\(f\) 是新角的单位，\(e=1-f\) 是原角的单位。交叉乘法为 \(xh=\overline{x\otimes h}\) 和 \(hx=h(x)\)。\(\bar L\) 对 \(X\) 和 \(X^*\) 分别经 \(\theta\) 作用和预合成。结合律由张量的平衡关系及 \((xh)y=x(hy)\)、\((hx)g=h(xg)\) 得到。

在 \(A,\bar L\) 上分别取 \(t,\lambda\)，在 \(f\) 及非对角块上取零，得到对称化迹 \(t_R\)。事实上
\[
 L\times\operatorname{End}_A X\longrightarrow k,\qquad
 (x\otimes h,v)\longmapsto t(h(v(x)))
\]
是完美配对，因为 \(X^*\cong D_kX\)。用 \(t(ab)=t(ba)\) 计算可知 \(\theta\) 自伴随，\(\ker\theta\) 配对于稳定端环，而 \(\lambda\) 配对于 \(1_X\)。故 \(\lambda\) 在 \(\ker\theta\) 上非零。若 \(cf+u\) 与所有 \(L\) 正交，则 \(c1_X+\theta(u)=0\)。因 \(X\) 非投射，有 \(c=0\)，再与 \(f\) 配对便得 \(\lambda(u)=0\)。这恰好给出上面除去的子空间。两个非对角块间的迹配对也是完美的。

理想 \(\mathcal P_A(X,X)\) 包含于 \(\operatorname{rad}\operatorname{End}_A X\)，否则 \(X\) 的某个不可分解直和项的恒等映射经投射模分解。因而 \(\bar L\) 幂零。若某个 \(h(x)\) 不在 \(J(A)\) 中，则 \(X\) 映满一个不可分解投射模，矛盾。故新角局部，新本原幂等元与各旧本原幂等元不等价，\(R\) 基本，根基的两个对角块为 \(\bar L,J(A)\)，非对角块全在根基内。又 \(R/ReR\cong k\)，\(R\) 连通且无半单块。下文常用
\[
 \dim fRf=2+\dim\mathcal P_A(X,X),\qquad
 \ker(fRf\longrightarrow\operatorname{End}_A X)=k s_f ,
\]
其中 \(s_f\) 是新投射模的 socle 元，按 \(t_R(s_f)=1\) 归一化。

## 2. 等价双模与迹

先记录所用的双模事实。设 \({}_A M_B\) 两侧投射，\(-\otimes_A M\) 在稳定范畴上是等价。由于两端对称，\(N=D_k M\) 给出它的左右伴随，且伴随下降到稳定范畴。于是左作用
\[
 A\longrightarrow\operatorname{End}_B(M)\cong M\otimes_B N
\]
是分裂单射，余核为投射 \(A\)-\(A\) 双模。反向亦然。

为说明这里的双模投射性，取上述伴随的单位。它在每个单模上都是稳定同构，因单模非投射，便是普通单射且余核投射。确实，目标是这个单模与一个投射模的直和，在该单模分量上的映射非零。由正合性及组成列，单位在所有模上均为单射且余核投射。取正则模得到上面的单射，记其余核为 \(K\)。因 \(A\) 自入射，此单射作为左模映射分裂，故 \(K\) 左投射。每个 \(S_i\otimes_A K\) 右投射，且为 \(e_i(K/J(A)K)\)。把这些右模沿 \(e_iK\to e_i(K/J(A)K)\) 提升，得到
\[
 \bigoplus_i Ae_i\otimes_k (S_i\otimes_A K)\longrightarrow K .
\]
它在左模顶上是同构，由满性及左投射性即为同构。因此 \(K\) 是投射双模。这个论证同样适用于后面构造的新双模。

记 \(V_A=J(A)/[A,A]\)，这里 \([A,A]\) 表示交换子的线性包，基本分裂性保证它在根基中。给有限生成投射右 \(B\)-模 \(P\) 的端态射取矩阵迹，结果在 \(B/[B,B]\) 中，记作 \(\operatorname{Tr}_P\)。具体地补一个直和项成有限自由模，把端态射在补项上延为零。矩形矩阵乘积的迹模交换子可循环置换，故结果与补项及基无关。

左作用再取迹给出
\[
 T_M: V_A\longrightarrow V_B,\qquad [a]\longmapsto [\operatorname{Tr}_{M_B}(a)] .
\]
根基元在 \(M/MJ(B)\) 各单模的重数空间上幂零，因而像确实在 \(V_B\) 中。转移对张量积满足复合公式，这可先对自由右模逐块取迹再取直和项。投射双模的转移在根基上为零，因为在 \(Ae_i\otimes_k e_j A\) 上得到 \(a\) 在 \(Ae_i\) 上的普通迹乘 \([e_j]\)。所以 \(T_M,T_N\) 在这两个空间上互逆。特别地
\[
 \dim V_A=\dim Z(A)-\ell(A)=\dim Z(B)-\ell(B)=\dim V_B ,
\]
其中第一个及最后一个等式用对称化迹对偶。

现在给定 \(t=t_A\)，取 \(t_B(b)=t_A(\operatorname{Tr}_{N_A}(b))\)。这是对称化迹。确实，\(t_A\operatorname{Tr}_{N_A}\) 在 \(\operatorname{End}_A N\) 上给出完美配对，可由矩阵代数取角得到。记 \(i:B\to\operatorname{End}_A N\) 为左作用。限制配对给出的 \(B\to D_kB\) 是 \(i\)、上述配对同构与 \(D_ki\) 的复合。由本节开头的分裂及 \(B\otimes_k B^{\mathrm{op}}\) 的对称性，它在双模的稳定范畴中是同构。\(B\) 作为双模没有投射直和项，否则相应块可分离，从而半单。因此这是普通同构。由转移的复合公式，
\[
              t_B(\operatorname{Tr}_{M_B}(a))=t_A(a)\qquad(a\in J(A)).
\]
只在根基上需要这个等式。

## 3. 同时加点后仍有 Morita 型稳定等价

写
\[
 U=X\otimes_A M=Y\oplus P,\qquad R'=R_{t_B}(B,Y),
\]
其中 \(P\) 投射，\(Y\) 无投射直和项。稳定等价保证 \(Y\ne0\)。用 \(e',f'\) 表示 \(R'\) 的旧、新幂等元。定义右 \(R'\)-投射模 \(V\) 的两部分为
\[
       eV=M\otimes_B e'R',\qquad fV=f'R'\oplus(P\otimes_B e'R').
\]
尤其 \((eV)e'=M,\ (fV)e'=U\)。此处必须保留 \(P\)，因为下面的复合是在普通模范畴中计算的。

**左作用。** 在这两个右投射模之间，只要源或靶是 \(eV\)，取 \(e'\) 就在 Hom 上给出同构。对源在 \(\operatorname{add}(e'R')\) 的情形用诱导伴随，对靶在其中的情形用 \(e'R'f'=Y^*=\operatorname{Hom}_B(Y,B)\) 及可加性即可。令 \(A\) 通过 \(M\) 作用，\(x\in X\) 与 \(h\in X^*\) 分别给出下列两个映射的唯一提升
\[
 M\longrightarrow U,\quad m\longmapsto x\otimes m,
 \qquad
 U\longrightarrow M,\quad y\otimes m\longmapsto h(y)m .
\]
合成回到 \(eV\) 得到 \(h(x)\) 的作用。为检验另一方向，设 \(u=\sum_i x_i\otimes h_i\) 满足 \(\theta(u)=0,\lambda(u)=0\)。在 \(fV\) 上相应的复合之和限制到 \(e'\) 为零，故只可能是 \(f'R'\) 上的 \(s_{f'}\) 的标量倍数，其余矩阵块均为零。以 \(t_{R'}\) 取投射模的迹，循环置换后得到
\[
    t_B\!\left(\operatorname{Tr}_{M_B}\left(\sum_i h_i(x_i)\right)\right)
     =t_A\!\left(\sum_i h_i(x_i)\right)=0 .
\]
这用到了 \(h_i(x_i)\in J(A)\)。所以复合之和为零，左作用良定义。对 \(\theta(u)=0,\lambda(u)=1\) 作同样计算，得到 \(s_f\) 在 \(fV\) 上恰为上述 \(s_{f'}\) 的作用。由构造还有 \(R\)-\(B\) 双模同构
\[
                    Ve'\cong Re\otimes_A M .
\]

**左投射性。** 只需验证 \(Vf'\)。写 \(Y\otimes_B N\cong X\oplus Q\)，这里 \(Q\) 投射，这个分解由稳定等价及 Krull–Schmidt 定理得到。由伴随有左 \(A\)-模同构
\[
 eVf'\cong\operatorname{Hom}_B(Y,M)
       \cong\operatorname{Hom}_A(Y\otimes_B N,A)\cong X^*\oplus Q^* .
\]
又有
\[
 \begin{aligned}
 \dim fVf'
   &= 2+\dim\mathcal P_B(Y,U)\\
   &= 2+\dim\mathcal P_A(Y\otimes_B N,X)
    = \dim fRf+\dim\operatorname{Hom}_A(Q,X).
 \end{aligned}
\]
第二行用伴随在经投射分解的映射空间上的限制，两函子均保投射。

由于 \(s_f\) 在 \(Vf'\) 上非零，从 \(Rf\) 可取一映射到 \(Vf'\)，使它在简单 socle 上非零。此映射为单射且分裂。记补项为 \(W\)，则 \(eW\cong Q^*\)，\(\dim fW=\dim(X\otimes_A Q^*)\)。乘法 \(Re\otimes_A eW\to W\) 在 \(e\) 上为同构，源的全部简单 socle 都在旧顶点上，故为单射，再按维数即为同构。于是
\[
                  Vf'\cong Rf\oplus(Re\otimes_A Q^*)
\]
作为左 \(R\)-模成立。特别地 \(S_f\otimes_R V\cong S_{f'}\)，而由 \(V\) 的右模分解同样有 \(S_{f'}\otimes_{R'} D_k V\cong S_f\)。

**稳定等价。** 记 \(c_e W\) 为从 \(W\otimes_A eR\) 到 \(\operatorname{Hom}_A(Re,W)\) 的自然映射的像，该映射把 \(w\otimes r\) 送到 \(u\mapsto w(ru)\)。它限制到 \(e\) 给出 \(W\)。其本质像为顶和 socle 均在旧顶点的模。事实上，顶在旧顶点等价于诱导的余单位为满射，socle 在旧顶点等价于余诱导的单位为单射，两者的复合就是定义映射。这里用到 \(D_k(Re)\cong eR\)。因此 \(c_e\) 全忠实，且其像也就是 \(\operatorname{add}(eR)\) 中态射的普通像。它送角投射到全代数投射。两中间延拓之间经投射分解的映射总可经靶的投射盖分解，而该盖在 \(\operatorname{add}(eR)\) 中，故 \(c_e\) 在稳定范畴中仍全忠实。

令 \(F=-\otimes_R V,\ G=-\otimes_{R'}D_kV\)。利用 \(eV=M\otimes_B e'R'\)、\(Ve'=Re\otimes_A M\)，以及对偶后所得的两个等式，由正合性得
\[
 F(c_e W)\cong c_{e'}(W\otimes_A M),\qquad
 G(c_{e'} W')\cong c_e(W'\otimes_B N).
\]
具体地，\(F\) 将旧投射之间的映射的像仍送到旧投射之间的映射的像，取 \(e'\) 后得到 \(W\otimes_A M\)。这没有用到 \(c_e\) 的正合性。

所以在稳定范畴中，这对伴随限制在两个中间延拓的像上是等价，单位和余单位在其中都是同构。新单模在两向都送到新单模，三角恒等式保证单位和余单位在它们上面也都是同构。所有旧单模都是角单模的中间延拓，因而单位和余单位在全部单模上均为稳定同构。两函子正合且保投射，沿组成列用三角和长正合列即得它们在所有对象上均为稳定同构。最后应用第 2 节开头的双模论证，得到 Morita 型稳定等价。这个构造每次都将原来已经匹配的单模仍送到相应的单模。

## 4. 用幂零矩阵消去余中心中的类

包含 \(A=eRe\subset R\) 诱导满射 \(V_A\to V_R\)。因为非对角块都是交换子，而 \(\bar L\) 由 \(xh\) 张成，模交换子有 \([xh]=[hx]=[h(x)]\)。并且 \(t_R|_A=t\)。

先给一个矩阵论证。设 \(Y\in M_m(J(A))\) 非零，\(Y^d=0\)，并满足
\[
             t(\operatorname{Tr}Y^j)=0\qquad(j\ge1).
\]
取 \(X=\operatorname{im}(Y:A^m\to A^m)\)。因 \(X\subseteq J(A)^m\)，它没有非零投射直和项，否则该项在 \(A^m\) 中由自入射性分裂。用 \(b_i,\pi_i\) 记标准列及分量投影，在第 1 节的扩张里取
\[
          u=\sum_i\overline{Yb_i\otimes(\pi_i|_X)}\in J(R).
\]
于是 \(\theta(u)=Y|_X\)，\(u^j=\sum_i\overline{Y^jb_i\otimes(\pi_i|_X)}\)，
\[
          [u]=[\operatorname{Tr}Y]\ \text{于 }V_R,\qquad
          t_R(u^j)=t(\operatorname{Tr}Y^j)=0 .
\]
特别地，\(Y^{d-1}|_X=0\)，再用迹为零，得 \(u^{d-1}=0\)。同一构造可对 \(R\) 中的一阶矩阵 \((u)\) 重复，至多 \(d-1\) 步后，\([\operatorname{Tr}Y]\) 的像为零。

对有限多个这样的 \(Y_\alpha\) 可将所有非零像取直和作为同一个 \(X\)。在每个 \(u_\alpha\) 中，列向量取到对应直和项，分量投影在其余直和项上补零。于是 \(\theta(u_\alpha)\) 在其余直和项上也为零，上述等式逐个成立。故步数只取决于共同的幂零指数上界。

下面从根基元构造满足迹条件的矩阵。设 \(x^d=0\)，特征零时假定 \(t(x)=0\)，特征 \(p>0\) 时假定
\[
                       t(x^{p^r})=0\qquad(r\ge0).
\]
可选有限多个标量 \(c_i\)，使 \(\sum_i c_i=1\)，而对 \(2\le j<d\)，在特征零时对所有 \(j\)、在正特征时对所有非 \(p\) 幂的 \(j\)，均有 \(\sum_i c_i^j=0\)。先取一个标量 \(1\)。按 \(j\) 递增，在 \(j\) 在 \(k\) 中可逆时，添上 \(T^j-a\) 的全部根，重根按重数计。它们不改变低于 \(j\) 的正次幂和，并把第 \(j\) 次幂和增加 \(ja\)，所以可以消去这一项。正特征下 \(j=p^r q\)、\(p\nmid q\) 时，第 \(j\) 次幂和是第 \(q\) 次幂和的 \(p^r\) 次幂。现在取
\[
               Y=\operatorname{diag}(c_1x,\ldots,c_mx).
\]
则 \(\operatorname{Tr}Y=x\)，且 \(Y\) 满足所需的全部迹条件。

在正特征下记 \(\Phi([x])=[x^p]\)。这个映射在余中心上良定义且半线性。展开 \((x+y)^p\) 后含两种字母的词按循环置换每轨有 \(p\) 个，且 \([(ab)^p]=[(ba)^p]\)，这也说明交换子的线性包映到零。令
\[
 W_t=
 \begin{cases}
   \ker(t|_{V_A}),&\operatorname{char}k=0,\\
   \{v\in V_A:t(\Phi^r v)=0\text{ 对所有 }r\ge0\},&\operatorname{char}k=p>0 .
 \end{cases}
\]
给 \(W_t\) 取一组基，选根基元代表，逐个构造上述对角矩阵，再同时消去它们。若 \(J(A)^d=0\)，至多增加 \(d-1\) 个顶点。所得代数 \(C\) 满足
\[
                         V_C\cong V_A/W_t .
\]
事实上，每步都是满射，迹在旧角上不变，正特征下包含也与 \(\Phi\) 相容。因此复合核包含在 \(W_t\) 中，而矩阵构造给出反向包含。

## 5. 最小维数及星形箭图

在连通非半单的基本对称代数中，所有本原投射模的 socle 元在 \(V_A\) 中张成同一条非零直线，记作 \(L_A\)。事实上，给定对称化迹 \(t_0\)，将各个 \(s_i\) 归一化为 \(t_0(s_i)=1\)。任一迹形如 \(t_0(z\,{-})\)，其中 \(z\in Z(A)\)。连通性使 \(z\) 在各本原顶点上的常数项相同，故这些迹在 \(s_i\) 上取值相同。反过来，任一在 \(L_A\) 上非零的迹都是对称化迹，因为其配对的根基是右理想，若非零则包含某个 \(ks_i\)。

特征零时，第 4 节直接给出 \(\dim V_C=1\)。特征 \(p>0\) 时令
\[
                h=\max\{r\ge0:L_A\subseteq\Phi^r(V_A)\}.
\]
\(\Phi\) 在 \(V_A\) 上幂零，且 \(k\) 完美，所以诸像都是线性子空间。选 \(t\) 在 \(L_A\) 上非零，在 \(\Phi^{h+1}(V_A)\) 上为零，在本原幂等元类上也取零。由上段它是对称化迹。于是 \(W_t\) 由至多 \(h+1\) 个线性条件给出，对第 \(r\) 个条件取 \(p^r\) 次根即可。若 \(\Phi^h v\) 在 \(L_A\) 中非零，则
\[
               v,\Phi v,\ldots,\Phi^h v
\]
模 \(W_t\) 线性无关。对任何非平凡关系，取最低的非零下标 \(i\)，作用 \(\Phi^{h-i}\) 再取迹即可。故 \(\dim V_C=h+1\)，且这一列给出所说的一条链。

这个下界适用于含有 \(A\) 作为角的任意基本对称代数。其对称化迹限制到角仍是对称化迹，故 \(L_A\) 在大代数的余中心中不消失。正特征时 \(\Phi^h v\) 的像仍非零，幂零性迫使维数至少为 \(h+1\)。特征零时同理至少为一。

在第 2 节的转移下 \(L_A,L_B\) 对应。确实，每个在 \(L_A\) 上非零的迹与 \(T_N\) 复合后在 \(L_B\) 上非零，所以 \(T_N(L_B)=L_A\)。在正特征下转移与 \(\Phi\) 交换，因为对任意方阵 \(D\)，将 \(\operatorname{Tr}(D^p)\) 按下标的循环置换分组，模交换子仅剩 \(\sum_i D_{ii}^p\)。因此两端的 \(h\) 相同。对第 4 节的每次扩张应用第 3 节，另一端的根基余中心始终同维，正特征时还具有相同的链。

最后，在所得的 \(C,C'\) 上用当时的等价 \(-\otimes_C M_1\) 和逆向 \(-\otimes_{C'}N_1\) 再作一次第 3 节的扩张。取
\[
 X=J(C)\oplus (J(C')\otimes_{C'}N_1)_{\rm np},
\]
其中下标表示删去投射直和项。相应的 \(Y=(X\otimes_C M_1)_{\rm np}\) 含 \(J(C')\) 为直和项。包含 \(J(C)\to C\) 给出 \(X^*X=J(C)\)，故旧顶点间的根基全在新根基的平方内。而 \(fJ(R)f=XX^*\) 也在根基平方中。另一端同理。这就得到了所要求的两张星形箭图。最后一次加点在余中心的根基像上仍给满射，已达到的下界保证维数不再下降。

由于基本对称代数的整个 socle 是中心中 \(\ell(R)\) 维的子空间，\(\dim V_R=1\) 等价于 \(Z(R)=k1_R\oplus\operatorname{soc}R\)。综上，若原代数根基的 \(d\) 次幂为零，至多各加 \(d\) 个顶点即可得到开头的结论。

## 6. 两个检验及尚缺的步骤

取 \(A=k[x]/(x^3)\)，\(\operatorname{char}k=0\)，取 \(x^2\) 的系数为迹。要消去 \([x]\)，直接用一阶矩阵 \((x)\) 不符合条件，因为 \(t(x^2)=1\)。取 \(\iota^2=-1\) 及 \(c_1=(1+\iota)/2,\ c_2=(1-\iota)/2\)。则 \(c_1+c_2=1,\ c_1^2+c_2^2=0\)。用 \(Y=\operatorname{diag}(c_1x,c_2x)\) 时，第一步的 \(X=(x)\oplus(x)\) 有四维稳定端环。原张量空间 \(L\) 维数为八，需要除去三维，得到 \(\dim fRf=6\) 和 \(\dim R=17\)。第 4 节的 \(u\) 作用在 \(X\) 上非零，但满足 \(u^2=0\) 且迹为零。再加一个顶点就消去 \([x]\)，剩下 \([x^2]\) 这一维。

取 \(A=k[x]/(x^{p+1})\)，\(\operatorname{char}k=p>0\)。则 \(\Phi([x])=[x^p]\) 张成 socle 线，而 \(\Phi^2(V_A)=0\)。所以最小维数为二。尤其在特征二时，上一例的同一截断代数不可能作为中心维数仅比单模数多一的基本对称代数的角。

目前尚缺的是上述特殊箭图上的计数。即使在特征零，\(\dim Z(R)-\ell(R)=\dim Z(R')-\ell(R')=1\) 本身没有比较两个中心的维数。删去匹配的中心顶点只会回到上一步的角。要利用这个归约，还须在保留整个星形箭图的条件下得到新的限制。

## 7. 同时消去一次扩张后，两项投射呈示还剩哪些映射

设 \(U_1,\ldots,U_b\) 是 \(A\) 上两两稳定正交的非投射稳定砖，均不含投射直和项。此处不要求生成性。取投射盖 \(P_i\to U_i\)，令 \(X_i=\Omega_A U_i\)，\(X=\bigoplus_i X_i\)，按第 1 节构造 \(R\)。记 \(Z_i=c_e U_i\)。则
\[
 \operatorname{Ext}^1_R(Z_i,Z_j)=0\qquad(1\le i,j\le b).
\]
而且 \(Z_i\) 的极小投射呈示复形是
\[
              T_i=(fR\xrightarrow{d_i}P_i\otimes_A eR)
\]
放在次数 \(-1,0\)，其中 \(d_i\) 在旧角上为投影 \(X\to X_i\) 后接 \(X_i\hookrightarrow P_i\)。在有界投射复形同伦范畴中有
\[
 \operatorname{Hom}_{K^b(\operatorname{proj} R)}(T_i,T_j[1])
       \cong\bigoplus_{a\ne i}\mathcal P_A(X_a,U_j).
\]

先证呈示。由定义，\((c_e W)f=\mathcal P_A(X,W)\)。令 \(K_i\) 为 \(P_i\otimes_A eR\to Z_i\) 的核，该映射为投射盖，因为顶在旧顶点上，且在 \(f\) 上的满性来自经投射分解的映射可沿 \(P_i\to U_i\) 提升。于是
\[
 K_i e=X_i,\qquad K_i f=\operatorname{Hom}_A(X,X_i).
\]
在 \(f\) 处分量，\(d_i\) 的像由投影 \(X\to X_i\) 和 \(\mathcal P_A(X,X_i)\) 张成，因合冲保持稳定正交砖条件，这就是整个 \(K_i f\)。所以 \(d_i\) 映满 \(K_i\)，且 \(fR\) 不可分解。

从 \(K_i\) 到 \(Z_j\) 的映射由其在 \(e\) 上的限制 \(g:X_i\to U_j\) 决定，因为 \(Z_j\) 的 socle 在旧顶点上。与 \(d_i\) 复合可知 \(g\) 接在 \(X\to X_i\) 后所得的映射经投射分解，故 \(g\) 也经投射分解。投射模是内射模，因而 \(g\) 延拓到 \(P_i\)。再用中间延拓就得到原映射在 \(P_i\otimes_A eR\) 上的延拓。这说明一次扩张为零。

另一方面，链映射模同伦给出
\[
 \operatorname{Hom}_{K^b(\operatorname{proj}R)}(T_i,T_j[1])
 \cong
 \operatorname{coker}\bigl(
   \operatorname{Hom}_R(P_i\otimes_A eR,Z_j)
   \longrightarrow \operatorname{Hom}_R(fR,Z_j)\bigr).
\]
这是因为从 \(fR\) 出发的映射可以沿 \(P_j\otimes_A eR\to Z_j\) 提升，提升之差经 \(d_j\) 分解。右端被除的空间是 \(\mathcal P_A(X,U_j)\)，除掉的像恰为其中第 \(i\) 个直和项 \(\mathcal P_A(X_i,U_j)\)。这就证明了公式。

例如，令 \(A\) 为两箭 Kronecker 箭图的路代数的平凡扩张。写 \(a_1,a_2:1\to2\)，反向箭为 \(b_1,b_2\)，按从左到右串接路径。则 \(a_i b_j=\delta_{ij}s_1,\ b_i a_j=\delta_{ij}s_2\)，一切长三路径为零。取完整的两项族 \(U_i=\operatorname{rad}(e_iA)=\Omega_A S_i\)。投射盖 \((e_2 A)^2\to U_1\) 由 \((a_1,a_2)\) 给出，其核 \(X_1\) 含 \((b_2,0)\)。从 \(X_1\) 投影到第一分量 \(e_2A\) 再左乘 \(a_2\)，将此元送到 \(s_1\ne0\)。所以 \(\mathcal P_A(X_1,U_1)\ne0\)，从而 \(\operatorname{Hom}_{K^b(\operatorname{proj}R)}(T_2,T_1[1])\ne0\)。因此不能直接对这些两项呈示套用 presilting 复形的直和项数上界。

## 8. 任意对称代数的角上都可以作这种替换

下面给出比第 3 节更一般的构造。设 \(R\) 为基本连通非半单对称代数，\(e\) 为若干本原幂等元之和，\(f=1-e\)，\(A=eRe\)。此节允许 \(A\) 不连通，两端均不含半单块。给定 \(A\) 到基本对称代数 \(B\) 的 Morita 型稳定等价，由 \({}_A M_B\) 诱导。则存在对称代数 \(R'\)、幂等元 \(e'\) 和 \(R\) 到 \(R'\) 的 Morita 型稳定等价，满足
\[
 e'R'e'=B,\qquad R'/R'e'R'\cong R/ReR .
\]
在旧角的中间延拓上得到给定的稳定等价，在商代数的整个模范畴上得到上述同构诱导的等价。因此
\[
                  \ell(R')-\ell(R)=\ell(B)-\ell(A).
\]
构造所得的 \(R'\) 可以有重复投射项，取基本代数时可保留 \(e'\) 内的所有本原投射。下面假定 \(0\ne e\ne1\)。

### 8.1. 两个角上的配对

写 \(D=fRf,\ X=fRe,\ X^*=\operatorname{Hom}_A(X,A)\)。取 \(R\) 的一个对称化迹，其在两个角上的限制分别记作 \(t_D,t_A\)。乘法给出 \(eRf\cong X^*\)，因为复合 \(t_A\) 后恰是 \(eRf\) 与 \(fRe\) 之间的完美配对。\(X\) 无投射直和项，否则一个到某本原投射的分裂满射和它的截面会给出 \(fR\) 与 \(eR\) 的公共直和项。特别地 \(h(x)\in J(A)\)。

记 \(E_X=\operatorname{End}_A X,\ L_X=X\otimes_A X^*\)，其配对与第 1 节相同。将 \(D\) 的左作用及交叉乘法写作
\[
          \rho:D\to E_X,\qquad \mu:L_X\to D .
\]
则 \(\rho\mu=\theta_X\)，且
\[
             t_D(\mu(v)d)=\langle v,\rho(d)\rangle_X .
\]
所以 \(I=\operatorname{im}\mu=(\ker\rho)^\perp\)，其中正交补在 \(D\) 中取。令 \(c\) 为 \(D\to\underline{\operatorname{End}}_A X\) 的像维数。因为 \(\rho(D)\) 包含 \(\mathcal P_A(X,X)\)，有
\[
             \dim I=\dim\rho(D)=\dim\mathcal P_A(X,X)+c .
\]

用第 2 节从 \(t_A\) 取 \(t_B\)，仍令 \(N=D_k M\)。置 \(U=X\otimes_A M\)，保留全部投射直和项。记 \(\alpha:E_X\to E_U\) 为张量给出的映射，\(\beta=\alpha\rho\)。这里 \(E_U,L_U,\theta_U,\lambda_U\) 等均按 \(B,U,t_B\) 定义。给 \(M_B\) 取对偶基 \(m_j,\varphi_j\)，使 \(m=\sum_jm_j\varphi_j(m)\)。有线性映射
\[
 \begin{aligned}
 T:L_X&\longrightarrow L_U,\\
 x\otimes h &\longmapsto
        \sum_j(x\otimes m_j)\otimes
        \bigl(y\otimes m\longmapsto\varphi_j(h(y)m)\bigr).
 \end{aligned}
\]
这是将 \(A\to X\to A\) 所用的两个映射分别张量后，利用 \(1_M\in M\otimes_B\operatorname{Hom}_B(M,B)\) 收缩。由此也可见它满足 \(A\) 上的平衡关系。对 \(v\in L_X,\ a\in E_X\) 有
\[
       \theta_U(Tv)=\alpha\theta_X(v),\qquad
       \langle Tv,\alpha(a)\rangle_U=\langle v,a\rangle_X.
\]
第一式由对偶基等式得到，第二式对纯张量就是第 2 节在 \(h(a(x))\in J(A)\) 上的迹等式。

### 8.2. 构造另一端

先取向量空间 \(\widehat D=D\oplus L_U\)，规定乘法为
\[
 (d,v)(d',v')=(dd',\,\beta(d)v'+v\beta(d')+vv').
\]
左作用在张量的第一分量上，右作用是预合成。把它放入
\[
             \widehat R=
             \begin{pmatrix}
               \widehat D&U\\
               U^*&B
             \end{pmatrix}.
\]
\((d,v)\) 在 \(U\) 上经 \(\beta(d)+\theta_U(v)\) 作用，在 \(U^*\) 上用预合成，交叉乘法为 \(uh=(0,u\otimes h)\)、\(hu=h(u)\)。结合律由 \(\beta\) 是代数同态及第 1 节的张量等式得出。以 \(t_D+\lambda_U\) 及 \(t_B\) 作两个对角块上的迹，得到对称结合配对。其根基 \(K\) 是双边理想，只在 \(\widehat D\) 中。具体地
\[
 (d,v)\in K
 \quad\Longleftrightarrow\quad
 \begin{cases}
   \beta(d)+\theta_U(v)=0,\\
   t_D(dd')+\langle v,\beta(d')\rangle_U=0\quad(d'\in D).
 \end{cases}
\]
这两式分别来自与 \(L_U,D\) 配对。置 \(R'=\widehat R/K,\ D'=\widehat D/K\)，用 \(f',e'\) 表示两个对角块的单位。\(R'\) 是对称代数，\(D\to D'\) 为单射，因为 \(t_D\) 在 \(D\) 上的配对完美。

将 \(K\) 投影到 \(D\) 的像恰为 \(I\)。事实上，第二式对所有 \(d'\in\ker\rho\) 给出 \(d\in I\)。反之对每个 \(v_0\in L_X\)，由 8.1 的两条等式得
\[
                     (\mu(v_0),-T v_0)\in K .
\]
这还保证原来的交叉乘法在新代数中成立。模去 \(R'e'R'\) 便得到 \(D/I\cong R/ReR\)。

还须计算新角的维数。\(K\to I\) 的核是 \(\ker\theta_U\) 中与 \(\beta(D)\) 正交的部分。\(\ker\theta_U\) 与 \(\underline{\operatorname{End}}_B U\) 完美配对，而 \(\beta(D)\) 在稳定端环中的像维数为 \(c\)，因为 \(\alpha\) 诱导稳定端环同构。由此
\[
 \begin{aligned}
 \dim K&=\dim I+\dim\ker\theta_U-c,\\
 \dim D'&=\dim D+\dim\mathcal P_B(U,U)-\dim\mathcal P_A(X,X).
 \end{aligned}
\]

### 8.3. 验证双模

取右 \(R'\)-模
\[
               V=(M\otimes_B e'R')\oplus f'R' .
\]
分别作为 \(eV,fV\)。\(A,D\) 分别通过 \(M\) 和 \(D\hookrightarrow D'\) 作用，\(x\in X,\ h\in X^*\) 的作用同第 3 节，在 \(e'\) 上分别为 \(m\mapsto x\otimes m\) 和 \(y\otimes m\mapsto h(y)m\)。由于 \(f'R'e'=U,\ e'R'f'=U^*\)，涉及旧投射的映射仍然唯一提升。合成回到 \(fV\) 所得的元素是 \((0,T(x\otimes h))\) 的类，按 8.2 它恰等于 \((\mu(x\otimes h),0)\) 的类。这就验证了左作用，且 \(Ve'=Re\otimes_A M\)。

写 \(U\otimes_B N\cong X\oplus Q\)，其中 \(Q\) 投射。由第 3 节相同的伴随计算有
\[
        eVf'\cong X^*\oplus Q^*,\qquad
        \dim fVf'=\dim D'=\dim D+\dim\operatorname{Hom}_A(Q,X).
\]
将 \(f\) 送到 \(f'\in fVf'\) 给出左模单射 \(Rf\to Vf'\)。在 \(f\) 上是 \(D\hookrightarrow D'\)，在 \(e\) 上是 \(X^*\to\operatorname{Hom}_B(U,M)\)，即 \(h\mapsto h\otimes_A M\)。后者为单射，因为 \(M\otimes_B N\) 含正则双模 \(A\) 作直和项。由 \(Rf\) 内射，该单射分裂。与第 3 节一样，补项在 \(e\) 上是 \(Q^*\)，由旧投射的 socle 及维数比较，补项就是 \(Re\otimes_A Q^*\)。于是 \(V\) 的两侧均投射。

由 \(eV=M\otimes_B e'R'\) 及 \(Ve'=Re\otimes_A M\)，两向张量函子在中间延拓上的公式仍成立。对于角外模，有
\[
 (R/ReR)\otimes_R V\cong V/(ReR)V\cong R'/R'e'R' .
\]
最后一个等式在 \(fV=f'R'\) 上就是模去 \(f'R'e'R'\)，因为 \(X\otimes_A M=U\)，而 \(D\to D'\to D/I\) 是原商映射。故在商代数模范畴上正向函子由商同构给出。反向伴随也把角外模送到角外模，这是因为 \((D_kV)e\cong D_k(eV)\) 作为左模属于 \(\operatorname{add}(R'e')\)。两向限制后仍伴随，所以反向限制为它的逆。特别地两边角外单模逐一对应。

现在每个旧单模及每个角外单模上的稳定单位与余单位都是同构，按第 3 节即得稳定等价。\(R'\) 没有简单投射模，因为任一简单模若投射，其反向像也投射，而角外单模及旧角单模的反向像均在稳定范畴中非零。第 2 节的双模判据由此适用。若 \(R'\) 不是基本代数，在第 2 节的判据中将 \(S_i\otimes_{R'} K\) 按每种简单模各取一次，左顶仍按相应的本原投射分解，证明不变。也可直接先取基本代数。

## 9. 任意角延拓的一个非平凡检验

令 \(R\) 为三点有向圈 \(0\to1\to2\to0\) 的路代数模全部长七路径，取每个长六回路的系数之和为迹。取 \(e=e_0\)，则 \(A=eRe=k[x]/(x^3)\)，其中 \(x\) 是从 \(0\) 出发的长三回路。\(D=fRf\) 维数为十，\(R/ReR\) 是一箭 \(1\to2\) 的路代数，\(X=fRe\cong(A/(x^2))^2\)。

令 \(B=A,\ M=\ker(A\otimes_k A\to A)\)，乘法给出该满射。它在两侧都分裂，故 \(M\) 两侧均投射，张量后在稳定范畴给出合冲自等价。作为右自由模，\(M\) 的基可取
\[
 a=x\otimes1-1\otimes x,\qquad b=x^2\otimes1-1\otimes x^2 .
\]
左乘 \(x\) 满足 \(xa=b-ax,\ xb=-ax^2\)，因此取 \(t_B=-t_A\) 符合第 2 节的根基迹等式。模去 \(x^2 M\) 后 \(bx=0\)，所以
\[
 U\cong (M/x^2 M)^2\cong A^2\oplus (A/(x))^2.
\]
按第 8 节计算，\(\dim\mathcal P_A(X,X)=4,\ \dim\mathcal P_B(U,U)=20\)，故 \(\dim D'=10+20-4=26,\ \dim R'=26+16+3=45\)。这里尚未去掉重复投射项。

同目录的 [check_symmetric_corner.py](./check_symmetric_corner.py) 按上述路径基实现乘法。验证左作用时将 \(B\) 角重复两次，得到 \(\operatorname{End}_{R'} V\) 的矩阵表示。取商前有 \(78\) 个基元。脚本逐一检验了这张整数乘法表上 \(78^3=474552\) 个有序基元三元组的结合律，并核对迹的对称性。随后在 \(\mathbb F_2,\mathbb F_3,\mathbb F_5\) 上分别用迹配对的秩计算商空间维数。三次均得到 \(\dim D'=26,\ \dim R'=45,\ \dim V=56\)。角外商中两个顶点和它们之间的一支箭线性无关。原三个 socle 元在 \(V\) 上的秩分别为 \(6,1,1\)，且检验了
\[
                 \operatorname{End}_{R'} V\cong R\oplus (Re\otimes_k eR)
\]
作为 \(R\)-双模成立。具体做法是从 \(e(\operatorname{End}_{R'}V)e\) 中取一个元素，以两侧各七条路径作用，验证所得 \(49\) 个向量与 \(R\) 的像合起来构成商空间的一组基。

反向也可以直接检验。由三个 socle 的作用得到 \({}_R V\cong (Re_0)^6\oplus Re_1\oplus Re_2\)，所以 \(\dim\operatorname{End}_R V=2(6+1+1)^2+6^2+1+1=166\)。脚本在八个左模生成元上评价右作用，得到四十五维的正则部分。再取 \(Ve'\cong (Re_0)^2\) 中从第二份到第一份的恒等映射，在其余部分补零，用两边各十一项作用，得到与上述四十五维部分线性无关的一百二十一个向量。故 \(D_k V\otimes_R V\cong R'\oplus (R'e'\otimes_k e'R')\)。两向检验的三个特征相同。

## 10. 还可以把有向圈的长度任意增大

固定整数 \(q\ge2\)。第 5 节的结论可以改为以下箭图。除了原星形箭图的叶子 \(i\)，还有 \(q-1\) 个匹配顶点 \(v_0,\ldots,v_{q-2}\)。全部箭形如
\[
          v_0\longrightarrow v_1\longrightarrow\cdots
          \longrightarrow v_{q-2}\longrightarrow i\longrightarrow v_0 .
\]
相邻两个 \(v_j\) 间恰有一支箭。涉及叶子的两组箭允许重数，沿扩张保留原星形的重数。所有简单有向圈长度恰好为 \(q\)。并且在两端都有
\[
                  \Omega^{2j}S_{v_0}\cong S_{v_j}
                    \qquad (0\le j\le q-2).
\]

证明只需说明一次加点。对当前对称代数 \(C\) 的一个已经匹配的顶点 \(v\)，置 \(p=e_v,\ X=pJ(C)=\Omega_C S_v\)。因等价保合冲，另一端的无投射部分恰为相应顶点的投射根基。取第 3 节的扩张，记新顶点为 \(w\)。由自入射性，\(X\to C\) 的映射都可延拓到 \(pC\)，所以
\[
 X^*\cong Cp/\operatorname{soc}(Cp),\qquad X^*X=CpJ(C).
\]
故在旧顶点间恰好去掉从 \(v\) 出发的箭。进入 \(w\) 的箭由 \(X^*\) 的左模顶给出，只有一支 \(v\to w\)。从 \(w\) 出发的箭由 \(X\) 的右模顶给出，恰为原来从 \(v\) 出发的箭改由 \(w\) 出发。这里没有额外的箭，因为新角根基由两个非对角块的乘积生成。

记加点后的代数为 \(H\)，以 \(P_z\) 表示相应的右投射模。包含 \(X\hookrightarrow pC\) 给出的映射 \(P_w\to P_v\) 有像 \(\operatorname{rad}P_v\)，且核为 \(S_w\)。在旧角上这就是包含映射，在新顶点上则由
\[
       k1_X+\mathcal P_C(X,X)=\operatorname{End}_C X
          \ \cong\ \operatorname{Hom}_C(X,pC)
\]
及第 1 节的一维核得到。这里 \(X\) 是稳定砖，且 \(X\to pC\) 的像必在根基中。由此前进一次得到 \(\Omega_H^2 S_v\cong S_w\)。

还要检验已得到的相邻合冲关系。若先前 \(\Omega_C^2 S_a\cong S_b\)，其中 \(a\ne v\)，则有旧投射间的极小映射 \(P_b^C\to P_a^C\)，其核为 \(S_b\)。这里用到了前面构造的相邻顶点间有唯一出箭。延拓到 \(H\) 后，它在 \(w\) 处是由 \(\operatorname{Hom}_C(X,-)\) 给出的映射。余核为零，因为 \(X\to P_a^C\) 的像在根基中，且 \(\underline{\operatorname{Hom}}_C(X,\Omega_C S_a)=0\)，故可以沿 \(P_b^C\to\Omega_C S_a\) 提升。核为 \(\operatorname{Hom}_C(X,S_b)\)。对于这次插点，\(v\) 总是链的最后一个点，它的出箭只通向叶子，所以到链中任何 \(b\) 的这个 Hom 都为零。已得到的合冲关系因此保留。反复插点即得所述形式。每次根基余中心仍是满射，故第 5 节的最小维数及正特征下的链长都不变。

特别地，即使同时要求无环箭、无二循环，乃至排除任何事先指定的有限组短有向圈，在本文的对称 Morita 型问题中仍须解决全部计数困难。
