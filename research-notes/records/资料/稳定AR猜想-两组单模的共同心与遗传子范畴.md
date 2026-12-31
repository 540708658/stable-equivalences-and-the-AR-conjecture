# 两组单模的共同心与两个遗传子范畴

2026 年 12 月 12 日。取代数闭域 \(k\)，无半单块的基本有限维自入射代数 \(A\)，用右模。记 \(\mathcal C=\underline{\mathrm{mod}}\,A\)，稳定移位为 \([1]=\Omega^{-1}\)。记 \(S_i\ (1\le i\le a)\) 为通常的单模，取另一完整 SMS 的无投射项代表 \(U_j\ (1\le j\le b)\)。即使两个集合相交，也保留两份标号。

这里给出一个同时容纳两组标号的有限长度阿贝尔范畴。在这个范畴内，两侧的模范畴各有一个右正交子范畴，后者都是遗传的，其中的单模数分别为 \(b,a\)。这给出数目的另一个比较问题。下述构造本身没有证明这两个遗传范畴有同样多的单模。

## 1. 共同的心与正次数的比较

把 \(S_i,U_j\) 的投射分辨率放在一起，用《稳定AR猜想-自入射代数的零根基余中心归约》§1 的正次 dg 子代数。明确地，若 \(D\) 是这些分辨率之和的 dg 自同态代数，则 \(D_+\) 在负次为零，零次为所有单项投影张成的半单代数，一次为 \(dD^0\) 在 \(D^1\) 中的一个双模补空间（双模指对上述半单代数），更高次等于 \(D\)。特别地，两组之间的零次态射在两个方向都截去。只保留一个方向会改变零次代数，此时不能再由半单性保证补空间的存在。

在 \(\mathcal D=\operatorname{per} D_+\) 中取由相应可表对象给出的有界心 \(\mathcal H\)，见 [Rickard–Rouquier, Propositions 3.4–3.5](https://www.math.ucla.edu/~rouquier/papers/stable.pdf)。仍用 \(S_i\) 表示第一组简单对象，第二组记为 \(T_j\)。评价后再投到稳定范畴得到三角函子
\[
              \pi:\mathcal D\longrightarrow\mathcal C,\qquad
              \pi S_i=S_i,\quad\pi T_j=U_j .
\]
在两组对象各自的扩张闭包上，前篇的论证分别给出 \(\mathrm{mod}\,A\) 和 \(\mathrm{mod}\,B\)，其中 \(B\) 也是无半单块的基本自入射代数。在第一组上，评价到 \(D^b(\mathrm{mod}\,A)\) 在简单对象之间的全部次数都给出同构。第二组上只需使用前篇构造给出的 \(B\)，不要求它等于某个预先指定的实现。两个模范畴都是 \(\mathcal H\) 的 Serre 子范畴，分别记为 \(\mathcal A,\mathcal B\)。记 \(\mathcal D_A,\mathcal D_B\) 为各自三角生成的全子范畴。两边的稳定范畴通过 \(\pi\) 分别等价于 \(\mathcal C\)。

对 \(L,M\in\mathcal H\)，写 \(H^n(L,M)=\mathcal D(L,M[n])\)。则
\[
    H^n(L,M)\longrightarrow \mathcal C(\pi L,\pi M[n])                 \tag{1}
\]
在 \(n=1\) 满，在 \(n\ge2\) 为同构。对简单对象直接由构造成立。在一个变量取短正合列，对长度归纳，长正合列在一次满性处只需较短对象的一次满性和二次单性，二次单性只需一次满性及二次单性。更高次数同理。对另一变量重复即可。若两对象同在 \(\mathcal A\) 或同在 \(\mathcal B\)，则一次也是同构，因为这时零次满。在不同两组之间，零次则为零。

在 \(\mathcal A\) 内，\(H^n\) 等于通常的 \(\operatorname{Ext}^n_A\)，在 \(\mathcal B\) 内同理。对 \(n\ge2\)，也可直接沿心中相应的投射分辨率作维数移动，因投射对象的稳定像为零。以下只在这些子范畴内默认这种高次比较。整个心上的 \(H^1\) 是心中的一次扩张。

## 2. 交叉的一次扩张

令 \(P=A_A\in\mathcal A\)。对 \(Y\in\mathcal B\) 置 \(E Y=H^1(P,Y)\)，通过第一变量上的预合成视为右 \(A\)-模。对 \(X\in\mathcal A\) 有自然同构
\[
                 H^1(X,Y)\cong\operatorname{Hom}_A(X,E Y).              \tag{2}
\]
事实上 \(H^0(X,Y)=0\)，故左边在 \(X\) 上逆变左正合。在投射模上已有同构，再用投射呈示即可。由于 \(H^0(P,Y)=H^2(P,Y)=0\)，\(E\) 是正合函子。互换两边得到正合函子 \(H:\mathcal A\to\mathcal B\)，使
\[
                 H^1(Y,X)\cong\operatorname{Hom}_B(Y,H X).
\]
函子 \(E,H\) 的选取只涉及预合成与投射生成元。

在 (2) 中用 \(1_{E Y}\) 取扩张
\[
             0\longrightarrow Y\longrightarrow Z_Y
                         \longrightarrow E Y\longrightarrow0 .        \tag{3}
\]
则对任意 \(X\in\mathcal A\) 有
\[
                         H^n(X,Z_Y)=0\quad(n\in\mathbb Z),\qquad
                         \pi Z_Y=0 .                                   \tag{4}
\]
先说明最后一式，避免只从投射对象的正交性推出全部正交。由 (2)，连接映射 \(\operatorname{Hom}_A(X,E Y)\to H^1(X,Y)\) 是同构。这先给 \(H^0(X,Z_Y)=0\)，还给出单射 \(H^1(X,Z_Y)\hookrightarrow H^1(X,E Y)\)。特别地 \(H^1(P,Z_Y)=0\)，且 \(H^1(-,Z_Y)\) 在 \(\mathcal A\) 上逆变左正合，因 \(H^0(-,Z_Y)=0\)。所以 \(H^1(X,Z_Y)=0\) 对一切 \(X\) 成立。由 (1) 的满性及 \(\mathcal A\) 在稳定范畴中的稠密性，得 \(\pi Z_Y=0\)，进而由 (1) 得 (4) 的其余次数。

由 (3)，\(\pi(E Y)\cong(\pi Y)[1]\) 自然成立。从 (4) 和 (3) 的长正合列看，\(Y\to Z_Y\) 是从 \(Y\) 到 \(\mathcal D_A^\perp\) 的通用态射，故 \(Z_Y\) 对 \(Y\) 函子化。由于 \(E\) 正合，(3) 的自然性说明 \(Y\mapsto Z_Y\) 也正合。在 \(\mathcal A\) 处同样有 \(0\to X\to Z'_X\to H X\to0\)，且 \(\pi(H X)\cong(\pi X)[1]\)。因此 \(E,H\) 都保投射。

对简单对象没有多余投射项。确实，(2) 给
\[
          \dim\operatorname{Hom}_A(S_i,E T_j)
                  =\dim\operatorname{Ext}^1_A(S_i,U_j)
                  =\dim\underline{\operatorname{Hom}}_A(S_i,E T_j).
\]
有非零投射直和项便与某个 \(i\) 上的等式矛盾。所以 \(E T_j\cong\Omega_A^{-1}U_j\)，另一方向对 \(H S_i\) 同理。这里取极小余合冲。

## 3. 两个遗传子范畴

记 \(\mathcal W_B=\mathcal D_A^\perp\cap\mathcal H\)。它恰为 \(Z_{T_j}\ (1\le j\le b)\) 在心中的扩张闭包，是遗传阿贝尔范畴，有 \(b\) 个互不同构的简单对象。而且
\[
         \operatorname{Hom}_{\mathcal H}(Z_Y,Z_W)
                  \cong \operatorname{Hom}_B(Y,W)                    \tag{5}
\]
自然成立。这里的 \(W\) 是 \(\mathcal B\) 的任意对象。

由 (3)、(4)，先将 (5) 左边的源换为 \(Y\)。再用 \(\operatorname{Hom}_{\mathcal H}(Y,E W)=0\)，即得 (5)。故 \(Z_{T_j}\) 组成普通正交砖族。若 \(0\ne L\in\mathcal W_B\)，其简单子对象只能形如 \(T_j\)。由通用性，嵌入 \(T_j\to L\) 延拓为 \(Z_{T_j}\to L\)。其核与 \(T_j\) 不交，故嵌入 \(E T_j\)，属于 \(\mathcal A\)。由 (4) 这个核为零。余核仍在 \(\mathcal W_B\)，对长度归纳即得滤过。

为说明满子范畴是阿贝尔的，注意从 \(Z_{T_j}\) 到任何滤过对象的非零映射均为单射，余核仍有滤过。只须沿靶的滤过归纳，用简单标号之间的正交性与非零自映射可逆。对一般映射，先限制到源的第一个滤层。若限制为零就去掉该层，若限制非零则两端同时除去该层及其像。由核余核正合列及归纳，核、像和余核均在子范畴内。这也说明上述标号恰为全部简单对象。

由 (4)，\(\mathcal W_B\) 上的 \(H^2\) 全部为零。因这个子范畴对扩张封闭，两个一次扩张的拼接在其中也为零。具体说，若中间对象为 \(L\)，第二列为 \(0\to L\to M\to N\to0\)，则 \(H^1(M,W')\to H^1(L,W')\) 满射，其中 \(W'\) 为第一列的子对象。提升所得扩张的中项仍在 \(\mathcal W_B\)，故拼接的二次 Yoneda 类为零。由此得遗传性。互换两边有相应的 \(\mathcal W_A\) 及其 \(a\) 个简单对象。

实际上 \(\mathcal D\) 由 \(\mathcal D_A\) 和 \(\mathcal W_B\) 三角生成，因为 (3) 包含了所有的第二组简单对象。由 (4)，它们给出半正交分解。具体地，形如 \(K\to L\to W\to K[1]\) 的三角的中项组成三角子范畴，其中 \(K\in\mathcal D_A\)，\(W\in\operatorname{thick}(\mathcal W_B)\)。这是由正交性将中项的态射延拓到两个三角，再取锥得到的。两块都包含于这类中项中，故得到整个 \(\mathcal D\)，并有 \(\mathcal D_A^\perp=\operatorname{thick}(\mathcal W_B)\)。另一端同理。这里不要求 \(B\)-模都在 \(\mathcal W_B\) 中由 (5) 的函子实现为全部对象。

## 4. 新增的一次扩张及矩阵等式

由 (3)、(4) 还有短正合列
\[
 0\longrightarrow \operatorname{Ext}^1_B(Y,W)
  \longrightarrow \operatorname{Ext}^1_{\mathcal W_B}(Z_Y,Z_W)
  \longrightarrow \mathcal P_B(Y,H E W)
  \longrightarrow0 .                                                  \tag{6}
\]
确实，把 \(H^1(Z_Y,Z_W)\) 换为 \(H^1(Y,Z_W)\)，再对 \(Z_W\) 用 (3)。其前一项是 \(H^1(Y,W)\)，再前一项为零。其后一项是 \(H^1(Y,E W)=\operatorname{Hom}_B(Y,H E W)\)，再后一项为 \(H^2(Y,W)\)。连接映射到最后一项的核恰为经投射模分解的映射空间。因为由 (3) 及交换两侧后的通用扩张，施加 \(\pi\) 后这个映射是在 \(\mathcal B\) 上作稳定化，再合成两次连接同构 \(\pi H E W\cong (\pi W)[2]\)，而 (1) 在二次是同构。第一支单射即正合函子 \(Z\) 在一次扩张上的作用，这由 (3) 的自然性及沿 \(Y\to Z_Y\) 的拉回看出。

以 \(E,H\) 同时表示这两个正合函子的组成矩阵，列向量记组成重数。约定
\[
      C^B_{ij}=\dim f_iB f_j,\qquad
      \Gamma^B_{ij}=\dim\operatorname{Ext}^1_{\mathcal W_B}(Z_{T_i},Z_{T_j})
\]
并在 \(A\) 侧同样定义 \(C^A,\Gamma^A\)。这样 \(C^B\) 第 \(j\) 列是 \(T_j\) 的内射包络的组成向量。则
\[
        H E= I_b+C^B(\Gamma^B-I_b),\qquad
        E H= I_a+C^A(\Gamma^A-I_a).                                    \tag{7}
\]
事实上 \(H E T_j\) 的非投射部分为 \(\Omega_B^{-2}T_j\)，由 (6) 知其内射直和项中 \(I(T_i)\) 的重数为 \(\Gamma^B_{ij}-\dim\operatorname{Ext}^1_B(T_i,T_j)\)。同时 \(\Omega_B^{-1}T_j\) 的 socle 中 \(T_i\) 的重数是 \(\dim\operatorname{Ext}^1_B(T_i,T_j)\)。展开两次极小余合冲即得第一式。第二式同理。

例如若 \(\det(I_b+C^B(\Gamma^B-I_b))\ne0\)，则 \(b\le a\)。更一般地，
\[
         b-a=\dim\ker (H E)^N-\dim\ker (E H)^N
                    \qquad(N\ge\max(a,b)),                            \tag{8}
\]
核在有理数域上计算，因为两乘积的非零广义特征空间逐一同构。若能证明 (7) 右边两个矩阵的零广义特征空间等维，即可得计数。无论哪一边，\(\Gamma\) 都不能直接用原代数的箭数矩阵代替。(6) 中多出的项即使在原来两组标号完全相同的时候也可能非零。

取 \(A=k[x]/x^3\)，两组都用它的普通单模。这时 \(B\) 可取 \(A\)，因为单独限制到任意一份都用同一个单模的投射分辨率，评价给出同构。两向的 \(E,H\) 均为一阶矩阵 \((2)\)，\(C^A=C^B=(3)\)。所以 \(\Gamma^A=\Gamma^B=(2)\)，原来各有一个环箭，两个遗传子范畴则各有两个。
