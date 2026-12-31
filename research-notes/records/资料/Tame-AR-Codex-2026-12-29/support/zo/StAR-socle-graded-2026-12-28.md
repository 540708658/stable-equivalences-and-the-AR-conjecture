# 去底商按根基分次时的稳定单模计数

项目 2，2026 年 12 月 28 日。本文给出由去底商的分次产生非零单底次数的构造，结合[开轨道与去底商稿](StAR-socle-open-2026-12-28.md)使用。使用有限生成右模。构造本身不要求 tame。

## 1　结论与依赖

设 $k$ 代数闭，$A$ 为基本有限维自入射代数，无半单直因子，$\pi v$ 是顶为 $S_v$ 的投射 $P_v$ 的底标号。置 $\Lambda=A/\operatorname{soc} A$，$J=\operatorname{rad}\Lambda$。

**构造定理。** 若 $\Lambda$ 具有一个分次
\[
 \Lambda=\bigoplus_{i\ge0}\Lambda_i,\qquad
 \Lambda_0=\bigoplus_v k e_v,\qquad
 J=\bigoplus_{i\ge1}\Lambda_i,\qquad
 \Lambda\text{ 由 }\Lambda_0,\Lambda_1\text{ 生成},                 \tag{1}
\]
则存在基本自入射 $A_0$，去底商仍是 $\Lambda$，投射顶底置换仍是 $\pi$，且 $A_0$ 有整数分次使顶点为零次，全部投射单底均在同一个严格正的次数。这里不要求 $\Lambda$ 的所有投射有相同 Loewy 长度。(1) 等价于 $\Lambda\simeq\operatorname{gr}_{J}\Lambda$，特别包括任意单项式去底商和任意 $J^3=0$ 的去底商。

**计数推论。** 假定 $A$ tame 并满足 (1)。依赖 tame 第 24–26 稿中非零单底次数对任意 sms 的签名定理，$A$ 上每个 sms 均有 $s(A)$ 项，且任意有限维自入射 $B$ 满足
\[
    \underline{\operatorname{mod}} A\simeq\underline{\operatorname{mod}} B
        \quad\text{普通加性等价}\qquad\Longrightarrow\qquad s(B)=s(A).
\]
不要求另一端的呈示、等价的三角性或线性、周期或等轨长。若原代数有半单直因子，先去掉再检验 (1)。若 $\operatorname{rad}^4 A=0$，则 $\operatorname{rad}^3 A\subseteq\operatorname{soc}A$，所以也在范围内。此处的主张是覆盖范围，未判定这些子类在文献上的优先权。

## 2　自入射完成所需的配对

记 $R=\Lambda_0$。自入射性给出右 $\Lambda$ 模同构
\[
               e_vJ\simeq D_k(J e_{\pi v}).                         \tag{2}
\]
因为 $\operatorname{rad}P_v$ 是 $\Lambda$ 上 $S_{\pi v}$ 的内射包，模去底即得 (2)。反之，给定这些同构，等价于给出逐点非退化、对 $\Lambda$ 平衡的配对
\[
       \phi_v:e_vJ\times J e_{\pi v}\longrightarrow k,\qquad
                  \phi_v(xb,y)=\phi_v(x,by)\quad (b\in\Lambda).
\]
令 $S=\bigoplus_v k\omega_v$ 为 $R$ 双模，$e_v\omega_v e_{\pi v}=\omega_v$，其他顶点乘积由正交性定出。$A(\phi)=R\oplus J\oplus S$ 上保留 $R$ 的乘法及双模作用，$JS=SJ=S^2=0$，并置
\[
            x*y=xy+\sum_v\phi_v(e_v x,y e_{\pi v})\omega_v
                         \quad(x,y\in J),
\]
右边 $xy$ 是 $\Lambda$ 的乘积。平衡性和顶点约束给结合律。$J\oplus S$ 是根基。对 $e_v A(\phi)$ 中根基内、$J$ 分量非零的元素，可以右乘 $J$ 使乘积在 $\omega_v$ 上有非零系数，故它不在底中。顶外的生成元也不可能在底中，因为它不被 $\omega_v$ 消去。因此每个投射有指定的单底。取 $\omega_v$ 上值为一、其余为零的泛函，其核不含非零右理想，因为每个非零右理想遇底非零，且底中各单模两两不同。故代数 Frobenius，自入射。该论证也允许 $e_vJ=0$。

**更一般的直接判据。** 对 $\Lambda$ 的任一整数分次，只要 (2) 可按分次同构到共同平移，即所有配对可选成仅在两个次数和为同一个 $d\ne0$ 时才非零，§2 已给出所需完成。以下从 (1) 构造这样的分次。

## 3　先按长度分别配对

在 (1) 下，$J^i=\bigoplus_{j\ge i}\Lambda_j$（$i\ge1$）。把 $e_vJ$ 分成分次不可分解的右模直和，把 $J e_w$ 分成分次不可分解的左模直和。每个非零直和项都由它的一次部分生成，因为整个模如此，投影保次。

这里分次不可分解也普通不可分解。任一普通自箭是齐次分量的和，负次分量因一次生成而为零，严格正次部分组成幂零理想，零次自箭环局部，故整个端环局部。对一个左直和项的对偶也有普通不可分解性。根据 (2) 和普通 Krull–Schmidt 分解，右直和项 $U$ 可逐个配到左直和项 $V$，使 $U\simeq D_k V$。普通同构分成齐次分量后，至少有一项是同构，因为复合逆箭后各项之和为恒等，而端环局部。以 $l$ 记 $U$ 的最高非零次数，则 $V$ 的最高次数同为 $l$，配对仅在次数和 $l+1$ 上非零。$U$ 的底全集中在 $l$ 次，因为对偶的 $V$ 由一次生成。对 $V$ 同理。

汇总最高次数为 $l$ 的直和项，右、左两种分解写作
\[
               J=\bigoplus_l U_l=\bigoplus_l V_l .
\]
$U_l$ 是右理想并对左顶点分解封闭，$V_l$ 对偶。各对配对独立选取，异组间配对为零。以 §2 先形成一次辅助完成 $\widehat A$，根基记 $\mathfrak r$。此时乘法不一定已有所需分次。

## 4　两侧的一次过滤相同

写 $U_{l,i}=U_l\cap\Lambda_i$，$V_{l,i}=V_l\cap\Lambda_i$。对每个 $l\ge0$，
\[
      \bigoplus_{h\le l} U_{h,1}
       =\{x\in\Lambda_1:x\mathfrak r^{\,l+1}=0\}
       =\{x\in\Lambda_1:\mathfrak r^{\,l+1}x=0\}
       =\bigoplus_{h\le l} V_{h,1}.                                  \tag{3}
\]
第一个等号的包含由右理想和配对次数给出，因为 $\mathfrak r^{l+1}$ 模 $S$ 至少为 $l+1$ 次。反向，若 $x$ 含非零 $U_{h,1}$ 分量且 $h>l$，可取 $V_{h,h}$ 中的齐次向量与它非零配对，并按顶点选定非零的那一块。该向量在 $\Lambda$ 中属 $J^h$，故有 $\mathfrak r^h$ 中的提升，乘积仍在相应单底上非零。末等号对偶。中间等号因 Frobenius 代数根基幂的左右消去子相同。具体地，若 $I=\mathfrak r^{l+1}$，$xI=0$，取 Frobenius 泛函 $\lambda$ 及其自同构 $\sigma$。对 $y\in I,z\in\widehat A$ 有 $\lambda(yxz)=\lambda(xz\,\sigma(y))=0$，故 $yx=0$。反向同理。

## 5　不同长度的一次生成元不能相乘

称 $U_{l,1}$ 中的非零向量属于第 $l$ 组。先证 $x\in U_{l,1}$，$y\in U_{b,1}$ 在 $\Lambda$ 中满足 $xy\ne0$ 时 $l\le b$。此时 $l\ge2$。$xy\in U_{l,2}$，可在 $\widehat A$ 中选 $z\in V_{l,l-1}$ 使 $(x*y)*z$ 有非零单底分量。若 $b<l$，则 $yz=0$ 在 $\Lambda$ 中成立，因为其次数为 $l>b$ 而属于 $U_b$。所以 $y*z\in S$，与 $x*(y*z)\ne0$ 矛盾。

接着证明 $l=b$。沿用同一 $z$，因 $V_l$ 左侧由 $V_{l,1}$ 生成，可把 $z$ 写成长度 $l-1$ 的一次字的和，末字母在 $V_{l,1}$。由 (3)，最后这个字母只需第 $h\le l$ 组。把其余位置也按各 $U_{h,1}$ 分解。在 $\widehat A$ 中将这些字接在 $x,y$ 之后，至少有一个长 $l+1\ge3$ 的字非零。字中每一对相邻字母在 $\Lambda$ 中乘积均非零，否则在 $\widehat A$ 中这对的乘积落在 $S$，再乘旁边的根基元素就为零。由上一段，沿该字各组编号不降。起点编号为 $l$，第二个为 $b$，终点至多为 $l$，故必有 $b=l$。

于是 $\Lambda$ 中不同组的箭相乘为零。因 $U_l$ 从右由 $U_{l,1}$ 生成，其所有正次部分由同一组的字张成，故不同 $U_l$ 的乘积全零，且每个 $U_l$ 实为双边理想。

## 6　同一次数的最终完成

在 $\widehat A$ 中，$x\in U_l,y\in U_b$ 的混合单底配对在 $l\ne b$ 时只可能来自两个一次字母。因为总字长至少三的混合字在 $\Lambda$ 中必有相邻混合乘积为零，故在 $\widehat A$ 中全字为零。由配对次数，两个一次字母有非零单底配对还要求 $l=1$。按编号排序，配对矩阵因此分块上三角，各对角块均非退化。逐个 $e_vJ\times J e_{\pi v}$ 也是如此，其中每个 $l>1$ 的行块只配自己的列块，而 $U_{1,1}=V_{1,1}$ 本身已配对非退化。删去所有混合块，保留同组配对。它们仍平衡，因为各组均为双边理想且异组乘积为零。

令 $d$ 为所有出现的 $l+1$ 的公倍数，取正值，若 $J=0$ 则取一。第 $l$ 组的一次生成元改赋度 $d/(l+1)$，在 $U_{l,i}$ 赋度 $id/(l+1)$。同组乘积齐次，异组乘积为零，所有非零配对的次数和恰为 $d$。由 §2 得 $A_0$。

$J^3=0$ 时取 $J^2$ 为二次，取 $R$ 双模补空间为一次，得到 (1)。单项式去底商由路径长度给出 (1)。最后 $A_0$ 与 $A$ 共享全部 sms，且 tame 性由共同去底商传递，§1 的计数推论成立。引用链为[去底商稿](StAR-socle-open-2026-12-28.md) §§1–5、本稿 §§2–6 和 tame [第 25 稿](../../tame/25-mixed-orbits.md)、[第 26 稿](../../tame/26-open-labels.md) 的单向分次计数。对后两稿的复核见[审计记录](StAR-tame-audit-2026-12-28.md)。

