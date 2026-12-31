# 根基清单的极小逼近、相对一次扩张和无环限制

2026 年 12 月 27 日。用[第 28 稿](28-trace-bijection.md)的迹构造，给出一项普通加性稳定等价必须满足的限制。只取那些经清单中每个对象的所有箭预合成后都为零的一次扩张。它们在另一端单模上组成的箭图无有向环，其路径长度小于另一端代数的 Loewy 长度。这使两张只用已知端数据构造的整矩阵相乘得到幺模矩阵。

## 1. 约定和迹逼近

设 $A$ 基本自入射，取有限维右模，$k$ 代数闭，先去掉半单和稳定孤立块。令 $\mathcal T_A$ 为稳定范畴，$h$ 为其中的 Hom 维数。$S_a$ 为单模，$W_a=\Omega S_a$。置 $\mathcal D=\operatorname{ind}\operatorname{Fac}J_A$。tame 时 $\mathcal D$ 有限。以下不把含投射项的模当作清单中的对象。

对任一约化模 $Z$ 记
\[
 RZ=\operatorname{tr}_{\mathcal D}Z,\qquad LZ=Z/RZ .
\]
这里迹是所有从清单中对象到 $Z$ 的普通箭的像之和，属于 $\operatorname{add}\mathcal D$。因为 $RZ\supseteq\operatorname{rad}Z$，$LZ$ 半单。取 $P(LZ)\to LZ$ 的投射盖并提升为 $P(LZ)\to Z$，得到短正合列
\[
 0\longrightarrow \Omega LZ
    \xrightarrow{(a,b)} RZ\oplus P(LZ)
    \xrightarrow{(r,c)} Z\longrightarrow0 ,                         \tag{1}
\]
其中 $r$ 是包含。$r$ 是普通和稳定的右 $\operatorname{add}\mathcal D$ 逼近。

**稳定极小性。** 若 $Z$ 无 $W_a$ 直和项，则 $RZ$ 也没有。确实若 $W_a$ 嵌入 $Z$，把它到 $P_a$ 的包含沿 $Z$ 延拓，像只能落回 $W_a$，故嵌入分裂。若稳定有 $rf=r$，则 $r(1-f)$ 普通地通过投射 $Q$ 分解。从 $RZ$ 到 $Q$ 的箭像落入 $\operatorname{rad}Q$，而 $\operatorname{rad}Q\to Z$ 的像落入 $RZ$。由 $r$ 的普通单性知 $1-f$ 通过 $\operatorname{rad}Q$ 分解，因无共同直和项属于根基，故 $f$ 可逆。$W_a$ 直和项上 $r$ 为恒等。一并得出 $r$ 稳定右极小。

对任一 $Z,Y$，定义
\[
 \mathcal K(Z,Y)=
 \{u\in\mathcal T_A(Z,Y):u v=0\text{ 对每个 }v:D\to Z,\ D\in\mathcal D\},
 \qquad k(Z,Y)=\dim\mathcal K(Z,Y).
\]
等价地 $ur=0$。由 (1) 的三角，$\mathcal K(Z,Y)$ 恰为通过 $Z\to LZ$ 分解的稳定箭。该理想的平方为零，因为 $LZ$ 在清单的加性闭包里。

## 2. 有限代数上的表示

当 $\mathcal D$ 有限时写 $D=\bigoplus_{U\in\mathcal D}U$，令 $\Gamma=\operatorname{End}_A D$，$\Lambda=\operatorname{End}_{\mathcal T_A}D$。考虑右模 $M(Z)=\mathcal T_A(D,Z)$，它可看成 $\Lambda$ 模或 $\Gamma$ 模。则
\[
 \operatorname{Hom}_\Lambda(M(Z),M(Y))
             \simeq \mathcal T_A(Z,Y)/\mathcal K(Z,Y).               \tag{2}
\]
确实，(1) 给出投射表示
\[
 M(\Omega LZ)\xrightarrow{M(a)}M(RZ)\xrightarrow{M(r)}M(Z)\to0.
\]
故左边由满足 $fa=0$ 的稳定箭 $f:RZ\to Y$ 给出，恰是从 $Z$ 限制到 $RZ$ 的箭。这里用的只是可表函子的 Yoneda 引理和三角长正合列。表示右端是投射盖，左端也是到其像的极小满射。若 $a$ 在一个非零直和项上为零，则三角分裂出 $Z$ 的相应单模直和项使 $Z\to LZ$ 在其上非零，这不可能，因为迹包含所有单模直和项。

在普通代数 $\Gamma$ 上有长度至多二的投射分解
\[
 0\to\operatorname{Hom}_A(D,R(\Omega Z))\to
 \operatorname{Hom}_A(D,\Omega\operatorname{top}Z)\to
 \operatorname{Hom}_A(D,RZ)\to M(Z)\to0.                            \tag{3}
\]
这是把 $P(Z)\to Z$ 限制到根基，因为任何经投射分解的箭都沿投射盖提升，且 $D$ 约化。两端的迹不改变从 $D$ 来的普通 Hom。对单模项，(3) 的前两项会抵消。

## 3. 把相对投射维数一传到另一端

令 $F:\mathcal T_A\to\mathcal T_B$ 为普通加性等价，$B$ 基本自入射，$FZ$ 等记号均指约化代表。记 $\mathcal P=\operatorname{add}(B\oplus FD)$。称普通短正合列为相对正合，若末箭经 $\operatorname{Hom}_B(P,-)$ 后对所有 $P\in\mathcal P$ 满。投射分解箭总能提升，因此只须检查稳定 Hom 满。该性质对拉回、推出封闭。取相对一次扩张即通常一次扩张中由这类正合列给出的部分。

**引理。** 每个 $B$ 模 $N$ 都有相对正合列 $0\to K\to Q\to N\to0$，其中 $K,Q\in\mathcal P$。若 $N=FZ$ 约化，可取
\[
                   K=F(\Omega LZ),\qquad Q=F(RZ)\oplus P'
\]
其中 $P'$ 投射。

**证明。** 取 $Fr$ 的普通代表，添投射项使之满射，并使所添项极小。其核没有投射项。若有，因核中投射为内射，它会在中项分裂，删去后剩余中项仍有同一个约化部分，稳定末箭不变，可重新选择代表并减少所添项。这里极小化允许在同一稳定箭的普通代表中选择。由[锥对象恢复](03-euler.md)和 (1)，约化核必同构于 $F(\Omega LZ)$。右逼近性使短列相对正合。投射项可直接分裂加回。证毕。

特别地，若 $N'\to N''$ 是相对正合列的满射，则
\[
        \operatorname{Ext}^1_{\mathcal P}(M,N')\to
        \operatorname{Ext}^1_{\mathcal P}(M,N'')\quad\text{满}.        \tag{4}
\]
给 $M$ 取引理中的列，任一相对扩张可从 $K\to N''$ 推出，因为 $Q$ 能提升。该箭又因 $K\in\mathcal P$ 提升到 $N'$，故得 (4)。这里无须对相对高阶 Ext 另作假设。

## 4. 无环和整分裂

令 $T_i$ 为 $B$ 单模，$X_i=F^{-1}T_i$。设 $m=s(B)$。定义非负整矩阵及两张 $|\mathcal D|\times m$ 矩阵
\[
  N_{ij}=k(X_i,\Sigma X_j),\qquad
  G_i=\langle RX_i\rangle-\langle\Omega LX_i\rangle,\qquad
  H_{Ui}=h(U,X_i)\quad (U\in\mathcal D).
\]
$\langle-\rangle$ 为分裂重数列。以下三个结论同时成立。

1. $N_{ij}=\dim\operatorname{Ext}^1_{\mathcal P}(T_i,T_j)$。
2. 若 $N_{ij}>0$ 时画箭 $i\to j$，则箭图无有向环。任一路径长度严格小于 $B$ 的 Loewy 长度。
3. 有整等式
\[
                \boxed{\qquad G^{\mathsf T}H=I_m-N .\qquad}          \tag{5}
\]
尤其 $H$ 的列在整格中分裂独立，左逆为 $(I+N+\cdots+N^{m-1})G^{\mathsf T}$。$G$ 也分裂独立。该结论与 Nakayama 作用相容，在所有系数域上均成立。

**证明 1。** 用普通 $\operatorname{Ext}^1_B(T_i,T_j)=\mathcal T_B(T_i,\Sigma T_j)$，经测试模的箭拉回后分裂恰指预合成为零。等价把测试对象和 $\Sigma X_j$ 的对象类传到另一端，保存相同的消零子群。简单源的稳定端环为 $k$，用该端环模长度计算维数，无须等价 $k$ 线性。

**证明 2。** 沿一条长 $l$ 的路径由后向前递推。末点取单模。若已得到顶为 $T_j$ 的单列模 $Y$，且 $Y\to T_j$ 为相对满射，则沿前一条箭 $i\to j$，用 (4) 将一支非零相对扩张提升为 $0\to Y\to Y'\to T_i\to0$。模掉 $\operatorname{rad}Y$ 后仍非分裂，因此 $\operatorname{rad}Y'$ 在 $Y/\operatorname{rad}Y$ 上满。由 Nakayama 引理得 $\operatorname{rad}Y'=Y$，故 $Y'$ 仍单列，顶商仍相对。于是路径给出长度 $l+1$ 的单列模。有限维代数上此长度不超过 Loewy 长度，排除所有有向环。

**证明 3。** 对 (1) 的三角施行 $\mathcal T_A(-,Y)$。在 $h(RZ,Y)$ 一项，前一箭的秩是 $h(Z,Y)-k(Z,Y)$。在 $h(\Omega LZ,Y)$ 一项，后一箭的秩是 $k(Z,\Sigma Y)$，因为该箭由 $\Omega Z\to\Omega LZ$ 诱导。故
\[
      h(RZ,Y)-h(\Omega LZ,Y)=h(Z,Y)-k(Z,Y)-k(Z,\Sigma Y).
\]
取 $Z=X_i,Y=X_j$。稳定正交性给出 $k(X_i,X_j)=0$，因为 $X_i$ 有从单模出发的非零箭，恒等不会被消掉。遂得 (5)。$\nu$ 保持两端清单，且置换两组单模。所有定义都等变，左逆也等变。

## 5. 与原来的估计如何同时使用

$H$ 在此记录从清单到原像的箭，与[第 12 稿](12-radical-bound.md)中的反方向测试不同。确切地说，令 $H^-_{Ui}=h(X_i,U)$。若 $X_i\notin\mathcal D$，则 $0\ne RX_i\subsetneq X_i$ 且 $LX_i$ 半单，故 $G_i$ 是原先的真切分，$(H^-)^{\mathsf T}G_i=0$。若 $X_i\in\mathcal D$，则 $G_i$ 是其标准基列，$(H^-)^{\mathsf T}G_i=e_i$。因此
\[
              \operatorname{rk}[H,H^-]
       = m+\operatorname{rk}\big[H^--H(I-N)^{-1}P\big],
\]
其中 $P$ 是 $X_i\in\mathcal D$ 的对角指示矩阵。等式由左乘 $G^{\mathsf T}$ 后消元得到。特别地，$m$ 加上 $H^-$ 在清单外标号的列秩至多为清单大小。还可对反代数重复以上步骤。

(2)、(3)、(5) 的矩阵恒等式在正交族上可直接使用。由相对正合得到的单列模及无环论证用了实际的另一端。无环性和分裂性本身仍未证明 $m\le s(A)$。
