# 改变单底乘法后伙伴上任意两模的普通 Hom 维数

2026-12-17。研究稿。设 $A,A',D,C,C',L,L'$ 如[第 132 项](LOCAL-58079d19a8.md)。无投射项的 $C$-模 $Y$ 对应 $C'$-模 $Y'$，是指 $LY,L'Y'$ 去掉投射项后同构于同一 $D$-模。补上对应的本原投射后按直和延拓，记为 $g$。

**结论。** 对任意 $C$-模 $Y,Z$ 有
\[
              \dim_k\operatorname{Hom}_C(Y,Z)
                     =\dim_k\operatorname{Hom}_{C'}(gY,gZ).         \tag{1}
\]
这不要求 $Y,Z$ 有任何一个来自单模合痕。未声称一般稳定 Hom 维数相同。

## 1. 两个变量都可加的维数差

记 $h_H(V,W)=\dim_k\operatorname{Hom}_H(V,W)$。定义
\[
                 b(Y,Z)=h_A(LY,LZ)-h_C(Y,Z).
\]
因 $L$ 正合、保持投射、诱导稳定等价，故 $L$ 在一次 Ext 上给出自然同构。可从投射盖短正合列看出这一点，$L$ 送出的投射满射即使不极小，其核仍可用于计算一次 Ext。该同构同时保持短正合列的连接映射，因为后者由拉回或推出给出。

固定 $Y$，对任意 $0\to Z_1\to Z_2\to Z_3\to0$，普通 Hom 的可加性误差由
\[
             \ker\big(\operatorname{Ext}^1_C(Y,Z_1)
                           \longrightarrow\operatorname{Ext}^1_C(Y,Z_2)\big)
\]
的维数给出。施 $L$ 后误差相同。因此 $b$ 在第二变量上可加，第一变量同理。以列向量 $\mathbf d$ 记组成重数，$X_i=L(S_i)$，于是
\[
 \begin{aligned}
      h_A(LY,LZ)&=h_C(Y,Z)+\mathbf d(Y)^{\mathsf T} H_{XX}\mathbf d(Z),\\
           (H_{XX})_{ij}&=h_D(X_i,X_j)-\delta_{ij}.
 \end{aligned}                                                       \tag{2}
\]
右边的矩阵正是第 132 项的 $H$ 的右下块。$C',A',L'$ 有同一个矩阵。这一推导只用了正合实现，未对给定的普通稳定等价本身使用 Ext 函子性。

## 2. 投射直和项的重数也固定

先取 $Y$ 无投射项，写 $LY=M\oplus P$，其中 $M$ 是 $D$-模，$P$ 为投射模。第 132 项的式 (3) 等价于
\[
                     H^{-1}w(M)=\binom{-\mathbf p(P)}{\mathbf d(Y)},
\]
其中 $\mathbf p(P)$ 是投射直和项重数列。故 $L'(gY)=M\oplus P'$，这里 $P'$ 按同一标号与同一重数取投射项。对 $Z$ 也如此。于是
\[
                          h_A(LY,LZ)=h_{A'}(L'(gY),L'(gZ)).
\]
普通 Hom 在两个无投射项部分间由 $D$ 计算，涉及投射项的部分由顶点组成重数及投射单底标号给出。对 (2) 的两个实现相减，得到 (1)。若 $Y$ 或 $Z$ 有投射直和项，再用第 132 项已给出的 $C,C'$ 的组成向量、Cartan 矩阵和置换相同即可。

**另一个推论。** 若 $N$ 为无投射项的 $C$-模，则对各 $i$ 和 $m\ge0$ 有
\[
\begin{aligned}
       \dim\operatorname{Ext}^m_C(S_i,N)
                      &=\dim\operatorname{Ext}^m_{C'}(S'_i,gN),\\
       \dim\operatorname{Ext}^m_C(N,S_i)
                      &=\dim\operatorname{Ext}^m_{C'}(gN,S'_i).
\end{aligned}
\]
正次数用稳定范畴将移位放到单模上，再用第 132 项 §2 的两个方向。由此任意模的极小投射分辨率和内射分辨率都逐点保持各阶重数，但尚不能据此将一般 $N$ 的合痕本身视为匹配对象。
