# 未分次交换局部代数上的 Koszul 三重乘积

2026 年 12 月 15 日。接续[短关系和零化理想](稳定AR猜想-短关系和零化理想控制下的交换局部代数.md)、[综合复核 §§8–9](稳定AR猜想-短关系零化理想复核-综合.md)和[分次时的有限判据](稳定AR猜想-分次交换局部代数上由Koszul复形给出的有限判据.md)。以下不要求原代数分次，也不要求关联分次代数是 Gorenstein 代数。

## 1. 结论

令 \(A\) 为代数闭域 \(k\) 上非半单的有限维交换局部自入射代数，\(\mathfrak m=J(A)\)，\(U=\mathfrak m/\mathfrak m^2\)，\(r=\dim U\ge2\)。设存在 \(a\ge2\) 满足
\[
    \operatorname{Sym}^i U\xrightarrow{\sim}\mathfrak m^i/\mathfrak m^{i+1}
                    \quad(0\le i\le a),\qquad
                         \mathfrak m^{4a-1}=0.                         \tag{1}
\]
选 \(U\) 的基及其在 \(A\) 中的提升 \(x_i\)，记
\[
 K=A\otimes_k\bigwedge U,\quad \partial=\sum_i x_i\iota_i,\quad
 J=\mathfrak m^a,\quad L=\mathfrak m^{a+1},\quad
 T=(0:J),\quad C=J^2+T .
\]
在 \(K\) 中用子空间
\[
                    W=\{v\in JK:\partial v\in CK\}.
\]
在 \(A\) 上取对 socle 非零的线性泛函 \(\lambda\)，在 \(K\) 上以 \(\langle v,w\rangle\) 表示对 \(vw\) 取最高外幂系数后施以 \(\lambda\)。附加检验是
\[
             \boxed{\quad \langle vw,z\rangle=0
                                    \quad(v,w,z\in W).\quad}            \tag{2}
\]
这是在原代数上做的有限次线性代数和乘法。\(W\) 是 \(A\)-子模，所以 (2) 也等价于 \(W^3\) 的最高外幂分量为零。事实上该分量的系数构成理想，非零理想均含 socle。没有要求 \(W^3\) 的所有外幂分量都为零。

**命题。** 在 (1)、(2) 下，任何按包含关系极大的有限稳定正交砖族均为 \(\{\Omega^n k\}\)，且这些单项族均极大。任一有限的 weak simple-minded system 也恰为这样的单项族，包括只要求一个方向检测的定义。每个非投射稳定砖都有非零的一次自扩张。特别地，每个有限完整 SMS 恰有一项，任意与 \(A\) 普通稳定等价的有限维代数恰有一种非投射单模。自入射代数之间以 \(A\) 为一端的 Morita 型稳定等价，去掉半单块并基本化后，在稳定范畴上经共同合冲移位由普通 Morita 等价诱导。

\(r=1\) 时直接用截断多项式环的单列模。此后取 \(r\ge2\)。若 \(\mathfrak m^{3a}=0\)，则 (2) 自动成立，这给出综合复核 §9 的另一证明。若 \(\mathfrak m^{3a}\ne0\)，第 6 节给出在首个边界上使用最高次乘法的一种检验。

## 2. 对同一个 Koszul 复形使用两种同伦

令 \(S_A=\operatorname{soc} A\)，\(E=H(K)=k\oplus V\oplus k\sigma\)，其中 \(V\) 的外幂次数从 \(1\) 到 \(r-1\)，\(\sigma\) 是最高外幂上的 socle 类。对 \(K\) 的配对，\(\partial\) 的带号转置仍是 \(\partial\)，故同调上的配对完美。用 \(B=\operatorname{im}\partial,\ Z=\ker\partial\)。以下的线性截面都按外幂次数选取。

先记三个事实。

* \(T\subseteq L\)。令 \(I=(0:L)\)。任一非零一次方向 \(x\) 乘出 \(I/(I\cap J)\to T/(T\cap L)\)。它是单射，因为次数低于 \(a\) 的非零首项乘 \(x\) 的首项不可能为零。两商由 Frobenius 配对对偶，故映射可逆。若公共维数正，取两个独立方向 \(x,y\)，则 \(x+cy\) 的行列式是正次多项式，首项系数非零，必有根，矛盾。这里沿用了综合复核 §9.1 的论证。
* 每个正外幂次数的同调类可在 \(JK\) 中取代表。并且
\[
  B\cap JK\subseteq\partial(\mathfrak m^{a-1}K),\qquad
  B\cap LK\subseteq\partial(JK).                                       \tag{3}
\]
若 \(\partial v\) 在 \(\mathfrak m^jK\) 中，\(j\le a+1\)，在次数 \(c<j-1\) 的首项上只需看多项式环的 Koszul 微分。正外幂次数的圈可按此次数逐项减去边界，直至系数在 \(\mathfrak m^{j-1}\) 中。求边界的原像只涉及正外幂次数。对真正的圈可消去全部低于 \(a\) 的项。
* \(C\subseteq L\)，而且 \(C^2=0\)。前者用 \(T\subseteq L\)，后者用 \(J^4=JT=0\)。写 \(D=C^\perp=J\cap(0:J^2)\)，其中取的是 \(A\) 上的正交补。对 \(K\) 的正交补只须相应张量外代数。又有
\[
                 JC=J^3\subseteq (0:\mathfrak m^{a-1}),\qquad
                 JD\subseteq T .                                      \tag{4}
\]

两次都取圈提升 \(j\)、投影 \(p\)、同伦 \(h\) 使
\[
       pj=1,\quad \partial h+h\partial=1-jp,\quad
                       h^2=hj=ph=0,\quad p\partial=0 .
\]
保留 \(j(1)=1\)，\(j\sigma\) 取归一化最高外幂 socle 元，\(jV\subseteq JK\)。

**第一次。** 只要求
\[
             h_0(JK)\subseteq \mathfrak m^{a-1}K,\qquad
             h_0(LK)\subseteq JK,\qquad j_0p_0(\mathfrak m K)\subseteq JK. \tag{5}
\]
沿 \(L\subseteq J\subseteq\mathfrak m^{a-1}\subseteq\mathfrak m\) 这条旗标取 \(j_0,p_0\) 及 \(b_0:B\to\ker p_0\) 为边界原像截面。具体地，按各层的圈在同调中的像扩基后在对应层取提升。再取适应旗标的 \(Z\) 的补，令投影在该补上为零。沿各层的微分像扩基，逐层取原像，减去其 \(j_0p_0\) 分量，得到 \(b_0\)。在 \(B\) 上取 \(h_0=b_0\)，在 \(j_0E+b_0 B\) 上令 \(h_0=0\)。对旗标中的每一层 \(F\)，
\[
                  \partial h_0(F)=(1-j_0p_0-b_0\partial)(F)
                                         \subseteq B\cap F.
\]
由 (3) 即得 (5)。这里没有要求 \(j_0p_0\) 为正交投影。

**第二次。** 改用自对偶旗标，各层张量外代数
\[
 S_A\subseteq(0:\mathfrak m^{a-1})\subseteq T\subseteq C\subseteq D
                          \subseteq J\subseteq\mathfrak m^{a-1}\subseteq\mathfrak m .
\]
取 \(j\) 适应该旗标，\(jp\) 为到 \(jE\) 的正交投影。它保持每层。事实上每层 \(F\) 的圈在同调中的像，与 \(F^\perp\) 的圈的像互为正交补，这由
\((F\cap Z)^\perp=F^\perp+B\) 与 \(Z/B=E\) 得到。再如第一次取适应旗标的 \(b:B\to (jE)^\perp\)。

可使 \(b(B)\) 自正交。具体地，取适应各 \(\partial F\) 的 \(B\) 的一组齐次基 \(c_i\)，记 \(b_i=b(c_i)\)。在 \((jE)^\perp\) 中，\(B\) 等于自身的正交补，因而与 \(b(B)\) 完美配对。把每个 \(b_i\) 改为 \(b_i+q_i\)，\(q_i\in B\)，令 \(\langle q_i,b_j\rangle\) 在 \(i<j\) 时为 \(-\langle b_i,b_j\rangle\)，在 \(i>j\) 时为零。对角如须调整则取负自配对的一半。特征二时正外幂次数的元素平方为零，无须调整。由分次对称性新补自正交。若 \(b_i\in F\)，所给的配对在 \(b(\partial F^\perp)\) 上全零，且 \(q_i\) 已与 \(jE+B\) 正交。由于 \(F^\perp\subseteq jE+B+b(\partial F^\perp)\)，有 \(q_i\in F\)。所以修正仍适应旗标。

用修正后的 \(b\) 定义 \(h\)。它带号自伴随，在两个边界上用微分乘积公式即可，其他分量用正交性。由 (3)、\(C\subseteq L\) 及对偶性得
\[
 \begin{gathered}
     \partial h(CK)\subseteq CK,\qquad h(CK)\subseteq JK,\qquad
     h(JK)\subseteq\mathfrak m^{a-1}K,\\
     h(TK)\subseteq DK,\qquad h((0:\mathfrak m^{a-1})K)\subseteq TK,
                 \qquad p(TK)\subseteq k\sigma .                      \tag{6}
 \end{gathered}
\]
最后一式因 \(jV\subseteq JK\)，socle 与正外幂的配对依次数决定。特别 \(h(J^3K)\subseteq TK\)。没有在第二次选择中要求 \(h(LK)\subseteq JK\)。

\(W\) 在任意 \(\iota_i\) 下封闭，因为收缩与 \(\partial\) 反对易。由 (6) 有 \(h(CK)\subseteq W\)。由 \(j(V\oplus k\sigma)\subseteq W\) 及 (2)，对 \(v,w\in W\) 和任意收缩 \(\iota_F\) 有
\[
               h(v\,\iota_F w)\in W,\qquad
               p(v\,\iota_F w)\in k\sigma .                            \tag{7}
\]
这给出分次判据中需要的两个运算。以下证明在没有内分次时仍能消去微分中的收缩。

## 3. 把含收缩的项移入 \(J^2\)

取不在 \(k\) 的合冲轨道上的稳定砖 \(M\)，总取无投射项的代表。先假设对每个 \(N=\Omega^n M\) 一切
\[
                         N\longrightarrow k\longrightarrow N[1]
                                                                         \tag{8}
\]
的复合为零。最后再去掉这项假设。

取 \(M\) 的极小完全分辨率 \(P\)，下标按同调次数，微分 \(d\) 使下标减一。按[偶数压缩情形 §2](稳定AR猜想-偶数socle次数的压缩Gorenstein代数与稳定正交族.md)，可写
\[
  P=K\otimes_k Z_\bullet,\qquad d=\partial+u,\qquad
         [d,H_i+\eta_i]=x_i,\qquad H_i=L_{e_i},\qquad \eta_i\in\mathfrak m .
\]
\(Z_\bullet\) 是逐次有限维的分次向量空间，这里不沿用第 2 节的圈空间记号。\(L_c\) 表示外乘，\(e_i\) 对应 \(U\) 的基。算子属于某理想是指所有矩阵系数均在该理想内。所用前提是 (8)、稳定砖条件和没有二次关系。具体地，一次微分系数反对易且平方零，各个乘 \(x_i\) 的零伦在顶上的作用与一次系数满足外乘和收缩的关系。(8) 经稳定 Serre 对偶给出任一到自身二次合冲的映射在顶上为零，故各零伦在顶上也反对易且平方零。这样分解后 \(u\) 在 \(\mathfrak m^2\) 中。

沿用[综合复核 §§3.1–3.3](稳定AR猜想-短关系零化理想复核-综合.md)的带号展开
\[
                  L_c\iota_F\otimes f,\qquad \delta=[\partial,-].
\]
约定乘积表示右边先作用，所有交换子按总次数带号。算子上的 \(\delta,j,p,h\) 只作用于 \(c\)，第一种同伦也如此。和 \(H_i\) 作交换子相当于带号删去一次收缩 \(i\)，没有 \(i\) 时为零。固定 \(i\) 后，含 \(i\) 的不同 \(F\) 删除后仍不同。所用符号不依赖外乘次数。记
\[
               e=\deg_{\wedge} c-|F|,\qquad -r\le e\le r .
\]
算子复合时 \(e\) 相加，\(h,h_0\) 将它增加一。

先将 \(u\) 改到 \(J\)。若最低系数次数 \(2\le b<a\)，由 \(\delta u=-u^2\) 在 \(b+1\) 次得到多项式环 Koszul 圈。用系数次数 \(b-1\) 的换基项消掉它即可，因 \(b+1\le a\)。重复至 \(b=a\) 为止。此后每次换基皆用 \(1+q\)，\(q\) 在根基中，总次数零。共轭后
\[
  u'=(1+q)^{-1}(u+\delta q+u q),\qquad
  u'-u_0=(1+q)^{-1}(u q-q u_0),\qquad u_0=u+\delta q .                \tag{9}
\]
相应零伦随之共轭，顶上不变。

先用第 2 节的第一次选择。取 \(q=-h_0u\)，则
\(q\in\mathfrak m^{a-1}\)，\(u_0=j_0p_0u-h_0(u^2)\in J\)，\(h_0u_0=0\)。
从 (9) 得 \(u'-u_0\in\mathfrak m^{2a-1}\subseteq L\)，从而 \(h_0u'\in J\)。把 \(u'\) 仍记作 \(u\)，现在对每个实际零伦作调整
\[
 \eta_i'=\eta_i-[d,h_0\eta_i]
 =j_0p_0\eta_i-h_0[u,H_i]-h_0[u,\eta_i]-[u,h_0\eta_i].
\]
右边第一项在 \(J\)，第二项由 \(h_0u\in J\) 和删除公式也在 \(J\)，第三项用 \([u,\eta_i]\in L\) 及 (5)，第四项用 \(u\in J\)。调整仍给出零伦，因为 \([d,[d,-]]=0\)。故可取全部 \(\eta_i\in J\)。

于是
\[
                    [u,H_i]\equiv-\delta\eta_i\pmod{J^2}.
\]
按每个非空 \(F\) 选定一个 \(i\in F\)，看删除后的那个分量，得到 \(u\) 在该 \(F\) 上的外乘系数模 \(J^2\) 为一个边界，并有 \(J\) 中的原像。将这些原像按相应符号添回收缩 \(i\)，得到一个总次数零的 \(q\in J\)，使 \(u+\delta q\) 的全部含收缩项在 \(J^2\)。由 (9) 换基后仍然如此，且新零伦仍满足 \(\eta_i\in J\)。这里只按每个 \(F\) 选一次，不必除以 \(|F|\)。

## 4. 再把含收缩的项化为最高类

以下只用第二种同伦。把 \(u\) 分成纯外乘部分 \(v\) 和所有 \(F\ne\varnothing\) 的部分 \(w\)。维持的条件为
\[
                         u\in J,\qquad w\in C,\qquad \eta_i\in J.       \tag{10}
\]
上节末尾已满足它们。由 \(\delta u=-u^2\) 和
\(\delta\eta_i=-[u,H_i]-[u,\eta_i]\)，\(u,\eta_i\) 的每个外乘系数均在 \(W\) 中。把 (7) 用于矩阵乘法时，只需将左因子的收缩逐一移过右因子的外乘。由 \(p\delta=0\)，\(p[u,H_i]=-p[u,\eta_i]\) 只有最高类系数。删除公式遂给出
\[
                  pw\ \text{仅有}\ k\sigma\ \text{系数}.
\]
又因 \(v^2\) 纯外乘，\(\delta w\in JC=J^3\)。

取 \(q=-hw\in J\)，于是
\[
               u_0=v+jpw+h\delta w,\qquad h\delta w\in T.             \tag{11}
\]
按 (9) 换基，仍满足 (10)。这里 \(jpw\) 在 socle 内，(9) 的误差在 \(J^2\)。需要注意换基也可能产生新的纯外乘项，每次按新的 \(u\) 重新分开。

先模 \(T\) 比较。因 \(J^3\subseteq T\)，有
\[
                u'\equiv v+v q-qv\pmod{T}.                            \tag{12}
\]
对 \(w\) 中系数在 \(T\) 内的项，其 \(q\) 在 \(D\) 中，由 \(JD\subseteq T\) 知它们对右边没有贡献。其他含收缩项须先施 \(h\) 增加一次 \(e\)，再同纯外乘项复合，后者的 \(e\ge0\)。所以模 \(T\) 的非零含收缩项的最小 \(e\) 严格增加。有限步后 \(w\in T\)。

现在 \(\delta w=0\)，\(q\in D\)，且 \(v q-qv\in T\)。由 \(JT=0\) 代入 (9)、(11) 得确切等式
\[
                       u'=v+jpw+v q-qv .
\]
因此可一直保持 \(w\in T\)。模去 \(j(k\sigma)\) 后，非零含收缩项的最小 \(e\) 再次严格增加，因为 \(hj=0\)。有限步后
\[
                        u=v+u_*,\qquad v\ \text{纯外乘},
                 \qquad u_*\ \text{全部系数在}\ j(k\sigma).             \tag{13}
\]

最后在纯外乘部分上反复取 \(q=-hv\in\mathfrak m^{a-1}\)。\(q\) 纯外乘且 \(e\ge1\)，与 \(u_*\) 的两个乘积均零。因 \(u\in J\) 且 \(h(J^2K)\subseteq JK\)，(9) 中 \(u_0=jpu-h(u^2)\in J\)，又 \(hu_0=0\)。故 (13) 保持，而下一次 \(hv'\) 中的非零项的最小 \(e\) 比原 \(hv\) 严格增加。得到
\[
           hu=0,\qquad u=j\alpha+u_*+b,\qquad b=-h(u^2),              \tag{14}
\]
其中 \(\alpha\) 是 \(pu\) 的 \(V\) 部分，纯外乘。这时把纯外乘的最高类也归入 \(u_*\)。\(b\) 纯外乘，系数在 \(\operatorname{im}h\cap W\)。此处已无须再将 \(\eta_i\) 保持在 \(J\)，因为对 \(u\) 的结论已经取得。

## 5. 同调及形变

从 (14) 起可以沿用分次判据 §§4–5。为说明没有再用内分次，列出所需的比较。对 \(P\) 上的 \(R=u\) 和映射复形上的 \(R=[u,-]\)，\(hR\) 都是幂零的。事实上第一次作用后系数已在 \(\mathfrak m^{a-1}\) 中，以后 \(u_*\) 均无作用，其余项每次至少增加一次 \(e\)，在 \(P\) 上用外幂次数代替 \(e\)。因此
\[
       \widetilde j=(1+hR)^{-1}j,\quad
       \widetilde h=(1+hR)^{-1}h,\quad
       d_E=pR\widetilde j
\]
都是有限和，给出同调同构及修正后的同伦，见综合复核 §4.1。

在 \(E\otimes Z_\bullet\) 上，从 \(1\) 到 \(V\) 只有 \(\alpha\)。从 \(V\) 出发，由 (7) 只到 \(k\sigma\)，该分量仅余 \(\alpha\) 与 \(V\) 的乘积配对。事实上 \(b\) 和提升中的所有高阶修正都在 \(\operatorname{im}h\) 中，既与 \(j(E)\) 正交又互相正交。最高外幂的投影由乘积配对精确给出。\(u_*\) 消去所有根基系数，末项是圈。若从 \(1\otimes Z_n\) 到中间项有非零核，由 \(hu=0\) 及 \(h(u^2)\) 的纯外乘形式可直接看出微分将相应顶元送到 socle。具体地，取 \(z\) 在该核中，\(y=u(1\otimes z)\) 满足 \(y=u_*(1\otimes z)-h(uy)\)，由 \(h u\) 作为复合算子在 \(P\) 上的幂零性及 \(u\) 消去 socle，得 \(y=u_*(1\otimes z)\)。这会使某次合冲有简单直和项，矛盾。由 \(P\) 正合，写 \(d_0=r+2\) 即得
\[
     0\to Z_n\longrightarrow\bigoplus_{p=1}^{r-1} V_p\otimes Z_{n-p-1}
                    \longrightarrow Z_{n-d_0}\to0 .                  \tag{15}
\]

在映射复形上用 \(X,Y,W'\) 分别表示外乘系数在 \(k,V,k\sigma\) 的部分。消元后只有
\[
            X^s\longrightarrow Y^{s+1}\longrightarrow (W')^{s+2},
                          \qquad X^s\longrightarrow(W')^{s+1}.
\]
第一条三项复形按收缩数至多 \(l\) 滤过。由 (7) 及外乘形式，中项到末项不增加收缩，保持收缩数的部分只有 \(\alpha\) 的分次交换子，理由同 (15)。首项到中项中，不减收缩的纯外乘部分在第一次修正时由 \(hu=0\) 消失。若 \(u_*\) 在第一步出现，系数在 socle 中，施 \(h\) 后在 \(T\) 内，随后被 \(J\) 消去。若在更晚出现则已无作用。故保持收缩数的部分也是 \(\alpha\) 的分次交换子。由 (15)，各收缩数的相邻商均可使用[偶数压缩情形 §§4–5](稳定AR猜想-偶数socle次数的压缩Gorenstein代数与稳定正交族.md)的有限段计算，特别是每个收缩数初段的末箭均满。因修正项全在根基，首项同调计算稳定自映射在全部顶上作用的像，中项同调计算其核。

若稳定自扩张在全部顶上作用为零，可在 \(\widetilde j(Y)\) 中取圈代表，所有系数都在 \(W\) 中。任何这些系数的矩阵的两两乘积之和若是圈，就有全部系数仍在 \(W\) 中的原像。这是因为先以 \(\widetilde h\) 取原像时 (7) 保证系数条件，余下的投影仅有最高类，按末箭满性用 \(\widetilde j(Y)\) 补齐，详见分次判据 §5。

现在反设顶上作用为零的一次自扩张空间也为零。记 \(x_n=\dim Z_n,\ h_p=\dim V_p\)。由 (15)，\(x\) 是非零双向非负递推列。令
\[
 D(t)=1-\sum_p h_p t^{p+1}+t^{d_0},\qquad
 p_x(t)=D(t)\sum_{n\ge0}x_nt^n,\qquad (Sx)_n=x_{n+1}.
\]
用 \(L(x,y)=\sum_{n=0}^{d_0-1}x_n[t^n]p_y(t)\)，令 \(A_m=L(x,S^m x)\)。有限段计算及稳定砖条件给出
\[
 \sum_{q=0}^l\binom rq A_{q+1}\le0,\qquad
 \sum_{q=0}^l\binom rq A_q\le1\qquad(0\le l\le r),
\]
两式在 \(l=r\) 时取等号。第一式用到负一次自映射在各顶上为零，这由稳定 Serre 配对及 \(N\to k\to N\) 为零得到。第二式的等号用到当前反设。按[偶数压缩复核 §§1–2](稳定AR猜想-偶数压缩情形的复核-综合.md)的分部求和与反向数列论证，这些式子不相容。准确地说，\(A_0=1,\ A_1=\cdots=A_{r+1}=0\)，遂在 \(D\) 的最小正根 \(\rho\) 处有 \(p_x(\rho)p_x(\rho^{-1})=1\)。但 \(y_n=x_{-1-n}\) 也非负，且 \(p_x(t)=-t^{d_0-1}p_y(1/t)\)，故该乘积非正。

所以在 (8) 下必有一个非零的一次自扩张，代表及其逐阶延拓均可取在 \(W\subseteq\mathfrak m K\) 中。用综合复核 §8.2 的递归式 (E) 得形式变形。若 (8) 失败，直接用该节的线性变形。这两种情形都可由该文 §8.1 从任一含 \(M\) 的有限稳定正交族构造新的双向正交稳定砖。由此证明极大族和检测断言，也排除了轨道外非投射刚性稳定砖。\(k\) 及其合冲本来就有非零一次自扩张。完整 SMS、普通稳定等价的计数和 Morita 型的加强分别用[短关系记录 §7](稳定AR猜想-短关系和零化理想控制下的交换局部代数.md)及[偶数压缩复核 §2.3](稳定AR猜想-偶数压缩情形的复核-综合.md)。

## 6. 当 socle 次数为 \(3a\)

此时可仅用最高次乘法给出充分条件。记 \(P=\operatorname{Sym}U\)，\(F\) 为 \(\lambda\) 在 \(P_{3a}\) 上的限制，在其余次数上延为零。以 \(Q\) 表示 \(P\) 模去配对 \(F(fg)\) 的根。\(Q\) 是 \(\operatorname{gr}_{\mathfrak m} A\) 的一个分次商，因为在 \(A\) 的更高次幂理想中的元素与互补次数相乘为零。用全部 \(r\) 个生成元取 \(K_Q=Q\otimes\bigwedge U\)，允许某些生成元在 \(Q\) 中为零。

**充分条件。** 在 \(H(K_Q)\) 中，任意三个系数次数为 \(a\) 的齐次类的乘积均为零，则 (2) 成立。

事实上 \(w\in W\) 的 \(a\) 次首部分投到 \(K_Q\) 后是圈。它的微分在 \(a+1\) 次只能来自 \(T\)，因为 \(2a>a+1\)。\(T\) 消去 \(\mathfrak m^{2a-1}\)，故这个微分在 \(Q\) 中为零。三个 \(W\) 元素的乘积只需看各自的 \(a\) 次部分。最高外幂上的边界为零，且 \(Q_{3a}=\mathfrak m^{3a}\) 经乘法配对同构，故充分条件给出 (2)。

**新范围内的一族例子。** 对任意 \(r\ge2,\ a\ge2\)，令 \(N=\dim P_a\)。取 \(U^*\) 上非零点 \(\xi_1,\ldots,\xi_N\)，使在 \(P_a\) 上的取值泛函为一组基。可先固定任一非零 \(\xi_1\)，再扩基，因为域无限且多项式若在所有点为零则为零。它们在 \(P_{2a-1}\) 上的取值泛函仍然独立，只要将 \(P_a\) 乘一个在所有这些点上均非零的一次式的 \(a-1\) 次幂即可。

在 \(P/(U)^{3a+1}\) 上取线性泛函
\[
       \lambda(f)=f_{3a}(\xi_1)+\sum_{i=1}^{N} f_{3a-1}(\xi_i),
\]
其中 \(f_j\) 表示 \(j\) 次部分。商掉 \(\lambda(fg)\) 的根得到交换局部自入射代数 \(A\)，socle 次数为 \(3a\)。若根中有从次数 \(a\) 开始的元，记首项为 \(u\)。依次与次数 \(2a\)、\(2a-1\) 的元相乘取泛函，得
\[
 u(\xi_1)=0,\qquad
 \sum_i u(\xi_i)\operatorname{ev}_{\xi_i}|_{P_{2a-1}}
                         \in k\operatorname{ev}_{\xi_1}|_{P_{2a-1}} .
\]
由独立性 \(u=0\)，矛盾。更低次首项乘适当的单项式即可排除，故 (1) 成立。

换基后 \(Q=k[x]/(x^{3a+1})\)，其余 \(r-1\) 个一次生成元作用为零。一个变量的 Koszul 同调仅在系数次数 \(0,3a\) 出现，再张量其余生成元的外代数后仍然如此。上面的充分条件成立。这里 \(\operatorname{gr}_{\mathfrak m} A\) 不可能是 Gorenstein 代数，因为一次对 \(3a-1\) 次的乘法秩为一，而一次空间维数为 \(r\)。这些例子在任意特征均可用。

相反，\(k[x,y,z]/(x^{a+1},y^{a+1},z^{a+1})\) 同样有 socle 次数 \(3a\)，但三个圈 \(x^a e_1,y^a e_2,z^a e_3\) 的乘积非零，故 (2) 确实需要检验。这里只说明判据的限制。
