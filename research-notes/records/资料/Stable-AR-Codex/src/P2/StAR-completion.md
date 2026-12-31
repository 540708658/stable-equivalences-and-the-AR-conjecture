# 去底核的补项由逆向余合痕实际给出

2026-12-18　接《QH-AR-tails》第 16 节和《StAR-kernel》。本稿求出一层和相邻两层去底核的**完整**倾斜补项。第一层给正反向所有非单核种数的精确差。依赖《QH-AR-tails》的高次合痕引理，本文列出实际所用条件以便独立检查。

## 1　记号与结果

取代数闭域上无半单块的基本自入射代数 $A,B$，$n,m$ 为各自的单模种数，$F,G$ 为互逆三角稳定等价。单模为 $S_i,T_b$，无投射代表为 $X_i=FS_i,Y_b=GT_b$。$(-)^\vee$ 为域对偶。实际 Morita 型输入可先作《QH-AR-trace》§§4–5 的两点构造，仍用同一记号。要求 $B$ 有点 $g$，$A$ 有点 $h$，满足《QH-AR-tails》§1 的条件。即在 $B$ 侧涉及 $g$ 的箭由进出各点的至少五条箭和至少五个环给出，按底置换反向配对到单底，其余涉及这些箭的非配对根基乘积为零；每个 $X_i$ 或在 $g$ 无分量，或等于 $T_g$。$A,h,Y$ 同样。取相反代数和对偶时条件也成立。

令 $D=B/\operatorname{soc}B$。对 $s\ge3$ 及 $a=s+1$，记
\[
 L_i=\Omega_B^s X_i,\quad K_i=\Omega_D L_i
        =\Omega_B^a X_i/\operatorname{soc}\Omega_B^a X_i,\quad
 N_b=\Sigma_A^{s+2}Y_b,\quad \Sigma=\Omega^{-1}.
\]
用 $\#Z$ 记 $Z$ 的不同不可分解直和项种数，含重复的只算一次。下标 $I$ 表在 $I\subseteq\{1,\dots,n\}$ 上取和，$\operatorname{soc}_I$ 表底中这些单模的全体分量。令
\[
 q_B(a)=\#\bigoplus_i K_i,\qquad
 q_{A^{\rm op}}(a)=\#\bigoplus_b
  \left(\Omega_{A^{\rm op}}^a Y_b^\vee/
                    \operatorname{soc}\Omega_{A^{\rm op}}^a Y_b^\vee\right).
\]

**定理 1。** 对任一 $I$ 同时有
\[
   m+\#K_I=|I|+\#\bigoplus_b(N_b/\operatorname{soc}_I N_b).              \tag{1}
\]
特别
\[
     m+q_B(a)=n+q_{A^{\rm op}}(a),\qquad
      c_B(a)-c_{A^{\rm op}}(a)=2(n-m),                                  \tag{2}
\]
这里 $c$ 只数相应的非单不可分解项。两边都允许大量非单核。没有用 $G$ 的组成阵等于 $F$ 组成阵的转置。正向的另一侧必须是**相反代数上的对偶族**。

(1) 给出实际秩下界的一个分解。对任意不交的 $I,H$，设 $r(I)=\#\bigoplus_b(N_b/\operatorname{soc}_I N_b)$，则
\[
       r(I)+r(H)-r(I\cup H)-r(\varnothing)
               =|\operatorname{ind}K_I\cap\operatorname{ind}K_H|.         \tag{3}
\]
对任意多组的交可继续作容斥。公式给出了同一个逆向余合痕表上所有部分删底后分裂的种数。未证明右端足以抵消全部非单核。

## 2　只把去底投射的普遍扩张加进来

第 2 节只需 $D$ 基本有限维、$L$ 基本、$\operatorname{Ext}^1_D(L,L)=0$。令 $K=\Omega_D L$，$H=\operatorname{End}_D(D\oplus K)^{\rm op}$，$h_U=\operatorname{Hom}_D(D\oplus K,U)$。允许 $L$ 只取前述 $I$ 上的和。对每个不可分解 $D$-投射 $\bar P_b$，取
\[
                0\to\bar P_b\to E_b\to L(b)\to0,                       \tag{4}
\]
$L(b)\in\operatorname{add}L$，各分量在 $\operatorname{Ext}^1_D(L_i,\bar P_b)$ 中取一组向量空间基即可。允许删去可由其他分量经拉回生成的冗余项，也可全留。则
\[
              h_L\oplus\bigoplus_b h_{E_b}
                 \quad\text{为投射维数至多一的倾斜模}.                   \tag{5}
\]

**证明。** 每支 $K\to L$ 经 $D$-投射分解，由 $\operatorname{Ext}^1_D(L,L)=0$ 将其延到 $L$ 的覆盖即可。故投射覆盖列给出
$0\to h_K\to h_{P_L}\to h_L\to0$，(4) 经 $h$ 仍正合。$D$ 在生成元内，$h$ 在所有 $D$-模上全忠实。由该投射分解有
$\operatorname{Ext}^1_H(h_L,h_U)=\operatorname{Ext}^1_D(L,U)$。
特别 $U=E_b$ 时，(4) 的连接满射和刚性给出零。用 (4) 在第一变量的长正合列得 (5) 的全部正次扩张消失，且投射维数至多一。由 (4) 的三角取回全部 $h_{\bar P_b}$，再由投射分解取回 $h_K$，故厚生成。由 [Aihara–Iyama 定理 2.27 及推论 2.28](https://arxiv.org/pdf/1009.3370)，去重后的项数为 $\#(D\oplus K)$，这里不要求 $H$ 有限整体维数。证毕。

要紧的是只需要 $m$ 个整组 (4)，不必逐种 $K$ 再作扩张。一个 $E_b$ 仍可能分成许多不同的项。下一节确定它的整个分裂类。

## 3　逐列算出一层补项

在第 1 节的高次条件下，有下列事实。

* $\Omega_B L_i$ 的底为其覆盖源 $P_{L_i}$ 的底，且在根基内。每一覆盖坐标内的底都可由 $\Omega_B L_i$ 中的一支纯新箭再乘配对箭得到。$L_i,\Omega_B L_i$ 及对偶方向的相应高次合痕均不可分解，顶包含每种单模至少两份。
* $K_i$ 无 $D$ 投射直和项，并且 $K_i$ 中每种单模均有直和项。确实 $K_i\subset J_D\bar P_{L_i}$，被所有涉及 $g$ 的箭杀掉，任一非零 $D$ 投射均无此性质。极小分辨率中，在上一覆盖坐标内有独立纯新箭落在核的顶内，模掉底后成为单直和项。顶为 $g$ 的覆盖坐标提供各点的这些箭。
* $\operatorname{Ext}^1_D(L_i,L_j)=0$，两层 $L_i,\Omega_B L_i$ 一起取时仍成立。这用《QH-AR-tails》(9)(10)。在 $B$ 上表示扩张的箭 $\Omega_B L_i\to L_j$ 对应去底扩张恰当杀掉源的底。在所用范围，从高层到低层的稳定箭由其在底上的作用忠实检测。该稿引理 3 给出检测所需的 $\Sigma_A^t Y_b$ 对 $\Omega_A^q S_i$ 的生成性。

写 $\bar P_b=B e_b/\operatorname{soc}B e_b=\Sigma_B T_{\sigma b}$，$\sigma$ 为顶到底的置换。则
\[
      \operatorname{Ext}^1_D(L_i,\bar P_b)
         =\operatorname{Ext}^1_B(L_i,\bar P_b).                        \tag{6}
\]
每支 $\Omega_B L_i\to\bar P_b$ 均落在根基内，否则给 $D$ 投射的满射，迫使它是源的直和项，与顶重数矛盾。纯新箭的作用杀掉目标根基，因此该箭在源的底上为零。用覆盖推出扩张即得 (6)。

在 (4) 取完整基。把三角用 $\Psi=\Sigma_A^s G$ 送回 $A$ 侧。得到
\[
        \Sigma_A^{s+1}Y_{\sigma b}\to\Psi E_b
          \to \bigoplus_{i\in I} S_i^{a_{ib}}
               \xrightarrow{\epsilon} \Sigma_A^{s+2}Y_{\sigma b}.
\]
(6) 表明 $\epsilon$ 对每种单模正好是全部稳定箭的基。到无投射对象的单模出发箭没有非零的投射因子化，故 $\epsilon$ 就是所选底的包含。于是
\[
             \Psi E_b\simeq\Omega_A
                        (N_{\sigma b}/\operatorname{soc}_I N_{\sigma b}).
                                                                         \tag{7}
\]
(4) 在 $D$ 上，无 $B$ 投射直和项。右边括号内也无 $A$ 投射直和项，且无 $\Sigma_A S_i$ 直和项。否则 $N_{\sigma b}$ 满到 $A/\operatorname{soc}A$ 上的投射 $\Sigma_A S_i$，故分裂。而 $N_{\sigma b}^\vee$ 是对偶方向的高次合痕，极小顶重数和单底性排除了这种同构。因而 (7) 的全部项与 $S_i$ 不重合。代入 (5) 去重计数得到 (1)。

## 4　把另一边也改写成同阶的核

在 $A^{\rm op}$ 上置 $Z=\Omega^a Y_b^\vee$，$P\to Z$ 为极小覆盖，$M=Z/\operatorname{soc}Z$，$J$ 为该代数根基。第 3 节中的纯箭性质给出
\[
      \Sigma(J\Omega Z)=P/J\Omega Z=P/J\Omega M=:\widehat M,\qquad
                       \widehat M/\operatorname{soc}\widehat M=M.        \tag{8}
\]
第一式的内射包为 $P$，因为 $\operatorname{soc}P\subseteq J\Omega Z$。中间等式由底在去底覆盖中可用纯新箭提升得到。详言之，$\Omega M$ 是 $\operatorname{soc}Z$ 在 $P$ 中的原像，选出提升后其根基只比 $J\Omega Z$ 可能多出 $\operatorname{soc}P$，而该底已经在 $J\Omega Z$ 内。最后，$\Omega M/J\Omega M$ 显然在 $\widehat M$ 的底中。任何底元素若投到 $Z$ 中非零，必落在 $\operatorname{soc}Z$，仍在 $\Omega M$ 的原像内。故等号成立。

$\widehat M$ 的构造保直和，且在 $M$ 的所有直和项上保持不可分解并反映同构。它无单直和项，因为其底 $\Omega M/J\Omega M$ 在根基内。由 (8)，它也无投射直和项。于是 $\#J\Omega Z=\# M$，此式对全体 $b$ 取和仍成立。左边为 $(N_b/\operatorname{soc}N_b)^\vee$ 的不同项数。代入 (1) 得 (2)。两侧每种单模都出现，故非单部分的差为 $2(n-m)$。

## 5　两组任选子集的版本

对 $A^{\rm op}$-模 $U$，令 $J_I U$ 为到顶中 $I$ 分量的投影之核，$J_\varnothing U=U$。取两组标号 $I,H$，允许相同。$K'_j=\Omega_D\Omega_B L_j$。这次令
\[
    W=\bigoplus_b N_b^\vee,\qquad
    P=P(W),\qquad U_{I,H}=J_I P/J_H\Omega W .
\]
设 $r_{I,H}$ 为 $U_{I,H}$ 的不同不可分解直和项中，删去全部 $\Omega S_i^\vee$（$i\in I$）、全部 $S_j^\vee$（$j\in H$）以后的个数。所有这些合痕在 $A^{\rm op}$ 上取。则
\[
         m+\#(K_I\oplus K'_H)=|I|+|H|+r_{I,H}.                         \tag{9}
\]
特别两组均为全部时，右端最后一项就是
\[
          \#_{\rm ns}\big(J P(W)/J\Omega W\big)
             =\#_{\rm ns}\big(J\,\widehat{W/\operatorname{soc}W}\big),    \tag{10}
\]
下标只取非单项。与 (1) 相比，这里无需在相邻层之间另挑相容的微分。

**证明。** 两层 $L_I\oplus\Omega_B L_H$ 的去底一次扩张均消失，而且无重合。无重合可用《QH-AR-tails》(7) 的单向零稳定同态，或用 $A$ 上 $S_i$ 与非单 $\Omega S_j$ 区分。用 (5)(6) 的完整基，先施 $\Psi$，再取模对偶和旋转。每个 $\Omega(\Psi E_b)^\vee$ 为下列箭的三角纤维，现按全部 $b$ 取和：
\[
              W\longrightarrow
             (\operatorname{top}W)_I\oplus
                 \Sigma\big((\operatorname{top}\Omega W)_H\big).
\]
第一分量可取普通投影。第二分量对应把覆盖列沿 $\Omega W\to(\operatorname{top}\Omega W)_H$ 推出，所得中项为 $P/J_H\Omega W$。再取第一分量的核，即得 $J_I P/J_H\Omega W$。这是先对第二分量取纤维再对复合到第一分量取纤维的八面体。因 $\operatorname{soc}P\subseteq J\Omega W$，该商无投射直和项。与两组 $L$ 重合的项经 $\Omega(-)^\vee\Psi$ 正好是规定删去的项。故 (9) 成立。两组全取时 $J P/J\Omega W$ 被所有涉及 $h$ 的箭杀掉，而 $\Omega S_i^\vee$ 上总有这种箭的非零作用，因配对可得单底。此时只需删掉单项。(10) 的等号由 (8) 得到。

可取同一 $W$ 检验任一 $I,H$。由 (9)，
\[
 |\operatorname{ind}K_I\cap\operatorname{ind}K'_H|
       =r_{I,\varnothing}+r_{\varnothing,H}-r_{I,H}-m.                \tag{11}
\]
所以两层都保留时不能把个别核的种数相加，也不能把每个非单核同某一项 (10) 逐个配对。

## 6　对计数的含义

令 $c_B(a,a+1)$ 数两层去底核的不同非单项并集，记 (10) 为 $u_{A^{\rm op}}(a+1)$。则
\[
               2(n-m)=c_B(a,a+1)-u_{A^{\rm op}}(a+1).                 \tag{12}
\]
这说明在原来的部分倾斜计数中，补项确实来自逆向模的实际根基运算。与 (2) 合用，
\[
 u_{A^{\rm op}}(a+1)-c_{A^{\rm op}}(a+1)
     =|\operatorname{ind}K(a)\setminus\operatorname{ind}K(a+1)|.
\]
将 $a+1$ 换到最后一项的另一处，类似得到相反的新增项数。本文没有证明两边非单核种数相同。单用 (2) 或 (12) 重复计数仍然会保留全部原差。
