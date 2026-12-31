# 短关系和零化理想控制下的交换局部代数

2026 年 12 月 15 日。研究证明，接续[偶数 socle 次数的压缩情形](稳定AR猜想-偶数socle次数的压缩Gorenstein代数与稳定正交族.md)及[“综合”的加强证明 §§1–2](稳定AR猜想-偶数压缩情形的复核-综合.md)。下面用 Koszul 复形上的一次线性消元代替前篇的单一中间次数，目标是同时处理奇数 socle 次数和非分次代数。全文只用一个标记的完全分辨率。

## 1. 范围和结论

令 \(A\) 为代数闭域 \(k\) 上交换局部自入射有限维代数，\(\mathfrak m=J(A)\)，\(U=\mathfrak m/\mathfrak m^2\)，\(r=\dim_k U\ge1\)，\(S_A=\operatorname{soc}A\)。假设存在整数 \(a\ge2,\ t\in\{a,a+1\}\) 满足
\[
 \begin{gathered}
  \operatorname{Sym}^q U\xrightarrow{\sim}\mathfrak m^q/\mathfrak m^{q+1}
                                               \qquad(0\le q\le a),\\
        (0:\mathfrak m^t)\subseteq\mathfrak m^{a+1},
                 \qquad \mathfrak m^{2a+t-1}=0.                       \tag{1}
 \end{gathered}
\]
那么每个完整 SMS 都是 \(\{\Omega^n k\}\)，其中 \(n\in\mathbb Z\)。此外，**在这些假设下没有非投射的刚性稳定砖**。刚性指 \(\operatorname{Ext}^1_A(M,M)=0\)，稳定砖取无投射项代表。

特别地，若 socle 次数为 \(g\ge4\)，且
\[
       \dim\mathfrak m^q/\mathfrak m^{q+1}
             =\binom{r-1+\min(q,g-q)}{r-1}\quad(0\le q\le g),
                                                                         \tag{2}
\]
则结论成立。取 \(a=\lfloor g/2\rfloor\)，\(g=2a\) 时取 \(t=a\)，\(g=2a+1\) 时取 \(t=a+1\)。Hilbert 函数对称给出 \((0:\mathfrak m^t)=\mathfrak m^{g+1-t}\)，故 (1) 成立。一般若关联分次为 Gorenstein，且前 \(a\) 次无额外关系，则 \(2a\le g\le3a-1\) 都在 (1) 的范围内。这里没有假设 \(A\) 同构于其关联分次。

以下写
\[
 J=\mathfrak m^a,\qquad T=(0:J),\qquad I=(0:\mathfrak m^t).
\]
由 (1) 有
\[
 \begin{gathered}
  J^2\subseteq\mathfrak m I,\qquad
  S_A\subseteq J^2\subseteq T\subseteq I\subseteq\mathfrak m^{a+1}
     \subseteq J,\\
  J^3=0,\quad JI\subseteq S_A,\quad I^2=0,\quad
                       \mathfrak m^{a-1}T\subseteq S_A .               \tag{3}
 \end{gathered}
\]
确实 \(\mathfrak m^{2a-1}\subseteq I\)，且 \(J^2\ne0\)，否则 \(J\subseteq T\subseteq\mathfrak m^{a+1}\)，与 (1) 矛盾。局部自入射性使每个非零理想含 \(S_A\)。

## 2. 在 Koszul 复形中选取提升和原像

令 \(K=K_A=A\otimes_k\bigwedge U\)，微分 \(\partial=\sum x_i\iota_i\)，其中 \(x_i\) 为一组一次生成元，\(\iota_i\) 为收缩。其同调有外幂分次
\[
               E=k\oplus V\oplus k\sigma,\quad
               V=\bigoplus_{p=1}^{r-1}V_p,\quad V_p=H_p(K).
\]
用 Frobenius 泛函和最高次外幂的系数给出 \(K\) 上的完美配对，规定 \(\sigma\) 的该系数为一。因 \(\partial\) 为导子，同调上乘法 \(V_p\otimes V_{r-p}\to k\sigma\) 完美。

一切正外幂次数的类均可在 \(JK\) 中取代表。若圈的最低系数次数 \(j<a\)，其首项是多项式环 Koszul 复形中的圈，由 (1) 可按该环上的正合性消去。零次系数的正外幂圈已为零。逐次消去即得。由 \(J^3=0\) 及完美配对，\(VV\subseteq k\sigma\)，因为与任何中间项的再乘积都为零。

以下构造线性映射 \(j:E\to K,\ p:K\to E,\ h:K\to K[+1]\)，最后一个映射指提高外幂次数一。它们满足
\[
 \begin{gathered}
 \partial j=p\partial=0,\qquad pj=1,\qquad
       \partial h+h\partial=1-jp,\qquad h^2=hj=ph=0,\\
 j(1)=1,\quad j(V)\subseteq JK,\quad j(\sigma)\in S_A K,\\
 h(JK)\subseteq\mathfrak m^{a-1}K,\qquad
 h(\mathfrak m^{a+1}K)\subseteq JK,\qquad
 h(J^2K)\subseteq IK,\qquad h(S_AK)\subseteq TK,\\
 p(\mathfrak m K)\subseteq V\oplus k\sigma,\qquad p(TK)\subseteq k\sigma .
                                                                        \tag{4}
 \end{gathered}
\]
另有
\[
                     h(J^2K)\ \perp\ j(V).                            \tag{5}
\]
这里 \(j\) 只要求是圈提升，不要求保持乘法。

当 \(t=a+1\) 时，记
\[
   W=\operatorname{im}(H(IK)\to E),\qquad
   W_0=\ker(E\to H(K/\mathfrak m^tK)).
\]
子复形 \(IK\) 与 \(K/\mathfrak m^t K\) 在互补次数完美对偶，故 \(W=W_0^\perp\)。又因 \(I\subseteq\mathfrak m^t\)，\(W\subseteq W_0\)。对 \(W\) 取 \(IK\) 中的圈提升，对 \(W_0\) 补充 \(\mathfrak m^t K\) 中的圈提升，再对其余中间项取 \(JK\) 中的圈提升。这些选择可按外幂次数作，\(1,\sigma\) 如 (4)。定义 \(p\) 由与 \(j(E)\) 的配对给出，使 \(jp\) 为到 \(j(E)\) 的正交投影。这样 \(p\) 在圈上就是取类。特别 \(jp\) 保持 \(IK\)，因 \(IK\) 与 \(j(W_0)\) 正交。它也保持 \(\mathfrak m^t K\)，因该空间与 \(j(W)\) 正交。同理或由 (3) 得 \(p(TK)\subseteq k\sigma\)，且 \(jp\) 保持 \(J^2K,TK,S_AK\) 和 \(\mathfrak m^q K\ (q\le a)\)。

当 \(t=a\) 时，\(I=T\)。此时不要求 \(jp\) 为正交投影。按下一段的子空间链给圈的同调类取适应这条链的代表，即逐个扩充各层圈在 \(E\) 中的像的基，逐层取提升。在圈上 \(p\) 是取类，在圈的适应该链的一个补空间上令 \(p=0\)。这样 \(jp\) 保持该链的每一层。因 \(TK\) 中的圈与全部中间项正交且没有单位项，它们的类只在 \(k\sigma\) 中。两种情况下 \(p(\mathfrak m K)\) 均无单位分量，外幂零次上的 \(p\) 就是剩余域映射。

在 \(\ker p\) 中给边界空间 \(B=\operatorname{im}\partial\) 取一个 \(\partial\) 的截面 \(b:B\to\ker p\)。要求对下面依次嵌套的每个空间 \(F\)，有 \(b(\partial F)\subseteq F\)
\[
    S_A K\subseteq J^2K\subseteq TK\subseteq IK
        \subseteq\mathfrak m^{a+1}K\subseteq JK\subseteq\mathfrak m^{a-1}K\subseteq K .
\]
逐次扩充各 \(\partial F\) 的基，在 \(F\) 中选原像，减去 \(jp\) 的值即可。按 \(K=j(E)\oplus B\oplus b(B)\) 定义 \(h|_B=b\)，其余两项上为零。第一行公式随即成立。

对 \(v\) 在该链中任一层 \(F\)，都有 \(hv=b(v-jpv-b\partial v)\)，括号内为 \(B\cap F\) 中的元。对 \(q=a,a+1\)，若 \(\partial u\in\mathfrak m^q K\)，则可将原像 \(u\) 取在 \(\mathfrak m^{q-1}K\)。将低于 \(q-1\) 的首项按前面的多项式环论证消去即可。这给出前两个 \(h\) 估计。

最后，\(B\cap J^2K\subseteq\partial(IK)\)。事实上 \(J^2\subseteq\mathfrak m I\)。在互补外幂次数配对下，\(H(IK)\) 对偶于 \(H(K/\mathfrak m^t K)\)。后者除单位外，均可取系数在 \(\mathfrak m^{t-1}\) 的代表，因为 \(A/\mathfrak m^t\) 是截断多项式环。故 \(B\cap J^2K\) 中的元与这些代表的配对为零，与单位的配对也为零，因它在 \(K\) 中已经是边界。同理，用 \(S_A\subseteq\mathfrak m T\) 及 \(A/J\) 得到 \(B\cap S_AK\subseteq\partial(TK)\)。这里 \(S_A\subseteq\mathfrak m T\) 由 \(T\cong D_k(A/J)\) 及 \(a\ge2\) 得到。至此证明 (4)。当 \(t=a+1\) 时，(5) 用 \(ph=0\) 及正交投影。当 \(t=a\) 时，\(h(J^2K)\subseteq TK\)，直接用 \(TJ=0\)。

## 3. 完全分辨率上的换基

反设 \(M\) 是一个完整 SMS 的成员，且不在 \(k\) 的合冲轨道上。也可以假设 \(M\) 是不在该轨道上的刚性稳定砖。后一种情况中 \(M\to k\to M[1]\) 的复合为零，以及下文顶上为零的一次自扩张消失，都直接由刚性得到。这里方括号表示稳定范畴悬移。

取 \(M\) 的极小完全分辨率 \(P\)，微分下标。前篇 §2 的证明只用了没有附加二次关系、全部合冲均非简单，以及稳定砖与所述复合消失。故有分次自由模分解
\[
            P=K\otimes_k Z,\qquad
            Z=\bigoplus_{n\in\mathbb Z} Z_n ,
\]
微分 \(d\) 的一次部分来自 \(K\)，每个 \(x_i\) 的零伦模根基恰为相应的左外乘 \(H_i\)。各 \(Z_n\) 有限维。按同调下标，\(d\) 降低一次，\(H_i\) 提高一次。

在 \(\mathcal C^s=\prod_n\operatorname{Hom}_A(P_n,P_{n-s})\) 上先用纯 Koszul 交换子微分 \(\delta f=[\partial,f]\)，括号为分次交换子。按 \(L_c\iota_F\otimes f_n\) 展开，其中 \(F\) 是收缩指标集，\(L_c\) 是左外乘，\(f_n\) 作用于 \(Z_n\)。如此 \(\delta\) 只对 \(c\) 作 Koszul 微分。以下 \(h,j,p\) 也仅作用于这一系数。所有理想条件均逐矩阵条目理解，换成外乘与收缩的基不改变条件。特别 \(\delta h+h\delta=1-jp\)。

先使
\[
                     d=\partial+u,\qquad u\in J\mathcal C^1.           \tag{6}
\]
若 \(d-\partial\) 的最低系数次数 \(b\) 满足 \(2\le b<a\)，则其首项是对一次微分的圈。到系数次数 \(b+1\) 与多项式环相同，在 \(b>0\) 没有同调，故可用恒等加系数在 \(\mathfrak m^{b-1}\) 的矩阵作换基，逐次消去。

还可以令 \(hu=0\)。为此取 \(q=-hu\)，以 \(1+q\) 换基。由 \(\delta u=-u^2\)，
\[
 u'= (1+q)^{-1}(u+\delta q+u q),\qquad
          u+\delta q=jpu-h(u^2),\qquad h(u+\delta q)=0 .
\]
首步 \(q\) 系数在 \(\mathfrak m^{a-1}\)，所以 \(u'-(u+\delta q)\) 的系数在 \(\mathfrak m^{2a-1}\subseteq\mathfrak m^{a+1}\)。再次作同样选择时 \(q\) 在 \(J\)，误差在 \(J^2\)。以后 \(q\) 依次在 \(I,T\)，误差在 \(S_A,0\)，因而有限步后得到所需换基。每次换基均不改变顶。在此基下
\[
                  u=jpu-h(u^2).                                       \tag{7}
\]

下面验证 \(pu\) 在 \(V\) 上的部分不含收缩。取任一 \(H_i\)，简写为 \(H\)。将实际零伦记为 \(H+\eta\)，则 \(\eta\in\mathfrak m\mathcal C^{-1}\)，且
\[
           \delta\eta=-[u,H]-[u,\eta].
\]
在外乘和收缩基中，与 \(H\) 作分次交换子只是消去对应的一次收缩，至多改变符号。因此 \(h[u,H]=0\)，且 \(p[u,H]=[pu,H]\)。这里 \([pu,H]\) 只记在收缩指标上带号删去相应生成元的运算。并未将 \(H\) 当作 Koszul 同调上的左外乘，因为相应的一次外向量并不是圈。在零伦上减去 \([d,h\eta]\) 后，剩下的误差为
\[
       \eta'=\eta-[d,h\eta]=jp\eta-h[u,\eta]-[u,h\eta]
                                  \in J\mathcal C^{-1}.
\]
这里用 \([u,\eta]\in\mathfrak m^{a+1}\mathcal C^0\) 及 (4)。新零伦仍是左外乘模根基。对其等式作用 \(p\)，得 \([pu,H]=-p[u,\eta']\)，右边只在 \(k\sigma\) 中。对所有 \(H_i\) 同时使用这点，得所求结论。

按 (7) 写
\[
             u=j\alpha+u_*+r_1+r_2,\qquad
           r_1=-h((j\alpha)^2),                                       \tag{8}
\]
其中 \(\alpha\) 的系数在 \(V\) 中，\(u_*\) 的系数在 \(S_A\) 中，\(r_1\) 在 \(I\) 中，\(r_2\) 在 \(T\) 中。前者 \(j\alpha\) 和 \(r_1\) 均只有外乘，后者 \(u_*,r_2\) 可带收缩。事实上 \(u_*\) 为 \(jpu\) 的最高外幂项，\(h(u^2)\) 在 \(I\) 中，故 \(u^2-(j\alpha)^2\) 在 \(S_A\) 中。由 (4) 得 \(r_2\) 的条件。还有 \(pr_1=pr_2=0\)，且 \(r_1\) 的每个外乘系数与 \(j(V)\) 正交。

## 4. 有限次消元和原模的双向递推

给出下文两处使用的线性消元。设原微分为 \(\partial_0\)，有满足 (4) 第一行的 \(p,j,h\)，将微分改为 \(D=\partial_0+R,\ D^2=0\)。若 \(hR\) 幂零，令
\[
       \widetilde j=(1+hR)^{-1}j,\qquad
       \widetilde h=(1+hR)^{-1}h,\qquad d_E=pR\widetilde j .
\]
则 \(D\widetilde j=\widetilde j d_E\)，且 \(\widetilde j\) 诱导同调同构。事实上 \(h\widetilde j=0,\ p\widetilde j=1,\ hD\widetilde j=0\)。若 \(hz=hDz=0\)，由原来的收缩等式得 \(z=\widetilde j pz\)，令 \(z=D\widetilde j v\) 即得链映射公式和 \(d_E^2=0\)。对任意 \(w\)，置 \(w'=w-D\widetilde h w\)，则 \(hw'=0\)，因 \(h\widetilde h=p\widetilde h=0\) 及 \(hD\widetilde h=h\)。若 \(Dw=0\)，得到 \(w'=\widetilde j pw'\)，所以同调满。若 \(Dw=\widetilde j v\)，则 \(hDw'=0\)，同样可写 \(w'=\widetilde j pw'\)，故 \(v=d_E pw'\)，这给出单性。

以下对 \(P\) 取 \(R=u\)，对 \(\mathcal C\) 取 \(R=[u,-]\)，两处 \(R\) 的条目均增加一个 \(J\) 因子。由 (4) 依次有
\[
    \text{全部}\ \xrightarrow{hR}\ \mathfrak m^{a-1}
         \ \xrightarrow{hR}\ J\ \xrightarrow{hR}\ I
         \ \xrightarrow{hR}\ T\ \xrightarrow{hR}\ 0 .                 \tag{9}
\]
这里中间各项指条目在相应理想中的空间。整个消元只用有限次运算。

先在 \(P\) 上作消元，得到 \(E\otimes Z\) 上的正合复形。将 \(E\) 按 \(k,V,k\sigma\) 的顺序分成三项。微分在首项到中间项恰为 \(\alpha\)，因为 \(hu=0\) 在 \(1\otimes Z\) 上也成立，从而 \(\widetilde j(1\otimes z)=1\otimes z\)。首项到末项的直接分量暂不使用。末项上微分为零，且 \(\widetilde j(\sigma\otimes z)=j(\sigma)\otimes z\)。

中间项到末项的分量恰为用 \(E\) 中的乘法将 \(\alpha\) 左外线性地延拓，带次数符号。确实 \(u j(V\otimes Z)\) 的系数在 \(J^2\) 中，故投影只可能在 \(k\sigma\) 中。由 (8)，\(u_*,r_2\) 均消去 \(J\)，\(r_1\) 与 \(j(V)\) 的积在 \(S_A\) 中且因 (5) 在最高外幂处投影为零。对于带一次修正的项 \(p u h u j\)，因 \(hu j(V\otimes Z)\) 在 \(I\) 中且与 \(j(V)\) 正交，同样得零。后续各项为零用 (9)。故此分量只由 \(j\alpha\) 的乘法给出。

按前篇 (7) 的记号，记 \(d_0=r+2\)，得到
\[
       0\to Z_n\xrightarrow{\alpha_n}
       \bigoplus_{p=1}^{r-1} V_p\otimes Z_{n-p-1}
              \xrightarrow{\psi_n} Z_{n-d_0}\to0 .                      \tag{10}
\]
为说明正合，先注意若 \(\alpha_n z=0\)，由 \(\widetilde j\) 的链映射公式，\(d(1\otimes z)\) 已在 \(S_A P_{n-1}\) 中。若 \(z\ne0\)，它在 \(\operatorname{im}d_n\) 给出非零的顶元且位于 socle，迫使 \(M\) 在 \(k\) 的合冲轨道上，矛盾。故 \(\alpha_n\) 单。由于消元所得复形正合，首项无核即表明中间项正合且末项满。于是 \(x_n=\dim Z_n\) 满足前篇 (8) 的递推，其中 \(h_p=\dim V_p\) 仍有 \(h_p=h_{r-p}\)。

## 5. 映射复形上不能忽略的收缩项

对 \(\mathcal C\) 用 §4 的消元，将 \(\partial_0=\delta\) 改为 \(D=[d,-]\)，记 \(R=[u,-]\)。写消元后的三部分为 \(X,Y,W'\)，分别表示外乘系数在 \(k,V,k\sigma\) 的项，均允许全部收缩。按上同调次数排列，微分的可能分量为
\[
        X^s\xrightarrow{\Phi}Y^{s+1}\xrightarrow{\Psi}(W')^{s+2},
             \qquad X^s\longrightarrow(W')^{s+1}.                       \tag{11}
\]
事实上 \(R\) 增加一个 \(J\) 因子，因而 \(p R\widetilde j\) 没有到 \(X\) 的分量。由 \(J^2\subseteq T\) 及 (4)，\(Y\) 的像只可能在 \(W'\) 中，而 \(W'\) 的代表已被 \(R\) 杀掉。故 \(\Psi\Phi=0\)。

以下只对 (11) 左边的三项使用收缩数滤过。**\(\Phi,\Psi\) 均不增加收缩数，并且它们的相伴分次由 \(\alpha\) 在 \(E\) 上的分次交换子给出。** 这里保留不减少收缩数的项时，收缩与外乘之间只作带号交换。下面分开验证。

* 对 \(X\to Y\)，在 \(pRj\) 中，\(u_*,r_2\) 均在 \(T\) 中，任何收缩对系数理想没有影响，故它们不贡献 \(V\) 分量。\(r_1\) 不含收缩且 \(pr_1=0\)，所以只有当某次收缩落在它的外乘因子上时才可能有贡献，此时收缩数严格减少。\(j\alpha\) 的不减项正是所求。
* 在 \(pR hRj\) 中先看 \(hRj(X)\)。若第一个 \(R\) 用 \(u_*,r_1,r_2\)，则结果已在 \(J\) 中，因三者都在 \(\mathfrak m^{a+1}\) 中。再作用 \(R\) 后没有 \(V\) 分量。若用 \(j\alpha\)，保留全部收缩的项被 \(h\) 消去，因 \(hj=0\)。其余的项严格减少收缩数且系数至少在 \(\mathfrak m^{a-1}\) 中。第二次 \(R\) 若用带收缩的 \(u_*,r_2\)，结果在 \(S_A\) 中，到 \(V\) 的分量为零。故可能留下的项仍严格减少收缩数。之后的各项用 (9) 即知没有 \(V\) 分量。
* 对 \(Y\to W'\)，在 \(pRj\) 中 \(u_*,r_2\) 都消去 \(J\)。\(r_1\) 的不减项只涉及它与 \(j(V)\) 的乘积，因 (5) 投影为零。故不减部分由 \(j\alpha\) 给出。再看 \(pR hRj\)，第一步 \(hRj(Y)\) 的系数属于 \(I\) 且与 \(j(V)\) 正交，收缩数未增加。第二次 \(R\) 只有 \(j\alpha\) 可能有作用，由正交性，仍只在减少收缩数时才有贡献。更高项为零。

因此收缩数恰为 \(l\) 的相邻商是 \(\binom rl\) 份前篇 (11) 中以 \(s-l\) 代替 \(s\) 的复形。这里用到的配对是 \(V_p\otimes V_{r-p}\to k\sigma\)，所需正合性恰为 (10)。由前篇 §§4–5 的有限段论证，每个收缩数初段的三项复形都在末项正合，前两项同调均有限。

再说明 (11) 中未计算的直接分量为何不影响所需结果。由 \(\Psi\) 的满性，任一 \(x\in\ker\Phi\) 的剩余 \(W'\) 分量均可由加上 \(Y\) 分量消去，而单独的 \(W'\) 都是边界。故总同调在 \(X\) 上的像就是 \(\ker\Phi\)，核为相应的 \(\ker\Psi/\operatorname{im}\Phi\)。由 (9)，\(\widetilde j\) 的修正项均在根基中，\(j(X)\) 中的纯收缩矩阵在顶上线性无关，\(j(Y),j(W')\) 在顶上为零。因此首项同调仍计算全部顶矩阵的像，次项同调计算顶矩阵的核。后一部分由 \(\widetilde j(Y)\) 代表，系数在 \(J\) 中。

最后，任一条目在 \(J^2\) 中的 \(D\)-圈 \(w\)，可取条目在 \(J\) 中的原像。§4 中的 \(\widetilde h w\) 的系数在 \(I\) 中。对这样的元素，\(D\widetilde h w\) 在 \(J^2\) 中，这里需对纯 Koszul 部分略作说明。由 \(h(J^2K)\subseteq IK\)、\(R(I)\subseteq S_A\)、\(h(S_AK)\subseteq TK\) 有
\[
        \widetilde h w=h w-hR h w .
\]
由 §2 的截面，\(\delta h w\) 的系数在 \(J^2\) 中，\(\delta hR h w\) 在 \(S_A\) 中。因此 \(w'=w-D\widetilde h w=\widetilde j p w'\) 的系数仍在 \(J^2\) 中，故 \(p w'\in W'\)。用 \(\Psi\) 的满性取 \(y\in Y\) 消去 \(p w'\)，则 \(w=D(\widetilde h w+\widetilde j y)\)，如所需。

## 6. 由双向数列得到矛盾

记 \(u^s\) 和 \(v^s\) 分别为 \(M\) 的次数 \(s\) 的稳定自映射在全部顶上的像维数与核维数。稳定砖给出 \(u^0=1,\ v^0=0\)，而 \(u^{-1}=0\) 由前篇 §6 的 Serre 配对论证给出。此外 \(v^1=0\)。在刚性情形这已知。在完整 SMS 情形，若有非零的这样的类，按 §5 取系数在 \(J\) 中的代表，任意多次接长。每次更远的副对角块的误差为 \(J^2\) 中的圈，按 §5 仍取 \(J\) 中的原像。前篇 §6 的上三角复形及 §2 的无圈论证遂给出矛盾。

设 \(S\) 为数列平移，\(L\) 如前篇 (9)，置 \(A_m=L(x,S^m x)\)。由 §5 的初段同调及前篇 §8 的分部求和，
\[
                    A_0=1,\qquad A_1=\cdots=A_{d_0-1}=0.              \tag{12}
\]
若 \(r=1\)，(10) 已迫使 \(Z=0\)。设 \(r\ge2\)。以下复述并使用[“综合”复核 §2](稳定AR猜想-偶数压缩情形的复核-综合.md)的非负数列论证，特别注意这里允许不同的 \(h_p\)。

令
\[
       D(t)=1-\sum_{p=1}^{r-1}h_p t^{p+1}+t^{d_0},\qquad
       P_x(t)=D(t)\sum_{n\ge0} x_n t^n .
\]
递推使 \(P_x\) 的次数小于 \(d_0\)。\(z=P_x(S)x\) 满足 \(z_n=L(S^n x,x)\)，故由 (12) 有 \(z_0=1,\ z_{-1}=\cdots=z_{1-d_0}=0\)，进而 \(P_z=1\)。由 \(t P_{Sx}=P_x-x_0 D\)，对 \(D\) 的任一根 \(\lambda\) 得
\[
                P_x(\lambda^{-1})P_x(\lambda)=1 .                      \tag{13}
\]
又 \(D\) 互反，\(y_n=x_{-1-n}\) 也满足递推。把正、负下标分开乘 \(D\)，逐系数有 \(P_x(t)=-t^{d_0-1}P_y(1/t)\)。

\(h_1\ge2\)，因为它是 \(A\) 对多项式环作极小呈示的关系数。具体地，取 \(Q=k[X_1,\ldots,X_r]\to A\) 及其核 \(H\)，由 Koszul 分辨率和正合列得到 \(V_1\cong H/(X_1,\ldots,X_r)H\)。局部化到原点后 \(H\) 包含各变量的充分高幂，且为真理想。若该空间维数至多一，由 Nakayama 引理该理想至多主生成。但局部化后两个不同变量的幂没有共同的非单位因子，矛盾。因此 \(D(0)=1,\ D(1)\le0\)，存在最小正根 \(\rho\in(0,1]\)。由 \(x,y\) 非负，\(P_x(\rho),P_y(\rho)\ge0\)。确实两有理级数在 \(0<t<\rho\) 收敛。若有较小收敛半径，因有理函数在该正实点解析，各阶导数从左的非负级数取极限，再在该点向右展开，用非负项交换求和便给出超出半径的收敛，矛盾。于是 \(P_x(\rho^{-1})=-\rho^{1-d_0}P_y(\rho)\le0\)，违反 (13)。

故 SMS 中的每个成员都在 \(k\) 的合冲轨道上。共同移动使一项为 \(k\)，其他无投射项的非零模都有非零稳定顶商到 \(k\)，故只能有该项。反向每个这样的单项族都是 SMS。若 \(M\) 是刚性稳定砖，得到同一轨道结论，又 \(\dim\operatorname{Ext}^1_A(k,k)=r>0\)，同样矛盾。

在自入射端间的 Morita 型稳定等价下，删去半单直因子并基本化，另一端也局部，给定稳定等价经一次共同移位后由普通 Morita 等价诱导。这里可直接用[复核 §2.3](稳定AR猜想-偶数压缩情形的复核-综合.md)中的双模证明。此句关于函子实现的断言只用于 Morita 型。

## 7. 对普通稳定等价的计数

本节只用 \(A\) 是代数闭域上交换局部自入射代数、\(\mathfrak m^2\ne0\)，以及每个完整 SMS 都只有一项。故也适用于[分次代数的有限判据](稳定AR猜想-分次交换局部代数上由Koszul复形给出的有限判据.md)及前篇。若任意有限维代数 \(B\) 与 \(A\) 普通稳定等价，则 \(B\) 恰有一种非投射单模。

这里需要分清两种生成条件。按 [Koenig–Liu, *Simple-minded systems in stable module categories*, Definition 2.1、Lemma 2.3(2)、Theorem 3.2](https://arxiv.org/pdf/1009.1427)，\(B\) 的非投射普通单模组被送为他们意义下的 SMS。原文用左模，若取右模就用于相反代数。该定义的扩张允许从 \(\mathfrak e(A)\) 添项，含有结点时须小心。在这里 \(A\) 自入射且无结点。事实上唯一单模 \(k\) 到 \(\mathfrak m\) 的 socle 包含不是分裂单射，因为 \(\mathfrak m\) 的 socle 简单且它自身不简单。该映射不能经投射分解，因为 \(\mathfrak m\) 无投射直和项。若从 \(k\) 出发的左几乎分裂映射的中项是投射模，则该映射必须经投射分解。故 \(\mathfrak e(A)\) 在稳定范畴不贡献任何项。其余允许中项另加投射模的短正合列均给出三角，故所得组满足本文所需的扩张生成性。稳定端环是除环，在本设定下即为 \(k\)。由单项结论得到计数。这一步无须假设给定的普通稳定等价是三角函子，更没有将其改称为 Morita 型。
