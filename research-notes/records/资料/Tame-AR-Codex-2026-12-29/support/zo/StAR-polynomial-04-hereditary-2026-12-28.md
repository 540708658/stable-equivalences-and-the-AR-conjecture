# 4　两个商、插值及完全检出时的计数

取[第 3 章 §3.4](StAR-polynomial-03-directions-2026-12-28.md)的选管 $\mathcal U$，已补全。记 $\mathcal V$ 为无选管直和项的对象，$\mathcal W=\mathcal U^\perp$，$b(X)=(b_i(X))$。称 $X$ 可见，指既无 $\mathcal U$ 也无 $\mathcal W$ 直和项。零对象允许。章节内的构造都在已知端稳定范畴进行。用 $F=H/\mathfrak a$ 表示有限路径商。

## 4.1　理想和两种维数

在 $\mathcal V$ 内令 $I$ 为全部 $\chi_i$ 零秩的箭。它们恰为所有 $H(U,-)$ 消去的箭，$U\in\mathcal U$，由第 1 章 (4) 的非正修正。扩到全范畴，令 $D=H/I$，行是源
\[
  \begin{array}{c|cc}
    &\mathcal V&\mathcal U\\\hline
   \mathcal V&H/I&H\\
   \mathcal U&0&F
  \end{array}
  \qquad
  J(X,Y)=I(Y,\mathbb S X)^\perp,\quad
  d=\dim D,\quad \epsilon(X,Y)=d(X,Y)-d(Y,\tau X).
\]
这确为理想商。$\mathcal V$ 内的 $I$ 箭后接到选管为零，由 Serre 对偶及求值判据。选管内的无限根基箭前接来自 $\mathcal V$ 的箭为零，因用 Serre 测试时在选管内得到两个无限根基元的配对，按内部条件为零。异分支箭在无限根基内，经选管分解的 $\mathcal V$ 内箭各方向秩零，其余复合可直接查表。

$J\subset I$，$IJ=JI=0$，两理想在悬移、Serre、平移下封闭。事实上，若一端在 $\mathcal U$，由内部条件得 $J=I$。两端在 $\mathcal V$ 时，$J=[\mathcal U]$，方括号表示经有限和分解的理想。这是将求值共同核取 Serre 正交补得到的，各 Hom 有限维。消去式再由理想性与配对自然性即得。记
\[
        e(X,Y)=h(X,Y)-d(X,Y)-d(Y,\mathbb S X)=\dim(I/J)(X,Y).
\]
若 $q:X\to X'$ 在 $\mathcal V$ 内且锥在 $\mathcal U$，则 $e(X,Y)=e(X',Y)$，另一变量同样成立。因为 $I(X',Y)\to I(X,Y)$ 满，由三角提升，提升仍在一般方向零秩。核经选管，且 $J(X',Y)\to J(X,Y)$ 满，由对偶方向的 $D$ 单射可知。此处 $q$ 在一般方向可逆，指各处一般值都为同构。**不意味着 $q$ 在 $D$ 内可逆**。在 $D$ 中能用的是相应前接或后接单射。

## 4.2　同时评价及消层

取一批有限个不同的选管齐次口，记为 $\Gamma$。对 $X\in\mathcal V$ 作全基评价三角
\[
   L_X=\bigoplus_{G\in\Gamma} G^{h(G,X)}
          \xrightarrow{\alpha_X}X\xrightarrow{q_X}T X
                         \xrightarrow{\delta_X}\Sigma L_X.         \tag{1}
\]
$TX\in\mathcal V$，$b(TX)=b(X)$，$T$ 对同构类可逆、可加且与 $\tau$ 交换。解释如下。对任一选管口 $W$，它到口 $G$ 的箭仅有恒等和几乎消失两类，后者接入 $X$ 为零。故 $H(W,\alpha_X)$ 的像为 $[W\in\Gamma]H(W,X)$，$H(W,\Sigma\alpha_X)$ 的核恰是几乎消失部分，维数 $[W\in\Gamma]h(W,X)$。于是口值都保持，全部一般值也保持，因为 $L_X$ 和其移位的一般值零。口值和与一般值的差非负，正好扣出 $TX$ 的选管项，故没有。对 $G\in\Gamma$，$H(G,\delta_X)$ 同构到相应几乎消失块，故 $\delta_X$ 到 $\Sigma G=\mathbb S G$ 的分量由对偶给出全基。在相反范畴从全余评价出发同理，给逆变换。故保持不可分解性。$T$ 在 $\mathcal W$ 上为恒等。在实际箭上可用逼近性及三角公理补方块 $(Tf)q_X=q_Y f$，不要求 $Tf$ 在原范畴中唯一。

设 $t_\Gamma(X,Y)$ 是从 $H(X,Y)$ 同时在所有 $G\in\Gamma$ 求值所得联合矩阵像的维数。由 (1) 得
\[
 \begin{split}
 d(TX,Y)&=d(X,Y)-t_\Gamma(X,Y),\\
 \epsilon(TX,Y)&=\epsilon(X,Y)-\sum_{G\in\Gamma}h(G,X)h(G,Y),\\
 \epsilon(X,TY)&=\epsilon(X,Y)+\sum_{G\in\Gamma}h(G,X)h(G,Y).
 \end{split}                                                       \tag{2}
\]
第一式前接 $q_X$，像恰为联合测试核。后接 $\tau q_X$ 的余维是 $H(Y,\tau TX)\to H(Y,\mathbb S L_X)$ 的秩，因 $I$ 在这里被杀。下一箭的秩由 Serre 对偶是 $t_\Gamma(X,Y)$，故两份余维相加给第二式。第三式用 $\epsilon(Y,\tau X)=-\epsilon(X,Y)$。

每方向固定一个齐次口组成 $\Gamma$，$q_Y^n:Y\to T^nY$ 为连续评价的复合。它杀掉从各固定管前 $n$ 层来的箭。为此可用第 3 章 (4) 的实际截断，把第 $l$ 层表示成一件口和第 $l-1$ 层的扩张。首步在该口上的复合为零，故余箭经第 $l-1$ 层分解，归纳即可。由第 1 章 (4)，$H(Y,X)$ 在这些层上的交核降至 $I$，因有限维，当 $n$ 充分大时已经相等。前接 $q_Y^n$ 在 $D$ 中单，故
\[
       d(T^nY,X)=0,\qquad
       d(X,T^nY)=n\sum_i b_i(X)b_i(Y)+\epsilon(X,Y)\quad(n\gg0).    \tag{3}
\]

另外给有限批测试齐次口 $\Gamma'$，同一方向可用多口。令 $X'$ 为以 $\Gamma'$ 评价所得对象。由 (3) 使 $d(T^nY,\tau X)=d(T^nY,\tau X')=0$ 后，(2) 给
\[
          t_{\Gamma'}(X,T^nY)=\sum_{G\in\Gamma'}h(G,X)h(G,Y).
\]
故所有矩阵可同时指定。若要在测试口上识别 $T^nY$ 与 $Y$ 的值，选 $\Gamma$ 避开 $\Gamma'$ 及其相邻移位即可。实际口处的单箭秩不大于一般秩，由第 1 章 (4)，故达到单、满或同构可分别推到一般值。这个论证适用于任何有限批测试，无须为所有测试同时选一个开集。

## 4.3　一般秩的半单商

记 $\mathcal F=\operatorname{mod}\mathcal T$ 为有限表示反变函子范畴，$h_X=H(-,X)$。它是阿贝尔范畴，可表投射且内射，每件对象是某 $h_f$ 的像，由三角补表示箭。$\chi_i$ 在这些函子上定义为整层维数的极限斜率，正合可加。令
\[
             \mathcal Q=\mathcal F/\bigcap_i\ker\chi_i .
\]
$\sum_i\chi_i$ 给正的整数长度界。

每个可表的子对象在商中可由原可表子对象提升，取 Serre 商中子商代表的像再取原像即可。因此它是某个 $h_f$ 像的商中像。可删掉 $f:X\to Y$ 两端的选管项。逐方向选实际口同时达到 $f$ 的一般秩，作 §4.2 的插值，得 $q:X\to T^n X$，$g:Y\to T^n X$，使 $g$ 在各测试口上给 $f$ 在像上的一支截面再接 $q$，延拓到整个空间。$q$ 在 $\mathcal Q$ 可逆，记 $u=q^{-1}g$。矩阵
\[
                   \begin{pmatrix}q&gf\\ f&0\end{pmatrix}
\]
在测试口秩为 $b_i(X)+\chi_i(f)$，一般秩不小于此。在 $\mathcal Q$ 内初等消元，其一般秩为 $b_i(X)+\chi_i(fuf)$，故 $\chi_i(fuf)=\chi_i(f)$。于是 $fu$ 在 $\operatorname{im} f$ 上诱导自同构，由有限长度即知。用逆给出收缩。所有可表的子对象均分裂，故 $\mathcal Q$ 半单。

每个 $\chi_i$ 只在一种单对象上非零。若两个单对象都在它上面取正值，各取表示箭，在同一实际口达到正秩，从第一支的靶插值到第二支源的足够高次评价，使三支复合在该口非零。第二支用 (1) 的方块移到新位置，$q$ 在该口可逆。复合一般非零，在商中给两单对象间非零箭，故同构。每方向都非零，因第 1 章 (5) 对普通单模和不可能全有界。不同方向不成比例，故对应单对象也不同。移位保持共同核，置换这些单对象。

## 4.4　完全检出时两个理想相等

现在设 $\mathcal W=0$。若 $X,Y\in\mathcal V$ 且 $b(X)=b(Y)$，由插值得 $X\to T^nY$ 在所有一般方向上可逆，移位也如此。长正合列使其锥一般值为零，故在 $\mathcal U$ 内。由 §4.1，$e$ 在每个变量仅依赖 $b$。令 $S$ 为所有可见普通单模之和，$b_i(S)>0$，用组成列的次可加性。各可见单模恒等一般非零，故 $d(S,S)=h(S,S)$，$e(S,S)=0$。对 $X\in\mathcal V$ 取 $m$ 使 $b(X)\le m b(S)$，插值取 $X\to T^n S^m$ 在每方向一般单。其移位也一般单，故锥的 $\mathcal V$ 部分 $L$ 满足 $b(X\oplus L)=mb(S)$。非负可加性给 $e(X,X)=0$，再代入任意两件的和得
\[
                               I=J,\qquad I^2=0.                   \tag{4}
\]

## 4.5　遗传商

对选管每个口 $U$ 的上升射线 $U_l$ 取反变正合函子
\[
  \Phi_U(M)=\varinjlim_l\operatorname{Hom}_{\mathcal F}(M,h_{U_l}),
  \quad
  \mathcal R=\mathcal F/\bigcap_U\ker\Phi_U,\qquad PX=\overline{h_X}.
\]
正合性用可表内射及滤过余极限。$P$ 是上同调函子，箭核为 $I$。逐项说明如下。

* 到选管对象的 $D$ 箭后接纯上升为单，源在选管由路径基，源在 $\mathcal V$ 时由 Serre 对偶及第 1 章无限根基沿上升的延拓。进入所选管的 $I$ 箭后接足够多次上升即零。只需处理两端都在选管的无限根基箭。与反向箭配对时，长上升后再接反向箭已在固定两端的无限根基内，由内部条件即零。
* $D$ 的非零箭可后接到选管而仍非零。靶在选管取恒等，两端在 $\mathcal V$ 时取检测口及 Serre 对偶。由可表内射，$\operatorname{Hom}(\operatorname{im}h_f,h_{U_l})$ 正是后接到 $U_l$ 的复合空间。这就证明箭核结论，也证明 $\chi_i$ 可降到 $\mathcal R$。

若 $Pa:PL\to PX$ 满，取三角 $K\xrightarrow j L\xrightarrow a X\xrightarrow\delta\Sigma K$。则 $\delta\in I$，移位仍在 $I$，故 $Pj$ 是核。若 $g:L\to Y$ 满足 $gj\in I$，则可减去一支 $I(L,Y)$ 箭使 $gj=0$。因 $I=J$，所需满性对偶为 $D(Y,\mathbb S K)\to D(Y,\mathbb S L)$ 单，由 $\mathbb S\delta\in I$ 及长正合列。一般的 $PX\to PY$ 用商前 $h_X$ 子对象到 $h_Y$ 商对象的箭表示，取可表满到所用子对象，再由投射性提升到 $h_Y$，得上述 $a,g$，其中 $Pa$ 满。于是 $g$ 调整后经 $a$ 分解，证明 $P$ 满。故 $\mathcal T/I$ 满忠实嵌入 $\mathcal R$。

像对满射核、单射余核封闭，由三角长正合列及箭核对移位封闭。对扩张 $0\to PY\to M\to PX\to0$，取 $PL$ 满到 $M$，其复合 $Pa$ 的核为 $PK$。原扩张是 $0\to PK\to PL\to PX\to0$ 沿 $PK\to PY$ 的推出。用满性提升该箭，后接悬移到 $\delta$ 上，仍在 $I$ 内，三角比较给所求推出，故像扩张封闭。像也对直和项封闭，因为有限直和的端环有限维，原不可分解项保有局部端环。

令 $\mathcal L$ 为 $\mathcal R$ 中全部 $\chi_i$ 的共同零子范畴。每件对象为某 $Pf$ 的像。若在 $\mathcal L$ 内，则到靶的 $\mathcal V$ 分量为零，故嵌入某件 $PU'$，$U'\in\mathcal U$。对准长 $l$ 的 $U'$，$\sum_U\dim\Phi_U(PU')=l$，由到高层的有限路径基和无限根基消失。故口都给单对象。管内网格的连接箭在 $I$ 内，给出短列，由口开始逐层得 $PU'$ 所有组成因子都是这些口。扩张封闭使 $\mathcal L$ 全在像内。

一般对象也可嵌入某个 $PX$。先取与 $X$ 的选管部分的交，由扩张封闭只需考察 $M\subseteq PX$ 且 $X\in\mathcal V$。$PX$ 无非零 $\mathcal L$ 子对象，因 $D(\mathcal U,X)=0$。在半单的 $\mathcal R/\mathcal L=\mathcal Q$ 中取 $M$ 的补，提升为 $PX$ 的子对象 $N$。则 $M\cap N=0$ 且 $PX/(M\oplus N)\in\mathcal L$。由满射核和直和项封闭得 $M$ 在像内。这证明本质满。

推出构造给
\[
                  \operatorname{Ext}^1_{\mathcal R}(PX,PY)
                          \simeq I(X,\Sigma Y)\simeq D(Y,\tau X)^* . \tag{5}
\]
连接箭到短列的映射对拉回、推出自然，由三角比较及直和给可加性。若短列分裂，提升截面 $s$，则 $as-1\in I$，由 (4) 得 $\delta=\delta as=0$，故该映射也单。式 (5) 对第二变量的满射保持满，所以 Yoneda 二次扩张为零，$\mathcal R$ 遗传。

## 4.6　两层例外序列

令 $\mathcal Z$ 为第 1 章两套实际系统之一。$D$ 在标号间为单位阵。$H(Z,\Omega Z')$ 由对偶和 $\nu$ 稳定性至多一维，非零时由几乎消失箭张成，故在 $D$ 为零。选管外由一般求值，选管内由第 1 章的配对，特别几乎消失箭与无限根基配对为零。$D(Z',\mathbb S Z)$ 同理。因此第二层 $P\Sigma\mathcal Z$ 到第一层 $P\mathcal Z$ 的 Hom 和一次扩张均为零。

同层按一次扩张画箭。每条选管至少有一口 $U$ 对某个标号 $Z$ 有 $E(U,Z)>0$，否则整层到标号的 Hom 有界，第 1 章 §1.1 给整层端环有界，违反有限路径维数增长。每个同管标号的口区间都避开该位置，因为 $E(Y,Z)=0$，由稳定正交和第 1 章 (2) 得到。将空口编号为零，区间从底到顶写为 $[a(Y),d(Y)]\subseteq[1,r-1]$，$\tau$ 向左移一步。若 $F(Q,\tau Y)\ne0$，先降后升路径要求
\[
                   a(Q)\le a(Y)-1\le d(Q)\le d(Y)-1 .
\]
故管内无圈，不同管间亦无箭。由 (5) 可见项不能指向选管项。

若可见项有圈，逆向反复取 $A_1,A_2,\ldots$ 及 $0\ne\eta_j\in I(A_{j+1},\Sigma A_j)$。从 $L_1=A_1,v_1=1$ 开始，逐次取三角
\[
 L_{j-1}\to L_j\xrightarrow{v_j}A_j
   \xrightarrow{\delta_{j-1}}\Sigma L_{j-1},\qquad
 \delta_{j-1}\in I,\quad (\Sigma v_{j-1})\delta_{j-1}=\eta_{j-1}.
\]
由 (5) 及 $Pv_{j-1}$ 满，可以提升。$L_j\in\mathcal V$，因连接箭及移位在选管口上求值为零，整口和与 $b$ 都相加，第 1 章 (5) 排除选管项。逐步有 $h(\mathcal Z,L_j)=1$。事实上新件标号的一维恒等被送到非零，前一边界 $\Omega\delta_{j-1}$ 作用于几乎消失箭为零，因为它在平方零理想内而不裂单。但某个固定方向的 $b_i(L_j)$ 无界，与第 1 章的固定口测试界矛盾。

依无圈次序，两层给 $D^b(\mathcal R)$ 的例外序列。若 $PY$ 位于共同右正交，则 $D(Z,Y)=D(Y,\mathbb S Z)=0$，后一项由第二层一次扩张给出。$I=J$ 蕴含 $h(Z,Y)=0$，故 $Y=0$。遗传性使有界复形为其上同调的导出移位之和。对任意对象自后向前用例外项各导出次数全基评价取锥，得到共同右正交中的零对象。因而两层类生成，Euler 矩阵单位上三角又给独立性，故
\[
            \boxed{\qquad 2|\mathcal Z|=\operatorname{rk}K_0(\mathcal R).\qquad}
\]
两端共用同一个 $\mathcal R$。这里稳定悬移和导出移位是两种操作。结论涵盖全周期的完全检出情形，不需要所有管均满足 (B)，也不假设另一端的加性等价保三角。

