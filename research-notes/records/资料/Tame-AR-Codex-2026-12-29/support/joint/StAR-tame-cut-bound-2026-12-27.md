# 从项目 2 的切分公式到 tame 项目的单模数上界

2026 年 12 月 27 日，交叉核对稿。以下是合读两个项目时得到的推论，未作新颖性判断。

## 结论

设 $A$ 是代数闭域上的有限维 tame 自入射代数，$B$ 是任意有限维自入射代数，取右模。去掉半单块，设有普通加性等价
$F:\underline{\mathrm{mod}}\,A\longrightarrow\underline{\mathrm{mod}}\,B$。
记 $J=\operatorname{rad} A$，$\mathcal D_A=\operatorname{ind}\operatorname{Fac}(J_A)$ 为有限份右模 $J$ 的商中所有不可分解模的同构类集。由 [Chen–Chen–Wen–Xia, Proposition 5.2、Remark 5.3](https://arxiv.org/pdf/2611.41684#page=24)，该集合有限。

先假设无孤立稳定顶点。令 $\mathcal S_B$ 为 $B$ 的单模集，则有可分裂的整线性单射
\[
                 \mathbb Z[\mathcal S_B]\ \longrightarrow\
                 \mathbb Z[\mathcal D_A].
\]
该单射及左逆均可取为与 Nakayama 置换 $\nu$ 相容。因此
\[
                      s(B)\le |\mathcal D_A|.
\]
有孤立顶点时，对非孤立部分使用上式，孤立部分另计。下面也直接给出无需对孤立点使用平移恢复的总数证明。

## 直接证明

$J$ 的任意有限直和的商都没有非零投射直和项。否则满射会在该项上分裂，而自入射性使该投射项嵌入相应正则模直和的根基后也分裂，矛盾。每个普通单模 $S$ 都属于 $\operatorname{Fac}J$。事实上 $S$ 的内射包 $I$ 为非单不可分解投射，$S$ 在 $I$ 内本质，故 $I$ 的任一长二子模 $V$ 有 $VJ=S$，而 $V$ 的投射盖限制后从有限份 $J$ 满到 $S$。这里 $V$ 可取 $I/S$ 中任一单子模的原像。

记 $S_i^B$ 为第 $i$ 个单模，$X_i$ 为 $F^{-1}(S_i^B)$ 的无投射项代表。定义
\[
 d_F:\mathbb Z[\mathcal D_A]\to\mathbb Z[\mathcal S_B],\qquad
 [Y]_\oplus\longmapsto \text{无投射项代表 }F(Y)\text{ 的普通组成向量}.
\]
这是分裂群的映射，只使用直和可加性。再令
\[
 j(e_i)=
 \begin{cases}
 [X_i]_\oplus,&X_i\text{ 单},\\
 [X_i J]_\oplus-[\Omega_A(\operatorname{top}X_i)]_\oplus,&X_i\text{ 非单}.
 \end{cases}
\]
两个模都属于 $\operatorname{Fac}J$，因为前者是根基，后者是投射盖的根基。这里 $[Y]_\oplus$ 按不可分解直和项的普通重数展开。

当 $X_i$ 非单时，设 $U=X_iJ$，$W=X_i/U$。有三角
$\Omega W\xrightarrow{f} U\to X_i\to W$。包含 $U\to X_i$ 在稳定商中非零，因为它在底上非零，而无投射项模之间经投射分解的态射杀掉底。故 $f$ 不是可分裂满射。加性等价保持锥对象的同构类，见 [tame 审计 §2](../../tame/01-audit.md)。本处也可仅使用 $f$ 右极小时锥是极小弱余核的靶这一事实。事实上若 $f$ 在源的某个非零直和项上为零，锥 $X_i$ 含有该项的移位作直和项，且另一个锥非零，因为 $f$ 不是可分裂满射，矛盾。所以无须在孤立对象上先恢复 $\Omega$。

取 $N,M$ 为 $F\Omega W,FU$ 的无投射项代表。实现 $Ff$ 的锥并去掉余核的投射项，得到 $0\to N\to M\oplus P\to S_i^B\to0$，其中 $P$ 投射。若 $P\ne0$，则 $P\to S_i^B$ 非零，否则核含投射项。若 $M\to S_i^B$ 也非零，则它满，$P$ 的映射可经它提升，变换坐标使 $P$ 落入核，再次矛盾。故此时 $M\to S_i^B$ 为零，$Ff$ 稳定可分裂满，矛盾。因此 $P=0$。于是
\[
 d_F([U]_\oplus)-d_F([\Omega W]_\oplus)=e_i .
\]
单模情形由定义成立。即 $d_F j=1$。这是[项目 2 真切分公式 (4)](../zo/StAR-relative-cuts-2026-12-27.md)和 [tame 第 11 稿 §1](../../tame/11-covers.md)的共同用法。

## 轨道数也有上界

在无孤立点条件下，$F$ 在对象同构类上与 $\nu$ 交换。两端的 $\nu$ 均为模范畴正合自等价，保持顶、根基和极小投射盖，故 $j,d_F$ 都与相应置换相容。

取 $\nu$ 在两有限集合上的置换阶的公倍数 $m$。任取素数 $p$，把模 $p$ 约化的分裂单射限制到 $\langle\nu^{m/p^{v_p(m)}}\rangle$。长为 $p^a u$、$p\nmid u$ 的轨道分成 $u$ 个长为 $p^a$ 的圈。每个这样的圈在 $\mathbb F_p$ 上给出一个大小为 $p^a$ 的特征值 1 的 Jordan 块。直和因子的每种块的数目均不超过原空间的对应数目。因此每个 $a\ge0$ 都有
\[
 \#\{S\in\mathcal S_B:v_p(|\nu^\mathbb Z S|)=a\}
 \ \le\
 \#\{Y\in\mathcal D_A:v_p(|\nu^\mathbb Z Y|)=a\}.
\]
若右端所有轨道长度都等于 $q$，左端所有轨道也都有长度 $q$。更一般地，此式可容许少量短轨道，且给出定量限制。

## 还差什么

$\mathcal D_A$ 可能远大于 $s(A)$。例如 $k[x]/(x^l)$ 的 $\mathcal D_A$ 有 $l-1$ 项而 $s(A)=1$。因此该上界不能独自证明稳定 AR 猜想。对具体模型，可以先把轨长和有限上界同第 11 稿的禁区相交，再决定是否有必要分析剩下的重数。没有声称已把任何一个覆盖例的所有较大候选排除。
