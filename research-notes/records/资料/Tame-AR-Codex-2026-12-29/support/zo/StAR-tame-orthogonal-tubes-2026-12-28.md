# 在其余管允许非零配对时选取部分管

项目 2，2026 年 12 月 28 日。研究证明，待独立复核。底域代数闭，$A$ 为有限维基本 tame 自入射代数，取表示无限连通块，$\mathcal T=\underline{\operatorname{mod}}A$，$H$ 为稳定 Hom，$h=\dim H$，$\Sigma=\Omega^{-1}$，$\mathbb S=\Sigma\tau$。$F$ 记模无限根基的有限路径空间。只用已知端的三角结构。

## 1　选管及补全

对稳定周期管 $C$ 记 $N_l(C)$ 为准长 $l$ 的整轨和，$\chi_C(f)=\lim_l\operatorname{rk}H(N_l(C),f)/l$，$b_C(X)=\chi_C(1_X)$。取非空的一批管 $\mathcal U$，同时用此字母记加性闭包，要求

* $\mathcal U$ 在 $\Omega^{\pm1}$ 下封闭。
* 对 $C,D\in\mathcal U$ 及 $V\in D$，有 $b_C(V)=0$，包括 $C=D$。

这是选管**内部**的要求。按 [tame 第 170 稿 §§1–2](../../tame/170-all-periodic-slots.md)，等价于两边无限根基之间的 Serre 配对在 $\mathcal U$ 内恒零。其证明是有限路径从高处前接纯下降仍非零，故无限根基的对侧正交补仍在无限根基内。对管口按轨道求和，其余维为 $b_C(V)$，非负项逐个为零，再用网格加性。于是有
\[
 h(U,V)=\dim F(U,V)+\dim F(V,\mathbb S U)\quad (U,V\in\mathcal U).
 \tag{1}
\]
允许外面的周期对象在这两项之外有严格正的余项。

**补全引理。** 所有选管给出的 $\chi_C$ 只有有限多个不同值。加入所有具有同一 $\chi_C$ 的管仍满足两条要求。每种函数都有无限多条实际齐次管实现，给定有限批箭，可以在实现它的齐次口处同时取到这些箭的一般秩，且可避开有限多个管。

证明。[原始管稿](StAR-tame-primitive-tube-2026-12-28.md) §§2–6 中直到得到一个占优的一般状态 $y$，只用 $b_C(\tau V_l)=0$，$V_l$ 是该管准长 $r_C l$ 的单项。特别是 $h(\Omega V_l,V_l)=l(1+[\Omega C=C])$ 和经固定对象复合的 $l+O(1)$ 上界仍成立。故 $\chi_C$ 由某固定顶与根基的满射空间 $F_y$ 的一般箭秩给出。一般项不可分解，轨道余维一。此处不要求它与每个周期对象一般正交。

取两条选管 $C,D$ 及其状态 $y,z$。对每个 $C$ 的口 $W$ 及它的相邻移位 $W'$，$b_D(W')=0$，因此对一般 $G_z$ 有 $H(W',G_z)=0$，用 Serre 对偶并同时选有限多个口即可。故 $b_C(G_z)=b_C(\Sigma G_z)=0$。固定这样的 $G_z$，一般 $G_y$ 满足 $H(G_y,G_z)=H(G_y,\Sigma G_z)=0$。可构造性给出独立一般参数上的消失，含同一状态的两次独立取值。由[范围核查 §2](StAR-tame-domestic-audit-2026-12-28.md)的直和微分和唯一分拆，所有出现的状态列整独立，因而有限。

若 $C',D'$ 与 $C,D$ 分别给出同一函数，则 $b_{D'}$ 在 $C$ 及其全部移位上为零。由 (1) 之前的余项非负和 Serre 对偶，$b_C$ 在 $D'$ 上亦为零，从而 $b_{C'}$ 也如此。移位对函数按箭的反向移位置换，故可补全。最后由 [tame 第 171 稿 §§1–5](../../tame/171-family-jets.md) 或[一般管口稿 §§2–4](StAR-tame-generic-mouths-2026-12-28.md)，一般状态的一片开集给实际齐次管口，其**整管**函数正是一般值。前者逐阶横截变形的证明在最后一段前不使用 (B)，后者的形式弧论证仅在末段推出 (B) 时使用对全部周期对象的消失。对每批有限测试再取一般位置即可。无须共同避开无穷多个坏集。

以下将 $\mathcal U$ 补全，把函数去重记为 $\chi_i$，$b=(b_i)_i$，令 $\mathcal V$ 为不含 $\mathcal U$ 项的对象。并记
\[
 \mathcal W=\{X\in\mathcal V:b(X)=0\}.
\]
由整层公式，$\mathcal W$ 恰为与 $\mathcal U$ 双向稳定正交的对象全子范畴。因 $\mathcal U$ 移位封闭，$\mathcal W$ 是厚子范畴。允许它非零。

## 2　商和配对

在 $\mathcal V$ 上置 $I(X,Y)=\{f:\chi_i(f)=0\ (\forall i)\}$。扩充到 $\mathcal T$ 上的理想，令 $D=H/I$，源为行，
\[
 \begin{array}{c|cc}
 D&\mathcal V&\mathcal U\\\hline
 \mathcal V&H/I&H\\
 \mathcal U&0&F
 \end{array},\qquad
 J(X,Y)=I(Y,\mathbb S X)^\perp,\qquad
 e(X,Y)=h(X,Y)-d(X,Y)-d(Y,\mathbb S X),
 \quad d=\dim D .
 \tag{2}
\]
则 $J\subset I$，$e=\dim I/J\ge0$，$IJ=JI=0$。有一侧在 $\mathcal U$ 时 $J=I$。两侧在 $\mathcal V$ 时 $J=[\mathcal U]$。

核查细节。若 $f:X\to Y$ 的两端在 $\mathcal V$，任一选管有
\[
 \operatorname{rk}H(N_l(C),f)
 =l\chi_C(f)-\sum_j\min(l,j)[\Omega\operatorname{Cone}(f):C_j].
 \tag{3}
\]
这是 [tame 第 165 稿 (1)](../../tame/165-tube-ranks.md)，因为 $X,\Omega Y$ 没有所选管项。于是 $I$ 的箭在所有所选管上求值都为零，反向取极限。以 Serre 对偶得到 $J=[\mathcal U]$，且经 $\mathcal U$ 的箭显然在 $I$ 内。若一端在 $\mathcal U$ 则直接用 (1)。[含扭对象稿 §1](StAR-tame-torsion-exact-2026-12-28.md) 验证理想性的复合论证只用这两个事实和不同分支间的箭属于无限根基，完全适用。由对偶关系得 $IJ=JI=0$。所有这些理想都在 $\Omega,\tau$ 下封闭。

若 $X\to Y$ 在 $\mathcal V$ 中且锥属 $\mathcal U$，则
\[
 e(X,Z)=e(Y,Z),\qquad e(Z,X)=e(Z,Y).
 \tag{4}
\]
确实它在全部一般求值上可逆。$I(Y,Z)\to I(X,Z)$ 满，因为 $I$ 消掉从该锥的前一移位来的箭，原三角给出提升，而任何提升仍一般为零。核经锥。$J(Y,Z)\to J(X,Z)$ 满，因为其对偶是 $D(Z,\mathbb S X)\to D(Z,\mathbb S Y)$ 的单射。第二变量用 $e(X,Y)=e(Y,\mathbb S X)$。有一端在 $\mathcal U$ 时自动成立。

## 3　有限次插值，不取评价后对象的一般同构类

给一批互不同构的实际齐次口 $\Gamma\subset\mathcal U$，对 $X\in\mathcal V$ 作三角
\[
 L_X=\bigoplus_{G\in\Gamma}G^{h(G,X)}
       \longrightarrow X\xrightarrow{q_X}X'\xrightarrow{\delta_X}\Sigma L_X
 \tag{5}
\]
首箭为全基评价。则 $X'\in\mathcal V$，$b(X')=b(X)$。事实上 $q_X$ 在所有一般处可逆。对任一所选管口 $W$，$H(W,G)$ 只有同构和几乎消失项。前者的评价给全基，后者后接到 $X$ 为零。悬移后的评价同样计算，给 $h(W,X')=h(W,X)$。对于非齐次 $W$，到 $L_X$ 及其悬移的两空间均零。逐管用整口公式即可排除 $X'$ 的全部 $\mathcal U$ 项。特别 $X'$ 可以有其余周期直和项，且无需它随参数一般恒定。

记 $t_\Gamma(X,Y)$ 为 $H(X,Y)$ 在这批口上的联合矩阵像的 $k$ 维数，$\epsilon(X,Y)=d(X,Y)-d(Y,\tau X)$。则
\[
 d(X',Y)=d(X,Y)-t_\Gamma(X,Y),\qquad
 \epsilon(X',Y)=\epsilon(X,Y)-\sum_{G\in\Gamma} h(G,X)h(G,Y).
 \tag{6}
\]
第一式用三角及 $q_X$ 一般可逆。第二式可核对另一变量
\[
 d(Y,X')-d(Y,X)=\sum_G h(G,X)h(G,Y)-t_\Gamma(X,\tau Y).
\]
这里 $H(Y,X')\to H(Y,\Sigma L_X)$ 杀 $I$，因 $\Sigma G=\mathbb S G$ 且 (3) 检出。核为从 $X$ 来的箭，下一箭秩由对偶为 $t_\Gamma(X,\tau Y)$。将此式的 $Y$ 换成 $\tau^{-1}Y$ 并用 $\tau G=G$ 及 $\tau X'$ 是 $\tau X$ 同一批评价，得 (6)。

**同时插值。** 预先指定每个方向一个实际齐次口 $G_i$，允许它们依赖待检验的有限批箭。对 $X,Y\in\mathcal V$，存在另一批 (5) 给 $q_Y:Y\to Y'$，其口避开 $G_i$ 及相邻移位，且
\[
 H(X,Y')\longrightarrow
       \bigoplus_i\operatorname{Hom}_k(H(G_i,X),H(G_i,Y'))
                \quad\text{满射}.                                \tag{7}
\]
为证，先用 $\Gamma=\{G_i\}$ 得 $X'$。再选足够多实际一般口作 $Y'$，使 $d(Y',\tau X)=d(Y',\tau X')=0$。这由 (6) 第一式可行，因全部可选口上的交核为 $I$，有限维允许截成有限交。于是
\[
 t_\Gamma(X,Y')=d(X,Y')-d(X',Y')
 =\epsilon(X,Y')-\epsilon(X',Y')=\sum_i b_i(X)b_i(Y),
\]
正是目标维数。$H(G_i,q_Y)$ 是同构。由 (3) 取 $l=1$，任何箭在 $G_i$ 处的秩均不超过一般秩。因此逐方向在该处取得单射、满射或同构，就在一般处也取得相应性质。整个过程没有使用齐次对象在给定维数下只有有限多个同构类这一错误断言。


## 4　一般秩的商半单，无须假设选管检出一切

令 $\mathcal F=\operatorname{mod}\mathcal T$，$h_X=H(-,X)$。这是阿贝尔范畴，可表既投射又内射。每个有限表示函子是某个 $h_f$ 的像，取给定表示最后一箭的锥即可。$\chi_i$ 在这些像上为一般求值的维数，因只需为给定短列同时取有限批一般值，故为非负整值可加函数。

**结论。** $\mathcal Q=\mathcal F/\bigcap_i\ker\chi_i$ 半单。这里不要求 $\mathcal W=0$。以下证明替代[一般方向商稿](StAR-tame-direction-quotient-2026-12-28.md)中较长的自然变换论证所需的半单性部分，不以那篇稿为前提。

任一对象均是某 $h_f$ 的像在商中的像。可去掉 $f:X\to Y$ 两端的 $\mathcal U$ 项。对每个方向选一个实际口 $G_i$ 在 $f$ 处达到 $\chi_i(f)$。用 (7) 交换两端得 $q:X\to X'$ 和一支 $g:Y\to X'$，可在各 $G_i$ 上指定 $H(G_i,g)$ 为 $H(G_i,f)$ 在其像上的截面后接 $H(G_i,q)$，再任意延拓。则商中 $q$ 可逆，置 $u=q^{-1}g$，此处对象及箭都已取可表再过商。希望证明 $fuf$ 与 $f$ 秩相同。为免把分式的特殊值误认作一般值，可取矩阵
\[
                  a=\begin{pmatrix}q&gf\\ f&0\end{pmatrix}
                      :X\oplus X\longrightarrow X'\oplus Y.
\]
在每个 $G_i$ 上其秩为 $b_i(X)+\chi_i(f)$。由 (3)，$\chi_i(a)$ 至少这么大。在商中作初等行列消去，$\chi_i(a)=b_i(X)+\chi_i(fuf)$，故 $\chi_i(fuf)=\chi_i(f)$ 对全部 $i$ 成立。这里对商中箭的 $\chi_i$ 取像的可加函数值。

于是 $fu$ 在 $\operatorname{im} f$ 上诱导满自箭，因所有 $\chi_i$ 的和为严格正的整数长度界，故是同构。通过该同构的逆，$fu$ 就给 $\operatorname{im} f\subset h_Y$ 的收缩。因此每件对象都同构于商中某个可表的直和项。任一可表的子对象可先以 Serre 商的子商表示提升为原可表的子对象，原子对象是某 $h_f$ 的像，故上述证明使其分裂。任意直和项上的子对象也分裂，证毕。

## 5　哪些对象会破坏满性

有精确等价
\[
 \boxed{\qquad I=J\quad\Longleftrightarrow\quad\mathcal W=0 .\qquad} \tag{8}
\]
一向因为 $\mathcal W$ 中非零对象的恒等在 $I$ 内，$J$ 被 $I$ 消去。反向设 $\mathcal W=0$。若 $b(X)=b(Y)$ 且 $X,Y\in\mathcal V$，由 (7) 得 $X\to Y'$ 在各一般方向上均同构。其移位也如此。锥 $C$ 满足 $b(C)=0$，故在 $\mathcal U$ 内。由 (4) 得 $e$ 在任一变量仅依赖 $b$。

令 $S$ 为属于 $\mathcal V$ 的普通单模各一份之和。对每个方向，$b_i(S)>0$。确实每个实际齐次口都有普通单商，其箭稳定非零。$\mathcal U$ 中的普通单模的一般值为零，故给定方向在 $S$ 上一般值正。$d(S,S)=h(S,S)$，因 $\mathcal W=0$，故 $e(S,S)=0$。给定 $X\in\mathcal V$，取 $m$ 使 $b(X)\le m b(S)$。用 (7) 得 $X\to(S^{\oplus m})'$ 在各方向一般单，移位也一般单。其锥的 $\mathcal V$ 部分 $C_0$ 满足 $b(X\oplus C_0)=m b(S)$。于是
\[
             0=e(S^{\oplus m},S^{\oplus m})
                =e(X\oplus C_0,X\oplus C_0)\ge e(X,X)\ge0 .
\]
再取任意两对象的和即得 $I=J$。

即使 $\mathcal W\ne0$，同一构造仍把锥限制为 $\mathcal U\oplus\mathcal W$ 中的对象，但 (4) 只能直接消去 $\mathcal U$ 部分。下文区分两种情形。

## 6　不要求完全检出时，所有保留标号仍给三角矩阵

令 $\mathcal Z$ 为普通单模，或某普通加性稳定等价下对端全套非投射单模的原像，先剔除稳定孤立部分。也适用于满足下列性质的抽象系统。

* 正交稳定砖，$\nu$ 置换其项，$H(\mathcal Z,-)$ 检出非零对象。
* 对任意固定 $G$，若 $h(\mathcal Z,L)$ 有界，则 $h(G,L)$ 有界。对实际系统，把 $L$ 送到对端并取无投射项代表。此时 $h(\mathcal Z,L)$ 是普通底长，故内射包给出维数界。非线性加性等价也保持不可分解间的 $h$，因为它是把 Hom 视作源端局部自同态环模的长度，底域代数闭。抽象 sms 可用固定 $G$ 的有限生成滤过和逐次次可加性。
* 每条选管至少有一个口未被系统标号的区间覆盖。对实际系统，整层到全体标号的 $h$ 若有界，在对端就是顶长有界，故普通维数有界，与整层的稳定自同态维数至少为 $l r_C$ 矛盾。于是某个口对某标号有正余项。对 sms 同理用固定普通单模按系统的有限滤过。正交性和 [tame 第 170 稿 (2)–(4)](../../tame/170-all-periodic-slots.md) 说明该口不在任何标号区间。

写 $\mathcal Z_0=\mathcal Z\setminus\mathcal W$。即使 $\mathcal W\ne0$ 也有
\[
 \epsilon|_{(\mathcal Z_0,\Sigma\mathcal Z_0)}
       =\begin{pmatrix}U&*\\0&U\end{pmatrix},
 \qquad U\text{ 可同时重排为单位上三角}.                           \tag{9}
\]
这次允许 $\mathcal Z_0$ 里有来自**没有选中的管**的周期标号。

证明。置 $\mathcal E(X,Y)=J(X,\Sigma Y)=D(Y,\tau X)^*$。两项标号间 $D$ 为单位矩阵。$H(Z,\Omega Z')$ 由 Serre 对偶及 $\nu$ 稳定性知至多一维，非零时由几乎消失箭张成。故 $D(Z,\Omega Z')=D(\Omega Z',\tau Z)=0$，后一空间等于 $D(Z',\mathbb S Z)$。在 $\mathcal V$ 内一般求值杀掉几乎消失箭，在 $\mathcal U$ 内由 (1) 该箭属于无限根基。于是下左块为零。

在 $\mathcal U$ 内有空口，故 $\mathcal E(P,Q)=F(Q,\tau P)^*$ 的非零方向无圈。具体地，空口取零，区间写在 $1,\dots,r_C-1$ 内，$\tau$ 减一。若 $F(Q,\tau P)\ne0$，先降后升的有限路径给 $a(Q)\le a(P)-1\le d(Q)\le d(P)-1$。从 $\mathcal V$ 到 $\mathcal U$ 的 $\mathcal E$ 为零，故只须排除 $\mathcal V$ 侧的圈。

**排圈论证。** 若有圈，沿圈反向依次重复取 $A_1,A_2,\ldots$，各有非零 $\eta_n\in J(A_{n+1},\Sigma A_n)$。包括可能的自圈。令 $L_1=A_1$，$v_1=1$。逐次构造
\[
 L_{n-1}\longrightarrow L_n\xrightarrow{v_n} A_n
                     \xrightarrow{\delta_{n-1}}\Sigma L_{n-1},
 \qquad \delta_{n-1}\in J,\qquad
                  (\Sigma v_{n-1})\delta_{n-1}=\eta_{n-1}.
 \tag{10}
\]
每步 $L_n$ 仍在 $\mathcal V$。事实上 $\delta_{n-1}$ 经 $\mathcal U$ 分解且属于 $I$，故按 (3) 在所选口及所有移位上给零。于是每个整口和以及每个 $b_i$ 在该三角上均相加。两端没有 $\mathcal U$ 项，由整口公式中非负修正项知中间也没有。$D(A_n,\tau A_{n+1})\to D(L_n,\tau A_{n+1})$ 为单，因为 $v_n$ 在每个一般口处满。对偶即给下一步所需的 $J$ 中提升。

另一方面，在**原稳定范畴**逐步有
\[
                         h(\mathcal Z,L_n)=1 .
\]
取 $H(\mathcal Z,-)$。$H(\mathcal Z,A_n)$ 的一维由恒等给出，后接 $\delta_{n-1}$ 非零。前一边界是后接 $\Omega\delta_{n-1}$，它杀掉 $H(\mathcal Z,\Omega A_n)$，因为这些箭至多是几乎消失箭，而 $\Omega\delta_{n-1}\in J$ 不能是分裂单射，由 $J^2=0$。这就给出等式。但各步 $b(L_n)$ 相加，至少一个方向趋于无界，固定该方向的一个实际口 $G$ 就有 $h(G,L_n)$ 无界，矛盾。得 (9)。

因此在稳定对象的分裂群上乃至 $\epsilon$ 的数值商上，$2|\mathcal Z_0|$ 个类构成整直和因子。这里没有把缺掉的 $|\mathcal Z\cap\mathcal W|$ 项预设成系统无关。


## 7　完全检出时的总数定理

若 $\mathcal W=0$，则
\[
       \boxed{\quad 2|\mathcal Z|=\operatorname{rank}_{\mathbb Z}K_0(\mathcal T/I) .\quad} \tag{11}
\]
这里的商为遗传阿贝尔范畴，下述证明不预设商的正合结构。故此情形任一普通加性稳定等价的两端非投射单模数相同。重要的是未要求外侧周期对象在所选方向上取零。事实上完全检出要求它们在某个方向上取正值。

**阿贝尔实现。** 在 $\mathcal F$ 上取所选各管口 $U$ 的上升射线 $U_l$，定义反变正合函子 $\Phi_U(M)=\varinjlim_l\operatorname{Hom}(M,h_{U_l})$。令 $\mathcal R=\mathcal F/\bigcap_U\ker\Phi_U$，$P X$ 是 $h_X$ 的像。这里 $P$ 是上同调函子，长三角列经 $P$ 给出长正合列。其箭核为 $I$。具体理由见[含扭对象稿 §2](StAR-tame-torsion-exact-2026-12-28.md)。后接纯上升在 $D(-,U_l)$ 上单，有限路径由路径基检验，从 $\mathcal V$ 来的箭对偶为到 $\mathcal V$ 的无限根基箭沿上升延拓。进入 $U_l$ 的 $I$ 箭由 (1) 及无限根基配对在充分高处消失。所有到所选管的 $D$ 箭联合检出，因一般求值不为零时，可用某实际齐次口求值再配对。这样 $\Phi_U(\operatorname{im}h_f)$ 全零恰为 $f\in I$。这些事实只用内部条件。

由 (8)，$I=J$。若 $P a:P L\to P X$ 满，取三角 $K\xrightarrow i L\xrightarrow a X\xrightarrow\delta\Sigma K$。则 $\delta\in I$，同时移位亦在 $I$，所以 $P i$ 是其核。若 $g:L\to Y$ 满足 $gi\in I$，可减去 $I(L,Y)$ 的一支箭使 $gi=0$。确实 $I(L,Y)\to I(K,Y)$ 满，其对偶是 $D(Y,\mathbb S K)\to D(Y,\mathbb S L)$ 的单射，由 $\mathbb S\delta\in I$ 得到。因此 $Pg$ 经 $Pa$ 分解且因子来自实际箭。

任一 $P X\to P Y$ 由 Serre 商中的子商箭表示。从可表满到所用的 $h_X$ 子函子，再提升到 $h_Y$，得如上 $a,g$，$P a$ 满且 $Pg$ 是给定箭与之复合。刚才的结论给出满性。由此 $\mathcal T/I\to\mathcal R$ 满忠实。像对满射核、单射余核封闭，后者取对偶方向的长正合列即可。它也对扩张封闭。给定扩张 $0\to P Y\to M\to P X\to0$，从可表满到 $M$，复合到 $P X$ 取核 $P K$。用满性提升 $P K\to P Y$ 到稳定箭，将 $\delta$ 后接其悬移。所得三角连接箭仍在 $I$ 中，映入 $\mathcal R$ 得原扩张的推出表示。等价地，此推出沿 $P K\to P Y$ 将可表给出的短列变成给定短列。

**本质满。** $\chi_i$ 均降到 $\mathcal R$。在 $\mathcal R$ 中它们的共同零子范畴 $\mathcal L$ 恰由 $P\mathcal U$ 给出。每个 $M\in\mathcal L$ 是一支 $P f$ 的像，按 (2) 其到 $\mathcal V$ 的分量全零，故嵌入某个 $P U'$，$U'\in\mathcal U$。若 $U'$ 准长 $l$，则 $\sum_U\dim\Phi_U(P U')=l$，因为后接上升的极限只留同管有限路径，充分高层正有 $l$ 个最低准长位置。故口对象单，网格给高层的全部因子均为口对象，因 AR 连接箭在 $I$ 内。扩张封闭给 $M$ 在像内，再由 $\mathcal W=0$ 即得所述结论。

任意 $\mathcal R$ 中对象嵌入某个 $P X$。取与 $P X$ 的 $\mathcal U$ 部分的交，再用扩张封闭，只需处理 $M\subset P X$ 且 $X\in\mathcal V$。此时 $P X$ 没有非零 $\mathcal L$ 子对象，因 $D(\mathcal U,X)=0$。由 §4，$\mathcal R/\mathcal L$ 半单，故可在其中为 $M$ 选补。用 Serre 商子商表示，将该补提升到 $P X$ 的子对象 $N$。于是 $M\cap N=0$，且 $P X/(M\oplus N)\in\mathcal L$。由满射核封闭及幂等完备性，$M$ 在像内。幂等完备性也可由 Krull–Schmidt 分解及 $I$ 在保留项上属于根基看出。

**遗传性。** 上述推出证明给自然同构
\[
        \operatorname{Ext}^1_{\mathcal R}(P X,P Y)
          \simeq I(X,\Sigma Y)\simeq D(Y,\tau X)^* .
\]
确实连接类的拉回推出由三角比较给出，分裂时提升截面 $s$ 得 $as-1\in I$，由 $I^2=0$ 得 $\delta=\delta as=0$。第二变量对满射满，由右边对偶公式可见，故一切二次 Yoneda 扩张为零。

**计数。** 由 (9) 得 $\mathcal Z,\Sigma\mathcal Z$ 依次在 $D^b(\mathcal R)$ 形成例外序列。其共同右正交为零。遗传性将任意有界复形拆为上同调的移位之和，对其中一项 $P Y$ 有 $D(Z,Y)=0$ 及 $\operatorname{Ext}^1(P\Sigma Z,P Y)=D(Y,\mathbb S Z)^*=0$。由 $I=J$ 得 $h(Z,Y)=0$，故 $Y=0$。由后向前取各例外对象全部导出次数的基作评价锥，逐个消去，所得末锥在共同右正交中，故为零。于是两层类生成，配对又是幺模的，得 (11)。

本节区分原稳定悬移 $\Sigma$ 与导出移位。普通加性输入只将两套对象放在同一已知端，剔除稳定孤立对象后 $\mathbb S,\tau,\Omega,\nu$ 的对象作用用 AR 邻点及可表的简单底恢复，见 [tame 第 3 稿 §1](../../tame/03-euler.md)。孤立块只比较孤立单对象的个数。整个证明没有把加性等价当作三角等价，也没有在另一端使用 tame。


## 8　这次选管没有重新强迫 domestic

取 tubular 典范代数 $C$ 的平凡扩张 $T(C)$。它是非 domestic 的多项式增长自入射代数，参见[多项式增长核对稿 §§3–4](StAR-tame-polynomial-2026-12-28.md)。也可从非 domestic 的 tubular 商 $C$ 看出，因 domestic 传给商。用 [Keller，§§4、7.1](https://arxiv.org/pdf/math/0503240#page=4) 取双模复形 $DC[1]$，相应自等价为 $\tau[2]$。遗传模型 $\mathcal H=\operatorname{coh}\mathbb X$ 的 $\tau$ 保持心，故每个轨道在心或其一次移位有代表，满足该文轨道范畴等于三角包的条件。§7.1 的 dg 平凡扩张此时集中在零次，即 $T(C)$。其奇点范畴等于稳定模范畴，得到
\[
    \underline{\operatorname{mod}}T(C)
                   \simeq D^b(\operatorname{coh}\mathbb X)/\tau[2].
\]
或者直接用重复代数下推，重复代数的 Nakayama 自等价对应导出 Serre 后接 $[1]$。

选 $\mathcal U$ 为全部有限长层的管及其一次移位的管。它们确为稳定管，原 AR 列在轨道中仍几乎分裂，可用分量分解逐个验算，或用上述下推保 AR 列。$\mathcal U$ 对移位封闭。按[遗传覆盖稿 (2)](StAR-tame-hereditary-lift-2026-12-28.md)，同层为普通 Hom，跨层为一次扩张。固定有限长对象时，同点的有限路径数由固定准长所界，异点之间为零；一次扩张由对偶同样有界。故满足 §1 的内部条件。

每个其余不可分解对象来自非零向量丛或它的一次移位。它到任一普通点单层有非零纤维满射，反向用 Serre 对偶。所以 $\mathcal W=0$。同时，固定秩为 $r>0$ 的丛到普通点长度 $l$ 的层的 Hom 维数为 $rl$，由局部自由及普通点的局部长度直接得。该丛也是平移周期对象，因为 tubular 时 $\tau$ 有限阶。因此所选管绝不满足原来的全周期测试条件 (B)。关于管和 Serre 性质，见 [Theorem 2.1 及随后 tubular 说明](https://arxiv.org/pdf/1402.6036#page=11)。这个例子验证范围确已越过 domestic，本例的等数也与此前的平凡扩张结果重合。
