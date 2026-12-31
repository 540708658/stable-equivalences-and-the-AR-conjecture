# 角外限制的扩张与商掉分解箭后的增长上界

2026 年 12 月 28 日。接[第 84 稿](84-corner-period.md)和[第 86 稿](86-corner-growth.md)。只扣掉经固定周期模分解的箭不改变线性增长，反例仍在。准许经过逐层扩张分解时，逆合痕方向具有统一稳定端环界，所需层数可显式给出。正合痕方向有相反的比较。

## 1　固定有限清单不能修补增长上界

$A$ 为基本 tame 自入射代数，$e$ 为 Nakayama 稳定点集，$D=eAe$，右模。置 $W=\bigoplus_{j\notin e}e_jAe$。第 84 稿保证 $W$ 是 $\Omega_D$ 周期模。令 $\mathcal G_1=\operatorname{add}\{\Omega_D^i W:i\in\mathbb Z\}$，只含有限种不可分解模。记 $[\,\mathcal C\,](U,V)$ 为所有经 $\mathcal C$ 对象分解的稳定箭空间，$\mathcal C$ 对有限直和封闭。

对固定 $U,V$ 和任意 $r\in\mathbb Z$，
\[
 \dim[\mathcal G_1](\Omega_D^r U,V)
            \le\sum_{G\in\operatorname{ind}\mathcal G_1}
                               h_D(U,\Sigma_D^rG)h_D(G,V)=O_{U,V}(1).
\]
同样可用任何有限份合痕周期模的全部合痕。因此扣掉这些箭不改变任何第 81 稿式的线性斜率。对第 86 稿的真实标号 $B_t$，先固定 $t$ 再取合痕增长，仍得 $2t$ 而 $e_A(B_t)=1$。故无统一端环界。

## 2　允许逐层扩张后恢复一侧上界

令 $\mathcal G_r$ 为由 $r$ 层 $\mathcal G_1$ 迭代三角扩张并取直和与直和项所得，$\mathcal G_0=0$。由八面体公理，$a$ 层与 $b$ 层扩张落在 $a+b$ 层，$\mathcal G=\bigcup_r\mathcal G_r=\operatorname{thick}(W)$。写
\[
 \bar h_{D,r}(U,V)
      =\dim\big(\mathcal T_D(U,V)/[\mathcal G_r](U,V)\big),\qquad
 \bar h_D(U,V)
      =\dim\big(\mathcal T_D(U,V)/[\mathcal G](U,V)\big).
\]
这里是加性理想商，未把商的 Hom 认成 Verdier 局部化的全部 Hom。记 $R(M)=Me$，$I(Y)=\operatorname{Hom}_D(Ae,Y)$，$F(Y)=Y\otimes_D eA$。

**主不等式。** 对任意约化 $A$ 模 $M$、$D$ 模 $Y$ 及 $r\ge0$，
\[
 \boxed{\quad
 \bar h_D(\Sigma_D^r RM,Y)\le
       \bar h_{D,r+1}(\Sigma_D^r RM,Y)
                         \le h_A(\Sigma_A^r M,IY).\quad}               \tag{1}
\]
反向变量的对应式为
\[
       \bar h_{D,r+1}(Y,\Omega_D^r RM)\le h_A(FY,\Omega_A^r M).
                                                                         \tag{2}
\]

**证明。** 普通余诱导伴随给出
\[
                 h_D(RN,Y)-\dim[\mathcal G_1](RN,Y)
                                      \le h_A(N,IY) .                 \tag{3}
\]
从 $RN$ 到 $Y$ 的普通箭都由 $N\to IY$ 给出，过 $A$ 投射者限制后经 $D$ 投射或 $W$ 分解。无法直接宣称 $R$ 给原稳定范畴之间的函子。

限制 $0\to M\to I_A(M)\to\Sigma_A M\to0$，得到稳定箭 $R(\Sigma_A M)\to\Sigma_D RM$，锥为 $\Sigma_D R(I_A(M))\in\mathcal G_1$。逐次移位复合，八面体给
\[
              b:R(\Sigma_A^r M)\longrightarrow\Sigma_D^r RM,
                                \qquad\operatorname{Cone}b\in\mathcal G_r .
\]
若 $g:\Sigma_D^r RM\to Y$ 满足 $gb$ 经 $G_1\in\mathcal G_1$ 分解，写 $gb=c a$。则 $(g,-c)$ 消去 $(b,a)^t$，故 $g$ 经后者的锥分解。该锥是 $G_1$ 与 $\operatorname{Cone}b$ 的一次扩张，属于 $\mathcal G_{r+1}$。因此将 $g$ 先预合成 $b$、再模掉经 $\mathcal G_1$ 分解的箭，所得线性映射的核**包含于**经 $\mathcal G_{r+1}$ 分解的箭。其秩不小于左侧商维数，用 (3) 得 (1)。这一步没有假定该映射在左侧商上本身良定义。对偶使用 $\Omega_D^r RM\to R(\Omega_A^rM)$ 及诱导伴随，即得 (2)。

第 86 稿及对偶给 $e_A(IY)=e_A(FY)=e_D(Y)$。由第 34 稿的逐步差分界，
\[
 \limsup_{n\to\infty}
       \frac{\bar h_{D,2n+1}(\Sigma_D^{2n}RM,Y)}n
                      \le 2\sqrt{e_A(M)e_D(Y)}.                       \tag{4}
\]
事实上 $\Sigma_A^{2n}=\tau_A^{-n}\nu_A^n$，初始的 $h_A(\nu_A^nM,IY)$ 由固定普通长度控制。对奇数步亦然，换用 $\Sigma_A M$ 作为固定对象即可。对 $\bar h_D$ 同样成立。再取正交稳定砖族 $M_i$，可按重数合并后一起使用 (4)，在共同子列上各商维数除以 $n$ 的极限平方和至多 $4 e_D(Y)$。此处不能把各行分别取到的上极限视为同时可取。

## 3　两方向的理想商比较

设 $\mathcal H$ 是 $A$ 端由角外单模生成的厚子范畴，$\bar h_A$ 用 $[\mathcal H]$ 定义。一般有
\[
 \begin{split}
     \bar h_A(N,IY)&=\bar h_D(RN,Y),\\
     \bar h_A(FY,N)&=\bar h_D(Y,RN).
 \end{split}                                                          \tag{5}
\]
确实，$R$ 把 $\mathcal H$ 送入 $\mathcal G$，因为它正合，送外点单模到零，送投射到 $D$ 投射及 $W$ 的直和。诱导与余诱导把 $\mathcal G$ 送入 $\mathcal H$。先看 $W_j=R(P_j)$，$F(W_j)\to P_j\to I(W_j)$ 分别在角上是同构，核、余核全由角外单模组成。再对普通正合列施加 $F$ 或 $I$，可能的非正合部分限制到角后为零，故仍在 $\mathcal H$，且 $F,I$ 保投射。这就把结论传给整个厚闭包。现用普通伴随，若限制箭经 $\mathcal G$ 分解，可用 $I$ 或 $F$ 把分解提升为经 $\mathcal H$ 分解，得 (5)。

用 §2 的锥论证，将任意 $G_1$ 改取 $\mathcal G$ 中对象，得到
\[
 \boxed{\begin{aligned}
   \bar h_D(\Sigma_D^r RM,Y)&\le\bar h_A(\Sigma_A^r M,IY),\\
   \bar h_D(\Omega_D^r RM,Y)&\ge\bar h_A(\Omega_A^r M,IY).
 \end{aligned}}                                                       \tag{6}
\]
第二式因比较箭方向相反，预合成 $\Omega_D^r RM\to R(\Omega_A^r M)$ 在商 Hom 上给单射。不能无证倒转它。这里也解释了为什么要在逆合痕方向尝试上界。

## 4　第 86 稿反例中的严格消去

用该稿 §3 的 $A=A_{n,1}$，$|e|\ge3$，边界一对相邻点 $i\in e,\ j\notin e$，$B_t e=S_i^t$，$e_A(B_t)=1$。对任意 $Y$、任意 $a\ge0$，由 (1) 得
\[
 \begin{aligned}
 t\bar h_{D,2a+1}(\Sigma_D^{2a} S_i,Y)
    &\le h_A(\tau_A^{-a} B_t,IY)\\
    &\le h_A(B_t,IY)+2a\sqrt{e_D(Y)}
      \le t h_D(S_i,Y)+2a\sqrt{e_D(Y)} .
 \end{aligned}
\]
第一行用 $A_{n,1}$ 对称，末式用余诱导伴随。最后一个上界方向可这样核对。经 $D$ 投射分解的箭经 $I$ 提升后必经 $A$ 投射分解，故 $h_A(N,IY)\le h_D(RN,Y)$，与 (3) 是夹住同一数的两侧。固定 $a$ 后令 $t\to\infty$，有
\[
               \bar h_{D,2a+1}(\Sigma_D^{2a} S_i,Y)\le h_D(S_i,Y).
                                                                        \tag{7}
\]
特别对 $Y=S_k$，所有 $k\ne i$ 的这些箭都已通过至多 $2a+1$ 层的 $\mathcal G_1$ 扩张分解，同点也至多剩一维。奇数步在 $\bar h_D$ 中移一格给 $Y$ 即得有界。这与 §1 中固定合痕清单对线性斜率毫无影响形成严格区别。

## 5　尚不能直接沿用的步骤

商掉分解箭后的值已恢复一侧端环界，但可能将正增长全部消去。(7) 说明了确实发生消去。尚未证明这些商 Hom 维数给出第 81 稿所需的三角次可加性。仅有锥在厚子范畴内的箭在上述理想商 Hom 上给单射，不能据此把所有长正合列原封不动地移到商。
