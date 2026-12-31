# 未检出对象必须逼近所选方向

项目 2，2026 年 12 月 28 日。独立研究稿，待复核。采用[选管稿](StAR-tame-orthogonal-tubes-2026-12-28.md)的记号与假设。$A$ 是代数闭域上的基本连通表示无限 tame 自入射代数，$\mathcal T$ 是其有限模稳定范畴，$\mathcal U$ 是非空、补全且对悬移封闭的选管，内部满足该稿 (1)。$\mathcal V$ 无 $\mathcal U$ 项，$\mathcal W=\mathcal U^\perp$。记 $\sigma$ 为 $\Sigma$ 在所选方向上的置换，故 $b(\Sigma X)=\sigma b(X)$，用 $\sigma e_i=e_{\sigma i}$ 约定列。$r_f(X)=\operatorname{rk}H(X,f)$。结论涉及实际对象，允许在一个对象上检出两个相邻方向。

## 1　一般商的单型和一支箭的补秩

对每个方向 $i$ 存在箭 $f_i$ 使 $\chi_j(f_i)=[i=j]$。而且对每个 $X\in\mathcal V$ 及 $0\le v\le b(X)$ 的整列，存在全基评价 $q:X\to X'$ 和实际箭 $a:X\to X'$ 使
\[
       (\chi_j(a))_j=b(X)-v,\qquad
                  b(\operatorname{Cone}(a))=v+\sigma v .          \tag{1}
\]
特别每个 $e_i+e_{\sigma i}$ 都由一件实际对象给出。对所有 (B) 管，这一特例与 tame [第 175 稿](../../tame/175-unit-defect.md) 重合。这里给较短的插值证明，不要求这些管与全部周期对象一般正交。

**一个方向只检测一个单型。** 记 $\mathcal Q=(\operatorname{mod}\mathcal T)/\bigcap\ker\chi_j$，它是半单长度范畴，见选管稿 §4。取两个单对象，都由 $\chi_i$ 取正值，分别写成箭 $f:B\to X,\ g:Y\to D$ 的像。可表取商记为上横线，删去各端的 $\mathcal U$ 项不改变这些像。选方向 $i$ 的一个实际齐次口 $G$ 同时达到两个一般秩。对 $X,Y$ 作选管稿 (7) 的插值，得到 $q_Y:Y\to Y'$ 及 $s:X\to Y'$。对 $D$ 也用同一批口作 $q_D:D\to D'$。全基评价三角的比较给
\[
                    g' q_Y=q_D g,\quad g':Y'\longrightarrow D'.
\]
确实只须在评价源按 $H(G',g)$ 的坐标选矩阵，$G'$ 遍历评价所用的口。$H(G,q_Y),H(G,q_D)$ 可逆，$H(G,s)$ 可任取，故可使 $H(G,g'sf)\ne0$。所有端点在 $\mathcal V$，由选管稿 (3)，$\chi_i(g'sf)>0$。在 $\mathcal Q$ 内 $q_Y,q_D$ 可逆，这给两个单对象间的非零箭。因此它们同构。

**坐标原始性。** 所选各 $\chi_i$ 由彼此不同的齐次一般状态 $y_i$ 给出。这里状态由普通顶重数与根基的不可分解直和重数组成。各坐标分别是某个固定有限表示稳定函子在一般点的维数。顶用 $H(-,S_a)$。令 $D$ 在 $\operatorname{ind}\operatorname{Fac}J_A$ 中，去掉 $\Omega S_a$。根基坐标用
\[
       \operatorname{Hom}_A(\operatorname{rad}(-),D)/
                    \operatorname{rad}_{\operatorname{add}(\operatorname{Fac}J_A)}
                               (\operatorname{rad}(-),D).
\]
此函子在投射上为零。它在普通模上有限表示，理由是 $\operatorname{ind}\operatorname{Fac}J_A$ 有限，分母是经清单中有限多根基箭的像之和；分子可将对偶根基写为几份对偶遗忘函子间矩阵的像，再对模同态条件取核。一个在投射上为零的有限表示函子可以把表示中的两件普通可表换成稳定可表，因从投射分解的箭都已在核中。约化模的根基中不会有 $\Omega S_a$ 项。若有，投射盖根基到此项的满射须有某支不可分解分量在稳定范畴非零，否则各分量均延至相应投射，像落在目标的根基。非零分量在稳定范畴为同构，因同作 $\Omega$ 前为单模。故投射盖中一项在其根基上单射，在整个投射项上也单射，分出投射项，矛盾。

这些列在有理数上独立且各自原始。独立性见选管稿 §1 的直和微分。原始性也可直接用 tame [第 137 稿 §§1–2](../../tame/137-generic-growth.md)。若 $y_i=d z$，$d>1$，则 $z$ 可行，因为 $F_z$ 的矩阵空间放大在 $d$ 倍有满射，对每个 $r$ 倍有至多常数的最小余核，且其维数被 $r$ 整除，见 [Derksen–Makam 命题 1.7](https://sites.lsa.umich.edu/hderksen/wp-content/uploads/sites/614/2018/05/A.I.a.53.pdf#page=4)。用足够大相邻的 $r,r+1$，比较 $r(r+1)z$ 的一般分拆，得 $z$ 可行。这里用 tame 情况下一般分拆随放大重复，独立参数的直和是一般位置。于是 $d z$ 一般可分解，矛盾。

故不同 $\chi_i$ 检出的单型不同，否则这两个函数成比例，状态列也成比例。每个 $\chi_i$ 在其单型上的值整除 $y_i$ 各坐标，故为一。取单对象的像函子代表即得所需 $f_i$。

**实现补秩。** 在 $\bar X$ 内取重数列 $v$ 的直和项作为商。商的核可提升成 $h_X$ 的子对象，故有一支实际箭 $f:X\to Y$ 在商中像的重数为 $v$。这里用 $h_X$ 模所提升的核再嵌入可表，后者由取表示箭的锥得到。取弱核 $d:K\to X$，删掉 $K$ 的 $\mathcal U$ 项，仍有 $\chi(d)=b(X)-v$。在每一方向选一个实际口达到 $d$ 的一般秩。对 $X,K$ 插值得 $s:X\to K'$，再用同批口取 $q_X:X\to X'$ 和 $d':K'\to X'$ 使 $d'q_K=q_Xd$。各预选口上可令 $d's$ 达到 $d$ 的秩，故各一般秩至少如此。又因 $\bar q_K,\bar q_X$ 可逆，$\chi(d's)\le\chi(d')=\chi(d)$，得等号。令 $a=d's$。锥的公式由长正合列直接给出。$v=e_i$ 时可取 $X$ 为全体普通单模的 $\mathcal V$ 部分。

## 2　漏项的不可分解直和项无统一上界

以下设 $\mathcal W\ne0$。固定不可分解 $X\in\mathcal V$，$b(X)\ne0$。由[双正交稿](StAR-tame-double-perp-2026-12-28.md)有一件 $P\in\mathcal W$ 满足 $H(P,X)\ne0$。作[核平方稿 §4](StAR-tame-invisible-factor-2026-12-28.md)的有限批逼近。具体地取两支从 $X$ 到 $X'$ 的箭。第一支 $q$ 是全基评价三角中的箭，第二支 $a$ 在全部选管方向一般可逆，且在给定有限批 $\mathcal W$ 对象上 $H(-,a)=0$。写成
\[
 L_\Gamma\to X\xrightarrow q X'\to\Sigma L_\Gamma,\qquad
 U_a\oplus W_a\xrightarrow{(u_a,w_a)} X\xrightarrow a X'
                     \to\Sigma(U_a\oplus W_a) ,
 \quad U_a\in\mathcal U,\quad W_a\in\mathcal W.                      \tag{2}
\]
则 $H(P,w_a)$ 对每个给定测试 $P$ 都满。**随着测试改变，$W_a$ 的不可分解项的普通维数必无界**，即使每次选择任意一个满足条件的逼近也是如此，只须递推地加入下面的测试。

第一步把一个非零 $P\to X$ 提升到 $W_{a_1}$。给定 $W_{a_j}$，对其每个不可分解项取左几乎分裂箭，直和为 $v:W_{a_j}\to E$。有 $E\in\mathcal W$，因 $\mathcal W$ 厚且在平移下封闭。每个分量到 $X$ 都不是截面，故 $w_{a_j}=t v$。在下一批加入 $E$，即得
\[
        w_{a_j}=w_{a_{j+1}} s_j,\qquad
          s_j:W_{a_j}\longrightarrow W_{a_{j+1}}\ \text{在根基中}.
\]
这些根基箭任意长的首段复合非零。若全部不可分解项长度有界，将矩阵展开，取普通代表，每个条目都是不可分解间的非同构，和 [Harada–Sai 引理](https://doi.org/10.18910/12717) 矛盾。因而可取一列这样的不可分解项 $Z_n\mid W_{a_j}$，$\dim Z_n\to\infty$，并可要求其到 $X$ 的分量非零。

对每个 $P\in\mathcal W$，不论是否曾在所选测试中，都有
\[
        h(P,Z_n)\le h(P,X)+h(P,\Omega X),\qquad
        h(Z_n,P)\le h(X,P)+h(\Omega X,P).                            \tag{3}
\]
沿第二个三角估计，并用 $q$ 在 $\mathcal W$ 上两向可逆。这个估计允许 $P$ 取 $Z_m$，右端对 $n$ 一致，但可以随 $m$ 增长。

## 3　逼近在全部固定箭上只有有界误差

记 $D_X=\{i:b_i(X)>0\}$，则有非负整数 $m_{ni}=r_{f_i}(Z_n)$ 使对每个固定箭 $f$
\[
 \boxed{\quad r_f(Z_n)=\sum_{i\in D_X}m_{ni}\chi_i(f)+O_{X,f}(1),
       \qquad\sum_{i\in D_X}m_{ni}\longrightarrow\infty .\quad}      \tag{4}
\]
特别按普通顶和根基直和分拆的状态列满足
\[
                    x_{Z_n}=\sum_{i\in D_X}m_{ni}y_i+O_X(1).
\]
这里 $O(1)$ 逐个固定测试成立，不将其当作测试随 $n$ 改变时的一致界。

证明。先取 $f:B\to C$ 满足 $\chi_i(f)=0$ 对全部 $i\in D_X$。一般地若 $A_1\to A_2\to A_3\to$ 为三角，则 $r_f(A_2)\le r_f(A_1)+h(A_3,C)$，由像向 $H(A_1,C)$ 的限制得。用 (2) 先取 $\Omega X'\to U_a\oplus W_a\to X$，再取 $\Omega X\to\Omega X'\to L_\Gamma$。第二次用对偶形式 $r_f(A_2)\le h(A_1,B)+r_f(A_3)$，即在源 Hom 中估计从 $A_3$ 来的部分的余维。故
\[
             r_f(Z_n)\le h(X,C)+h(\Omega X,B)+r_f(L_\Gamma).
\]
最后一项有界，因为 $L_\Gamma$ 是互不同构的选管齐次口按 $b_i(X)$ 各取相应份数，方向均在 $D_X$。由 tame [第 165 稿 (1)](../../tame/165-tube-ranks.md)，一般秩为零的方向上仅 $\beta r_f$ 支撑处的有限条管能给非零值。

现取 $\operatorname{mod}\mathcal T$ 中任意有限表示函子 $M$。模去全部 $D_X$ 方向同时为零的 Serre 子范畴后，$M$ 的像是上述 $f_i$ 的像函子按 $\chi_i(M)$ 份的直和，$i\in D_X$。在商范畴同构的两个对象，在 $Z_n$ 的值的维数相差有界。事实上可取子商间的箭表示同构，去掉的子商及该箭的核余核都在零类，分别由上段有界，点值正合。用 $M=\operatorname{im}h_f$ 得第一式。若系数和沿子列有界，则对每个普通单模取恒等箭，给出 $Z_n$ 的普通顶长有界，与维数趋于无穷矛盾。将 §1 的有限个坐标函子代入得状态式。

## 4　全部 (B) 管时的含义

每个所选方向 $i$ 都可先用 (1)，再取命中 $i$ 的不可分解项 $X$，使 (4) 中 $D_X\subseteq\{i,\sigma i\}$。按系数和归一化取子列，得到某个非零极限，支撑在这两项之内。若极限只用了 $\sigma i$，可再整体作用 $\Omega$，使极限用 $i$。这不保证相邻两项的混合总能分开。

特别选用全部 (B) 管且非空时，若用到 tame 第 137、142、171 稿所给的非周期对象检测结论，$\mathcal W$ 恰由非 (B) 周期管组成。在这种情况下，任一固定非 (B) 管 $D$ 只能包含 (4) 中有限多个 $Z_n$。确实可取周期 $P$ 使 $b_D(P)>0$，由逐层递推，$D$ 上每个准长 $l$ 的项 $Z$ 都满足
\[
                  h(Z,P)=(l/r_D)b_D(P)+O_{D,P}(1).
\]
$P$ 可取在 $\mathcal W$ 中，因为选管同其余周期管正交。故 (3) 迫使准长有界，与 $\dim Z_n\to\infty$ 矛盾。因而遗漏部分若存在，它须在每个所选方向的相邻对附近给出来自无穷多条不同管的不可分解逼近，且同时满足 (3)、(4)。这也说明为什么用一条固定管的准长修正通常不足。

这里尚未得到整个计数。归一化极限只看一般秩，(3) 是每个固定对象对应的界，不允许把所有 $Z_n$ 共同当作一个有界测试。
