# 非齐次管口的整圈变换与单方向 Euler 式

2026 年 12 月 28 日。用第 165、170、171 稿和项目 2 的[原始管稿](../support/zo/StAR-tame-primitive-tube-2026-12-28.md)。已对照[评价稿](../support/zo/StAR-tame-tube-evaluation-2026-12-28.md)。该稿从若干齐次管口同时作评价，本稿对一条**任意秩**的 (B) 管同时取全部管口，认真保留口的位置。只在无平移周期直和项的对象全子范畴 $\mathcal N$ 作此变换。无须任何对象或系统上的统一周期。

## 1　记号

固定一条 (B) 管 $C$，方向 $i$，即 $\chi_C=\chi_i$。$H,h$ 表示稳定 Hom 及其维数，$\mathbb S=\Sigma\tau$。$X,Y\in\mathcal N$，置
\[
 \begin{aligned}
  K_i(X,Y)&=\{f\in H(X,Y):\chi_i(f)=0\},\\
  d_i(X,Y)&=\dim_k H(X,Y)/K_i(X,Y),\\
  \epsilon_i(X,Y)&=d_i(X,Y)-d_i(Y,\tau X).
 \end{aligned}
\]
$d_i$ 数所有箭在一般族上的共同线性像的 **$k$ 维数**，与每支箭的秩不同，也不是第 179 稿的组成列坐标。$\epsilon_i$ 是整数，并满足 $\epsilon_i(Y,\tau X)=-\epsilon_i(X,Y)$。不预设它对所有三角可加。

写 $U$ 遍历 $C$ 的口，$v_U(X)=h(U,X)$，则 $\sum_U v_U(X)=b_i(X)$。令
\[
 t_C(X,Y)=\operatorname{rk}_k
   \left[H(X,Y)\to\bigoplus_U\operatorname{Hom}_k(H(U,X),H(U,Y))\right].
\]
每个 $K_i$ 内的箭在 $C$ 所有对象上求值为零。确实第 165 稿在 $f:X\to Y$ 上给
\[
        r_f(N_l)=l\chi_i(f)-\sum_j\min(l,j)[\Omega\operatorname{Cone}f:C_j],
\]
右端第一项为零时其余均非正。反向除以 $l$ 亦得。此结论依赖 $X,Y$ 没有周期项。

## 2　全部口的评价将位置转动一步

取评价三角
\[
    L_X=\bigoplus_{U\text{ 为口}}U^{v_U(X)}
        \xrightarrow{\alpha_X}X\xrightarrow{q_X}T_CX
        \xrightarrow{\delta_X}\Sigma L_X,                           \tag{1}
\]
首箭为各 Hom 的全基。则 $T_C$ 在 $\mathcal N$ 的同构类上是可逆的加性变换，保持不可分解性，与 $\tau$ 交换。对所有 (B) 管口 $W$，
\[
  \boxed{\quad
       h(W,T_C X)=
       \begin{cases}h(\tau W,X),&W\in C,\\ h(W,X),&W\notin C .
       \end{cases} \quad}                                           \tag{2}
\]
所有一般方向列均不变。逆由到 $\operatorname{add}\Sigma N_1(C)$ 的余评价给出。

证明。对任意 (B) 口 $W$，$H(W,U)$ 只有同构和几乎消失两类贡献，维数为 $[W=U]+[\mathbb S W=U]$，两位置重合时仍独立。任何经几乎消失箭后接到无周期项对象的复合均为零。于是 $H(W,\alpha_X)$ 的秩为 $[W\in C]v_W(X)$，而 $H(W,\Sigma\alpha_X)$ 的核恰为几乎消失部分，维数为 $[\tau W\in C]v_{\tau W}(X)$。这给 (2)。$q_X$ 在所有一般方向上求值为同构，因为 $L_X$ 及其移位周期。

若锥有周期直和项 $V$，它到 $\Sigma L_X$ 的分量非零，否则 $V$ 已是 $X$ 的直和项。因而 $V$ 属于 $C$ 或 $\Sigma C$。但对任何 (B) 管 $D$，(2) 使其整口和到锥的维数恰为 $b_D(T_C X)$，第 165 稿 (2) 排除这两个位置的任何周期直和项。故 $T_C X\in\mathcal N$。又对 $W=\tau^{-1}U$，$H(W,\delta_X)$ 同构到相应的几乎消失块。因 $\Sigma U=\mathbb S W$，Serre 配对说明 $\delta_X$ 到每个 $\Sigma U$ 的各分量正是 Hom 基。故这是全余评价，给左逆。在相反范畴从全余评价起步，同一论证给右逆。加性由全基选择，平移交换由其置换全部口。以上只在同构类上作变换。

## 3　保留口位置的精确式

有
\[
 \boxed{\begin{aligned}
 d_i(T_CX,Y)&=d_i(X,Y)-t_C(X,Y),\\
 d_i(X,T_CY)&=d_i(X,Y)+\sum_{U\in C}v_{\tau^{-1}U}(X)v_U(Y)
                                      -t_C(Y,\tau X),\\
 \epsilon_i(X,T_CY)&=\epsilon_i(X,Y)+\sum_{U\in C}v_{\tau^{-1}U}(X)v_U(Y),\\
 \epsilon_i(T_CX,Y)&=\epsilon_i(X,Y)-\sum_{U\in C}v_U(X)v_U(Y).
 \end{aligned}}                                                     \tag{3}
\]
求和只取管口。特别整圈满足
\[
     \epsilon_i(X,T_C^{r_C}Y)=\epsilon_i(X,Y)+b_i(X)b_i(Y).          \tag{4}
\]
每个其他 (B) 管的各口值在这一步前后均不改变。

证明。沿 $q_X$ 前复合，$H(T_CX,Y)$ 的像是口上同时求值的核，包含 $K_i(X,Y)$。因为 $q_X$ 一般可逆，前复合恰识别一般像，给第一式。沿 $q_Y$ 后复合在一般像上是单射。其余核维数正是
\[
                  \operatorname{rk}[H(X,T_CY)\to H(X,\Sigma L_Y)].
\]
事实上任何 $f\in K_i(X,T_CY)$ 在 $W=\tau^{-1}U$ 处求值为零，故 $\delta_Y f=0$，用 $\Sigma U=\mathbb S W$ 的完美配对。反之凡 $\delta_Y f=0$ 就来自 $H(X,Y)$。而
\[
      h(X,\Sigma L_Y)=\sum_U v_{\tau^{-1}U}(X)v_U(Y).
\]
下一箭由 $\Sigma\alpha_Y$ 给出，秩由 Serre 对偶为 $t_C(Y,\tau X)$，故第二式得证。第三式由前两式消去同一项，第四式由 $\epsilon_i(Y,\tau X)=-\epsilon_i(X,Y)$ 和第三式得到。逐次用 (2) 即为 (4)。

此外
\[
                   d_i(T_CX,T_CY)=d_i(X,Y).                        \tag{5}
\]
每支 $X\to Y$ 可用 $\alpha_Y$ 的逼近性补成三角之间的箭。反之给 $g:T_CX\to T_CY$，$\delta_Yg q_X$ 在每个 $\tau^{-1}U$ 处求值均为零，由 (2) 证明中 $H(W,q_X)=0$ 及 Serre 配对知它为零。故 $gq_X=q_Y f$ 对某支 $f:X\to Y$ 成立。两方向用一般同构 $q_X,q_Y$ 比较即得。

## 4　范围

本稿只用单个方向 $i$，不要求合痕固定 $i$，也没有声称单个 $T_C$ 保持普通稳定 Hom 维数。第 3 节消去的是共同求值在同一支箭空间内的秩。若任意把各口的像维数相加，(3) 中前两式会失效。一般不满足 (B) 的管在评价时有额外的周期对象间余项，第 178 稿的一般纤维存在性不足以直接推出 (2)。
