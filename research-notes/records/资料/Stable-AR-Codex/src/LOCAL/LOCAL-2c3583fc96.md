# 自入射代数各 Nakayama 特征空间上的符号差与计数

2026-12-16。研究稿，建议优先复核。这里用[第 85 项](LOCAL-03798226d4.md)的轨道平均，并将[第 84 项](LOCAL-ec60b15ad3.md)的分块矩阵用于非对称自入射代数。本篇要求实际 Morita 型稳定等价。

设 $A,B$ 为代数闭域上有限维基本连通非半单自入射代数，有实际 Morita 型稳定等价。给 $A$ 任意整数分次。将各本原投射模单底次数的轨道平均数写成既约分数 $a/b$，$b>0$。记 $C_H$ 为普通 Cartan 矩阵，$c_l(H)$ 为长度 $l$ 的 Nakayama 循环数。

**结论。** 若 $a$ 为奇数，且 $C_A+C_A^{\mathsf T}, C_B+C_B^{\mathsf T}$ 均半正定，则
\[
 \begin{gathered}
                  c_l(A)=c_l(B)\quad(l\ge3),\\
                  c_1(A)+c_2(A)=c_1(B)+c_2(B),\\
                  n_B-n_A=c_2(B)-c_2(A)\in2\mathbb Z .                \tag{1}
 \end{gathered}
\]
特别地，若 $b>1$，或两端均无 Nakayama 不动点，或两端均无长度二的循环，则全部循环数相同。若两个对称部分均正定，也有相同循环型。若 $A$ 局部，则在上述奇数分子及两端半正定的条件下 $B$ 必局部。

不假设半正定时仍有下面 §3 的符号差公式。此结论与第 81 项的分次条件不同。这里不要求任何一端的分次非负。

## 1. 归一化后双重右对偶保留分次

由第 85 项 §1 取相容分次，放大 $b$ 倍并逐点平移，使两端所有投射单底都在 $s=a$ 次。记 $e_i H$ 的单底为 $S_{\pi_H(i)}\langle s\rangle$，$P_H$ 为在列上把第 $i$ 个坐标向量送到第 $\pi_H(i)$ 个的矩阵。于是右乘于行时使用逆置换。分次 Cartan 矩阵满足
\[
               C_H(z)=z^s P_H^{\mathsf T} C_H(z)^*,\qquad
               P_H C_H(z)=C_H(z)P_H .                                \tag{2}
\]
$*$ 为转置、共轭复系数及以 $z^{-1}$ 代 $z$，只在维数矩阵上使用。分次模的运算仍在原域上进行。

取实现等价、无投射双模直和项的 $\,{}_B N_A$，右对偶 $M=N^\vee=\operatorname{Hom}_A(N,A)$，用全部齐次 Hom。无分次后 $M$ 是实际逆双模，且 $M^\vee\cong N$，由 [Hu–Xi, Lemma 3.1(1)](https://arxiv.org/pdf/1412.7301) 的双向伴随及伴随唯一性即得。这里要检验最后一个同构没有分次平移。

$N$ 无分次后不可分解。若有两个非投射直和项，张量逆双模后，因正则双模为不可分解非投射模，其中至少一项成为投射双模。再张量回来就推出该项原来已投射，因为这些双模在两侧分别投射。矛盾。故 $M^\vee$ 与 $N$ 的分次至多差整体平移，见第 84 项引用的齐次分解论证。

对任一归一化的 $H$，作为左模有
\[
                    D_k(e_i H)\cong H e_{\pi_H(i)}\langle-s\rangle .
\]
由 (2) 各列的维数多项式沿 $\pi_H$ 相同。所以
\[
                \operatorname{Hilb}(H e_i)
                         = z^s\operatorname{Hilb}(e_iH)(z^{-1}).
\]
将右投射模逐项对偶可知，右对偶对总 Hilbert 多项式的作用是 $p(z)\mapsto z^s p(z^{-1})$。做两次得原多项式，所以 $M^\vee\cong N$ 保次数。这里仅比较总次数以确定已经知道存在的整体平移，没有用 Hilbert 多项式直接推出模同构。

于是 $F=-\otimes_B N$ 和 $G=-\otimes_A M$ 在分次模范畴中互为左右伴随。它们还在普通分次模范畴上与 Nakayama 函子交换到自然同构。确实，对分次投射 $T$ 和任一分次 $A$-模 $Y$，有
\[
 \begin{aligned}
       \operatorname{Hom}_{\mathrm{gr}\,A}(Y,\nu_A F T)
           &\cong D_k\operatorname{Hom}_{\mathrm{gr}\,A}(F T,Y)
            \cong D_k\operatorname{Hom}_{\mathrm{gr}\,B}(T,G Y)\\
           &\cong\operatorname{Hom}_{\mathrm{gr}\,B}(G Y,\nu_B T)
            \cong\operatorname{Hom}_{\mathrm{gr}\,A}(Y,F\nu_B T).
 \end{aligned}
\]
由自然性先得投射上的同构，再取任一分次投射表示的余核。对 $G$ 同理。

按第 84 项 §1，$M\otimes_B N$ 与 $N\otimes_A M$ 分别为 $A\oplus Q$ 及 $B\oplus R$，正则项不带平移。证明仍是两个张量与各自右对偶同构，再比较非投射项。外积投射双模的对偶这时要多一次置换，具体地
\[
 (A e_i\otimes e_j A\langle w\rangle)^\vee
        \cong A e_j\otimes e_{\pi_A^{-1}(i)} A\langle -s-w\rangle .
\]
所以记录投射块生成次数的矩阵满足
\[
                          Q=z^{-s} Q^* P_A.                           \tag{3}
\]
这里及以下视上下文省略多项式变量。对 (3) 应用两次得 $P_A Q=Q P_A$。$R$ 同理。

## 2. 特征空间上的分块矩阵

用 $U$ 记录 $F S_i^B$ 的组成次数，用 $L$ 记录 $F(e_i B)$ 的右投射生成次数，即第 84 项中的 $U,P$。因 $M$ 是右对偶，$G S_j^A$ 的组成次数矩阵仍是 $L^*$。这点只需将 $e_i N$ 作为右 $A$-投射模的各份 $e_j A\langle w\rangle$ 对偶为 $A e_j\langle-w\rangle$。故有
\[
           C_B U=L C_A,\qquad L^* U=I+Q C_A,\qquad U L^*=I+R C_B.     \tag{4}
\]
由 §1 在普通分次模范畴上的 Nakayama 相容性，同时有 $P_B U=U P_A,\ P_B L=L P_A$。这里若只用稳定范畴的相容性，不能直接在投射生成次数上使用后一等式。

固定单位根 $\lambda$。对两端的 $P_H$ 作酉对角化，以下所有矩阵均指它们在 $\lambda$ 特征空间之间的相应分块。$C_H$ 的这个分块写为 $C_{H,\lambda}$。上标 $*$ 仍按原方式解释。由 (2)–(3)
\[
          C_{H,\lambda}=z^s\lambda^{-1} C_{H,\lambda}^*,
                       \qquad Q=\lambda z^{-s} Q^* .
\]
固定一个 $\lambda$ 的平方根。令
\[
           z=e^{\mathrm i\theta},\qquad
           d=e^{\mathrm i s\theta/2}/\sqrt{\lambda},\qquad
           H_{A,\lambda}=d^{-1}C_{A,\lambda},\quad
           H_{B,\lambda}=d^{-1}C_{B,\lambda}.
\]
则 $H_{A,\lambda},H_{B,\lambda},dQ$ 均为 Hermitian 矩阵。由 (4)
\[
        \begin{pmatrix}H_{B,\lambda}&L\\ L^*&dQ\end{pmatrix}
              \binom{U}{-H_{A,\lambda}}=\binom{0}{I}.
\]
左边的方块矩阵处处非奇异。先用此式的共轭转置说明核向量的下半部为零，再由 (4) 末式说明上半部也为零。此项不要求两端 $\lambda$ 的特征空间维数相等。

## 3. 符号差与循环数

照第 84 项 §3 给上面的方块矩阵在右下角加一行一列块，在新位置用单位矩阵与原右下块配对。两次取 Schur 补可知
\[
 \begin{aligned}
   \dim\ker H_{B,\lambda}(\theta)&=\dim\ker H_{A,\lambda}(\theta),\\
   \operatorname{sig} H_{B,\lambda}(\theta)-
            \operatorname{sig} H_{A,\lambda}(\theta)
                             &\text{ 不随 }\theta\text{ 改变}.
 \end{aligned}
\]
当 $s$ 奇时，由 $\theta\mapsto\theta+2\pi$，第二行只能为零。因此这时有
\[
      m_B(\lambda)-m_A(\lambda)
           =2\left(q(H_{B,\lambda}(\theta))-q(H_{A,\lambda}(\theta))\right),     \tag{5}
\]
其中 $m_H(\lambda)$ 为 $\lambda$ 重数，$q$ 为负特征值个数。

令 $\theta=0$，若 $\lambda=e^{\mathrm i\phi}\ne-1$，取 $-\pi<\phi<\pi,\ \sqrt{\lambda}=e^{\mathrm i\phi/2}$。此时普通矩阵 $C_H+C_H^{\mathsf T}$ 的相应分块为
\[
                    2\cos(\phi/2) H_{H,\lambda}(0),
\]
右边的 $H_{H,\lambda}$ 按端点 $H=A,B$ 分别读作前面的两个矩阵。因余弦为正，假设中的半正定性说明 (5) 右边为零。因此除了 $-1$ 外，每个特征值的重数相等。对 $-1$，普通 Cartan 矩阵在该块反对称，对称部分为零，故此处不能由半正定性作相同推断。

按长度从大到小比较每个本原 $l$ 次单位根的重数，先得 $c_l(A)=c_l(B)$ 对 $l\ge3$ 成立。用 $\lambda=1$ 比较总轨道数，得 $c_1+c_2$ 相等。再由 (5) 对 $\lambda=-1$ 或第 85 项的奇偶性，即得 (1)。若 $b>1$，所有轨道长度为 $b$ 的倍数，因而没有不动点。若对称部分正定，$-1$ 特征空间必为零。若 $A$ 局部，$B$ 只有一个循环，长度只能为一或二，再由长度二的循环数为偶数，得 $B$ 局部。

**一个补充检验。** 若两端在归一化分次下 $C_H(-1)$ 在 $P_H$ 的 $-1$ 特征空间上均半正定，仍假设 $s$ 奇和普通对称部分半正定，则 (5) 在 $\theta=\pi,\lambda=-1$ 处也给出等数。此时可选平方根使 $d=1$。只需在这个缺失的分块上检验。
