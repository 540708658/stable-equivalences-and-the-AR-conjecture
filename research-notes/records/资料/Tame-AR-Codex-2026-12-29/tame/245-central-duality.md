# 中心参数商的双边对偶，适用于任意幂等直和项

2026 年 12 月 28 日。沿用第 232–244 稿。在一个端内工作。用 $B(L,N)$ 表示正交限制范畴 $\mathcal P$ 的箭空间，$M_X=H(-,X)|_{\mathcal W}$，可见对象不含 $\mathcal U,\mathcal W$ 项。为缩短公式，实际对象的下标可以省去。$\mathbb S=\Sigma\tau$。这里专门处理不一定单独由实际对象实现的幂等角。

取可见对象的有限和 $X$ 使 $M_{\tau X}\simeq M_X$，令 $R=B(X,X)$。使用全体 (B) 管时，每张有限清单均可通过加入有限次平移满足这个条件，见第 241 稿。假设 $\mathcal W\ne0$。按第 236 稿取中心参数 $w=\prod_{\lambda\in E}(z-\lambda)$。必要时将它换为足够高的正幂。$R$ 在 $k[[w]]$ 上有限自由。

## 1　对偶与中心

在 $\operatorname{add}M_X$ 中，$w$ 及所有 $R$ 的中心元均自然作用在每件对象上。对所有 $a\in Z(R)$，有
\[
                        \tau(a_X)=a_{\tau X}.                       \tag{1}
\]
因而平移在 $R$ 的分式代数的中心上恒等，逐个保持正规化点，不改变各点的幂等秩。对任意正整数 $n$ 及任意 $L,N\in\operatorname{add}M_X$，有对两变量自然的完美配对
\[
 \boxed{\quad
       B(L,N)/w^n\ \times\ B(N,\tau L)/w^n\ \longrightarrow k .
 \quad}                                                             \tag{2}
\]
商记号均指模掉 $w^n$ 倍的子空间。此处的自然性包括任意幂等元，不能仅由实际稳定箭的配对换位直接宣称。

## 2　混合纤维的配对核查

对实际箭 $g:U\to V$，若纤维为 $T_u\oplus T_w$，$T_u\in\mathcal U,\ T_w\in\mathcal W$，两端可见，记纤维到 $U$ 的 $T_w$ 分量为 $i$，前一箭 $\Omega V\to T_w$ 为 $j$。按第 239 稿，项目 2 [缺额稿 §2](../support/zo/StAR-tame-W-defect-2026-12-28.md) 的配对
\[
  B(U,Z)/B(V,Z)g\quad\times\quad
          B(Z,\tau V)/(\tau g)B(Z,\tau U)
         \longrightarrow k,\qquad
      (\beta,\gamma)\longmapsto
              \operatorname{tr}_{T_w}\!\big((\mathbb S j)\gamma\beta i\big)
                                                                         \tag{3}
\]
仍然完美。这里以 Yoneda 和对偶解释 $i,\mathbb S j$ 在限制上的复合。理由是先沿 $T_u\to U$ 取锥，得到 $U\to U'$ 在限制上同构，后一步 $U'\to V$ 纤维为 $T_w$。八面体的比较箭识别 (3) 的两支分量，前一步不改两个商。对实际交换方块，补成三角间的箭，在 $T_w$ 上取分量，换位仍成立，因为 $T_u,T_w$ 双向正交。对任意 $B$ 中作用在 $Z$ 上的箭，直接用复合即可换位。

## 3　把足够大的方块提升到实际稳定范畴

按第 233、234 稿，$A_*=\bigcup_m D(X,T^m X)$ 是 $R$ 的稠密子代数，$q_X^m:X\to T^mX$ 给限制同构。选择原始 $w_0=\prod_{\lambda\in E}(z-\lambda)$ 的实际代表 $g_0:X\to T^l X$，将 $(M_{q_X^l})^{-1} M_{g_0}$ 记作 $v$。它在 $\mathcal A$ 中属于根基，因为 $w_0$ 在 $R$ 的根基内且 $F$ 在此为幂零理想。由第 240 稿，$F$ 有限维，故 $v^b F=Fv^b=0$ 对充分大 $b$ 成立。对任意自然自箭 $h$，$[v,h]\in F$，展开 $[v^a,h]$ 得在 $a\ge 2b$ 时恒为零。取 $w=w_0^a$，则它有在自然变换范畴中已中心的提升 $v^a$。

对任意 $n$，$v^{an}$ 可由连续 $T$ 作用后的 $g_0$ 复合实现。记所取实际代表为 $g:X\to T^s X$，它在全部一般方向可逆，故有 §2 的纤维分解。任取 $c\in A_*$，写成 $h:X\to T^mX$，可用后接评价箭将 $m$ 任意增大，不改其在限制上的识别。考虑
\[
 \begin{matrix}
   X &\xrightarrow{g}& T^sX\\
   \downarrow h &&\downarrow T^s h\\
   T^mX &\xrightarrow{T^m g}& T^{m+s}X .
 \end{matrix}                                                       \tag{4}
\]
每次 $T$ 作用于箭只须补评价三角，限制上由 $M_q$ 唯一决定。两条复合在限制上相等，因为 $v^{an}$ 已中心。其差按第 232 稿在 $J(X,T^{m+s}X)$，而
\[
           \dim J(X,T^{m+s}X)=d(T^{m+s}X,\mathbb S X)=0
                                                        \quad(m\gg0)
\]
由第 233 稿消层得出。因此 (4) 在实际稳定范畴交换。这里若只知 $w^n$ 在 $B$ 中中心，差可能落在 $I$ 而非 $J$，故前段取高幂不可略去。

## 4　换位与中心固定

在 (3) 取 $U=Z=X,\ V=T^s X$，用 $q_X^s,\tau q_X^s$ 识别两端限制。得完美配对
\[
          R/Rw^n\quad\times\quad
     B(X,\tau X)/(\tau w^n)B(X,\tau X)\to k .
\]
在 (4) 取竖箭为 $q_X^m,T^s q_X^m$ 时，(3) 的换位说明下方箭与上方箭产生相同的配对。再取一般 $h$，得
\[
                \langle \beta c,\gamma\rangle
                        =\langle\beta,(\tau c)\gamma\rangle,\qquad
                \langle c\beta,\gamma\rangle
                        =\langle\beta,\gamma c\rangle .               \tag{5}
\]
第二式本来就对全部限制箭成立。第一式先由 (4) 对稠密子代数成立，两个商都是有限维连续商，$\tau$ 连续，故对 $R$ 成立。对中心 $c$，由两式得 $(\tau c)\gamma=\gamma c$ 模 $(\tau w)^n$，对所有 $n$ 成立。取交得到实际相等。用 $M_X\simeq M_{\tau X}$ 即得 (1)。因 $R$ 在中心参数上有限自由，中心局部化就是分式代数的中心，故分式域因子被逐个固定。幂等秩可由矩阵角的向量空间维数读出，亦不变。

现在 $(\tau w)^n$ 可直接写为 $w^n$。由 (5) 在直和上逐块取和并对两侧取任意幂等元，得到 (2)。在中变量换位表示该配对通过箭的复合再取线性泛函得到。

## 5　任意幂等角的满性

给 $G\in\operatorname{add}M_X$，置 $R_G=B(G,G)$。对任意 $P\in\operatorname{add}G$ 和 $Y\in\operatorname{add}M_X$，有自然同构
\[
 \boxed{\quad B(Y,\tau P)
       \ \simeq\ \operatorname{Hom}_{R_G}\big(B(G,Y),B(G,\tau P)\big) .
 \quad}                                                             \tag{6}
\]
不需 $G$ 单独是某个实际对象的限制，亦不要求它覆盖所有点。

证明。先把所有 $B$ 箭模 $w$，在此有限维范畴中，(2) 将右边识别为
\[
         \operatorname{Hom}_{R_G/(w)}
               (B(G,Y)/(w),D_k(B(P,G)/(w))) .
\]
这里以 $D_k$ 表示向量空间对偶。张量对偶和 $P\in\operatorname{add}G$ 给 $D_k(B(P,Y)/(w))$，恰为左边模 $w$。由换位，这个同构由后接给出。对 $w^n$ 同理。故对给定右模同态，在每一阶商得唯一后接元，彼此相容，取逆极限即得 (6)。没有用 Hom 函子自动与换环交换，只对给定同态取商并逐级唯一提升。

若 $\operatorname{add}\tau G=\operatorname{add}G$，且 $B(G,Y)$ 是非零有限生成投射右模，则 $Y$ 在 $\mathcal P$ 中含有非零的 $\operatorname{add}G$ 直和项。更一般，只要 $B(G,Y)$ 有一个非零投射直和项亦然。取裂满到该项，用 (6) 提升，再用 Yoneda 提升截面，两箭在 $\operatorname{add}G$ 上的复合仍为恒等。这一步是向不一定全由实际物体实现的角传递的关键。

