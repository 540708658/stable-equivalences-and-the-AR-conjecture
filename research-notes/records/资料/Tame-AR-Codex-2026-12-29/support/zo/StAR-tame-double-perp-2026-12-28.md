# 补全选管的双正交与连通性

项目 2，2026 年 12 月 28 日。研究证明，待复核。沿用[选管稿](StAR-tame-orthogonal-tubes-2026-12-28.md) 和[核平方稿](StAR-tame-invisible-factor-2026-12-28.md)。$A$ 是代数闭域上连通、基本、表示无限、tame 自入射代数，$\mathcal T=\underline{\operatorname{mod}}A$。$\mathcal U$ 是非空、按全部同函数管补全、对移位封闭的一批管，其内部满足选管稿 (1)。记 $\mathcal W=\mathcal U^\perp$。这些正交在稳定 Hom 上取，涉及的类对 Serre 和悬移封闭，正交方向可以互换。

**定理。** 有二择一
\[
       \boxed{\quad \mathcal W=0\qquad\text{或}\qquad
                   \mathcal W^\perp=\mathcal U .\quad}              \tag{1}
\]
故若有一件被选管检出的管外不可分解对象，与所有漏掉的对象在稳定范畴中正交，就已经落在[选管稿总数定理](StAR-tame-orthogonal-tubes-2026-12-28.md)的范围。证明不假定 $\mathcal U$ 只由原 (B) 管组成，也不假定全部外部对象非周期。

## 1　先在正交部分内恢复一般子对象

置 $\mathcal C=\mathcal W^\perp$，这是含 $\mathcal U$ 的厚子范畴。$\mathcal V$ 指无 $\mathcal U$ 直和项的对象。用选管稿的 $D=H/I$、$J(X,Y)=I(Y,\mathbb S X)^\perp$。由核平方定理，
\[
 I(X,Y)=J(X,Y)\qquad\text{若至少一端在 }\mathcal C .               \tag{2}
\]
记 $\mathcal F=\operatorname{mod}\mathcal T$，$\mathcal R$ 是沿所选管全部上升射线取极限测试的 Serre 商，$P X$ 是 $H(-,X)$ 在其中的像。再按一般秩取 Serre 商 $\mathcal R\to\mathcal Q$，写 $\overline X$ 为 $P X$ 的像。$\mathcal Q$ 由选管稿 §4 半单，诸 $\chi_i$ 在其中是联合严格正的可加函数，给 $\chi_i(\bar X)=b_i(X)$。$P$ 的箭核为 $I$，在任意三角上给出长正合列，见该稿 §7 开头不依赖 $\mathcal W=0$ 的论证。

**满性。** 对任意 $Y\in\mathcal C$ 及任意 $X$，$\operatorname{Hom}_{\mathcal R}(P X,P Y)=D(X,Y)$。子商表示给 $a:L\to X,g:L\to Y$，$P a$ 满、$P g$ 为给定箭与它的复合。取三角 $K\xrightarrow i L\xrightarrow a X\to\Sigma K$。连接箭在 $I$ 中，故它的全部移位及 Serre 像也在 $I$，$P i$ 及 $P(\mathbb S i)$ 都单。$gi\in I(K,Y)=J(K,Y)$。$J(L,Y)\to J(K,Y)$ 满，由 $D(Y,\mathbb S K)\to D(Y,\mathbb S L)$ 的单性对偶即得。减去提升，$g$ 经 $a$ 分解，证明满性。

**扩张封闭。** $P\mathcal C$ 在 $\mathcal R$ 内对扩张封闭。给 $0\to P Y\to M\to P X\to0$，$X,Y\in\mathcal C$。从可表满到 $M$，复合到 $P X$ 仍满，提升复合成 $a:L\to X$。这里因 $X\in\mathcal C$ 可用满性，$L$ 不要求在 $\mathcal C$ 中。照上段取三角，连接箭属于 $I$。$P K$ 为该满射的核，核上的箭到 $P Y$ 可提升。将此箭的悬移后接连接箭得到的新三角，其前两端为 $Y,X$，连接箭仍在 $I$ 中。由比较及推出，中项的像为 $M$，而中项属于厚子范畴 $\mathcal C$。

$\ker(\mathcal R\to\mathcal Q)$ 仍恰为 $P\mathcal U$。事实上任一件为 $P f$ 的像，一般秩为零时其到 $\mathcal V$ 的部分为零，由商箭表得它嵌入 $P U$，其中 $U\in\mathcal U$。所选管的全部口给单对象，管上任一准长 $l$ 的对象有这样的 $l$ 个因子，由上升极限及网格得到。于是扩张封闭使所求对象来自 $\mathcal C$。在 $\mathcal C$ 内 $b=0$ 就只含 $\mathcal U$ 项，因为 $\mathcal C\cap\mathcal W=0$。

**一般子对象提升。** 取 $X\in\mathcal C\cap\mathcal V$。每个 $\bar X$ 的子对象都能写成 $\bar X_0$，$X_0\in\mathcal C\cap\mathcal V$。在半单商中取补，把两者分别提升为 $P X$ 的子对象 $M,N$。交为零，因为 $P X$ 没有非零 $P\mathcal U$ 子对象。这里 $D(\mathcal U,X)=0$ 且有满性。余商为 $P U$。映射 $P X\twoheadrightarrow P U$ 可以提升到实际箭，取纤维得 $M\oplus N$ 来自 $\mathcal C$。由满忠实及幂等完备性分别得到 $M,N$ 的代表，去掉 $\mathcal U$ 部分即可。幂等完备性用 $\mathcal C$ 内没有非零被 $P$ 杀掉的对象，在每个有限直和的端环上 $I$ 包含于根基。

## 2　不能有一件不可分解对象同时跨越两部分

称某个 $\mathcal Q$ 单型被 $\mathcal C$ 使用，若它出现为某个 $X\in\mathcal C$ 的 $\bar X$ 直和项。取任意不可分解 $Y\in\mathcal V$。取 $\bar Y$ 的所有被 $\mathcal C$ 使用的等型直和部分 $M$，假设 $M\ne0$。它可嵌入来自 $\mathcal C$ 的有限直和，故由 §1 可取 $X\in\mathcal C\cap\mathcal V$ 使 $\bar X\simeq M$。因而 $b(X)\le b(Y)$。

用选管稿 §3 的评价 $q:Y\to Y'$ 和插值，取 $a:X\to Y'$ 在每个方向一般单。悬移也一般单，故锥 $L$ 满足
\[
      0\to\bar X\to\overline{Y'}\to\bar L\to0,\qquad
                 \overline{Y'}\simeq\bar Y.
\]
这里 $\bar L$ 不含任何被 $\mathcal C$ 使用的单型。分出 $L=L_u\oplus L_0$，$L_u\in\mathcal U,\ L_0\in\mathcal V$。有
\[
                 H(L_0,\Sigma X)=0 .
\]
确实 $D(L_0,\Sigma X)$ 和 $D(\Sigma X,\mathbb S L_0)$ 分别单入 $\mathcal Q$ 中对应的 Hom，因为两端都在 $\mathcal V$，$I$ 正是一般核。第一项由单型不交而零。$\mathbb S$ 诱导 $\mathcal Q$ 上自等价，保持被 $\mathcal C$ 使用的单型集合，第二项同为零。再用 (2) 得到断言。这一步不能仅从 $D$ 的单向消失推回 $H$。

故三角的 $L_0$ 分量分裂，$Y'\simeq L_0\oplus M_0$，其中 $M_0$ 为 $L_u$ 与 $X$ 给出的三角中项，属于 $\mathcal C$ 且一般像非零。$Y'$ 不可分解。这里直接核查，评价批 $\Gamma$ 的口 $G$ 到 $Y'$ 的求值经 $d_Y$ 同构到 $H(G,\Sigma L_Y)$ 的几乎消失块，所以到 $\Sigma G=\mathbb S G$ 的分量是一组 Hom 基。故 $d_Y$ 为全基余评价，可由 $Y'$ 恢复 $Y$。若 $Y'$ 分解，余评价分块，某个非零直和项的余评价须为同构，迫使该项属于 $\mathcal U$，与 $Y'\in\mathcal V$ 矛盾。于是 $L_0=0$，$Y'\in\mathcal C$，再由 $q$ 的锥在 $\mathcal U$ 内得 $Y\in\mathcal C$。

## 3　连通性

方向集合分成 $D_1,D_2$，$i\in D_1$ 表示有某个 $X\in\mathcal C\cap\mathcal V$ 使 $b_i(X)>0$。由 §2，任意 $\mathcal V$ 内不属于 $\mathcal C$ 的不可分解 $Y$ 在 $D_1$ 上全零。确实若有共同正坐标，则有限插值给 $X\to Y'$ 一般非零，故 $\bar X,\bar Y$ 有共同单型，矛盾。两个方向集对悬移封闭。

现在将 $\mathcal C\cap\mathcal V$ 及 $D_1$ 上的全部所选管列为第一组，把其余不可分解对象列为第二组。两组在全部移位下双向正交。对 $\mathcal V$ 两端用 (2) 和方向支撑不交。含一条所选管时用整层口值公式以及移位封闭性；两条所选管之间用选管稿 (1)。两组各自是厚子范畴，因为对任一组内箭取锥，另一组到此锥的 Hom 为零，故不可能有另一组的直和项。连通自入射块不能有这种非平凡分解，因全部普通单模被非零一次扩张连通，且生成稳定范畴。若 $\mathcal W\ne0$ 则第二组非空，故 $D_1$ 为空，亦即 $\mathcal C=\mathcal U$，证毕。

## 4　对两套标号的分解

若 $\mathcal W\ne0$，每件标号恰在以下三部分之一。选管中的项，漏掉的 $\mathcal W$ 项，以及与两边都接触的项。尤其核平方稿 (3) 的第三式变成
\[
       \dim I^2(Z,\mathbb S Z)=|\mathcal Z|-|\mathcal Z\cap\mathcal U|,\quad
       \dim (I^2\cap J)(Z,\mathbb S Z)
                  =|\mathcal Z|-|\mathcal Z\cap\mathcal U|-|\mathcal Z\cap\mathcal W|.
\]
若两正交部分均非零，第三类标号必非空，否则由生成和正交分解违背连通性。尚不能断言这三个维数各自与标号系统无关。

