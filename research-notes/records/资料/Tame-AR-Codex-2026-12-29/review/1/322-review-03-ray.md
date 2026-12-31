# T322 独立复核 03　选管商、插值和完全检出分支

依赖 [01](322-review-01-base.md) 和 [02](322-review-02-detection.md)。本稿在一端计算。$\mathcal U$ 为全体 (B) 管的加性闭包，$\mathcal V$ 是没有选管项的对象，$\mathcal W=\mathcal U^\perp$。前四节也只需内部斜率零、移位封闭、补全及 02 的实际口实现性质。这里 $J$ 是稳定箭理想，与 02 的代数根基无关。Z 后的短名按 [项目 2 快照表](322-review-zo-versions.tsv) 定位。

## R1　两理想与两个商，T271:46–67，T273:77–96，通过

对 $X,Y\in\mathcal V$，取一般秩全零的箭为 $I(X,Y)$。D4 的有限层修正只余非正项，故等价于 $H(U,f)=0$ 对全部 $U\in\mathcal U$。行源列靶，$D=H/I$ 的其余块取 $D(\mathcal V,\mathcal U)=H$，$D(\mathcal U,\mathcal V)=0$，$D(\mathcal U,\mathcal U)=\mathcal L$，其中 $\mathcal L$ 为有限路径商。$I$ 是理想。一般零箭后接到选管为零，用 Serre 配对。选管之间无限根基箭前接从 $\mathcal V$ 来的箭为零，因对侧配对箭经异分支，亦在无限根基，D4 的 $E$ 为零。选管间经 $\mathcal V$ 的复合为无限根基，$\mathcal V$ 内经选管的复合一般为零。其余块由定义。

置 $J(X,Y)=I(Y,\mathbb S X)^\perp$。Serre 自然性给双边理想和 $IJ=JI=0$。涉及选管时 $I=J$，因为两侧无限根基配对为零且恰互补。两端在 $\mathcal V$ 时 $J=[\mathcal U]$，即经选管有限和分解。实际理由是同时求值核的正交补由各项配对像张成，Serre 自然性把这些像化为二箭复合。故 $J\subset I$，$J(X,\Sigma Y)=D(Y,\tau X)^*$。

在 $\operatorname{mod}\mathcal T$ 中将全体 $\chi_i$ 的共同零类作 Serre 商得 $\mathcal Q$，可表像记 $\bar X$。有限表示函子均为可表间箭的像，整层极限对短列可加，$\sum\chi_i$ 为严格正的整数长度上界。所有一般可逆箭在此商可逆。在 $\mathcal V$ 中 $D$ 到该商忠实，故此等箭前后复合在 $D$ 上均单。**未把它们在 $D$ 中当成可逆。**

## R2　评价、消去与同时插值，T271:69–94，通过

取有限个不同的实际齐次口 $G$，作全基评价三角 $L_X=\bigoplus G^{h(G,X)}\to X\xrightarrow{q_X}TX\xrightarrow{\delta_X}\Sigma L_X$，$X\in\mathcal V$。对任一选管口 $U$，$H(U,L_X)$ 只有同构与几乎消失两个可能块。前者给基，后者在接到 $X$ 后为零。移位后评价的核恰是来自 $U$ 的几乎消失块，维数与原评价的秩相同，包括移位重合。故 $h(U,TX)=h(U,X)$。$q_X$ 一般可逆，由 D4 的整口修正无新增选管项。由 $H(G,\delta_X)$ 及 Serre 配对，$\delta_X$ 是全基余评价，逆向操作复原 $X$，不需三角补箭唯一。$\tau G=G$ 保证该操作在对象同构类上与 $\tau$ 交换。

令 $d=\dim D$，$t(X,Y)$ 为在这批口的联合矩阵像维数。用长正合列并在 $D$ 中消去 $q_X$，得
\[
\begin{split}
d(TX,Y)&=d(X,Y)-t(X,Y),\\
d(Y,TX)&=d(Y,X)+\sum_G h(G,X)h(G,Y)-t(X,\tau Y).
\end{split}
\]
第一式的像对应同时求值零的箭，第二式中后接 $\delta_X$ 杀掉 $I$，下一箭的秩由 Serre 对偶给最后一项。故 $\epsilon(X,Y)=d(X,Y)-d(Y,\tau X)$ 在第一变量作评价后减掉上述乘积和。


固定每方向一个由 D7 给的横截口反复评价。横截形式族到固定靶 $Y\in\mathcal V$ 的稳定 Hom 由完全内射分解连续三项算出。中项维数固定，特殊纤维与一般纤维上同调维数相等，由 D4、D7 均为 $b_i(Y)$，故两微分各自常秩，消元给自由模并与各阶截断相容。系数配对自然于靶，故也适用于 $q_Y$。它在一阶口为零，在二阶截断秩 $b_i(Y)$，由 D4 及 $\Omega\operatorname{Cone}(q_Y)=L_Y$。所以是参数乘可逆方阵。反复前接，落入 $D(Y,Z)$ 的递降像在每个方向无限阶消失，故交为零。有限维给出 $d(T^nY,Z)=0$ 最终成立。这里的重复评价取同一批口，不能从每次维数不增直接推出消失。

现在另定有限批测试口，反复评价的口避开测试口及相邻移位。先在测试口评价 $X$ 得 $X'$。取 $n$ 使 $d(T^nY,\tau X)=d(T^nY,\tau X')=0$。把上面的 $\epsilon$ 式作用于 $(X,T^nY)$，联合求值像的维数等于全部矩阵空间的维数，即为满射。$H(G,q_Y^n)$ 在测试口同构，且实际口秩至多为一般秩，由 D4 的非正修正。另可用 Zorthogonal-tubes:86–97 的有限交替代重复评价，因为避开有限管后的实际口仍联合检出 $D$，可同时使上述两空间为零。

## R3　一般商半单与 $I/J$，T271:96–112，通过

去掉一般商中的零项，对 $f:X\to Y$ 每方向选一实际口取得一般秩。插值得 $g:Y\to T^nX$ 在各口上为广义逆后接 $q=q_X^n$。在 $\mathcal Q$ 中置 $u=q^{-1}g$。实际箭矩阵 $\left(\begin{smallmatrix}q&gf\\ f&0\end{smallmatrix}\right)$ 在各口有秩 $b_i(X)+\chi_i(f)$，一般秩只会更大。商中消元给 $b_i(X)+\chi_i(fuf)$，故 $\chi_i(fuf)=\chi_i(f)$。于是 $fu$ 在 $\mathrm{im} f$ 上为同构，给收缩。可表的子对象可先在 Serre 商前取回，取可表满射，即为这种像。任意对象亦为可表的子对象，故 $\mathcal Q$ 半单。若两个单因子均被同一方向检出，在一口达到一般秩后插值连接两像，商中非零，故同构。反之若同一单因子被两方向检出则两函数正比例，与 D7 矛盾。单因子的数目等于方向数。这一步尚未假定单因子权重一。

置 $e(X,Y)=\dim(I/J)(X,Y)$。若作 $Y\to Y'$ 评价，$I(Y',X)\to I(Y,X)$ 满且核经选管，因为 $I$ 在选管上求值零，提升后仍一般零。$J$ 的相应映射由 $D$ 中单性对偶而满，故 $e$ 不变。另一变量用 Serre。对 $f\in I(X,Y)$，每方向取 $e(X,Y)+1$ 个不同口，从 $Y$ 到充分高 $Y'$ 同时插值。$af\in J$ 给 $a$ 至多 $e(X,Y)$ 个条件，故每方向至少一口可达全矩阵，否则各口损失相加已超界。有限交取一般可逆的 $a$。由 $D$ 中前接单性，$J(X,Y)\to J(X,Y')$ 满，从 $f$ 扣一支 $J$ 箭后经 $a$ 的纤维分解。纤维一般为零，故在 $\mathcal U\oplus\mathcal W$。于是
\[
                         I=J+[\mathcal W].
\]
此处反向包含利用 $\mathcal W$ 与选管双向正交。$\mathcal W=0$ 时得 $I=J,\ I^2=0$。


## R4　射线商，T271:114–148，T273:98–103，$\mathcal W=0$ 时通过

对每个口 $U$ 的上升射线 $U_l$，取 $\Phi_U(F)=\varinjlim_l\mathrm{Hom}(F,h_{U_l})$。可表内射，向量空间的滤过余极限正合，故为反变正合函子。模共同核为 $\mathcal R_{\rm ray}$，$P$ 代表可表取像。

* **核。** 后接上升在 $D(-,U_l)$ 上单，管内用路径基，$\mathcal V$ 源用 Serre 对偶及无限根基沿上升延拓。进入 $U_l$ 的 $I$ 箭被足够长上升杀掉，因反向配对箭前接长段后落入固定两端的无限根基。任一非零 $D$ 箭可再后接到某个选管对象仍非零，靶已在管内取恒等，否则在实际口取非零求值再 Serre 配对。用 $\Phi_U(\operatorname{im} h_f)$ 计算知箭核恰 $I$，而且 $\chi_i$ 降到该商。此段不需 $\mathcal W=0$。
* **满与扩张。** 设 $Pa:PL\to PX$ 满，补三角 $K\xrightarrow i L\xrightarrow a X\xrightarrow\delta\Sigma K$，则 $\delta\in I$，$Pi$ 为核。$D(Y,\mathbb S K)\to D(Y,\mathbb S L)$ 单，因 $\mathbb S\delta$ 的移位亦在 $I$，在射线商中先用长正合列，尚不需满性。故 $I(L,Y)\to I(K,Y)$ 满，用了 $I=J$。若 $gi\in I$，可减去 $I$ 箭使 $gi=0$，再沿 $a$ 分解。任意商箭可用 $h_X$ 的子对象到 $h_Y$ 的商对象表示，先取可表满到该子对象，再利用投射性提升到 $h_Y$ 得上述 $a,g$，故满。长正合列给像对满射核、单射余核封闭。对扩张的中项取可表像满射，接到末项成为 $Pa$，沿 $PK$ 到首项的箭作推出。由满性及三角比较，实际推出由将 $\delta$ 后接首项箭的悬移实现。故扩张封闭。
* **本质满。** 零一般长度对象作为 $Pf$ 的像嵌入某个 $PU'$，$U'\in\mathcal U$，因为到 $\mathcal V$ 的分量为零。准长 $l$ 的 $PU'$ 在各 $\Phi_U$ 下的维数和为 $l$，由充分高处有限路径数。口简单，AR 网格的连接箭属于 $I$，归纳得各层全部成分都是口。像对直和项封闭，因为非零不可分解像端环局部，有限直和端环有限维。故零一般长度对象均在像中。任意对象嵌入 $PX$，先与选管项取交，归结为 $M\subset PX$ 且 $X\in\mathcal V$。此时 $PX$ 无非零零一般长度子对象。到半单商选补并取回子对象 $N$，则 $M\cap N=0$，$PX/(M\oplus N)$ 为零一般长度，故用满射核和直和项封闭即得。
* **遗传。** 连接箭给出自然满射 $I(X,\Sigma Y)\to\operatorname{Ext}^1(PX,PY)$，三角比较给推出、拉回及直和相容。若列分裂，提升截面 $s$ 后 $as-1\in I$，故 $\delta=\delta as=0$。由此一次扩张正是 $D(Y,\tau X)^*$。第二变量对满射满，故二次 Yoneda 扩张全零。

## R5　两层序列，T271:150–173，T273:105–109，T322:9，通过

固定一端，把两套实际标号逐套记作 $\mathcal Z$。由 01 A1，稳定正交、$\nu$ 置换、顶底界均可用。标号间 $D$ 为单位矩阵，$H(Z,\Omega Z')=H(\nu^{-1}Z',Z)^*$ 的非零箭几乎消失，在 $\mathcal V$ 一般零，在选管内属无限根基。$H(Z',\mathbb S Z)$ 同理。故从 $P\Sigma\mathcal Z$ 到 $P\mathcal Z$ 的 Hom、一次扩张皆零。


每条选管至少一个口在某标号上有正 $E$ 值，否则整层向 $\mathcal Z$ 的 Hom 有界，普通顶长界给自箭界，与有限路径下界 $nr_C$ 矛盾。此口不在任何同管标号区间，因为标号之间 $E=0$，D4 的逐口和非负。将此口记零后同管标号的区间在 $1,\ldots,r_C-1$ 内。若有限路径 $Q\to\tau Y$ 非零，则 $a(Q)\le a(Y)-1\le d(Q)\le d(Y)-1$，不成圈。$J(V,\Sigma U)=0$ 对 $V\in\mathcal V,U\in\mathcal U$，剩下只需排除 $\mathcal V$ 内的圈。

若有圈，沿圈反复逆取 $A_j$ 和非零 $\eta_j\in J(A_{j+1},\Sigma A_j)$。从 $L_1=A_1$ 开始构造
\[
 L_{j-1}\to L_j\xrightarrow{v_j} A_j\xrightarrow{\delta_{j-1}}\Sigma L_{j-1},
 \qquad (\Sigma v_{j-1})\delta_{j-1}=\eta_{j-1},\quad\delta_{j-1}\in J.
\]
相应 $D$ 中前接是单射，由 $Pv_{j-1}$ 满，故有提升。$\delta$ 及移位在选管口上为零，$b$ 与口 Hom 同时相加，D4 排除新增选管项。另一方面 $h(\mathcal Z,L_j)=1$。恒等在后边界送到非零连接箭，前边界杀掉几乎消失箭，因为 $\Omega\delta$ 不能分裂单。某固定方向的 $b_i(L_j)$ 无界，故实际口测试无界，违背底长界。

排成无圈次序后，两层的 Euler 矩阵单位上三角。若 $PY$ 在共同右正交，则 $D(Z,Y)=D(Y,\mathbb S Z)=0$，第二式由第二层的一次扩张给出。$I=J$ 于是给 $h(Z,Y)=0$，故 $Y=0$。遗传性将有界复形拆为上同调的导出移位，逆序取评价锥可消去全部分量，故两层生成且独立。于是
\[
                   2|\mathcal Z|=\operatorname{rk}K_0(\mathcal R_{\rm ray}).
\]
两套标号用同一端的射线商即得等数。这里 $\Sigma$ 是原稳定悬移，未把它等同于导出移位。R5 的同层无圈部分在 $\mathcal W\ne0$ 时也能用于去除 $\mathcal W$ 标号后的系统，满性、本质满性及全生成不能照搬。

## 原始交叉文件

核对了 Zall-periodic-corners:24–57 的逐轨严格缺额、网格与换序，Ztube-flags:20–41 的有限路径下界，Zprimitive-tube:24–100 的普通提升和截断配对，与 01 B1 及 02 D4–D6 一致。Zorthogonal-tubes:5–198 对应 R1–R5，Ztorsion-exact:5–54 补理想复合与射线检验。Zorthogonal-tubes:121–128 仅在完全检出时给 $I=J$ 的另一证法，T271:106–112 的 $I=J+[\mathcal W]$ 更一般。前者没有作为后者的输入。选管补全采用 02 的独立途径，不依赖 Zprimitive-tube 后半的另一种误差估计或任何几何模型。

