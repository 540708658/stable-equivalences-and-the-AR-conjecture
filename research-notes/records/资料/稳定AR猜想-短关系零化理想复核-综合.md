# 短关系和零化理想控制下的交换局部代数的独立复核

2026 年 12 月 15 日。核对[第 83 篇](稳定AR猜想-短关系和零化理想控制下的交换局部代数.md)，下文用原文 (1)–(13) 和记号。对完全分辨率及数列的共同部分参见[第 82 篇的独立复核](稳定AR猜想-偶数压缩情形的复核-综合.md)。本篇补出截面、消元、逐项收缩和符号的验证，并检验哪些条件不能直接删除。

**判断。** 在 (1) 下，所核对的证明成立。§9 将假设减为前 \(a\ge2\) 次无额外关系且 \(\mathfrak m^{3a}=0\)，§8 将结论加强到有限弱 SMS 和极大的有限稳定正交砖族。每个完整 SMS 形如 \(\{\Omega^n k\}\)，也不存在非投射的刚性稳定砖。两次无圈论证只需要到标记的 coghost 理想幂零，故任意有限维代数若与这里的 \(A\) 加性稳定等价，也恰有一个非投射单模，其像是 \(\Omega^n k\)。这一计数结论不要求对端自入射。关于给定等价经合冲后由普通 Morita 等价诱导的较强断言，只在自入射端之间的 Morita 型实现下使用。

最容易影响结论的是三个环节。第一，原式 (5) 的正交性控制中间项到末项，单凭系数次数不够。第二，\(h\) 是 \(k\)-线性的，估计 \(\delta h\) 时必须回到边界截面。第三，收缩数滤过只用于 \(\Phi,\Psi\) 组成的三项复形。直接分量 \(X\to W'\) 不必保持这个滤过。下文各自验证。§7 给出拿掉 (5) 后消元真会多出一项的例子。

## 1. 参数与理想链

令 \(A\) 为代数闭域 \(k\) 上有限维交换局部自入射代数，\(\mathfrak m=J(A)\)，\(S_A=\operatorname{soc}A\)，\(U=\mathfrak m/\mathfrak m^2\)，\(r=\dim U\ge1\)。设 \(a\ge2,\ t\in\{a,a+1\}\)，前 \(a\) 次的对称幂映射都是同构，且
\[
       I=(0:\mathfrak m^t)\subseteq\mathfrak m^{a+1},
              \qquad\mathfrak m^{2a+t-1}=0 .
\]
置 \(J=\mathfrak m^a,\ T=(0:J)\)。由于 \(2a+t-1\le3a\)，有 \(J^3=0\)，且 \(\mathfrak m^{2a-1}\subseteq I\)。若 \(J^2=0\)，则 \(J\subseteq T\subseteq I\subseteq\mathfrak m^{a+1}\)，违反第 \(a\) 次维数。故
\[
 \begin{gathered}
 S_A\subseteq J^2\subseteq T\subseteq I\subseteq\mathfrak m^{a+1}
                   \subseteq J\subseteq\mathfrak m^{a-1},\\
 J^2\subseteq\mathfrak m I,\quad JT=0,\quad
 JI\subseteq S_A,\quad I^2=0,\quad \mathfrak m^{a-1}T\subseteq S_A .
 \end{gathered}
\]
这里 \(JI\) 乘 \(\mathfrak m\) 后为零，\(I\subseteq\mathfrak m^t\) 给出 \(I^2=0\)。又 \(T\) 的维数为 \(\dim A/J>1\)，故 \(\mathfrak m T\ne0\)，从而 \(S_A\subseteq \mathfrak m T\)。这些包含式允许相等。

若 socle 次数为 \(g\)，则 \(2a\le g\le 2a+t-2\)。当关联分次 Gorenstein 时，\((0:\mathfrak m^t)=\mathfrak m^{g+1-t}\)，可取
\[
  t=a\quad(2a\le g\le3a-2),\qquad
  t=a+1\quad(2a+1\le g\le3a-1).
\]
特别地，\(g=4,5\) 分别取 \(a=2\) 时的两种 \(t\)，均在范围内。对原式 (2) 的奇数次压缩情形，\(g=2a+1\)，后一选择给 \(I=\mathfrak m^{a+1}\)。这里不使用分次提升。

## 2. Koszul 截面

### 2.1. 圈和对偶

令 \(K=A\otimes\bigwedge U\)，\(\partial=\sum x_i\iota_i\)，\(E=H(K)\)。对 \(K\) 取 Frobenius 泛函与最高外幂系数给出的配对。互补次数之间完美，导子公式给微分的带号转置。故在同调上 \(E_0=k,\ E_r=k\sigma\)，且 \(V_q=H_q(K)\) 与 \(V_{r-q}\) 的乘法完美，\(1\le q<r\)。下文的正交性都按外幂次数配对，符号由外幂交换给出，不用除以二。

给定正外幂次数的圈，最低系数次数若为 \(c<a\)，由 \(c+1\le a\)，其首项在多项式环的 Koszul 复形中是圈。\(c=0\) 时只能为零，\(c>0\) 时可减去系数次数 \(c-1\) 的原像的边界。迭代得到 \(JK\) 中的代表。于是 \(V^3=0\)。若 \(u,v\in V\) 齐次且外幂次数之和低于 \(r\)，则 \(uv\) 与相应的互补 \(V\) 配对恒零，故 \(uv=0\)。超过 \(r\) 自动为零，因而 \(VV\subseteq k\sigma\)。

### 2.2. 两种投影的构造

令 \(Z(K)=\ker\partial,\ B(K)=\operatorname{im}\partial\)。全部线性分解按外幂次数作。对任一理想 \(L\)，正交补恰由 \((0:L)\) 给出，因为 Frobenius 泛函的核中没有非零理想。这同时给出了 \(LK\) 与 \(K/(0:L)K\) 之间互补次数的复形对偶。

先取 \(t=a+1\)。写 \(W=\operatorname{im}(H(IK)\to E)\)，\(W_0=\ker(E\to H(K/\mathfrak m^t K))\)。由复形对偶，上述两个同调映射互为转置，故
\[
 W=W_0^\perp,\qquad W^\perp=W_0,\qquad W\subseteq W_0 .
\]
最后一式因 \(I\subseteq\mathfrak m^t\)。长正合列说明 \(W_0\) 中的类可在 \(\mathfrak m^t K\) 中取圈。于是可以沿 \(W\subseteq W_0\subseteq E\) 扩基并按原文选择 \(j\)，其中 \(\sigma\in W,\ 1\notin W_0\)。\(j(E)\) 上的限制配对完美，因为它就是同调配对。由此取正交投影 \(jp\)。在圈上 \(p\) 取其类，故 \(p\partial=0\)。而
\[
 (IK,j(W_0))=0,\quad(\mathfrak m^t K,j(W))=0
      \ \Longrightarrow\ p(IK)\subseteq W,\quad p(\mathfrak m^t K)\subseteq W_0.
\]
所以 \(jp\) 保持 \(IK,\mathfrak m^tK\)。又 \(TK\) 与 \(j(V)\) 正交，\(p(\mathfrak m K)\) 没有单位分量，故 \(p(TK)\subseteq k\sigma\)。因 \(j(\sigma)\in S_A K\) 且 \(j(V)\subseteq JK\)，所列整条理想链均由 \(jp\) 保持。

若 \(t=a\)，则 \(I=T\)。用以下同时适应子空间链的选择即可。对于原式 (4) 后所列的每个 \(F\)，将 \((Z(K)\cap F+B(K))/B(K)\) 的基沿递增链逐次扩充，逐层在 \(Z(K)\cap F\) 取提升，得到 \(j\)。把 \(Z(K)\) 在 \(K\) 中的补空间也取为适应该链的补空间，即对每个 \(F\) 先补 \(Z(K)\cap F\)，保持前面所选的补向量。令 \(p\) 在圈上取类，在补空间上为零。于是 \(jp\) 保持各层，且 \(p(TK)\subseteq k\sigma\)，因为 \(TK\) 中的圈同 \(j(V)\) 的乘积为零，且没有单位分量。这一选择不假定 \(jp\) 是正交投影。

### 2.3. 边界上的截面和六个估计

沿各 \(\partial F\) 给 \(B(K)\) 扩基并在相应 \(F\) 中取原像，减去 \(jp\) 的值，得到截面 \(b:B(K)\to\ker p\) 满足 \(b(\partial F)\subseteq F\)。于是
\[
 K=jE\oplus B(K)\oplus b(B(K)),\qquad
 h|_{B(K)}=b,\qquad h|_{jE\oplus b(B(K))}=0 .
\]
由定义 \(h^2=hj=ph=0\)，\(\partial h+h\partial=1-jp\)。除原式 (4) 外，后面还需要
\[
       \partial h(v)=v-jpv-b\partial v\in B(K)\cap F\quad(v\in F).
                                                                         \tag{A}
\]
因而估计 \(h(F)\) 只须对 \(B(K)\cap F\) 找合适的原像。

* 对 \(q=a,a+1\)，若 \(\partial u\) 在 \(\mathfrak m^q K\) 中，则 \(u\) 在低于 \(q-1\) 次的首项是多项式环上的圈。可如 §2.1 减去边界，不改变 \(\partial u\)。故 \(B(K)\cap\mathfrak m^q K\subseteq\partial(\mathfrak m^{q-1}K)\)。最后一次只需要次数 \(q-1\le a\) 的对称幂条件。
* 若 \(w\in B(K)\cap J^2K\)，则它是 \(IK\) 中的圈。对偶复形 \(K/\mathfrak m^t K\) 在正外幂次数的同调代表可取在 \(\mathfrak m^{t-1}\)，因 \(t-1\le a\)，商是截断多项式环。由 \(J^2\mathfrak m^{t-1}=0\)，与这些代表的配对全零。与单位的配对为零用到 \(w\in B(K)\)。故 \(w\in\partial(IK)\)。
* 同理，\(w\in B(K)\cap S_A K\) 是 \(TK\) 中的圈。用 \(K/JK\) 和 \(S_A\mathfrak m^{a-1}=0\) 得 \(w\in\partial(TK)\)。

合用 (A) 即得
\[
 h(JK)\subseteq\mathfrak m^{a-1}K,\quad
 h(\mathfrak m^{a+1}K)\subseteq JK,\quad
 h(J^2K)\subseteq IK,\quad h(S_A K)\subseteq TK .
\]
另两个 \(p\) 的估计已在 §2.2 验证。当 \(t=a+1\) 时 \(ph=0\) 与正交投影给 \(h(J^2K)\perp j(V)\)。当 \(t=a\) 时 \(I=T,\ TJ=0\)，结论直接成立。以后只可将这个正交性用于没有被收缩改变的两个完整外乘系数。

## 3. 完全分辨率上的换基

### 3.1. 哪些前提来自前篇

设 \(M\) 不在 \(k\) 的合冲轨道上。若它属于完整 SMS，前篇的两个无圈论证可以使用。若它只是刚性稳定砖，则刚性在共同合冲下保持。于是对每个 \(M_n=\Omega^n M\)，经过 \(k\) 的 \(M_n\to k\to M_n[1]\) 为零，且顶上全零的一次自扩张也为零。这正好取代两次无圈论证。前篇的其余一次部分仅使用 \(A\) 对称、乘根基元在稳定砖上为零以及没有附加二次关系。故两种情况下均有
\[
       P=K\otimes_k Z,\qquad d\equiv\partial\bmod\mathfrak m^2,
        \qquad \widetilde H_i\equiv L_{e_i}\bmod\mathfrak m .
\]
这里按同调下标分次，\(Z_n\) 各自有限维，\(e_i\) 是 \(U\) 中选定基元，\(d\widetilde H_i+\widetilde H_i d=x_i\)。以下 \(H_i=L_{e_i}\) 是 \(K\) 上的左外乘。

若 \(B=L_c\iota_F\otimes f\) 是算子的一个齐次项，令 \(q\) 为 \(c\) 的外幂次数，\(l=|F|\)，\(w\) 为 \(f\) 的同调下标增量。采用
\[
 B(v\otimes z)=(-1)^{w|v|}c\wedge\iota_F(v)\otimes f(z),\qquad s=l-q-w .
\]
则 \(\delta B=[\partial,B]=L_{\partial c}\iota_F\otimes f\)，且矩阵上的 \(h,j,p\) 只作用于 \(c\)。例如 \(hB=L_{h(c)}\iota_F\otimes f\)，一般不能把它理解成 \(P\) 上的 \(h\) 后复合 \(B\)。外乘收缩基到普通矩阵单位的变换在 \(k\) 上可逆，故系数属于某个理想的条件可以来回使用。所有运算在每个总次数上只涉及有限多个 \(Z\) 下标的相互作用。

### 3.2. 共轭的方向和迭代次数

当首个偏差的系数次数为 \(2\le b<a\) 时，\(d^2=0\) 的 \(b+1\) 次正好给一次微分的圈条件。该处系数次数在 \(1,\ldots,a-1\)，只涉及多项式环上的 Koszul 微分，其同调为零。可取系数在 \(\mathfrak m^{b-1}\) 的次数零算子 \(q\) 使 \(\delta q\) 消去首项，按 \((1+q)^{-1}d(1+q)\) 共轭即可。以下记 \(u=d-\partial\in J\mathcal C^1\)。

因为 \(\delta u=-u^2\)，取 \(q=-hu\) 得
\[
 \begin{aligned}
    u_0&=u+\delta q=jpu-h(u^2),& hu_0&=0,\\
    u'&=(1+q)^{-1}(u_0+uq),&
    u'-u_0&=(1+q)^{-1}(u q-q u_0).
 \end{aligned}                                                         \tag{B}
\]
这里 \(u_0\in J\)，\(q\) 的所有系数均在根基中，\(1+q\) 有有限几何级数给出的逆。因为 \(hu_0=0\)，下一次 \(q\) 只需作用于最后一项误差。精确的次数如下。

| 当前 \(q\) | 误差 \(u'-u_0\) | 下一个 \(q\) |
|---|---|---|
| \(\mathfrak m^{a-1}\) | \(\mathfrak m^{2a-1}\subseteq\mathfrak m^{a+1}\) | \(J\) |
| \(J\) | \(J^2\) | \(I\) |
| \(I\) | \(JI\subseteq S_A\) | \(T\) |
| \(T\) | \(JT=0\) | \(0\) |

只需至多四次共轭，不必要求相邻理想严格不同。\(a=2\) 时 \(2a-1=a+1\) 仍够，第一段消去 \(2\le b<a\) 为空。换基后 \(\widetilde H_i\) 也要随之共轭，其模根基的值不变。由 \(hu=0\) 和 \(\delta u=-u^2\) 得
\[
                              u=jpu-h(u^2).
\]
没有使用 \([u,u]/2\)。

### 3.3. 消去收缩的含义

按 \(\iota_F=\iota_{i_1}\cdots\iota_{i_l}\) 的乘法次序书写。由 \(\iota_iL_{e_j}+L_{e_j}\iota_i=\delta_{ij}\)，
\[
        [B,H_j]=
        \sum_{\nu:\,i_\nu=j}(-1)^{w+l-\nu}
                L_c\iota_{F\setminus\{j\}}\otimes f .
                                                                         \tag{C}
\]
未发生删除的项相消，因为 \((-1)^{w+l+q}=(-1)^s\)。号只与 \(w,l,\nu\) 有关，故对 \(c\) 施 \(h\) 或 \(p\) 后仍是同一个删除运算。原文已说明 \(p[u,H_j]=[pu,H_j]\) 右边只是这个记号。一次外向量本身不是圈，不能未经说明地把 \(H_j\) 作用到 \(E\) 上。

写 \(\widetilde H_j=H_j+\eta,\ \eta\in\mathfrak m\mathcal C^{-1}\)。由 \([\partial,H_j]=x_j\) 得 \(\delta\eta=-[u,H_j]-[u,\eta]\)。由于 \(hu=0\)，(C) 给 \(h[u,H_j]=0\)。又 \([d,[d,h\eta]]=0\)，可把零伦改为
\[
     H_j+\eta',\qquad
     \eta'=\eta-[d,h\eta]=jp\eta-h[u,\eta]-[u,h\eta].
\]
右边三项分别在 \(J\)、\(h(\mathfrak m^{a+1})\subseteq J\) 以及 \(J\) 中，第三项不需要 \(h(\mathfrak m K)\subseteq\mathfrak m K\)。对新零伦的等式施 \(p\)，由 \(p\delta=0,\ [u,\eta']\in J^2\subseteq T\) 得 \([pu,H_j]\) 仅有 \(k\sigma\) 系数。对固定 \(j\) 而言，含 \(j\) 的不同 \(F\) 删除后仍不同。对每个 \(j\) 这样做，就排除了 \(pu\) 的 \(V\) 部分的一切收缩。这里不必要求所有调整后的实际零伦相互反对易。

令 \(\alpha\) 为 \(pu\) 的 \(V\) 部分，\(u_*=j(pu)_\sigma\)。有
\[
      u=j\alpha+u_*+r_1+r_2,\qquad
      r_1=-h((j\alpha)^2),\qquad r_2=-h(u^2-(j\alpha)^2).
\]
\(u-j\alpha\) 在 \(I\) 中，因 \(u_*\) 在 \(S_A\)，\(h(u^2)\) 在 \(I\)。所以 \(u^2-(j\alpha)^2\) 在 \(JI\subseteq S_A\) 中。不需要这两个算子可交换。故 \(r_1\) 在 \(I\) 中且无收缩，\(r_2\) 在 \(T\) 中且可含收缩。由 \(ph=0\) 两者都被 \(p\) 消去。更强的是 \(r_1\) 的各完整外乘系数均与 \(j(V)\) 正交。

## 4. 有限消元与原模的递推

### 4.1. 消元确实给同调同构

在 \(P\) 上取 \((\partial_0,R)=(\partial,u)\)，在映射复形上取 \((\delta,[u,-])\)。两处均有 \(D=\partial_0+R,\ D^2=0\)。每次 \(R\) 都使条目增加一个 \(J\) 因子，收缩仅作用于外幂。故
\[
     \text{全部}\xrightarrow{hR}\mathfrak m^{a-1}
         \xrightarrow{hR}J\xrightarrow{hR}I
         \xrightarrow{hR}T\xrightarrow{hR}0 .
\]
这里 \(hR\) 在同一复形上作，特别在映射复形上不能误用 \(P\) 上的后复合算子。于是 \(G=(1+hR)^{-1}=\sum_{l=0}^4(-hR)^l\) 在直积上也逐项定义良好。写 \(\widetilde j=Gj,\ \widetilde h=Gh\)。直接有
\[
 \begin{gathered}
  p\widetilde j=1,\quad h\widetilde j=p\widetilde h=h\widetilde h=0,\\
  hD\widetilde j=(1+hR)\widetilde j-j=0,\qquad
  hD\widetilde h=(1+hR)\widetilde h=h.
 \end{gathered}
\]
若 \(hz=hDz=0\)，由 \(\partial_0h+h\partial_0=1-jp\) 知 \((1+hR)z=jpz\)。对 \(D\widetilde j\) 使用此式，得 \(D\widetilde j=\widetilde j d_E,\ d_E=pR\widetilde j\)，因 \(p\widetilde j=1\) 也有 \(d_E^2=0\)。

任取 \(w\)，有 \(w'=w-D\widetilde h w\) 满足 \(hw'=0,\ Dw'=Dw\)。若 \(Dw=0\)，则 \(w'=\widetilde j p w'\)，给出同调满性。若 \(Dw=\widetilde j v\)，同样 \(hDw'=0\)，所以 \(w'=\widetilde j p w'\)，得 \(v=d_E p w'\)。这是单性。使用的是给定的收缩恒等式，不需要 \(p,j\) 保持乘法。

### 4.2. 作用在 \(P\) 上的三个分量

对 \(1\otimes z\)，带非空收缩的项全零，故 \(h_Pu(1\otimes z)=(h_{\mathcal C}u)(1\otimes z)=0\)。由此 \(\widetilde j(1\otimes z)=1\otimes z\)，首项到中间项为 \(\alpha\)。对 \(\sigma\otimes z\)，因 \(JS_A=0\)，修正和微分全为零。

对中间项，\(u j(V\otimes Z)\) 的系数在 \(J^2\) 中。\(u_*,r_2\) 消去 \(J\)。\(r_1\) 与 \(j(V)\) 的积系数在 \(S_A\) 中，且只有总外幂次数 \(r\) 才可能被 \(p\) 保留，此时配对为零。第一次修正满足 \(hu j(V\otimes Z)\subseteq IK\otimes Z\)，且其系数与 \(j(V)\) 正交。故再次作用 \(u\) 时只有 \(j\alpha\) 可有作用，投到 \(E\) 上仍为零。第二次修正已经在 \(T\) 中，随后被 \(u\) 消去。因此中间项到末项只来自 \(j\alpha\) 的乘法。对 \(v\in V_q\) 的值为
\[
           (-1)^q\,v\,\alpha(-).
\]
例如 \(\alpha\) 的外幂次数 \(p\) 的分量在 \(Z\) 上的度为 \(-p-1\)，把结果中的两外乘因子换回 \(v\) 在前时，号为 \((-1)^{(p+1)q+pq}=(-1)^q\)。只有 \(p+q=r\) 可贡献。故末项确为原式 (10) 的 \(Z_{n-r-2}\)。

在 \(E\otimes Z\) 上，消元后微分具有
\[
             (z,v,w)\longmapsto(0,\alpha z,\lambda z+\psi v)
\]
的形式。若 \(\alpha z=0\)，则 \(d(1\otimes z)=\widetilde j(0,0,\lambda z)\) 落在 \(S_A P\)。极小性保证当 \(z\ne0\) 时，其像在相应合冲的顶上非零。该 socle 元给出简单直和项，与所有合冲不可分解非简单矛盾。因而 \(\alpha\) 单。由总复形正合，\((0,v,0)\) 在 \(\psi v=0\) 时为边界，所以 \(\ker\psi=\operatorname{im}\alpha\)。每个 \((0,0,w)\) 都是边界，其原像必有 \(\alpha z=0\)，故 \(z=0\)，即 \(\psi\) 满。直接项 \(\lambda\) 确实没有影响这两个结论。

## 5. 映射复形上的逐项检查

### 5.1. 只对两支相邻箭作滤过

在 \(\mathcal C\) 上有
\[
        d_E=pRj-pRhRj+pR(hR)^2j-\cdots,\qquad R=[u,-].
\]
记三个部分为 \(X,Y,W'\)，外乘系数依次在 \(k,V,k\sigma\) 中。\(R\) 使系数落入 \(J\)，故 \(p\) 后没有到 \(X\) 的箭。第一步 \(Rj(Y)\subseteq J^2\)，再经修正仍只可能投到 \(W'\)。\(Rj(W')=0\)。故总微分的形式为
\[
          (x,y,w)\longmapsto (0,\Phi x,\lambda x+\Psi y),
                         \qquad\Psi\Phi=0 .
\]
以下收缩数断言只关于 \(\Phi,\Psi\)。在两个外乘收缩单项的乘积中，把每个收缩往右移。若没有击中外乘因子，收缩数为两者之和，重复指标则该项为零。每击中一个外乘因子，收缩数减一。收缩不变动 \(A\) 中的系数。\(p,j,h\) 本身均不改变收缩指标。特别是，没有击中时的交换号只依赖次数，不依赖同次外向量的具体基指标，故可对完整的 \(j(V)\) 或 \(r_1\) 使用线性恒等式。

下表按消元公式的项数列出所有可能影响收缩数的情形。表内偶次或奇次项前的总号不影响消失判据。

| 分量 | 消元项 | 未降低收缩数时的结果及原因 |
|---|---|---|
| \(X\to Y\) | \(pRj\) | \(u_*,r_2\) 在 \(T\) 内，即使它们带收缩也只能投到 \(k\sigma\)。\(r_1\) 无收缩，若输入的收缩不击中它，则由 \(pr_1=0\) 消失。只留下 \(j\alpha\) 的带号作用。 |
| \(X\to Y\) | \(pRhRj\) | 第一个 \(R\) 若用 \(u_*,r_1,r_2\)，经 \(h\) 后系数在 \(J\) 内，第二次 \(R\) 后即在 \(J^2\) 内，投不到 \(V\)。若用 \(j\alpha\)，保留全部收缩的项被 \(hj=0\) 消去。其余项已少一次以上收缩，系数在 \(\mathfrak m^{a-1}\) 内。第二次 \(R\) 若用带收缩的 \(u_*,r_2\)，系数在 \(\mathfrak m^{a-1}T\subseteq S_A\)，仍投不到 \(V\)。用 \(j\alpha,r_1\) 都不能增加收缩数。 |
| \(X\to Y\) | \(pR(hR)^l j,\ l\ge2\) | 第二次 \(hR\) 后已在 \(J\) 内，故最后经 \(R\) 后无 \(V\) 分量。 |
| \(Y\to W'\) | \(pRj\) | \(u_*,r_2\) 消去 \(J\)。\(r_1\) 的不减项只含 \(r_1\) 与 \(j(V)\) 的完整乘积，系数在 \(S_A\) 中，最高外幂的投影由原式 (5) 消去。故只余 \(j\alpha\) 的带号作用。 |
| \(Y\to W'\) | \(pRhRj\) | 第一次 \(R\) 只有不含收缩的 \(j\alpha,r_1\) 可有作用。经 \(h\) 后系数在 \(I\) 中，且完整的系数与 \(j(V)\) 正交。第二次 \(R\) 只有 \(j\alpha\) 可有作用，因为 \(I^2=0\)。收缩数不减时，最高外幂由上述正交性消去。 |
| \(Y\to W'\) | \(pR(hR)^l j,\ l\ge2\) | 第二次 \(hR\) 后已在 \(T\) 中，随后被 \(R\) 消去。 |

因此 \(\Phi,\Psi\) 都不增加收缩数，保持收缩数的部分由 \(\alpha\) 的分次交换子给出。一个细节是 \(p(j(v)j(v'))=vv'\) 只因为两者都是圈且 \(p\) 在圈上取类。对已经被收缩击中的系数，不应先假定 \(j,p,h\) 与收缩可交换。

### 5.2. 相邻商与直接分量

把 \(\iota_F\) 放在源端先作用。模较少收缩的部分，分次交换子只作用于它后面的算子。故对 \(|F|=l\) 的商，总上同调次数 \(s\) 换为 \(s-l\)。由 (10) 及 \(V_q,V_{r-q}\) 的完美配对，[前篇复核 §6](稳定AR猜想-偶数压缩情形的复核-综合.md) 的无限区间消元原样适用。尤其是向左延拓中单个 \(f_{n-d_0}\) 的贡献为 \((-1)^{(s-l)d_0+1} f_{n-d_0}\psi_n\)。没有用到 \(V_q\) 在根基滤过中只占一个次数。于是每个初段的三项复形末项均满，前两项同调有限维。这里 \(\Psi\) 对每个次数都满。

在总次数 \(s\) 上，任一 \(x\in\ker\Phi^s\) 可取 \(y\in Y^s\) 使 \(\Psi^s y=-\lambda^s x\)，得到总圈。若首项为零，则 \(y\in\ker\Psi^s\)，而 \(W'^s\) 中任意元素都是来自 \(Y^{s-1}\) 的边界。模去余下的边界正是将 \(y\) 模去 \(\operatorname{im}\Phi^{s-1}\)。故有短正合列
\[
 0\longrightarrow\ker\Psi^s/\operatorname{im}\Phi^{s-1}
   \longrightarrow H^s(d_E)\longrightarrow\ker\Phi^s\longrightarrow0.
\]
经 \(\widetilde j\) 比较实际顶矩阵时，\(hR\) 的像在 \(\mathfrak m^{a-1}\)，而 \(a\ge2\)，故修正项在顶上全零。\(j(X)\) 中纯收缩及各 \(Z\) 上的矩阵线性无关，因为它们是外乘收缩基的一部分，且考虑的是全部同调下标。故右端维数为 \(u^s\)，左端维数为 \(v^s\)，左端各类可由 \(\widetilde j y\) 表示，系数在 \(J\)。按三项复形 \(X^s,Y^{s+1},(W')^{s+2}\) 取 Euler 特征时，应取 \(u^s-v^{s+1}\)。这里没有用到 \(\lambda\) 对收缩数的任何界。

### 5.3. \(J^2\) 中的圈确有 \(J\) 中的原像

设 \(Dw=0,\ w\in J^2\mathcal C\)。由 \(hw\in I,\ Rhw\in S_A,\ hRhw\in T,\ RT=0\) 得
\[
       \widetilde h w=hw-hRhw,\qquad
       D\widetilde h w=\delta hw+Rhw-\delta hRhw .
\]
\(\delta hw\in J^2\) 不能仅从 \(hw\in I\) 推出，因为普通包含 \(\mathfrak m I\subseteq J^2\) 并未假设。正确理由是 (A) 对 \(F=J^2K\) 的结论，逐个外乘系数使用。同理 \(\delta hRhw\in S_A\)。故 \(w'=w-D\widetilde h w\) 仍在 \(J^2\) 中。由 §4.1，\(w'=\widetilde j p w'\)，且 \(p w'\in W'\)。取 \(\Psi y=p w'\)，便有
\[
                   w=D(\widetilde h w+\widetilde j y),
          \qquad \widetilde h w+\widetilde j y\in J\mathcal C .
\]
这说明第二次无圈用到的原像有统一的理想界。注意 \(J^2\) 未必等于 \(S_A\)，所以这里显式保留了圈的条件。不过在当前证明中还可更直接地看出 \(p w'\) 在 \(W'\) 中。由 \(p\delta=0\) 得 \(pw'=pw-pR\widetilde h w\)，前者只在 \(W'\)，后者也只在 \(W'\)，因为 \(\widetilde h w\in I\)。这样甚至不必先验证 \(w'\) 仍在 \(J^2\)。

## 6. 由消元到计数

若 \(M\) 是稳定砖且不在 \(k\) 的合冲轨道上，则 \(u^0=1,\ v^0=0,\ u^{-1}=0\)。最后一式由对称代数的稳定 Serre 配对在每个下标验证，详见前篇复核 §7。若假定刚性，\(v^1=0\) 是直接的。若假定 \(M\) 属完整 SMS，非零 \(v^1\) 类可由 \(J\) 中的圈表示。将同一分辨率沿对角排任意多次，每一更远的副对角误差都是 \(J^2\) 中的圈，按 §5.3 用 \(J\) 中的原像消去。与前篇相同，由极小性和相邻二层类非零，得到任意长的无投射项滤过，违反 coghost 理想幂零。这里确实只用自圈情形。

设 \(d_0=r+2,\ x=(\dim Z_n)_n,\ A_m=L(x,S^m x)\)，\(L\) 依原文所引的前篇定义。对于总次数 \(s=-1\)，每个初段都没有首项同调，末项满，所以
\[
   P_l=\sum_{q=0}^l\binom rq A_{q+1}\le0,\qquad P_r=0.
\]
对于 \(s=0\)，零收缩层给出 \(A_0\le1\)。由总和及分部求和有
\[
  0=v^1=1-A_0+\sum_{m=1}^r\frac{r+1}{m(m+1)}(-P_{m-1}).
\]
故 \(A_0=1,\ A_m=0\) 对 \(1\le m\le r+1\) 成立。此步是维数间的有理数计算。

\(r=1\) 时 (10) 的中间项为零。\(r\ge2\) 时，取多项式环 \(Q\) 到 \(A\) 的满射，核为 \(H\)，令 \(\mathfrak n\) 为原点极大理想。由 \(H\subseteq\mathfrak n\)，\(V_1=\operatorname{Tor}_1^Q(A,k)\cong H/\mathfrak nH\)。若该维数小于二，局部化到原点后 \(H\) 为主理想或零。它包含两个不同变量的充分高次幂，且为真理想，在这个唯一分解整环中不可能。故 \(h_1\ge2\)。所用互反性仅需 \(h_p=h_{r-p}\)，这已由 Koszul 配对给出。

用数列的分子 \(P_x(t)\) 及反向数列 \(y_n=x_{-1-n}\)，有 \(P_x(t)=-t^{d_0-1}P_y(t^{-1})\)。另一方面 \(P_x(S)x\) 的第 \(n\) 项是 \(L(S^n x,x)\)，故它的分子为 \(1\)。在 \(D\) 的最小正根 \(\rho\) 处得 \(P_x(\rho)P_x(\rho^{-1})=1\)，与两向非负性给出的 \(P_x(\rho),P_y(\rho)\ge0\) 矛盾。前篇复核 §2.2 的证明对重根也成立。这排除了所设的 \(M\)。合冲轨道上的砖有 \(\dim\operatorname{Ext}^1_A(M,M)=r\)，故没有例外的刚性稳定砖。

普通稳定等价的结论可直接用[前篇复核 §3](稳定AR猜想-偶数压缩情形的复核-综合.md)。若采用原文后补 §7 的路线，我也核对了 [Koenig–Liu, *Simple-minded systems in stable module categories*, Definition 2.1、Lemma 2.3(2)、Theorem 3.2](https://arxiv.org/pdf/1009.1427) 及定义前的扩张操作。该定义允许从 \(\mathfrak e(A)\) 取项。此处 \(A\) 自入射，唯一单模到 \(\mathfrak m\) 的 socle 嵌入非分裂且稳定非零，排除了以投射模为中项的相应几乎可裂列，故额外项不影响三角扩张生成。对右模可用于相反代数。

## 7. 两个区分条件的例子与符号检验

### 7.1. 仅 \(t=a\) 可用，且关联分次不是 Gorenstein

取任意特征的
\[
          A=k[x,y]/(x^3 y,\ y^4-x^5),\qquad a=3.
\]
由 \(x^8=x^3y^4=0\)，一组基为
\[
     1,x,\ldots,x^7,\qquad x^iy^j\ (0\le i\le2,\ 1\le j\le3).
\]
例如以 \(y\) 优先的字典序，三个首项 \(x^3y,y^4,x^8\) 的重叠均化为零。约化单项式不降低总次数，故根基 Hilbert 函数为 \((1,2,3,4,3,2,1,1)\)。普通 socle 是 \(kx^7\)，因为 \(x^2y^3\) 乘 \(y\) 仍给 \(x^7\)。但 \(x^2y^3\) 及 \(x^7\) 在关联分次上给出不同的 socle 元。

直接相乘得到
\[
 \begin{aligned}
 (0:\mathfrak m^3)&=\langle x^5,x^6,x^7,xy^3,x^2y^2,x^2y^3\rangle
                                  \subseteq\mathfrak m^4,\\
 (0:\mathfrak m^4)&=\mathfrak m^4+\langle y^3,xy^2,x^2y\rangle
                                  \not\subseteq\mathfrak m^4 .
 \end{aligned}
\]
因 \(\mathfrak m^8=0\)，原式 (1) 对 \(t=a\) 成立，对 \(t=a+1\) 失败。这里确实要用第 83 篇的截面选择，不能直接换成第 82 篇按一个系数次数集中处理所有中间同调的证明。

### 7.2. 只保留 (4) 而删除 (5)，消元后会多出最高次分量

以下只测试消元等式，不假设测试复形正合。令 \(Q=k[x,y,z,w]\)，取线性泛函 \(\lambda\) 在下列五个单项式上等于 \(1\)，在其余所有单项式上为零，
\[
                 x^2y^2z,\quad z^5,\quad zw^4,\quad x^2w^3,\quad y^2w^3 .
\]
置 \(A=Q/\{f:\lambda(fQ)=0\}\)。所得代数交换、分次、局部，且由定义有完美乘法配对。用系数泛函的记号列出二次单项式乘三次单项式时非零的列，每个表内值均为 \(1\)。

| 二次项 | 相配的三次项 | 二次项 | 相配的三次项 |
|---|---|---|---|
| \(x^2\) | \(y^2z,w^3\) | \(y^2\) | \(x^2z,w^3\) |
| \(z^2\) | \(z^3\) | \(w^2\) | \(zw^2,x^2w,y^2w\) |
| \(xy\) | \(xyz\) | \(xz\) | \(xy^2\) |
| \(yz\) | \(x^2y\) | \(xw\) | \(xw^2\) |
| \(yw\) | \(yw^2\) | \(zw\) | \(w^3\) |

十行独立，故 Hilbert 函数为 \((1,4,10,10,4,1)\)，\(a=2,\ t=3\) 是 (1) 中可用的参数，\(I=\mathfrak m^3,\ T=J^2=\mathfrak m^4\)。在 \(A\) 中有
\[
        x^3=y^3=xz^2=yz^2=wz^2=0,\qquad z^4=x^2y^2,\qquad z^5\ne0 .
\]
这同时给出 \(\mathfrak m I=J^2,\ JI=S_A\ne0\)。在 Koszul 复形中取
\[
       v_x=x^2 e_x,\qquad v_y=y^2 e_y,\qquad v_w=z^2 e_w .
\]
它们的类对应三个独立三次关系 \(x^3,y^3,wz^2\)，故可同时选为 \(j(V_1)\) 的基向量之一组。令
\[
      c=z^3 e_z\wedge e_x\wedge e_y,\qquad
      \partial c=z^4 e_x\wedge e_y=v_xv_y,\qquad
      c\,v_w=z^5 e_x\wedge e_y\wedge e_z\wedge e_w\ne0 .
\]
最后的号由 \(e_z\) 跨过两个向量得到。特别 \(c\) 在 \(IK\) 中，且 \(\partial c\) 在 \(J^2K\) 中，但 \(c\) 与 \(j(V)\) 不正交。

可以选择满足 (4) 且 \(h(v_xv_y)=c\) 的非正交数据。事实上，\(\partial c\) 是系数恰为四次的边界，所以不在 \(\partial(\mathfrak m^4 K)\)。沿理想链扩充 \(\partial F\) 的基时，可把它放在 \(\partial(\mathfrak m^3 K)\) 对应的新基元中，指定截面值为 \(c\)。先取此截面，再在圈中沿理想链选 \(j\)，并令 \(p\) 在截面像上为零。这给出同时适应各层的直和分解。§2.3 中关于次数的四项估计不依赖正交性，\(p(TK)\subseteq k\sigma\) 也成立。此时 \(pc=hc=0\)。

取 \(Z_4,Z_2,Z_0\) 各为 \(k\)，分别记基为 \(b_4,b_2,b_0\)，其余 \(Z_n=0\)。在 \(K\otimes Z\) 上以纯左外乘定义 \(u\)，
\[
  u(1\otimes b_4)=v_y\otimes b_2-c\otimes b_0,\qquad
  u(1\otimes b_2)=v_x\otimes b_0,\qquad
  u(1\otimes b_0)=0 .
\]
三个 \(Z\) 分量之间的下标增量均为偶数。于是 \(u^2\) 的唯一非零项为 \(v_xv_y\) 从 \(4\) 到 \(0\)，\(\delta u\) 恰为其负，\((\partial+u)^2=0\)。并且 \(hu=0\) 按系数成立，\(-c\) 正是原式 (8) 的 \(r_1\) 分量。

取中间项 \([v_w]\otimes b_4\)。若只保留 \(\alpha\) 的作用，所得为零，因为 \(v_y v_w=0\)，且 \(pc=0\)。实际却有
\[
       u(v_w\otimes b_4)=-c\,v_w\otimes b_0 .
\]
右边是非零最高同调代表，\(h\) 消去它，因而换为 \(\widetilde j\) 也没有其他项可消掉这个贡献。映射复形中同样可取从 \(b_4\) 到 \(b_4\) 的矩阵单位配外乘 \(v_w\)。没有以 \(b_4\) 为终点的 \(u\) 分量，右复合为零，左复合同上。即使没有收缩，\(\Psi\) 也会多出这一项。

这说明只靠 (4) 不能推出原文使用的两个消元公式。按原文 \(t=a+1\) 的正交选择，原像可改为 \(c-jp(c)\)，此处的 \(p\) 是正交投影所给的映射。其边界不变，仍在 \(IK\) 中，且与 \(j(V)\) 正交。原式 (5) 正好消去这个错误项。该有限复形只检验代数运算，没有充当完全分辨率或 SMS 的反例。

### 7.3. 独立计算的范围

用第一个例子的单项式基逐项约化，复核了结合律、两项零化理想和关联分次的两个 socle 元。对第二个例子以五个非零系数定义配对，分别在特征 \(2,3,5,7,11\) 计算各次配对的秩，并核对上述单项式关系。另按有序外幂基，以 \(1\le r\le4\) 的所有 \(F\)、外乘基、输入向量、单个生成元及 \(w\) 的两种奇偶，逐个比较 (C) 和 \(\delta B=L_{\partial c}\iota_F\otimes f\) 的矩阵值，共 \(36\,112\) 组输入。数值检验只用于查找符号或边界错误，上述一般证明不依赖这些计算。

## 8. 加强到最大有限正交族和有限弱 SMS

消元还给出比无自圈矛盾更强的结论。这里用原式 (1) 的假设，不预设生成性。

**命题。** 设 \(\mathcal V\) 是一组有限的两两稳定正交的稳定砖。若其中有一项不在 \(k\) 的合冲轨道上，则存在新的稳定砖 \(Y\)，使得
\[
   \underline{\operatorname{Hom}}_A(Y,V)=
   \underline{\operatorname{Hom}}_A(V,Y)=0
                       \qquad(V\in\mathcal V).
\]
因而这样的有限族可反复扩大。特别地，按包含关系极大的有限稳定正交砖族恰为 \(\{\Omega^n k\}\)。只要求单向检测所有非零不可分解稳定对象的有限弱 SMS，也恰为这些单项族。

证明的关键是把任意长的自扩张选成相容的形式变形，使其一般纤维成为所需的正交对象。先处理如何从一个变形得到这种对象。

### 8.1. 一阶不分裂的变形怎样给出新砖

令 \(R_0=k[[z]],\ K_0=k((z))\)，\(N\in\mathcal V\)。假设有有限自由 \(R_0\) 模 \(\mathcal N\)，带有 \(A\otimes_k R_0\) 模结构，满足
\[
 \mathcal N/z\mathcal N=N,\qquad \mathcal N S_A=0,\qquad
 0\longrightarrow N\xrightarrow{\ \cdot z\ }\mathcal N/z^2\mathcal N
    \longrightarrow N\longrightarrow0\quad\text{不分裂}.
                                                                         \tag{D}
\]
首箭由任取提升后乘 \(z\) 给出。以下取右模。

在固定底空间的表示簇上，普通 Hom 维数上半连续，而投射分解部分维数下半连续。为同时允许两个变量都变动，可取 \(A\) 的 Frobenius 对偶基 \(a_i,b_i\)，以 \(\lambda(a_i b_j)=\delta_{ij}\) 为约定。投射分解空间恰为
\[
 \operatorname{Hom}_k(L,L')\longrightarrow\operatorname{Hom}_k(L,L'),
       \qquad g\longmapsto\Big(v\longmapsto\sum_i g(va_i)b_i\Big)
\]
的像。事实上 \(v\mapsto\sum_i va_i\otimes b_i\) 是到自由右模 \(L_k\otimes_k A\) 的单射，\(L_k\) 表示只取底空间。右线性由对偶基恒等式给出，取第二因子的 \(\lambda\) 即得左逆。任一投射分解映射都可经该单射延拓，因为投射模内射。故上述公式给出全部投射分解映射，其矩阵项随模结构多项式变化。稳定 Hom 维数因而上半连续。这个证明不要求 \(\lambda(1)\ne0\)。

令 \(X=\mathcal N\otimes_{R_0} K_0\)。对 \(V\ne N\) 的旧标记，两个方向的稳定 Hom 在一般纤维上都为零。对 \(N\) 本身，若 \(\underline{\operatorname{Hom}}_{A_{K_0}}(N_{K_0},X)\ne0\)，则普通 Hom 的一般维数至少为
\[
         1+\dim_k \mathcal P_A(N,N)=\dim_k\operatorname{End}_A(N).
\]
这是因为投射分解部分在一般纤维的秩不小于特殊纤维。普通 Hom 的上半连续性迫使取等。令 \(\mathcal H=\operatorname{Hom}_{A_{R_0}}(N\otimes R_0,\mathcal N)\)。这是有限自由 \(R_0\) 模，且 \(\mathcal H/z\mathcal H\to\operatorname{End}_A(N)\) 单，因为落在 \(z\mathcal N\) 中的同态可以除以 \(z\)。由等维性它满，故恒等态射可以提升。该提升模 \(z\) 可逆，遂为同构，与 (D) 矛盾。从 \(\mathcal N\) 到常值族的方向完全相同，因而这两个稳定 Hom 也都为零。

再由 \(\mathcal N S_A=0\)，\(X\ne0\) 且无投射项。故一般稳定端环维数至少为一，另一方面不超过特殊点的一，恰为一。在 \(\operatorname{Rep}_{\dim N}(A/S_A)\) 上，要求两个方向的上述稳定 Hom 都为零、稳定端环维数至多为一，是有限个开条件。它们的交有 \(K_0\) 点，故非空。由 \(k\) 代数闭及弱零点定理，它有 \(k\) 点。这个 \(k\) 点对应一个无投射项的非零模，稳定端环为 \(k\)，就是所需新砖。这里无须把形式幂级数代入某个非零的 \(k\) 中的值。

### 8.2. 为轨道外的砖构造 (D)

取 \(M\in\mathcal V\) 不在 \(k\) 的合冲轨道上。将它和全族作同一合冲不改变稳定正交性。若在移动后的族上构造出所需新砖，最后施逆移位并取无投射项代表即可。

**第一种情形。** 某个合冲 \(N=\Omega^n M\) 有非零的 \(N\to k\to N[1]\) 类。写 \(u:N\to k,\ v:\mathfrak m\to N\) 为它的两个代表。由前篇复核 §4.2，\(uv=0,\ v(S_A)=0\)。这两式只用稳定砖和轨道外条件。取 \(N\otimes_k R_0\) 的底空间，把 \(x\in\mathfrak m\) 的右作用改为
\[
                   m*x=mx+z\,u(m)v(x).
\]
对 \(x,y\in\mathfrak m\)，因 \(u(N\mathfrak m)=0,\ uv=0\) 及 \(v(x)y=v(xy)\)，有 \((m*x)*y=m*(xy)\)。单位照旧作用，且 \(S_A\) 消去全族。模 \(z^2\) 的扩张正是沿 \(v\) 推出再沿 \(u\) 拉回的类，故满足 (D)。

**第二种情形。** 每个合冲上的上述复合均为零。于是 §3.1 所需的一次部分成立，对 \(N=M\) 可完整执行 §§2–5 的消元，无须对这一步假定刚性或完整生成。由稳定砖条件仍有 \(u^0=1,\ v^0=u^{-1}=0\)。若 \(v^1=0\)，§6 的双向数列矛盾原样适用。因此 \(v^1>0\)。

选非零类的圈代表 \(g_1\in J\mathcal C^1\)。递归选 \(g_l\in J\mathcal C^1\) 使
\[
       [d,g_l]=-\sum_{i=1}^{l-1}g_i g_{l-i}\qquad(l\ge2).              \tag{E}
\]
右端在 \(J^2\) 中且为圈。具体地，将 \([d,-]\) 逐项作用，用各低阶方程后两份有序三重乘积和的号相反。由 §5.3 可解。每个层距只选择一次 \(g_l\)，于是
\[
               \mathcal D=d+\sum_{l\ge1}z^l g_l,\qquad
               \mathcal D^2=0
\]
在各 \(P_n\otimes_k R_0\) 上成立。每个系数都只涉及有限和。置 \(\mathcal N=\operatorname{coker}\mathcal D_1\)。它模 \(z\) 为 \(N\)，且无 \(z\) 挠。若 \(zv=\mathcal D_1w\)，则 \(\bar w\in\ker d_1=\operatorname{im}d_2\)。取提升 \(w'\) 使 \(w-\mathcal D_2w'=zw''\)，便有 \(v=\mathcal D_1w''\)。故 \(\mathcal N\) 有限自由。

对每个 \(l\)，模 \(z^l\) 的复形在 \(A\) 上是以原分辨率为对角块的有限三角复形，按幂次的各层正合，故整体正合。其微分各个块的系数都在 \(\mathfrak m\)，故 \(\mathcal N/z^l\mathcal N\) 是一个自由 \(A\) 模的根基中的子模，由 \(S_A\) 消去。对所有 \(l\) 取交，得 \(\mathcal N S_A=0\)。最后模 \(z^2\) 时，两层扩张由 \(-(g_1)_1\) 投到 \(N\) 的类给出，正是所选非零类差一个总号。这个构造也满足 (D)。

至此两种情形均得到新砖。任意有限次扩大后仍含最初的轨道外砖，故可继续扩大。另一方面 \(k\) 双向检测全部非零无投射项模，移位后也成立，故含轨道上标记的稳定正交族只能是该单项族。这证明了命题。它没有对无限弱正交族作计数断言。

## 9. 去掉 (1) 中额外的零化理想假设

**定理。** 仍设 \(A\) 为代数闭域上有限维交换局部自入射代数，\(r\ge1\)。只假设存在 \(a\ge2\) 满足
\[
 \boxed{\qquad
 \operatorname{Sym}^q U\xrightarrow{\sim}
       \mathfrak m^q/\mathfrak m^{q+1}\quad(0\le q\le a),\qquad
                     \mathfrak m^{3a}=0 .
 \qquad}                                                               \tag{F}
\]
则原文的全部结论以及本文 §8 均成立。特别包含没有二次关系且 \(\mathfrak m^6=0\) 的情形。本节不再假设 \((0:\mathfrak m^{a+1})\subseteq\mathfrak m^{a+1}\)。它在 (F) 下确实可能失败，见 §9.6。

若 \(r=1\)，直接用 \(A=k[x]/(x^N)\) 的单列模计算。长度 \(l\) 的非投射不可分解模的稳定端环维数为 \(\min(l,N-l)\)，只可能由 \(k,\Omega k\) 给出砖。以下 \(r\ge2\)。

### 9.1. 先从低次无关系推出两个包含式

本节记
\[
  J=\mathfrak m^a,\qquad L=\mathfrak m^{a+1},\qquad
  T=(0:J),\qquad I=(0:L).
\]
对任意 \(x\in\mathfrak m\setminus\mathfrak m^2\)，乘 \(x\) 给出
\[
                   I/(I\cap J)\longrightarrow T/(T\cap L).            \tag{G}
\]
确实 \(xI\subseteq T\)，且 \(xJ\subseteq L\)。这映射单，因为若 \(u\notin J\) 的首项次数为 \(q<a\)，则 \(xu\) 的 \(q+1\) 次项是多项式环上两个非零首项的积，不能落入 \(L\)。两空间等维，因为
\[
  \dim (I+J)/J=\dim J^\perp-\dim (I+J)^\perp=\dim T/(T\cap L).
\]
故 (G) 对每个这样的一次元都是同构。取两个一次部分线性独立的 \(x,y\)。若上述公共维数为正，则 (G) 对 \(x+cy\) 的行列式是 \(c\) 的正次多项式，首项系数是 \(y\) 对应的非零行列式，必有根，矛盾。所以
\[
                         I\subseteq J,\qquad T\subseteq L.             \tag{H}
\]
这个结论只用到低次无关系和 Frobenius 对偶。特别地，只要 \(g\le3a-2\)，原文取 \(t=a\) 已经够用。余下要处理的是 \(g=3a-1\)，以下统一证明。又 \(J^2\ne0\)，否则 \(J\subseteq T\subseteq L\) 矛盾。

### 9.2. 用交与和取代不可比较的两个理想

令
\[
        D=I\cap L,\qquad G=I+L,\qquad
        F=J^2\cap(0:\mathfrak m^{a-1}).
\]
本节中的 \(D,G,F\) 均为理想，只在本节采用这组字母。由 (F)、(H) 得
\[
 \begin{gathered}
  S_A\subseteq F\subseteq J^2\subseteq T\subseteq D\subseteq G
                  \subseteq J\subseteq\mathfrak m^{a-1},\\
       G^\perp=D,\qquad D^\perp=G,\qquad
       \mathfrak m^{2a-1}\subseteq D,\qquad JG\subseteq F .
 \end{gathered}                                                        \tag{I}
\]
其中 \(J^2\subseteq T\) 用 \(J^3=0\)，\(\mathfrak m^{2a-1}\subseteq I\) 用 \(\mathfrak m^{3a}=0\)，并且 \(2a-1\ge a+1\)。最后 \(JI\subseteq S_A\) 而 \(JL=\mathfrak m^{2a+1}\) 被 \(\mathfrak m^{a-1}\) 消去，故 \(JG\subseteq F\)。特别 \(G^2\subseteq F\)，但一般 \(G^2\ne0\)。

按 §2.2 对 \(DK\subseteq GK\) 选择提升 \(j\)。具体地，先对 \(H(DK)\) 在 \(E\) 中的像取 \(DK\) 中的圈代表，再补到 \(H(GK)\) 的像，最后对剩余正次的类取 \(JK\) 中的圈代表。前两个像互为正交补，因为 \(DK\) 的对偶是 \(K/GK\)，且 \(E\to H(K/GK)\) 的核为 \(H(GK)\) 的像。取 \(jp\) 为正交投影，则 \(jp\) 保持 \(DK,GK\)。其余层也保持，因为 \(p(TK)\subseteq k\sigma\) 且 \(p(\mathfrak m K)\) 没有单位分量。此处没有要求同时保持 \(IK,LK\)。

按 (I) 取适应的截面 \(b\) 和同伦 \(h\)。由 (A) 及以下四项边界原像估计，
\[
 \begin{array}{ll}
 B(K)\cap JK\subseteq\partial(\mathfrak m^{a-1}K),&
 B(K)\cap DK\subseteq\partial(JK),\\
 B(K)\cap J^2K\subseteq\partial(IK)\subseteq\partial(GK),&
 B(K)\cap FK\subseteq\partial(TK),
 \end{array}
\]
得到
\[
    h(JK)\subseteq\mathfrak m^{a-1}K,\quad h(DK)\subseteq JK,\quad
    h(J^2K)\subseteq GK,\quad h(FK)\subseteq TK.                        \tag{J}
\]
前两项只用 \(D\subseteq L\) 和多项式环上的消去。第三项用 \(IK\) 与 \(K/LK\) 对偶，因 \(J^2\mathfrak m^a=0\) 而成立，不要求 \(I\subseteq L\)。第四项用 \(TK\) 与 \(K/JK\) 对偶，因 \(F\mathfrak m^{a-1}=0\) 而成立。这里的 \(h(DK)\subseteq JK\) 代替了原来的 \(h(LK)\subseteq JK\)。

### 9.3. 使 \(h(J^2K)\) 自身也两两正交

新问题是 \(G^2\) 未必为零，故原来由 \(I^2=0\) 消去的某些乘积现在需另行处理。我们可以在不改变 \(j,p\) 和 (J) 的条件下保证
\[
             h(J^2K)\perp j(E),\qquad h(J^2K)\perp h(J^2K).             \tag{K}
\]
第一式已由正交投影和 \(ph=0\) 给出。证明第二式时，写 \(B=B(K)\)，令
\[
       C=B\cap J^2K,\quad C_0=C\cap\partial(DK),\quad B_G=B\cap GK.
\]
现有 \(C\subseteq\partial(GK)\)，\(b(C)\subseteq GK\)，\(b(C_0)\subseteq DK\)，所以 \(b(C_0)\) 已与 \(b(C)\) 正交。取齐次 \(c_1,\ldots,c_m\in C\) 代表 \(C/C_0\) 的基，记 \(b_i=b(c_i)\)。\(B_G\) 在配对下能任意指定对这些 \(b_i\) 的值。事实上
\[
                 B_G^\perp=\ker\partial+DK .
\]
若 \(\sum_i a_i b_i\) 在此正交补中，取 \(\partial\) 就得到 \(\sum_i a_i c_i\in C_0\)，故所有 \(a_i=0\)。这证明所需的满射，且可逐外幂次数使用。

将 \(b_i\) 改为 \(b_i+q_i\)，其中 \(q_i\in B_G\) 与 \(b_i\) 同次。\(B_G\) 自身两两正交，且与所有圈正交。令 \(\langle-,-\rangle\) 为 \(K\) 上的配对，指定
\[
 \langle q_i,b_j\rangle=
 \begin{cases}
  -\langle b_i,b_j\rangle,&i<j,\\
  0,&i>j .
 \end{cases}
\]
对角在特征非二时取 \(-\langle b_i,b_i\rangle/2\)。在特征二时取零即可，因为 \(b_i\) 的外幂次数为正，特征二下每个正外幂次数的元素平方为零。由分次对称性，新向量两两正交。它们与 \(b(C_0)\) 仍正交，仍在 \(\ker p\cap GK\)，且边界未变。

为说明这种修正可以作在整个截面上，先在 \(\partial(DK)\) 中沿较小各层取基，再把 \(c_i\) 添入，补成 \(\partial(GK)\) 的基，最后补到全部 \(B\)。只在所列 \(c_i\) 上修改旧截面。这样仍保持整条 (I) 对应的原像条件。用新截面按 §2.3 重新定义 \(h\)，由 (A) 有 \(h(J^2K)\subseteq b(C)\)，即得 (K)。

### 9.4. 换基和零伦需作的改动

式 (B) 仍成立。连续各步的 \(q\) 和误差依次落在
\[
\begin{array}{c|c}
 q & u'-u_0\\ \hline
 \mathfrak m^{a-1}&\mathfrak m^{2a-1}\subseteq D\\
 J&J^2\\
 G&JG\subseteq F\\
 T&0
\end{array}
\]
故 (J) 保证仍可作到 \(hu=0\)。

对 \(\widetilde H_i=H_i+\eta\)，现在不能直接调用 \(h(LK)\subseteq JK\)。先把 \(\eta\) 改到 \(\mathfrak m^{a-1}\)。若最低次数为 \(1\le j<a-1\)，则由 \(\delta\eta=-[u,H_i+\eta]\) 在 \(J\) 中，知其首项为一次微分的圈。该处无同调，故可减去 \([d,\theta]\)，其中 \(\theta\) 的总上同调次数为 \(-2\)，系数在 \(\mathfrak m^{j-1}\) 中，\(\delta\theta\) 消去首项，\([u,\theta]\) 不会引入低项。这保持零伦等式。\(a=2\) 时无需此步。于是
\[
               [u,\eta]\in\mathfrak m^{2a-1}\subseteq D,
                    \qquad h[u,\eta]\in J.
\]
现在 §3.3 的 \(\eta'\) 论证可照用，得到 \(pu\) 的 \(V\) 部分 \(\alpha\) 无收缩。仍写
\[
           u=j\alpha+u_*+r_1+r_2,\qquad r_1=-h((j\alpha)^2).
\]
这里 \(u_*\in S_A,\ u-j\alpha\in G,\ r_1\in h(J^2K)\) 逐外乘系数成立，\(r_1\) 不含收缩，且 \(hr_1=0\)。由于 \(u^2-(j\alpha)^2\) 在 \(JG\subseteq F\) 中，\(r_2\) 在 \(T\) 中。

### 9.5. 消元的每个可能新增项

由 (I)、(J)，\(hR\) 依次将所有系数送入
\[
              \mathfrak m^{a-1},\quad J,\quad G,\quad T,\quad 0.
\]
两种消元仍然有限。比较 §§4–5，只有下述地方需要变动。

* 对原分辨率的中间项，第一次修正 \(hu j(V)\) 的各外乘系数在 \(h(J^2K)\) 中。再乘 \(j\alpha\) 或 \(r_1\) 时，(K) 的两条正交性分别使最高外幂的投影为零。较低外幂由于乘积在 \(J^2\subseteq T\) 中而投影为零。这里 \(p\) 是正交投影，所以即使最高外幂的系数本身不在 \(S_A\)，其投影仍由与 \(1\) 的配对给出。因而原式 (10) 不变。
* 对 \(X\to Y\)，第一次 \(R\) 若用 \(u_*,r_2\)，由 \(T\subseteq D\) 及 (J)，经过 \(h\) 后在 \(J\) 中，第二次 \(R\) 后没有 \(V\) 分量。若用 \(r_1\)，现在它可能不在 \(L\) 中。但 \(r_1\) 不含收缩，且 \(hr_1=0\)。故它与 \(j\alpha\) 一样，第一次 \(hR\) 后的非零项必已严格减少收缩数，系数在 \(\mathfrak m^{a-1}\) 内。下一次若用可能带收缩的 \(u_*,r_2\)，系数在 \(\mathfrak m^{a-1}T\subseteq S_A\)，不贡献 \(V\)。其余项不再增加收缩数。
* 对 \(Y\to W'\)，第一次 \(R\) 只有 \(j\alpha,r_1\) 可能有作用。经过 \(h\) 后各系数在 \(h(J^2K)\) 中，收缩数未增加。第二次 \(R\) 可能比原证明多用 \(r_1\)。若没有收缩击中外乘系数，来自 \(j\alpha\) 的项由 (K) 的第一式消去，来自 \(r_1\) 的项由第二式消去。若有击中，则收缩数已下降。后续各项仍为零，因为第二次 \(hR\) 后已在 \(T\) 中。

至此 \(\Phi,\Psi\) 的相邻商同原式 (11) 所用者一致。对 \(J^2\) 中的圈 \(w\)，有 \(\widetilde h w\in G\subseteq J\)。故用 §5.3 最后的简化，\(p(w-D_{\mathcal C}\widetilde h w)=pw-pR\widetilde h w\) 只在 \(W'\) 中，因为 \(R(G)\subseteq F\subseteq T\)。这里 \(D_{\mathcal C}=[d,-]\)。照旧可在 \(J\) 中取原像。没有使用 \(JG=0\) 或 \(G^2=0\)。

§6 的计数和刚性结论、§8 的变形论证由此均可用，证得定理。

### 9.6. 新范围与第一处边界

取
\[
               A=k[x,y]/(x^2y,\ y^3-x^4).
\]
由 \(x^6=0\)，可取基 \(1,x,\ldots,x^5,y,xy,y^2,xy^2\)。两个关系的唯一非平凡重叠给 \(x^6\)，约化不降低总次数。socle 是 \(kx^5\)，根基 Hilbert 函数是 \((1,2,3,2,1,1)\)。故满足 (F) 的 \(a=2\)。取 \(t=2\) 时 \(\mathfrak m^5\ne0\)，取 \(t=3\) 时 \(xy\in (0:\mathfrak m^3)\setminus\mathfrak m^3\)，且 \((xy)^2=x^2y^2=0\) 而 \((xy)y^2=x^5\ne0\)，其中 \(y^2\) 也属于 \((0:\mathfrak m^3)\)。因此原文 (1) 不成立，且 \(I^2\ne0\)。上面的两两正交修正处理的正是这种乘积。

若只把 \(\mathfrak m^{3a}=0\) 放宽到 \(\mathfrak m^{3a+1}=0\)，就不能沿用本文的理想估计。以 \(k[x,y]/(x^{a+1},y^{2a+1})\) 为例，前 \(a\) 次无额外关系，socle 次数为 \(3a\)。\(y^{2a}\in J^2\)，却有 \(x^a y^{2a}\ne0\)，故 \(J^2\not\subseteq T\)。此时 \(VV\subseteq k\sigma\) 以及映射复形的三项消元均需另作验证。这个例子只否定上述理想包含式，并不否定计数结论。
