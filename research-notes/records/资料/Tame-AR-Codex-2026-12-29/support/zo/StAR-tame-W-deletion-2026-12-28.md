# 删去正交部分的普通单模会删去哪些限制项

项目 2，2026 年 12 月 28 日。独立研究稿，待复核。沿用[限制稿](StAR-tame-W-restriction-2026-12-28.md)、[完备稿](StAR-tame-W-completion-2026-12-28.md)及[重数稿](StAR-tame-W-split-2026-12-28.md)。$\mathcal P$ 和 $B(X,Y)$ 是把稳定对象限制到 $\mathcal W$ 后模掉经过有限可表分解的箭并取幂等完备闭包得到的范畴和箭空间。以下在一套单模有普通模实现的实际端 $\Lambda$ 计算，右模。选一组属于 $\mathcal W$ 的普通单模 $\mathcal O$，假设 $\nu\mathcal O=\mathcal O$。不要求它们之间无箭，也不要求被平移平方置换。$e$ 为其他顶点之和，$\Gamma=\Lambda/\Lambda e\Lambda$。

## 1　限制项上的点值

每个不可分解 $P\in\mathcal P$ 可提升为一件实际直和项 $\widetilde P$，它是某个混合对象 $X$ 的 $M_X$ 的直和项，且同构类唯一。的确，$\operatorname{End}(M_X)$ 模掉的理想来自 $X$ 的稳定端环中经 $\mathcal W$ 分解的箭，属根基，故幂零。沿幂零理想可提升幂等元，若有两种实现，放在同一有限和内提升同构及其逆即可。定义
\[
    \lambda_T(P)=\dim\widetilde P(T),\qquad
    \mu_T(P)=\dim\widetilde P(\mathbb S^{-1}T)
                                 \qquad(T\in\mathcal O).
\]
对混合对象，按直和相加给
\[
          \lambda_T(M_X)=h(T,X),\qquad \mu_T(M_X)=h(X,T).
\]
这是普通底、顶中 $T$ 的精确重数。只对混合对象使用，落在 $\mathcal W$ 的直和项在 $\mathcal P$ 中会成为零对象，不能把被删单模自己也代入。$\widetilde P$ 是上同调函子的直和项，因此沿 $\Gamma$ 模的普通组成列有
\[
       \dim\widetilde P(V)\le
                 \sum_{T\in\mathcal O}[V:T]\lambda_T(P)
                                  \quad(V\text{ 为 }\Gamma\text{ 模}).\tag{1}
\]

## 2　被删项与保留项的充要条件

记 $\mathcal L,\mathcal R,\mathcal H$ 分别为所有无 $\mathcal O$ 顶、无 $\mathcal O$ 底、顶底均无 $\mathcal O$ 的混合对象的限制的加性及直和项闭包。按[共同口稿 §3](StAR-tame-common-mouth-2026-12-28.md)，最后一类的普通模条件正是来自角 $e\Lambda e$ 中间延拓的条件。此处只在原端定义这些子范畴，不要求限制函子保所有投射。则在 $\mathcal P$ 中有
\[
 \boxed{\quad
 \mathcal L=\{\mu=0\},\qquad \mathcal R=\{\lambda=0\},\qquad
 \mathcal H=\mathcal L\cap\mathcal R=\{\lambda=\mu=0\}.
 \quad}                                                              \tag{2}
\]

证明。必要性见 §1。对混合对象 $X$ 取最大 $\Gamma$ 子模 $U_X$、最大 $\Gamma$ 商 $V_X$，写
\[
        X^+=X/U_X,\qquad X^-=\ker(X\to V_X)=Xe\Lambda .
\]
$X^+$ 无 $\mathcal O$ 底，$X^-$ 无 $\mathcal O$ 顶。$U_X,V_X$ 属于 $\mathcal W$，因为 $\mathcal W$ 厚。若 $P\mid M_X$ 且 $\lambda(P)=0$，将投影 $M_X\to\widetilde P$ 前接 $P_{U_X}\to M_X$ 得零，由 Yoneda 和 (1)。故投影经 $M_{X^+}$ 分解，因为先降到 $M_X\to M_{X^+}$ 的像，再用 $\widetilde P$ 内射延拓。于是 $P$ 是 $M_{X^+}$ 的直和项。对 $\mu(P)=0$，用逐点对偶或在 $M_X\to P_{V_X}$ 上取包含箭，得 $P\mid M_{X^-}$。各步若有两类应去掉的项，先投掉它们，不改变 $P$ 在商中的直和项性质。若两种点值都零，先去顶再去底，因商去子模不会增加普通顶的支撑，结果同时满足两种条件。得 (2)。

这里的去底、去顶两步也可在实际端直接施行。若给定的是普通加性稳定等价，$\mathcal W$ 仍由与选管双向正交刻画，故在该实际端对移位封闭且厚。自然变换与经有限可表分解的理想都是加性资料。箭的维数在原端取限制点值时，用不可分解测试端环的模长，直和项亦同，故不需要给定等价保标量。

## 3　从一个方向来的限制箭可以精确求商

记 $C_{\mathcal H}=B/[\mathcal H]$。若 $X$ 是无 $\mathcal O$ 顶的混合对象，$f:X\to X^+$，则 $M_{X^+}\in\mathcal H$。有
\[
 \boxed{\quad
 \dim C_{\mathcal H}(M_X,P)
      =\dim B(\ker M_f,P)
      \le\sum_{T\in\mathcal O}[U_X:T]\lambda_T(P).
 \quad}                                                               \tag{3}
\]
对混合 $Z$ 作靶，等号左边还等于 $\epsilon(X-X^+,Z)$。对偶地，若 $Y$ 无 $\mathcal O$ 底，则
\[
       \dim C_{\mathcal H}(P,M_Y)\le
                        \sum_T [V_Y:T]\mu_T(P).
\]
特别 $C_{\mathcal H}(\mathcal L,\mathcal R)=0$。

证明。限制稿 (2) 只需验证经 $M_{X^+}$ 的箭 $B(X^+,Z)M_f$ 恰为经 $\mathcal H$ 的箭。一个方向自动。反向，任何到 $\mathcal H$ 的箭前接 $\ker M_f$ 后在商上为零，因 $\ker M_f$ 是 $P_{U_X}$ 的商，靶项 $\widetilde P(U_X)$ 由 (1) 为零。故任一经 $\mathcal H$ 的箭都属于该核。可加取直和项得所有 $P$ 的情况。维数上界再用 (1)。这也证明了公式在 $\mathcal H$ 没有已知有限清单时仍成立。

进一步，对两个无 $\mathcal O$ 顶的混合对象 $X,Y$，令 $\delta_X=[X]-[X^+]$，则
\[
      \epsilon(\delta_X,\delta_Y)=\dim C_{\mathcal H}(M_X,M_Y),
                  \qquad \epsilon(\delta_X,\Omega\delta_Y)=0.        \tag{4}
\]
后一式因为 $\Omega Y$ 和 $\Omega Y^+$ 无 $\mathcal O$ 底。确实 $\operatorname{add}\mathbb S^{-1}\mathcal O=\operatorname{add}\Sigma\mathcal O$，故 $\sum h(T,\Omega Y)=\sum h(Y,T)$。如 $Y^+$ 有 $\mathcal W$ 项，去掉后仍适用。对 $\epsilon$ 的等式在实际端可直接用限制稿 (2) 及其加性表述，或在已知端比较同一箭的弱余核。没有要求加性等价送指定短列到指定短列。

## 4　每个有接触的点产生两个不同类型

若 $e\Lambda e_T\ne0$，用[补标号稿 §3](StAR-tame-fill-2026-12-28.md)取 $X_T$，顶为保留单模且底为 $T$，$U_{X_T}=\operatorname{rad}X_T$，其中 $[U_{X_T}:T]=1$。于是 $M_{X_T}$ 在 $\mathcal H$ 以外**恰好有一种项、恰好一份**，记作 $P_T$，满足
\[
                       \mu(P_T)=0,\qquad \lambda(P_T)=e_T .
\]
这是 (2) 和非负点值之和为一的直接结果。反向由对偶及 $\nu$ 封闭同样得到 $\lambda(P_T')=0,\ \mu(P_T')=e_T$。此处由 $e\Lambda e_T\ne0$ 及自入射的 Nakayama 对偶和 $e$ 的封闭性得 $e_T\Lambda e\ne0$。不将 $\Omega P_T$ 的顶值先验识别为 $P_T$ 的底值。故不同 $T$ 和两个方向均给不同类型。式 (3) 给 $C_{\mathcal H}(P_T,P_T)=k$。若不是每点都有接触，可在 $\mathcal O$ 为全部遗漏单模时按补标号稿 §4 作变异，点值此时对变异后的单模计算。

同一底标号也不可擅自合并。对所有满足 $U_X$ 有单底 $T$、$[U_X:T]=1$、无 $\mathcal O$ 顶的这些 $X$，对应的不同 $P_X$ 在商内有
\[
       \dim C_{\mathcal H}(P_X,P_Y)\in\{0,1\},
  \qquad C_{\mathcal H}(P_X,P_Y)\ne0\ \Longrightarrow\ U_X\hookrightarrow U_Y .
                                                                         \tag{5}
\]
取非零商箭，用 $M_X\to M_Y$ 表示。它对 $P_{U_X}\to M_X$ 的复合由某支 $U_X\to Y$ 给出，由 (3) 的核判定必非零。其像落在 $U_Y$，非零像的底含 $T$。又 $[U_X:T]=1$，故不能杀掉 $U_X$ 的单底 $T$，于是单。此种单箭的复合在底上仍非零。若某支经有限可表分解的自然箭在底上非零，可能导致反推失效，故需另核查。对自箭，这不可能，因为经有限可表分解的理想幂零，在一维点值上作用为零。故任何沿非零商箭走出的圈在每个起点都给非零标量的底作用，且绕圈复合不可能经 $\mathcal H$ 或有限可表分解。于是圈中各 $P_X$ 同构。这里用 (3) 给自箭商一维，及通过 $\mathcal H$ 的自箭在未保留项上属于根基。故对不同类型按非零箭作图无圈。任一有限批两两不同的这些项可按拓扑序使 (4) 的第一矩阵单位上三角，连同其 $\Omega$ 行列共同贡献两倍的整秩。

当前不能从一个坐标读到一个标号就反推同一坐标只有一种限制项。式 (2) 判定全部消失的类型，式 (3)–(5) 说明重复贡献可能出现在哪里。它们既不以删点间无箭为前提，也未证明每种被删类型都由某个单模唯一产生。
