# 正交纤维的真实 Hom 由重数商和两个有限维误差精确给出

2026 年 12 月 28 日。延续第 232、233、239 稿。可见对象无 $\mathcal U,\mathcal W$ 直和项。写 $\mathcal A$ 为把 $M_X$ 在自然变换范畴中取直和、直和项的闭包，这里的 $X$ 限于可见对象。$P_T=H(-,T)|_{\mathcal W}$。置
\[
  F(L,N)=[P](L,N)\subseteq\mathcal A(L,N),\qquad
  B(L,N)=\mathcal A(L,N)/F(L,N),\qquad\mathcal P=\mathcal A/F .
\]
$F$ 指经有限份 $P_T$ 分解的自然变换，和稳定管内有限路径无关。第 232 稿给
\[
 F(M_X,M_Y)=I(X,Y)/J(X,Y),\qquad
 \dim F(M_X,M_Y)=e(X,Y)=h(X,Y)-d(X,Y)-d(Y,\mathbb S X).             \tag{1}
\]
它在有限清单上有限维且幂零，故 $\mathcal P$ 的幂等分解、同构均能提升到 $\mathcal A$。两范畴的不可分解同构类一一对应。可按第 236 稿的半完备性使用 Krull–Schmidt 分解。$\Omega,\tau,\mathbb S$ 在这两范畴上由测试源的反向变换给出。

## 1　余核加核

取实际三角
\[
       \Omega Y\xrightarrow b R\xrightarrow a X
                \xrightarrow g Y\longrightarrow\Sigma R,
       \qquad R\in\mathcal W,\quad X,Y\ \text{可见}.
\]
令 $u=M_g$，对任意 $L\in\mathcal A$ 置
\[
 q_u(L)=\dim B(M_X,L)/B(M_Y,L)u .
\]
则
\[
 \boxed{\begin{aligned}
  \dim L(R)=q_u(L)
     &+\dim\operatorname{coker}\big(F(M_Y,L)\xrightarrow{u^*} F(M_X,L)\big)\\
     &+\dim\ker\big(F(M_{\Omega Y},L)
                        \xrightarrow{(\Omega u)^*}F(M_{\Omega X},L)\big).
 \end{aligned}}                                                       \tag{2}
\]
特别 $q_u(M_Z)=\epsilon(X-Y,Z)$。此式对所有纤维在 $\mathcal W$ 的箭成立，并未要求不可约。

证明。将 $H(-,-)|_{\mathcal W}$ 应用于三角，再用 $\operatorname{Nat}(-,L)$。后者正合，因为 $L$ 是内射的直和项。由 Yoneda，所得长正合列在 $L(R)$ 左右为
\[
  \mathcal A(M_Y,L)\to\mathcal A(M_X,L)\to L(R)
     \to\mathcal A(M_{\Omega Y},L)\to\mathcal A(M_{\Omega X},L).
\]
第 233 稿 §1 给两端前接在 $B$ 中均单，在直和项上亦单。因此右端核正是 $F$ 的核。左端余核是 $B$ 的余核被 $F$ 的余核扩张，得 (2)。没有把经可表分解的箭丢掉。

## 2　当重数商是单函子时

设 $B(M_X,-)/B(M_Y,-)u$ 在整个 $\mathcal P$ 上是 $P$ 所对应的单协变函子，即 $q_u(L)=m_P(L)$，且作用为取半单商的 $P$ 块。此时称 $g$ 实现了 $P$ 的单函子。由第 239 稿对偶，$B(-,M_Y)/u B(-,M_X)$ 是 $\tau^{-1}P$ 对应的单反变函子。分别在 $\mathcal A$ 两端作同构，可以写
\[
   u=1_D\oplus\alpha:\quad D\oplus P\longrightarrow
                                    D\oplus\tau^{-1}P .              \tag{3}
\]
这里同一记号也用于提升到 $\mathcal A$ 的项。确实先把所有可逆直和块消去，剩下的箭在根基内，故两侧余核的顶分别给剩余源和靶的顶。两者分别是一件 $P$ 与一件 $\tau^{-1}P$。$B$ 中可逆的块在 $\mathcal A$ 中仍可逆，故消元可以在后者完成。$R$ 必是稳定管口，由第 239 稿。

因此 (2) 的误差只来自 $\alpha,\Omega\alpha$。特别在
\[
     F(P,L)=F(\Omega\tau^{-1}P,L)=0                                \tag{4}
\]
时，$L(R)$ 自然同构于取半单商的 $P$ 块，映射为前接 $M_a$。自然性同时用于所有满足 (4) 的 $L$ 及其间的箭。对于直和带有其他项的情形，只对这些指定块作断言。

## 3　一个有用的对偶

在 $\mathcal A$ 上有非退化配对
\[
                         F(L,N)\times F(N,\mathbb S L)\to k .         \tag{5}
\]
对实际 $M_X,M_Y$，用稳定 Serre 对偶及 $I^\perp=J$ 即得。还须看非实际的幂等元。将第一支经可表分解的箭写成 $M_X\to P_T\to M_Y$，由 Yoneda 及其对偶是 $v:X\to T,\ w:T\to Y$。对第二支取其限制箭 $z:M_Y\to M_{\mathbb S X}$，配对为
\[
                      \operatorname{tr}_T((\mathbb S v)z w).
\]
这是把实际 Serre 迹循环换位的结果，式中的复合均可按自然变换在 $P_T$ 上进行。故在 $M_Y$ 上的自然变换可在两边换位，在 $M_X$ 上亦同，后一项用逐点 Serre 对偶与 $\mathbb S$ 后前接测试的相容性。于是取幂等角后仍完美。这也可直接从表示 $M_X\to P_T$ 的泛函 $M_X(\mathbb S^{-1}T)^*$ 读出。

## 4　两件这种纤维之间

给 $P$ 的平移轨 $\mathcal O=\{\tau^jP\}$，暂设
\[
             F(P,\tau^j P)=F(P,\Omega\tau^j P)=0\quad(j\in\mathbb Z). \tag{6}
\]
则对 $P_1,P_2\in\mathcal O$ 的任意两次实现，纤维记作 $R_1,R_2$，有
\[
 \boxed{\quad h(R_1,R_2)
           =[P_1=P_2]+[P_1=\Omega\tau^{-1}P_2].\quad}              \tag{7}
\]
证明。由 (5) 有 $F(P,\Sigma\tau^jP)=0$，故 $L$ 属于 $\mathcal O$ 或 $\Omega\mathcal O$ 时 (4) 都成立。现在对第二个三角取 $H(R_1,-)$。其中 $h(R_1,R_2)$ 等于 $H(R_1,g_2)$ 的核维数加 $H(R_1,\Omega g_2)$ 的余核维数。按 (3) 分块，恒等块没有贡献。余下各块的 $R_1$ 点值是取 $P_1$ 块的单函子，根基箭的作用为零。得 (7)。

还需从相同项判定实际同构。若 $P_1=P_2$，在 $M_{X_2}$ 的 $P_2$ 块取一支从 $R_1$ 来的非零元，其他块取零。它被 $M_{g_2}$ 杀掉，所以提升为 $r:R_1\to R_2$，在 $P_2(R_2)\to P_2(R_1)$ 上非零。反向同理。两个点值均为一维，两箭的复合在上述点值上非幂零，故在不可分解端环中可逆。因此 $R_1\simeq R_2$。反过来，若 $R_1\simeq R_2$ 则 (4) 的 $P_1$ 点值给 $P_1=P_2$。同理
\[
      R_2\simeq \mathbb S R_1\quad\Longleftrightarrow\quad
                         \Omega\tau^{-1}P_2=P_1 .                    \tag{8}
\]
为检验右推左，可直接将第二个实现施加 $\mathbb S^{-1}$，用上面的相同项判据。左推右可按 $P_1$ 在 $\mathbb S^{-1} R_2$ 的点值计算，需要 $L=\mathbb S P_1$ 的 (4) 或改用 $L=\mathbb S^{-1}P_2$ 在 $R_1$ 的值。后者属于 $\Omega\mathcal O$，恰有 (4)。从而 (7) 在一条实际管的全部口上精确给同构和几乎消失两块，没有余项。

(6) 是暂时检验的假设，后稿将证明在非周期端选择全体 (B) 管时它不能与这种实现共存。

