# 任意真子模给出的整系数列与秩界

研究稿。取代数闭域上的基本有限维自入射代数 $A,B$，去半单块。$F$ 是普通稳定范畴的加性等价，$G$ 为逆。只对无投射代表取普通组成。记 $S_i,T_v$ 为两组单模，$X_i=FS_i,Y_v=GT_v$。记 $H$ 为稳定 Hom，$p$ 为经投射因子化的映射空间维数，$\Omega$ 取极小投射覆盖核。$K$ 表示 $B$ 的无投射模按直和得到的分裂群。

## 1　同一个左逆对所有切分有效

任取一组非单的 $X_i$，逐项任选非零真子模
\[
             0\longrightarrow U_i\longrightarrow X_i
                   \xrightarrow{b_i} W_i\longrightarrow0,\qquad
             V_i=\Omega_B W_i .
\]
$U_i,W_i$ 均无投射直和项。定义两个群同态
\[
     d[Z]=[GZ]_{\rm comp},\qquad
     h[Z]=(\dim H_B(X_j,Z))_{j=1}^{n(A)}
\]
作用在 $K$ 上。则
\[
 \boxed{\qquad d([U_i]-[V_i])=\mathbf e_i,\qquad
                  h([U_i]-[V_i])=0 .\qquad}                         \tag{1}
\]
这里 $G$ 是稳定逆在对象上的取值。直接用不删投射的张量函子会改变等式。

**证明。** 先说明稳定等价的使用范围。除掉稳定范畴的孤立对象后，$\Omega,\Sigma$ 在对象上由加性范畴决定。对不可分解靶的一支非零非可逆箭，连续取两次极小右弱核，第二次的源就是靶的合痕。在一般箭上先分出靶的零分量，剩余左极小箭的三角纤维由一次极小右弱核恢复，被分出的靶分量贡献其合痕。这还说明加性等价保持指定箭的锥的对象。细节见 [additive-intervals §1](../P2W/additive-intervals.md)。孤立对象都是单模，两端匹配，对这里的非单项没有影响。由几乎消失箭所确定的稳定 Serre 函子及它与 $\Omega$ 的关系，$X_j$ 受 Nakayama 函子 $\nu$ 置换。

在稳定三角
\[
            V_i\xrightarrow{\alpha_i}U_i\longrightarrow X_i
                         \xrightarrow{b_i}W_i
\]
上，$H_B(X_j,U_i)\to H_B(X_j,X_i)$ 为零。否则稳定正交性迫使 $j=i$，真包含就有稳定右逆，不可能。这里用到不可分解无投射代表的自同态若稳定可逆，则普通可逆。类似地 $H_B(W_i,\nu X_j)\to H_B(X_i,\nu X_j)$ 为零，因为 $b_i$ 没有稳定左逆。由 Serre 对偶，$H_B(X_j,\Omega b_i)$ 为零。故 $H_B(X_j,\alpha_i)$ 全部是同构。

对 $G\alpha_i$ 取普通代表 $a_i:GV_i\to GU_i$。它在每个单模的 Hom 上为同构，因为无投射代表上来自单模的经投射映射全零。故 $a_i$ 在底上是同构，从而单射。其普通余核是 $GU_i$ 的商，没有投射直和项，稳定为 $G X_i=S_i$。因此有真正的短正合列
\[
              0\longrightarrow GV_i\xrightarrow{a_i}GU_i
                            \longrightarrow S_i\longrightarrow0       \tag{2}
\]
且前两项的底相同。这给出 (1)。全程只对单模端环上的维数作比较，加性等价即足够。

**直接数值复核。** 置 $E_{\cdot v}=d_A Y_v$，$L_{\cdot i}=d_B X_i$，$C_A,C_B$ 按投射列记。逐模补投射公式给
\[
 d[Z]=E d_B Z-C_A(p(Z,X_j))_j,\qquad E C_B=C_A L^{\mathsf t}.
\]
若 $t$ 是 $W_i$ 的顶重数列，则
\[
      p(V_i,X_j)=t^{\mathsf t}d_B X_j-\dim\operatorname{Hom}_B(W_i,X_j).
\]
又有 $p(U_i,X_j)+\dim\operatorname{Hom}_B(W_i,X_j)=p(X_i,X_j)$。这是因为投射因子化可从子模延拓，且经 $b_i$ 复合得到的箭总为稳定零。相减也给出 (1) 第一式。

## 2　可直接扣除的行数

记所选的非单标号集为 $I$，$\mathcal R$ 为全部 $U_i,V_i$ 出现的不可分解直和项同构类集合。以 $\mathcal R$ 作行，设 $\Gamma_i=[U_i]-[V_i]$，$H_{\mathcal R}=(\dim H_B(X_j,R))_{j,R}$。对任意辅助域 $K_0$ 均有
\[
           |I|+\operatorname{rank}_{K_0}H_{\mathcal R}
                               \ \le\ |\mathcal R| .                 \tag{3}
\]
确实 $d\Gamma$ 是单位列，且 $H_{\mathcal R}\Gamma=0$。所以可对所有子集同时用这个界。对于同一标号另取若干切分产生的差列，它们共同处在 $\ker d\cap\ker h$，若也纳入这些行，则 (3) 的左端还可加上差列的秩。每个非空 $\mathcal R$ 在有理数上至少能扣去一行，因为任一非投射模都受某个 $X_j$ 检测。

应用时所需的是右边扣去这两类已知维数后不超过未匹配的普通顶点数。一般情形中 $|\mathcal R|$ 可能很大，目前没有这样的统一上界。尤其不能直接把 $U_i,V_i$ 换成普通组成或固定窗口的根基层重数。

## 3　固定两端时的另一个证明及适用范围

这里只用 $B$ 自入射和一族稳定正交砖 $X_j$，它们从左检测所有非投射模。不需要 $A$ 或 $\nu$ 封闭。

固定 $U,W$，看所有短正合列 $0\to U\to Z\to W\to0$，要求中项无投射直和项且非零。若有这样的列，则有一个 $j$ 使每个这样的中项都满足 $H_B(X_j,Z)\ne0$。因此不可能有两组不交标号的非零直和都作这样的中项。

确实，连接箭 $\alpha:\Omega W\to U$ 必在稳定范畴的根基中。若有可逆的不可分解分量，按 $\Omega$ 的等价性及源靶可逆换基分出一块，所对应的扩张正是相应投射覆盖列，中项会有投射项。稳定自同构可在无投射代表上提升为普通自同构。反过来不声称根基箭的中项没有投射项。

在根基这一向量空间上，$\dim H_B(X_j,\operatorname{cone}\alpha)$ 上半连续。由三角长正合列可写成常数减去 $H_B(X_j,\alpha)$ 和 $H_B(X_j,\Sigma\alpha)$ 的秩。若每个 $j$ 均能取到零，就存在同一支根基箭使这些维数全零。由检测性其锥为零，故是同构。这迫使 $U=\Omega W=0$，与原列矛盾。

所以即使只在这一较弱的条件下，成对的列 $([U_i],[W_i])$ 仍在两个分裂群的直和中有理线性无关。对正负两侧分别作直和即可。这一步也允许分别在大直和内部切分，不要求子模按标号分裂。
