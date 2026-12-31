# 稳定 AR 猜想的一个自入射归约

2026 年 12 月 12 日。研究记录。本文采用有限维右模，底域 \(k\) 代数闭，特征任意。记 \(\ell(A)\) 为普通单模同构类数，\(s(A)\) 为非投射单模同构类数。本文中的稳定 AR 猜想是指稳定等价保持 \(s(A)\)。

## 要证明的归约

固定任意一个整数 \(q\ge2\)。一般稳定 AR 猜想等价于下面的特殊计数问题。

取两个基本、连通、非半单的有限维自入射代数 \(H,H'\) 和它们之间的 Morita 型稳定等价，要求它们同时满足以下条件。

1. \(J(H)=[H,H]\)，且 \(J(H')=[H',H']\)。这里交换子取线性包。也就是说，普通余中心只有顶点类组成的一组基。
2. 两张 Gabriel 箭图各有 \(q-1\) 个指定顶点 \(v_0,\ldots,v_{q-2}\)。其余顶点记为 \(i\)，每一支箭都在下列图中
   \[
        v_0\longrightarrow v_1\longrightarrow\cdots\longrightarrow v_{q-2}
             \longrightarrow i\longrightarrow v_0 .
   \]
   相邻指定顶点间恰有一支箭，涉及其余顶点的两组箭允许重数。\(q=2\) 时只有一个指定顶点。所有简单有向圈都长 \(q\)。
3. 指定顶点在 Nakayama 置换下逐个固定，两端的指定单模由等价逐一匹配，且各自满足 \(\Omega^{2j}S_{v_0}\cong S_{v_j}\) 对 \(0\le j\le q-2\) 成立。

4. 两端的整 Cartan 矩阵都可逆且逆矩阵仍为整数矩阵。在两端逆矩阵中，指定顶点对应的主子矩阵都是单位阵。

特殊计数问题是证明这两张图的其余顶点等数。现在还没有这最后一步。第 1 节说明从普通稳定等价转到 Morita 型时用到的项目论证，第 2 至 6 节可独立从一对自入射代数的 Morita 型稳定等价出发。第 8 节说明如何同时取得第 4 项，最后给出特征零对称代数的相应结论。

## 1. 从普通稳定等价到自入射代数的 Morita 型计数

[Martínez-Villa, Theorem 2.6 及其后的推论](https://doi.org/10.1080/00927872.1990.12098256) 将代数闭域上的一般计数问题归约到自入射代数。Theorem 2.6 本身对无 nodes 且无半单直因子的两端陈述，所用的一般归约是紧接该定理的推论。去掉半单块并取基本代数后，自入射情形有 \(s(A)=\ell(A)\)。

由 [Koenig–Liu, Theorem 3.2 和 Corollary 2.8](https://arxiv.org/pdf/1009.1427)，在普通稳定等价下，对端单模的像给出有限族 \(U_1,\ldots,U_b\)，满足
\[
          \underline{\operatorname{Hom}}_A(U_i,U_j)=k\delta_{ij},
\]
且稳定范畴由它们经有限直和、扩张和直和项生成。取无投射直和项的普通代表。以下重述并核对项目主记录 §5 及《SMS方向研究记录》§4 的实现论证。其任务是构造一个有 \(b\) 个普通单模的自入射代数与 \(A\) 之间的 Morita 型稳定等价，并不要求提升给定的普通稳定等价。

取 \(U_i\) 的上有界有限生成投射分辨率 \(P_i\)，设 \(P=\bigoplus_i P_i,\ D=\operatorname{End}_A^\bullet(P)\)。记各链投影所张成的半单代数为 \(S\)。取 \(S\)-双模分解 \(D^1=d(D^0)\oplus C\)，定义子 dg 代数 \(D_+\) 在负次数为零，在 \(0,1\) 次分别为 \(S,C\)，在次数至少二时为 \(D\) 的原分量。正次数相乘落在未变的分量内，且 \(dC=d(D^1)\)。故包含在所有正次上诱导上同调同构。

在右 dg 模导出范畴中取由 \(E_i=e_iD_+\) 三角生成的全子范畴 \(\mathcal T\)。这些对象满足负次 Hom 为零、零次 Hom 为 \(k\delta_{ij}\)。由 [Rickard–Rouquier, Hypothesis 1、Propositions 3.4–3.5 及其后说明](https://www.math.ucla.edu/~rouquier/papers/stable.pdf)，\(\mathcal T\) 有一个有界 \(t\)-结构，心 \(\mathcal H\) 为有限长度范畴，简单对象恰为 \(E_i\)。评价函子
\[
       -\otimes^{\mathbf L}_{D_+}P:\mathcal T\longrightarrow D^b(\mathrm{mod}\,A)
\]
把 \(E_i\) 送到 \(U_i\)。由长度归纳，它把心送到集中于零次的对象，从而给出正合函子 \(G:\mathcal H\to\mathrm{mod}\,A\)。后接到奇异范畴的商函子，并用自入射代数的稳定范畴与奇异范畴之间的等价，所得三角函子在心上的限制记为 \(\pi\)。

对心中任意 \(L,M\)，比较
\[
      \operatorname{Hom}_{\mathcal T}(L,M[n])
        \longrightarrow
      \operatorname{Hom}_{\underline{\mathrm{mod}}\, A}(\pi L,\pi M[n]).
\]
在 \(n=0\) 时它为满射，在 \(n>0\) 时为同构。对一对简单对象，这是稳定正交性、\(D_+\subset D\) 的正次上同调同构以及自入射情形的维数移位。一般情形先固定简单源对靶的长度归纳，再固定任意靶对源的长度归纳。两次都是比较短正合列所给的三角长正合列。中间第 \(n\) 次项的满性用两侧较短对象在第 \(n\) 次的满性与第 \(n+1\) 次的单性，单性另用第 \(n-1\) 次的满性与第 \(n\) 次的单性。因而第零次不需要单性。

第零次满性表明心中不可分解对象的像为零或仍不可分解，因其自同态环为局部环的商。由 Krull–Schmidt 分解，稳定本质像对直和项封闭。第 \(1\) 次比较将心中的 \(\operatorname{Ext}^1\) 同构到稳定范畴的连结态射空间，故本质像对扩张封闭，从而 \(\pi\) 本质满。

取 \(V_i\in\mathcal H\) 使 \(\pi V_i\cong\Omega U_i\)，把同构 \(U_i\to(\pi V_i)[1]\) 提升为扩张
\[
                 0\longrightarrow V_i\longrightarrow Q_i
                       \longrightarrow E_i\longrightarrow0 .
\]
因 \(\pi Q_i=0\)，双向使用第 \(1\) 次比较，知 \(Q_i\) 既投射又内射。它们的和是投射生成元，因为它满射覆盖每个简单对象，再沿组成列提升即可。心中各 Hom 有限维，由简单对象间的 Hom 有限维及长度归纳得到。所以心等价于某个有限维自入射基本代数 \(B\) 的模范畴。每个 \(E_i\) 的稳定像非零，故 \(B\) 没有半单块，且 \(\ell(B)=b\)。

所有心中投射对象均被 \(G\) 送到投射模。若 \(u:L\to M\) 被 \(\pi\) 送到零，沿 \(u\) 拉回 \(M\) 的投射盖短正合列。所得扩张在稳定范畴的连结态射为零，故第 \(1\) 次比较的单性给出扩张分裂。于是 \(u\) 经投射模分解。这证明 \(G\) 诱导稳定等价。用有限自由呈示即知 \(G\) 由 \(G(B)\) 张量给出，且该双模两侧投射。第 2 节的单位论证说明这个稳定等价为 Morita 型。

这一步仅对计数作替换。新出现的 \(B\) 不要求与原来另一端的代数同构。反过来，Morita 型稳定等价当然给出普通稳定等价。

## 2. 双伴随与 Nakayama 函子的相容性

现在给定基本自入射代数 \(A,B\)，都无半单块，及由两侧投射双模 \({}_A M_B\) 给出的稳定等价 \(F=-\otimes_A M\)。可去掉 \(M\) 的投射双模直和项。基本自入射代数是 Frobenius 代数，故左右伴随都由两侧投射双模张量给出，并在稳定范畴上诱导逆等价。

先核对双模层面的分解。若右伴随为 \(-\otimes_B N\)，则单位给出 \(A\to M\otimes_B N\)。在每个简单模上，单位是稳定同构，所以是普通单射，且余核投射。沿组成列归纳，它在每个模上都是单射且余核投射。记正则模处的余核为 \(K\)，它左投射，因为左正则模内射。各 \(S_i\otimes_A K\) 是右投射模，提升它们到 \(e_iK\)，得
\[
               \bigoplus_i Ae_i\otimes_k(S_i\otimes_A K)\longrightarrow K .
\]
它在左模顶上为同构，所以满且由左投射性分裂，进而是同构。因此 \(K\) 是投射双模。同样用余单位的满射和投射核得到 \(N\otimes_A M\cong B\oplus K'\)，其中 \(K'\) 为投射双模。这也证明了第 1 节末尾所用的判据。

左右伴随双模分别为 \(N_\ell=\operatorname{Hom}_{A^{\mathrm{op}}}(M,A)\) 和 \(N=\operatorname{Hom}_B(M,B)\)。它们均无投射双模直和项，因为这两个对偶在 Frobenius 情形只与 \(k\)-对偶相差自同构扭曲。将 \(N_\ell\otimes_A M\otimes_B N\) 作两次结合，用上述正则双模分解及 Krull–Schmidt 定理，得 \(N_\ell\cong N\)。记共同伴随为 \(G\)。取 \(F\dashv G\) 的单位 \(\eta:1\to GF\) 与 \(G\dashv F\) 的余单位 \(\epsilon:GF\to1\)。则 \(\epsilon\eta\) 是恒等函子的自然自同态，在每个单模上可逆，故来自中心单位。调整第二对伴随，使 \(\epsilon\eta=1\)。

写 \(\mathcal N_A=-\otimes_A D_k A\)。对任意有限生成投射右模 \(P\)，由自然对偶
\[
    \operatorname{Hom}_A(T,\mathcal N_A P)\cong
                      D_k\operatorname{Hom}_A(P,T)
\]
在 \(T=P\) 处对 \(1_P\) 评价，得到迹 \(\operatorname{tr}_P:\operatorname{Hom}_A(P,\mathcal N_A P)\to k\)。取 Frobenius 泛函 \(t_A\)，按 \(t_A(ab)=t_A(b\nu_A(a))\) 规定自同构 \(\nu_A\)。用 \(y\mapsto (a\mapsto t_A(ay))\) 将 \(D_kA\) 写成 \({}_1 A_{\nu_A}\)。于是 \(\mathcal N_A X=X_{\nu_A}\)，在 \(P=A\) 处有 \(\operatorname{tr}_A(u)=t_A(u(1))\)。对 \(B\) 用相同约定。

有一个自然同构
\[
             \xi:F\mathcal N_A\longrightarrow\mathcal N_B F,\qquad
             \operatorname{tr}_{FP}(\xi_P F u)=\operatorname{tr}_P(u)
               \quad(u:P\to\mathcal N_A P).
\]
在投射模上，用如下自然同构定义它
\[
 \operatorname{Hom}_B(T,F\mathcal N_A P)
   \cong\operatorname{Hom}_A(GT,\mathcal N_A P)
   \cong D_k\operatorname{Hom}_A(P,GT)
   \cong D_k\operatorname{Hom}_B(FP,T)
   \cong\operatorname{Hom}_B(T,\mathcal N_B FP).
\]
取 \(T=FP\)，第一步将 \(Fu\) 送到 \(u\epsilon_P\)，第三步评价 \(1_{FP}\) 时取的是 \(\eta_P\)，所以迹等式正是 \(\epsilon_P\eta_P=1_P\)。用投射呈示和右正合性将 \(\xi\) 自然延拓到所有模。

## 3. 自入射代数加一个固定顶点

设 \(X\) 非零且无投射直和项，并给定同构 \(\sigma:X\to\mathcal N_A X\)。在向量空间上它满足 \(\sigma(xa)=\sigma(x)\nu_A(a)\)。沿用《稳定AR猜想-对称角扩张与最小中心》§1 的乘法
\[
 X^*=\operatorname{Hom}_A(X,A),\quad
 L=X\otimes_A X^*,\quad
 \theta(x\otimes h)(y)=x h(y),\quad
 (x\otimes h)(y\otimes g)=x h(y)\otimes g .
\]
需要改变的是泛函
\[
                     \lambda(x\otimes h)=t_A(h(\sigma x)).
\]
由 Frobenius 等式它满足平衡关系。更一般地
\[
 \langle x\otimes h,a\rangle=t_A(h(a(x)))\qquad
          (a:X\to\mathcal N_A X)
\]
给出 \(L\) 与 \(\operatorname{Hom}_A(X,\mathcal N_A X)\) 的完美配对。这也可由 \(X^*\) 的 \(k\)-对偶及张量–Hom 伴随得到。直接在纯张量上计算有
\[
              \lambda(uv)=\langle v,\sigma\theta(u)\rangle
                         =\langle u,\theta(v)\sigma\rangle .
\]
后一式中 \(\theta(v)\) 在 \(\mathcal N_A X\) 上按同一个线性映射作用。故 \(\ker\theta\) 与经投射分解的 \(X\to\mathcal N_A X\) 恰互为零化空间。特别地 \(\lambda\) 在 \(\ker\theta\) 上非零。

置
\[
 R=
 \begin{pmatrix}
 kf\oplus L/(\ker\theta\cap\ker\lambda)&X\\
 X^*&A
 \end{pmatrix},\qquad e=1-f .
\]
两个交叉乘法是 \(xh=\overline{x\otimes h}\) 和 \(hx=h(x)\)。商掉的空间双侧消去 \(L\)，且作用在两个非对角块上均为零，所以乘法结合。取 \(t_R\) 在 \(A,L\) 上分别为 \(t_A,\lambda\)，在其他部分为零。它给出 Frobenius 泛函。两个非对角块间双向配对完美，若 \(cf+u\) 与 \(L\) 右配对为零，则 \(\sigma(c1_X+\theta(u))=0\)，由 \(X\) 非投射得 \(c=0\)，再与 \(f\) 配对即得 \(\lambda(u)=0\)。这证明非退化性。

相应的 Nakayama 自同构在 \(A,X,X^*\) 上分别为
\[
                 \nu_A,\quad \sigma,\quad h\longmapsto\nu_A h\sigma^{-1}.
\]
它固定 \(f\)，在 \(xh\) 上按乘法作用。可在各生成元上用 \(t_R(ab)=t_R(b\nu_R(a))\) 检验。特别地新顶点固定，旧角仍为 \(A\)。与对称情形相同，\(X^*X\subseteq J(A)\)，\(\mathcal P_A(X,X)\) 在端环根基中，所以 \(R\) 基本自入射且新角局部。还有
\[
  \dim fRf=2+\dim\mathcal P_A(X,X),\qquad
  \ker(fRf\to\operatorname{End}_A X)=k s_f ,
\]
其中 \(s_f\) 按 \(t_R(s_f)=1\) 归一化。仍有满射
\[
 V_A=J(A)/[A,A]\longrightarrow V_R=J(R)/[R,R]
\]
由旧角的包含诱导，因为 \(xh\) 与 \(h(x)\) 在余中心中同类，非对角元是交换子。这个满射无需泛函是迹。

## 4. 两边同时加点

取 \(U=FX=Y\oplus P\)，其中 \(P\) 投射，\(Y\) 无投射直和项。令
\[
                \sigma_U=\xi_X F\sigma:U\longrightarrow \mathcal N_B U .
\]
取其从 \(Y\) 到 \(\mathcal N_B Y\) 的分量 \(\sigma_Y\)。它是稳定同构，两端都不含投射直和项，故为普通同构。以 \(B,Y,\sigma_Y\) 作第 3 节的构造得 \(R'\)，相应幂等元记为 \(e',f'\)。

写 \(M=F A\)，取右 \(R'\)-投射模
\[
                  eV=M\otimes_B e'R',\qquad
                  fV=f'R'\oplus(P\otimes_B e'R').
\]
如同对称情形，\(x:A\to X,\ h:X\to A\) 所给的映射 \(Fx:M\to U,\ Fh:U\to M\) 在这两个右投射模之间唯一提升。这里将 \(x\in X\) 视为将 \(1\) 送到 \(x\) 的映射。\(A\) 通过 \(M\) 作用，\(f\) 为相应投影。只有 \(L\) 内的商关系还需核查。

设 \(v=\sum_i x_i\otimes h_i\in\ker\theta_X\)。在 \(fV\) 上相应复合之和限制到 \(e'\) 为零，因而只有 \(f'R'\) 到自己的分量可能非零，且为 \(s_{f'}\) 的标量倍数。给 \(M_B\) 取对偶基 \(m_j,\varphi_j\)，写
\[
             Tv=\sum_{i,j} F x_i(m_j)\otimes(\varphi_j Fh_i)\in L_U .
\]
则 \(\theta_U(Tv)=F(\theta_X(v))=0\)。\(s_{f'}\) 的系数是 \(Tv\) 在 \(Y\otimes_B Y^*\) 分量与 \(\sigma_Y\) 的配对。把 \(\sigma_Y\) 在其余分量上补零，与 \(\sigma_U\) 的差经投射分解。由第 3 节的零化空间等式，该系数为
\[
 \begin{aligned}
 \langle Tv,\sigma_U\rangle
    &=\sum_i\operatorname{tr}_M
          \bigl(\mathcal N_B(Fh_i)\,\sigma_U\,F x_i\bigr)\\
    &=\sum_i\operatorname{tr}_A
          \bigl(\mathcal N_A(h_i)\,\sigma\,x_i\bigr)=\lambda(v).
 \end{aligned}
\]
第一行是投射模迹的对偶基公式，第二行用 \(\xi\) 的自然性和第 2 节的迹等式。故商关系成立，且 \(s_f\) 作用为 \(f'R'\) 上的 \(s_{f'}\)。这里没有要求 \(\sigma_U\) 保持选定的投射分解。

有 \(Ve'\cong Re\otimes_A M\)。由 \(G Y\cong X\oplus Q\) 和 \(G\dashv F\)，得到
\[
 \begin{aligned}
 eVf'&\cong\operatorname{Hom}_B(Y,M)\cong X^*\oplus Q^*,\\
 \dim fVf'&=2+\dim\mathcal P_B(Y,FX)
          =2+\dim\mathcal P_A(GY,X)
          =\dim fRf+\dim\operatorname{Hom}_A(Q,X).
 \end{aligned}
\]
此处 \(Q\) 投射。由 \(s_f\) 的非零作用，\(Rf\) 嵌入 \(Vf'\) 并分裂。余项在 \(e\) 上为 \(Q^*\)，由乘法得到从 \(Re\otimes_A Q^*\) 到该余项的映射，在 \(e\) 上是同构。源的 socle 全在旧顶点，因为旧顶点集在 Nakayama 置换下稳定。故映射为单射，按维数为同构。于是 \(V\) 左投射。

取 \(\widehat F=-\otimes_R V\)，右伴随为 \(\widehat G=\operatorname{Hom}_{R'}(V,-)\)。它们正合且保投射。新单模在两向都送到新单模，由以上的左右投射分解得到。对旧角仍用中间延拓
\[
        c_e W=\operatorname{im}
          (W\otimes_A eR\longrightarrow\operatorname{Hom}_A(Re,W)).
\]
其像是顶和 socle 都在旧顶点的模，亦是旧投射之间态射的像。其在稳定范畴上全忠实，因为两中间延拓之间经投射分解的映射可以经靶的投射盖分解。这里旧投射类与旧内射类相同，正是旧顶点集的 Nakayama 稳定性所保证的。

由 \(eV,Ve'\) 的公式，
\[
                \widehat F c_e\cong c_{e'} F,\qquad
                \widehat G c_{e'}\cong c_e G .
\]
对第二式，取 \(e\) 后得到 \(\operatorname{Hom}_B(M,-)\)。又 \(\widehat G\) 将旧内射送到旧内射，这是由 \(\widehat G(D_k L)\cong D_k(V\otimes_{R'} L)\) 对 \(L\in\operatorname{add}(R'e')\) 得出的。故两式都可在旧投射之间取像得到。在稳定范畴中伴随限制在中间延拓的像上是等价，单位与余单位也在新单模上是同构。由全部单模沿组成列归纳，两函子诱导互逆稳定等价。由第 2 节即为 Morita 型。

## 5. 消去根基在余中心中的全部像

这是与对称情形的主要区别。对称化迹在 socle 元上非零，并且必须在交换子上为零。一般 Frobenius 泛函没有后一项限制。

设 \(T\subseteq J(A)\) 是一个不必含单位的子代数，满足 \(\nu_A(T)=T\)，在 \(V_A\) 中的像为全空间，且 \(T^d=0\)。一开始取 \(T=J(A)\)。若 \(V_A\ne0\)，则 \(W=TA\ne0\)，它包含在 \(J(A)\) 中，故无投射直和项。取
\[
             X=W\oplus W,\qquad
             \sigma(w_1,w_2)=(\nu_A w_2,\nu_A w_1).
\]
这是 \(X\to\mathcal N_A X\) 的同构。作第 3 节的扩张。设 \(\iota_i:W\to X\) 为第 \(i\) 个直和项的包含，\(h_i:X\to A\) 为相应投影后接 \(W\subseteq A\)。对 \(x\in T\) 置
\[
                      u_{x,i}=\overline{\iota_i(x)\otimes h_i}
                           \in fJ(R)f,\qquad i=1,2 .
\]
直接相乘得到
\[
 \begin{gathered}
       u_{x,i}u_{y,j}=\delta_{ij}u_{xy,i},\qquad
       \nu_R(u_{x,i})=u_{\nu_A(x),\,3-i},\\
       [u_{x,i}]=[x]\ \text{于 }V_R,\qquad
       \lambda(\iota_i(x)\otimes h_i)=0 .
 \end{gathered}
\]
最后一式是因为 \(\sigma\) 交换两个直和项。若 \(x\in T^{d-1}\)，则 \(xW\subseteq T^d A=0\)，从而 \(\theta(\iota_i(x)\otimes h_i)=0\)。由商的定义，\(u_{x,i}=0\)。

所以由所有 \(u_{x,i}\) 张成的 \(T'\subseteq J(R)\) 是 Nakayama 自同构稳定的子代数，满足 \((T')^{d-1}=0\)，而且在 \(V_R\) 中的像仍为全空间。归纳时降低的是这个子代数的幂零指数，整个扩张代数的 Loewy 长度可以增加。若 \(J(A)^d=0\)，至多各加 \(d-1\) 个顶点，便在第一端得到 \(V=0\)。每次用第 4 节同时延拓另一端。

还需说明另一端也有 \(V=0\)。对任意 Morita 型稳定等价，张量双模通过左作用的投射模矩阵迹给出 \(V_A\to V_B\)。根基元在右模顶的每个重数空间上幂零，故其矩阵迹模交换子落在 \(V_B\) 中。转移与张量复合相容，投射双模 \(Ae_i\otimes_k e_j A\) 在根基上的转移为零，因为根基元在 \(Ae_i\) 上的普通迹为零。因此两向转移在 \(V\) 上互逆。此处无需对称性。

## 6. 同时规定箭图

记上一步的代数为 \(C,C'\)，给定函子及其双伴随仍记为 \(F,G\)。取
\[
                 X=J(C)\oplus \bigl(G(J(C'))\bigr)_{\rm np},
\]
下标表示去掉投射直和项。两个根基在各自的 Nakayama 函子下都与自身同构，由第 2 节对 \(G\) 的自然同构和 Krull–Schmidt 定理，\(X\) 也有第 3 节所需的同构。\(Y=(FX)_{\rm np}\) 含 \(J(C')\) 为直和项。再用第 4 节同时加点。此时 \(X^*X=J(C)\)，因为可以将 \(X\) 投影到 \(J(C)\) 后再包含到 \(C\) 中。旧顶点间的根基遂全部在新根基的平方内，新角根基也由两个非对角块的乘积生成。另一端同理。故两端只有新点与旧点之间的箭。每个旧块都与新点相接，两端连通。这给出 \(q=2\) 的情形。

若要增大 \(q\)，在已经匹配的中心点 \(v\) 取 \(X=pJ(C)=\Omega S_v\)，其中 \(p\) 是该点的幂等元。这一步的 \(C\) 表示当时的代数。因为 \(v\) 在 Nakayama 置换下固定，\(X\cong\mathcal N_C X\)，且对端对应的无投射部分仍是相应顶点的投射根基。新点为 \(w\) 时，
\[
       X^*\cong Cp/\operatorname{soc}(Cp),\qquad X^*X=CpJ(C).
\]
所以从 \(v\) 出发的全部箭改由 \(w\) 出发，另有唯一的箭 \(v\to w\)，其余箭不变。包含 \(pJ(C)\to pC\) 给出
\[
           0\longrightarrow S_w\longrightarrow P_w
                \longrightarrow P_v\longrightarrow S_v\longrightarrow0 .
\]
在旧角上这来自根基包含，在 \(w\) 处用到 \(X\) 为稳定砖，故 \(k1_X+\mathcal P_C(X,X)=\operatorname{End}_C X\)，新角到这个端环的作用核恰为一维。

每次都在指定点列的末点插入下一点。已得到的相邻关系 \(\Omega^2 S_a\cong S_b\) 保留。事实上 \(a\ne v\)，所以 \(\underline{\operatorname{Hom}}_C(X,\Omega S_a)=0\)，任何 \(X\to P_a\) 都可沿 \(P_b\to\operatorname{rad}P_a\) 提升。又 \(v\) 的出箭只通向链外，故 \(\operatorname{Hom}_C(X,S_b)=0\)。这正好表明旧的投射映射 \(P_b\to P_a\) 在新顶点上为同构。由此得到所述全部合冲关系。由于包含旧角在 \(V\) 上总给出满射，两个零空间在后续步骤中均保持为零。

若开始的自入射代数满足 \(J(A)^d=0\)，两端至多各加 \(d+q-2\) 个顶点。每步新增一个匹配单模，保留先前已经匹配的单模。因而即使原稳定等价两端单模数不相等，这个差也会原样出现在第 1 至 3 项所限制的情形中。这证明了开头的归约。

## 7. 一个小例子及问题所在

取 \(A=k[z]/(z^2)\)，\(T=(z)\)。第 5 节给出两个顶点，各方向两支箭。记它们为 \(x_i\in fRe,\ h_i\in eRf\)。非零长二乘积满足
\[
              h_i x_i=z,\qquad x_i h_{3-i}=s_f
              \qquad(i=1,2).
\]
其余长二乘积均为零，长三乘积也为零。于是 \(z\) 和 \(s_f\) 各自都是交换子，\(\dim HH_0(R)=2=\ell(R)\)，而 \(R\) 仍是自入射代数。由于 \(s_f\) 非零且为交换子，\(R\) 不能是对称代数。这个现象在特征二也成立。

在最后的特殊情形中，两个余中心各自的维数就是所求的单模数。转移保证的是各自去掉顶点类以后的部分同构。这里这些部分同时为零，所以还需另外证明两个顶点空间等维。既有的转移公式本身不提供这一步。

## 8. 加强归约，同时使两个 Cartan 矩阵整可逆

下面证明开头第 1 至 3 项还可同时附加一项

4. 两端 Cartan 矩阵在整数上可逆。取 \(C_{ij}=\dim_k e_i H e_j\)，还有
   \[
                        (C^{-1})_{v_i v_j}=\delta_{ij}
                         \qquad(0\le i,j\le q-2).
   \]
   换言之，逆矩阵在指定顶点上的主子矩阵是单位阵。

此处加点次序有用。先做第 5 节的消去，再作下面的一次多点扩张，最后将第 6 节的星形扩张略加修改。第 6 节所给的加点数上界只用于原来的第 1 至 3 项。

### 8.1. 先在一端扩张的理由

设 \(A=eRe\) 为基本自入射代数 \(R\) 的一个角，\(e\) 在 Nakayama 置换下稳定，且各代数均不含半单块。若有 \(B\) 到 \(A\) 的 Morita 型稳定等价，将 \(B\) 的单模送到 \(U_i\)，则 \(R\) 中有一个完整的稳定正交砖族
\[
             \{c_e U_i\}_i\ \cup\ \{S_j:j\text{ 不在 }e\text{ 中}\}.
\]
稳定正交性由中间延拓的全忠实性和顶、socle 的支撑得到。为证明生成性，将任一 \(A\)-模先送到 \(B\) 端，取组成列再送回。由复合中的正则双模及投射双模分解，原模加上一个投射项后具有因子为 \(U_i\) 或投射模的滤过。

对短正合列 \(0\to L\to M\to N\to0\)，序列 \(c_e L\to c_e M\to c_e N\) 首映射单，末映射满。前者由余诱导的左正合性，后者由诱导的右正合性得到。中间同调仅由角外单模组成，因为取 \(e\) 后正合。因此由两条短正合列即可逐层得到全部中间延拓。任一 \(R\)-模 \(Z\) 有自然映射
\[
              Ze\otimes_A eR\longrightarrow Z
                      \longrightarrow\operatorname{Hom}_A(Re,Ze) .
\]
复合的像是 \(c_e(Ze)\)，首箭的余核和末箭的核均仅支撑在角外。故再用两条短正合列便得生成性。

由第 1 节的实现论证，存在自入射代数 \(R'\) 与 \(R\) Morita 型稳定等价，而且
\[
                 \ell(R')-\ell(R)=\ell(B)-\ell(A).
\]
这里无须预先知道 \(R'\) 的乘法。两端的 \(V\) 同构，而整 Cartan 矩阵的余核是各自稳定 Grothendieck 群（按列记录右投射的组成向量时取转置）。于是只要第一端的 Cartan 矩阵整可逆，另一端也整可逆。

### 8.2. 补成整可逆 Cartan 矩阵

从第 5 节所得的一端 \(A\) 出发。以下构造对任一基本自入射代数也成立。写原顶点为 \(i=1,\ldots,n\)，右投射 \(e_i A\) 的 socle 为 \(S_{\pi i}\)。记 \(P_{i,\pi i}=1\) 的置换矩阵为 \(P\)，其余项为零。各取一个非零的 \(s_i\in e_i A e_{\pi i}\) 生成相应 socle。对照这个置换，原 Cartan 矩阵满足 \(C=C^{\mathsf T}P\)。

每个 \(i\) 另添五个顶点 \((a,i)\)，\(0\le a\le4\)，将 \(\pi\) 延拓为 \((a,i)\mapsto(a,\pi i)\)。取
\[
 W=\begin{pmatrix}
 1&1&0&1\\
 1&1&0&1\\
 0&1&1&1\\
 0&1&1&1
 \end{pmatrix}.
\]
将第 1 行和第 1 列各复制一份置于第 0 行、第 0 列，得 \(\widehat W\)。先加入以下一组箭，称为第一组。对每个 \(i\) 取一支 \(i\to(0,i)\)，并按 \(\widehat W-I_5\) 的条目在同一组五个新顶点之间取箭。让 \(\pi\) 保持箭的编号。

对每支第一组箭 \(a:u\to v\) 再加一支 \(a^*:v\to\pi u\)。在每个新点 \(z\) 增加一个 socle 基元 \(s_z\) 从 \(z\) 到 \(\pi z\)。旧代数的乘法不变。路径从左到右串接，新增的非零根基乘法只有
\[
                     a a^*=s_u,\qquad a^*\,\pi(a)=s_v .
\]
旧根基与新箭相乘以及新 socle 与根基相乘均为零。若有多支同向箭，只有指定配对非零。所有含新箭的三个根基元的乘积都为零，因此乘法结合。取旧 Frobenius 泛函在所有 \(s_i\) 上为一，并在新 \(s_z\) 上也取一，在新箭和新顶点上取零。旧配对非退化，新顶点与新 socle 配对，新箭双向按置换成对，故得到基本自入射代数 \(\widetilde A\)。旧角恰为 \(A\)，且是 Nakayama 稳定角。

若 \(J(A)=[A,A]\)，则 \(J(\widetilde A)=[\widetilde A,\widetilde A]\)。新箭都不是环箭。若 \(\pi z\ne z\)，则 \(s_z\) 是非对角元。对固定点上的新 socle，沿相连的新箭用 \([a,a^*]=s_u-s_v\) 把它的类移到旧 socle，即得零。相同论证表明，若原来是连通对称代数，这次仍得连通对称代数且 \(\dim V\) 不变。此时 \(\pi=1\)，原来的对称化迹可以延拓，新 socle 类可移到旧点，原代数在大代数中的交换子商没有新增关系，因为每个连通分支只接到一个旧点。

下面验证整可逆性。新点之间的 Cartan 块为 \(\widehat W\otimes I_n+\widehat W^{\mathsf T}\otimes P\)。旧点到第 0 组的块为 \(I_n\)，第 0 组到旧点的块为 \(P\)。第 0 组块行减去第 1 组块行，块列也做同样操作，得到直和
\[
 \begin{pmatrix}C&I_n\\P&0\end{pmatrix}
       \ \oplus\ (W\otimes I_n+W^{\mathsf T}\otimes P).
\]
第一部分的逆矩阵为
\[
                \begin{pmatrix}0&P^{-1}\\ I_n&-CP^{-1}\end{pmatrix}.
\]
第二部分写 \(W=UV^{\mathsf T}\)，其中
\[
        [U\ V]=
        \begin{pmatrix}
         0&1&0&1\\
         0&1&1&1\\
         1&0&1&0\\
         1&0&1&1
        \end{pmatrix}.
\]
这是整可逆矩阵。第二部分等于
\[
    ([U\ V]\otimes I_n)
       \begin{pmatrix}0&I_{2n}\\ I_2\otimes P&0\end{pmatrix}
    ([U\ V]^{\mathsf T}\otimes I_n).
\]
故整个 Cartan 矩阵整可逆，论证不要求 \(\pi\) 平凡。在对称情形，两个直和项的正负惯性指数分别相等，所以这一步所得第一端的 Cartan 签名为零。

### 8.3. 控制星形扩张的行列式

设自入射代数 \(C\) 已有整可逆 Cartan 矩阵 \(K\)。对满足第 3 节条件的 \(X\)，令 \(x_i=\dim X e_i\)，记列向量为 \(x\)，写
\[
                   b_C(X)=x^{\mathsf T}K^{-1}x
                                  -\dim\mathcal P_C(X,X).
\]
因为 \(X\cong\mathcal N_C X\)，组成重数沿 Nakayama 轨道不变，故 \(\dim\operatorname{Hom}_C(X,e_i C)=x_{\pi i}=x_i\)。把新点排在最后，扩张的 Cartan 矩阵是
\[
             \begin{pmatrix}K&x\\x^{\mathsf T}&2+\dim\mathcal P_C(X,X)\end{pmatrix}.
\]
因此行列式为 \((2-b_C(X))\det K\)。目标是做到 \(b_C(X)=1\)，此时逆矩阵在新顶点的对角元恰为一。

对同一个 \(X\) 取 \(m\) 份直和，\(b_C(X^m)=m^2 b_C(X)\)。若 \(C'\) 也是整可逆的另一端且 \(Y=(FX)_{\rm np}\)，则
\[
                             b_C(X)=b_{C'}(Y).
\]
确实，对 \(m=1,2\) 用第 4 节的延拓，两端新 Cartan 矩阵的余核同构。有限余核的阶是行列式绝对值，无穷时两边行列式同时为零，故 \(|2-m^2 b_C(X)|=|2-m^2 b_{C'}(Y)|\)。若两个 \(b\) 不等，便同时有 \(b_C(X)+b_{C'}(Y)=4\) 和 \(b_C(X)+b_{C'}(Y)=1\)，矛盾。

下面给出可在任意特征使用的两个辅助模。先取 \(k[z]/(z^3)\)，用第 5 节消去 \(V\)。所得自入射代数 \(D_0\) 保留一个固定旧顶点 \(i\)，其 Cartan 对角元为三。按 8.2 将 \(D_0\) 补成 \(D\)，记新顶点 \((0,i)\) 为 \(u\)，\(D\) 的 Cartan 矩阵为 \(K_D\)。以 \(\mathbf 1\) 表示全一列向量。由块变换有
\[
 \begin{gathered}
 \mathbf 1^{\mathsf T}K_D^{-1}\mathbf 1=0,\qquad
 (K_D^{-1})_{ii}=0,\qquad (K_D^{-1})_{uu}=-3,\\
 (K_D^{-1}\mathbf 1)_i=(\mathbf 1^{\mathsf T}K_D^{-1})_i=0,\qquad
 (K_D^{-1}\mathbf 1)_u=(\mathbf 1^{\mathsf T}K_D^{-1})_u=1 .
 \end{gathered}
\]
为核对第一式，第 0 组减第 1 组后，全一向量在第 0 组变为零。第一个直和项的逆在旧点间为零，第二个直和项中的全一向量在 \(U\otimes I\) 的像内，因为 \(U\) 的两列之和为全一向量。第二项逆矩阵对它的配对也是零。其余四个坐标等式从第一个直和项的逆读出，使用 \(\pi i=i\)。

一般地，\(\operatorname{End}_D J(D)\) 的维数为 \(\dim D-\ell(D)\)，因为 \(J(D)\to D\) 可延拓到 \(D\)，且这些映射的像都在根基内。稳定端环的维数为 \(\ell(D)\)，因为根基是全部单模直和的合冲。于是
\[
 \dim\mathcal P_D(J(D),J(D))=\dim D-2\ell(D).
\]
根基组成向量为 \(K_D^{\mathsf T}\mathbf 1-\mathbf 1\)，且 \(K_D^{\mathsf T}\mathbf 1=K_D\mathbf 1\)。这给出 \(b_D(J(D))=\mathbf 1^{\mathsf T}K_D^{-1}\mathbf 1=0\)。单模与无投射项模之间经投射分解的映射双向都为零，故直接代入得到
\[
                 b_D(J(D)\oplus S_i)=2,\qquad
                 b_D(J(D)\oplus S_u)=-3 .
\]
两个模都含 \(J(D)\)，并且均在 Nakayama 函子下与自身同构。

### 8.4. 完成归约

将第 5 节所得的代数按 8.2 补成整可逆，按 8.1 保留两端计数差，所得两端现在记为 \(C,C'\)。先如第 6 节取
\[
                 X_0=J(C)\oplus (G(J(C')))_{\rm np}.
\]
按 \(2a-3b=1-b_C(X_0)\) 取非负整数 \(a,b\)。这样的解总存在，例如先取任一整数解，再同时加上足够多份 \((3,2)\)。在两端各直积 \(a+b\) 份上节的 \(D\)，等价在这些因子上取恒等。将 \(X_0\) 与其中 \(a\) 份的 \(J(D)\oplus S_i\) 及另 \(b\) 份的 \(J(D)\oplus S_u\) 作直和。不同直因子间没有 Hom，故整个 \(b\) 值为一。由 8.3，另一端的 \(b\) 值也为一。现在作一次第 4 节的延拓。因为两端的模都含有所在代数的整个根基，箭图同时变成连通星形，\(V\) 仍为零。两边新增顶点的逆 Cartan 对角元均为一。

最后核对插点。在当前链的末点 \(v\) 取 \(X=\operatorname{rad}(e_v C)\)，写 \(\epsilon_v\) 为对应标准列。此点是 Nakayama 不动点，故
\[
 x=K^{\mathsf T}\epsilon_v-\epsilon_v=K\epsilon_v-\epsilon_v,\qquad
 \dim\mathcal P_C(X,X)=K_{vv}-2 .
\]
第二式由 \(X\) 是稳定砖以及从 \(X\) 到 \(e_v C\) 的映射可延拓得到。于是 \(b_C(X)=(K^{-1})_{vv}=1\)。新矩阵的 Schur 补为一。若 \(K^{-1}\) 在已有指定点上的主子矩阵为单位阵，则 \(K^{-1}x=\epsilon_v-K^{-1}\epsilon_v\) 在这些点的分量都是零，行向量 \(x^{\mathsf T}K^{-1}\) 同样如此。分块求逆得新逆矩阵在所有指定点上的主子矩阵仍为单位阵。反复应用即得第 4 项。

至此，可将一般稳定 AR 猜想限制到两端稳定 Grothendieck 群都为零、根基都等于交换子空间且满足指定箭图及合冲关系的情形。这同时说明，单独证明某个非零稳定 Grothendieck 群给出的数值界，仍不足以覆盖全部情形。

### 8.5. 特征零时保留对称性

如果原来只问特征零对称代数的 Morita 型计数，整个证明可以保留对称性。用《稳定AR猜想-对称角扩张与最小中心》§§4–5 将 \(V\) 压到一维，跳过其最后的星形加点。按本记录 8.2 补全 Cartan 时，用该文 §8 的任意对称角延拓得到另一端。辅助代数 \(D_0\) 也从 \(k[z]/(z^3)\) 出发，用该文 §6 的对称构造保留原顶点及对角元三。各辅助块的 \(V\) 都是一条 socle 线。对直积作最终的对称星形扩张时，各旧块的 socle 类在新的连通对称代数中张成同一条线。旧角在 \(V\) 上的映射为满射，故仍有 \(\dim V=1\)。

因此，对特征零的对称 Morita 型问题，可同时要求两端 Cartan 矩阵整可逆、中心为 \(k1\oplus\operatorname{soc}\)，并有开头的箭图及全部指定顶点条件。此时普通稳定中心 \(Z^{\rm st}\) 也只有一维。事实上，取对称化迹的对偶基 \(a_l,b_l\)，映射 \(x\mapsto\sum_l a_l x b_l\) 的每个值都给出经投射双模分解的中心乘法。它在各本原幂等元上的值，按迹归一化的 socle 基写出，系数恰为 Cartan 矩阵相应的列。这可对任意 \(y\) 用迹配对，计算 \(z\mapsto yze_i\) 在代数上的普通迹得到。故整个 socle 都在投射中心中，而单位不在其中。

## 9. 从任意 Nakayama 稳定的角延拓，并保留整个商代数

8.1 只用到了单模数。如果已给定角上的 Morita 型稳定等价，还可以直接构造另一端的乘法。以下允许 Nakayama 置换非平凡。

设 \(R\) 为基本自入射代数，\(e\) 是非空的、在 Nakayama 置换下稳定的一组本原幂等元之和，令 \(f=1-e\ne0,\ A=eRe\)。设 \(R,A,B\) 都无半单块，\(B\) 基本自入射，\(F=-\otimes_A M\) 为 \(A\) 到 \(B\) 的 Morita 型稳定等价，已去掉投射双模直和项。则有自入射代数 \(R'\)、幂等元 \(e'\) 及 Morita 型稳定等价 \(\widehat F\) 使得
\[
    e'R'e'=B,\qquad R'/R'e'R'\cong R/ReR,\qquad
    \widehat F c_e\cong c_{e'} F .
\]
最后一式在普通模范畴中成立。在被 \(e\) 消去的全部模上，\(\widehat F\) 就是由上述商代数同构给出的等价。取基本代数时保留 \(e'\) 中的本原幂等元和每个角外投射同构类各一份即可。

### 9.1. 另一个角的乘法

取 \(R\) 的 Frobenius 泛函使得 \(\nu_R(e)=e\)。这是可能的，只须使泛函在各 \(e_iRe_{\pi i}\) 的 socle 生成元上取一，在不属于这些角的部分取零，再作线性延拓。记 \(D=fRf,\ X=fRe\)。两个角的限制 \(t_A,t_D\) 都是 Frobenius 泛函，乘法给出 \(eRf\cong X^*\)，因为复合 \(t_A\) 得到完美配对。\(X\) 无投射直和项，否则从 \(X\) 到某个本原投射的分裂满射及其截面会使 \(eR,fR\) 有公共不可分解直和项。写
\[
     \sigma=\nu_R|_X,\qquad \rho:D\to\operatorname{End}_A X,\qquad
     \mu:L_X=X\otimes_A X^*\to D
\]
分别为 Nakayama 作用、左乘和交叉乘法。按第 3 节的配对有
\[
      \theta_X=\rho\mu,\qquad
      t_D(\mu(v)d)=\langle v,\rho(d)\sigma\rangle_X .
\]
第二式在纯张量上就是 \(t_R(xhd)=t_R(hd\nu_R(x))\)。所以 \(I=\operatorname{im}\mu\) 是 \(\ker\rho\) 的左正交补。令 \(c\) 为 \(\rho(D)\) 在稳定端环中的像维数，则
\[
      \dim I=\dim\rho(D)=\dim\mathcal P_A(X,X)+c .
\]

取 \(U=FX\)，此处保留所有投射项，令 \(\sigma_U=\xi_X F\sigma,\ \beta(d)=F\rho(d)\)。由自然性，
\[
          \sigma_U\beta(d)=\beta(\nu_D d)\sigma_U .
\]
记 \(T:L_X\to L_U\) 为第 4 节的对偶基公式给出的映射。该公式在所有张量上成立，且
\[
 \theta_U(Tv)=F\theta_X(v),\qquad
 \langle Tv,\beta(d)\sigma_U\rangle_U
                =\langle v,\rho(d)\sigma\rangle_X .
\]
事实上，将第 4 节的迹计算中 \(h_i\) 换成 \(h_i\rho(d)\) 即得第二式，只有在那里计算新 socle 的系数时才需要 \(\theta_X(v)=0\)。

置
\[
 \widehat D=D\oplus L_U,\qquad
 (d,v)(d',v')=(dd',\,\beta(d)v'+v\beta(d')+vv'),\qquad
 \widehat R=\begin{pmatrix}\widehat D&U\\U^*&B\end{pmatrix}.
\]
规定 \((d,v)\) 通过 \(\beta(d)+\theta_U(v)\) 作用在 \(U\) 上，在 \(U^*\) 上则用预合成，规定 \(uh=(0,u\otimes h),\ hu=h(u)\)。这些乘法结合，因为 \(\theta_U\) 与左右作用相容，且 \((u\otimes h)y=u h(y)\)。取泛函 \(\widehat t\) 在对角块上分别为 \(t_D+\lambda_U\) 和 \(t_B\)，其中 \(\lambda_U(v)=\langle v,\sigma_U\rangle_U\)，在其余部分取零。

此处须核对非对称配对的左右根基相同。在 \(D,U,U^*,B\) 上分别取
\[
      \nu_D,\quad \sigma_U,\quad h\mapsto\nu_B h\sigma_U^{-1},
      \quad\nu_B .
\]
这些映射按乘法延拓到 \(L_U\)。由 \(\sigma_U\beta(d)=\beta(\nu_Dd)\sigma_U\) 及半线性，它们给出 \(\widehat R\) 的自同构 \(\gamma\)。有 \(\widehat t(ab)=\widehat t(b\gamma(a))\)。只须对生成元 \(a\) 验证。对 \(a\in D\) 和 \(b=u\otimes h\)，等式就是 \(t_B(h(\sigma_U\beta(a)u))=t_B(h(\beta(\nu_Da)\sigma_U u))\)。对交叉乘积用第 3 节的计算，余下的是两个原有的 Frobenius 等式或零等式。由此配对的根基 \(K\) 为双边理想。它仅在 \(\widehat D\) 内，且满足
\[
 (d,v)\in K\quad\Longleftrightarrow\quad
 \begin{cases}
       \beta(d)+\theta_U(v)=0,\\
       t_D(dd')+\langle v,\beta(d')\sigma_U\rangle_U=0
                         & (d'\in D).
 \end{cases}
\]
两式分别来自与 \(L_U,D\) 右配对。令 \(R'=\widehat R/K,\ D'=\widehat D/K\)，则 \(R'\) 为 Frobenius 代数，两个对角幂等元 \(f',e'\) 均为 Nakayama 不动元。

由第二式，\(D\to D'\) 为单射，且 \(K\to D\) 的像含于 \(I\)。反向包含来自 \((\mu(v),-Tv)\in K\)，这是上面两条关于 \(T\) 的等式。因此 \(R'/R'e'R'\cong D/I\cong R/ReR\)。再者，\(K\to I\) 的核是 \(\ker\theta_U\) 中与 \(\beta(D)\sigma_U\) 正交的部分。由第 3 节的配对和稳定端环同构，它在 \(\ker\theta_U\) 中的余维恰为 \(c\)。于是
\[
            \dim D'=\dim D+\dim\mathcal P_B(U,U)-\dim\mathcal P_A(X,X).
\]

### 9.2. 等价双模

取
\[
           eV=M\otimes_B e'R',\qquad fV=f'R' .
\]
用 \(M,D\hookrightarrow D'\) 规定 \(A,D\) 的左作用，用 \(Fx,Fh\) 的唯一提升规定 \(x\in X,\ h\in X^*\) 的作用。提升的唯一性来自 \(e'R'f'=U^*\) 与诱导伴随。合成回到 \(eV\) 给出 \(h(x)\)，合成回到 \(fV\) 给出 \((0,T(x\otimes h))\) 的类，即 \((\mu(x\otimes h),0)\) 的类。涉及 \(D\) 的相容性由 \(\beta(d)=F\rho(d)\) 得到。所以左作用良定义，且 \(Ve'\cong Re\otimes_A M\)。

令 \(GU\cong X\oplus Q\)，其中 \(Q\) 投射。用第 4 节的伴随与上面的维数公式，得
\[
          eVf'\cong X^*\oplus Q^*,\qquad
          \dim fVf'=\dim D+\dim\operatorname{Hom}_A(Q,X).
\]
将 \(f\) 送到 \(f'\) 得左模单射 \(Rf\to Vf'\)。在 \(f\) 处这是 \(D\hookrightarrow D'\)，在 \(e\) 处是 \(h\mapsto Fh\)，而 \(GF\) 含恒等函子为直和项。单射分裂后，余项同第 4 节为 \(Re\otimes_A Q^*\)。所以 \(V\) 两侧投射。

令 \(\widehat F=-\otimes_R V\)，右伴随为 \(\widehat G=\operatorname{Hom}_{R'}(V,-)\)。由 \(eV,Ve'\) 的公式及旧顶点集合的 Nakayama 稳定性，按第 4 节得到 \(\widehat F c_e\cong c_{e'}F,\ \widehat G c_{e'}\cong c_e G\)。在角外有
\[
           V/(ReR)V\cong R'/R'e'R'
\]
作为两个商代数间的双模成立，因为 \(X\otimes_A M=U\)，所以去掉 \(eV\) 及其生成的部分后，在 \(f'R'\) 上恰好模去 \(f'R'e'R'\)。若 \(Z e'=0\)，则 \((\widehat G Z)e=\operatorname{Hom}_{R'}(eV,Z)=0\)。故这两个函子限制到商模范畴后仍伴随，且正向是由商同构给出的等价。由此角外单模逐一匹配。

在中间延拓的像及商模范畴上，稳定单位与余单位均为同构。它们包括全部单模，故沿组成列即得互逆稳定等价。\(R'\) 无半单块，因为其全部单模在逆向函子下的稳定像均非零。取基本代数后应用第 2 节，便得 Morita 型稳定等价。特别是 8.2 用到的扩张在两边均可显式写出。
