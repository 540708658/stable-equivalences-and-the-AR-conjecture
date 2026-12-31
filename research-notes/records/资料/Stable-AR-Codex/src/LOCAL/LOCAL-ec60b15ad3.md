# 单位圆上的分次 Cartan 配对与奇数单底次数的符号差

2026-12-16。研究稿，建议优先复核。本篇加强[第 76 项](LOCAL-21fdacaec1.md)。不要求正分次，不要求 Cartan 矩阵可逆，也不限制特征。

设 $A,B$ 是代数闭域上有限维基本连通非半单对称代数，有实际 Morita 型稳定等价。设 $A$ 有整数分次，取相容分次使二者单底次数均为 $s$。第 76 项给出此种提升，允许扩域。记 $C_H(z)_{ij}=\operatorname{Hilb}(e_i H e_j)$。对实对称或 Hermitian 矩阵，记 $p,q,r$ 分别为正、负、零特征值的个数，$\operatorname{sig}=p-q$。

**定理。** 对任意实数 $\theta$，置
\[
                 H_A(\theta)=e^{-\mathrm i s\theta/2} C_A(e^{\mathrm i\theta}),
            \qquad H_B(\theta)=e^{-\mathrm i s\theta/2} C_B(e^{\mathrm i\theta}).
\]
则两矩阵均为 Hermitian 矩阵，且
\[
 \begin{aligned}
 r(H_A(\theta))&=r(H_B(\theta)),\\
 \operatorname{sig} H_B(\theta)-\operatorname{sig} H_A(\theta)
          &=\operatorname{sig} C_B(1)-\operatorname{sig} C_A(1).       \tag{1}
 \end{aligned}
\]
所有矩阵先按整数维数定义，再到复数上计算。$\theta$ 取在实直线上，$s$ 为奇数时不把上述半次幂当成圆上的单值函数。

**推论。** 若 $s$ 为奇数，则两个普通 Cartan 矩阵的符号差相等，且
\[
              n_B-n_A=2\big(q(C_B(1))-q(C_A(1))\big).                 \tag{2}
\]
若伙伴 $B$ 的普通 Cartan 矩阵半正定，则 $n_B\le n_A$。若两端均半正定，就有等数。特别地，局部原端有奇数单底次数时，任何多点伙伴的普通 Cartan 矩阵都必须不定，并有恰好 $(n_B-1)/2$ 个负特征值。

## 1. 双模对偶确定正则直和项的平移

取无投射双模直和项的相容双模 $\,{}_B N_A$，记
\[
                     M=N^\vee=\operatorname{Hom}_A(N,A)
                                        \cong D_k N\langle s\rangle .
\]
此处取右模的全部齐次 Hom，并以映射增加的次数为度。由齐次对称化迹，$D_k H\cong H\langle-s\rangle$，故所写平移为正 $s$，并且 $M^\vee\cong N$。忘掉分次后可用 $M$ 作实际逆。事实上去掉投射双模直和项后原来的两个函子互为伴随，见 [Hu–Xi, Lemma 3.1(1)](https://arxiv.org/pdf/1412.7301)。由伴随唯一性和在正则模上对其自同态的自然性，原逆双模与此对偶双模同构。

按[分次分裂的论证 §2](LOCAL-58a218dd78.md)，可先写
\[
                M\otimes_B N\cong A\langle a\rangle\oplus Q,\qquad
                N\otimes_A M\cong B\langle b\rangle\oplus R ,
\]
其中 $Q,R$ 为分次投射双模。两个张量都同构于自身的 $\vee$ 对偶。比如 $(M\otimes_B N)^\vee\cong N^\vee\otimes_B M^\vee$，由有限投射模的 Hom 与张量伴随即得。对偶保持投射双模，且 $A^\vee=A$。因为非半单连通的正则双模是不可分解非投射模，比较分次 Krull–Schmidt 分解得到 $A\langle a\rangle\cong A\langle-a\rangle$，故 $a=0$。同理 $b=0$，并有 $Q^\vee\cong Q,\ R^\vee\cong R$。

令 $Q(z)_{ij}$ 记录 $Ae_i\otimes_k e_jA$ 在 $Q$ 中的生成次数多项式。一个生成次数为 $w$ 的此类块的对偶是交换两个点后生成次数为 $-s-w$ 的块，因为
\[
              \operatorname{Hom}_A(Ae_i\otimes_k e_j A,A)
                         \cong Ae_j\otimes_k D_k(Ae_i).
\]
对矩阵记 $T^*(z)=T(z^{-1})^{\mathsf T}$，于是
\[
                   Q^*(z)=z^s Q(z),\qquad R^*(z)=z^s R(z).            \tag{3}
\]
这里 $R(z)$ 同样定义在 $B$ 的点上。

## 2. 一个始终可逆的分块矩阵

令 $U(z)_{ij}$ 为 $(S_i^B\otimes_B N)e_j$ 的 Hilbert 多项式，$P(z)_{ij}$ 为右模 $e_iN$ 的分解中各份 $e_jA$ 的生成次数多项式。因此 $U$ 也是 $N$ 作为左 $B$-模的投射生成次数矩阵。$M$ 对应的这两张矩阵分别为 $P^*,U^*$，因为对左、右本原投射模取底域对偶后再平移 $s$，生成次数变号。由先对 $e_iB$ 的组成列张量，再比较两个方向在单模上的复合，可得
\[
             C_B U=P C_A,\qquad
             P^* U=I+Q C_A,\qquad U P^*=I+R C_B.                    \tag{4}
\]
例如第一式两端都计算 $e_iN$ 的组成次数。第二式右端的 $Q C_A$ 来自 $S_j^A\otimes_A Q$。

置 $z=e^{\mathrm i\theta}$，$d=e^{\mathrm i s\theta/2}$，并省略变量。由对称配对 $C_H^*=z^{-s} C_H$，故 $H_A,H_B$ 均为 Hermitian 矩阵。由 (3)，$dQ$ 也是 Hermitian 矩阵。现在构造
\[
                   K=\begin{pmatrix}H_B&P\\ P^*&dQ\end{pmatrix}.
\]
(4) 给出
\[
                K\begin{pmatrix}U\\-H_A\end{pmatrix}
                                   =\begin{pmatrix}0\\I\end{pmatrix}. \tag{5}
\]
若 $K\binom{x}{y}=0$，其中 $x,y$ 为列向量，由 (5) 的共轭转置先得 $y=0$，再得 $H_B x=P^*x=0$。由 (4) 的末式 $x=0$。因此 $K$ 对所有 $\theta$ 都可逆。这里没有对 $C_A,C_B$ 求逆，故也包括它们在整条曲线上都奇异的情形。

## 3. 两次配方

考虑 Hermitian 矩阵
\[
                \begin{pmatrix}H_B&P&0\\P^*&dQ&I\\0&I&0\end{pmatrix}.
\]
先用 $K$ 作 Schur 补。由 (5)，$K^{-1}$ 的右下块是 $-H_A$，故原矩阵合同于 $K\oplus H_A$。若改用右下两行两列的块作 Schur 补，该块可逆，其逆的左上块为零，且它在复数上合同于 $n_A$ 个双曲平面。故原矩阵也合同于
\[
                        H_B\oplus\begin{pmatrix}0&I\\I&0\end{pmatrix}.
\]
比较惯性指数，得
\[
            r(H_B)=r(H_A),\qquad
            \operatorname{sig} H_B-\operatorname{sig} H_A
                                       =\operatorname{sig}K .
\]
$K$ 连续且处处非奇异，故右边不依赖 $\theta$。这就证明了 (1)。

若 $s$ 为奇数，$\theta$ 增加 $2\pi$ 后两个 $H$ 都变号。因此 (1) 中的常数等于它的负值，只能为零。再用两边零特征值重数相等即得 (2)。局部端的普通 Cartan 矩阵是一个正数，于是伙伴非奇异且负特征值重数如上。普通 Cartan 矩阵有正对角元，故有负特征值时确为不定。

## 4. 非零偶数单底次数的有限覆盖

若 $s\ne0$，令 $m$ 为 $|s|$ 的任一正因子，使 $s/m$ 为奇数。可取 $m=2^{v_2(|s|)}$。用[第 83 项 §2](LOCAL-2117c272fc.md)的循环坐标构造两端的 $m$ 层覆盖。此处仅用覆盖的定义及 Fourier 分解，不要求任何有限整体维数。因为 $m\mid s$，覆盖的普通 Cartan 矩阵 $\widehat C_H$ 对称，其复数酉分解的各块为
\[
                   C_H(e^{2\pi\mathrm i j/m}),\qquad 0\le j<m .
\]
在这些点，归一化因子 $e^{-\mathrm i s\pi j/m}$ 等于 $(-1)^j$。若 $m$ 为偶数，将 (1) 按交替符号相加，普通覆盖矩阵两端的符号差相等。若 $m$ 为奇数，则 $s$ 也为奇数，(1) 的常数已经为零。两种情形各块的零特征值重数也相等。于是
\[
             m(n_B-n_A)=2\big(q(\widehat C_B)-q(\widehat C_A)\big).   \tag{6}
\]
特别地，只要 $B$ 的此覆盖 Cartan 矩阵半正定，便有 $n_B\le n_A$。这里还可用更少的矩阵。$m$ 为偶数时，取 $\zeta=e^{2\pi\mathrm i/m}$，只比较 $1,\zeta$ 即得
\[
        n_B-n_A=q(C_B(1))+q(C_B(\zeta))
                         -q(C_A(1))-q(C_A(\zeta)).                  \tag{7}
\]
更一般地，$m$ 层中的任意一对偶指标和奇指标均可如此配对。

**范围。** 普通对称代数的 Cartan 矩阵未必半正定。例如有两点和三支同向平行箭的路径代数的平凡扩张，其普通 Cartan 矩阵对角元均为二，非对角元均为三。用路径代数作零次，对偶作一次，单底次数正是奇数。故不能省去推论中的符号条件来推出一般等数。
