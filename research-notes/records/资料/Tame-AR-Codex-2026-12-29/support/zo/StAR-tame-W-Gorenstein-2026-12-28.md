# 覆盖方向的限制端环有双边内射维数一的典范双模

项目 2，2026 年 12 月 28 日。独立研究稿，待复核。采用[缺额稿](StAR-tame-W-defect-2026-12-28.md)的假设和记号。$G$ 是混合对象的有限和，在各选管方向 $b_i(G)>0$，$R=B(G,G)$，$L_X=B(G,X)$。$\mathcal W\ne0$。此处 $R$ 是双边 Noether 的完备 $k$ 代数，不是原来的有限维代数。记
\[
                  \omega=B(G,\tau G).
\]
右边前接 $R$，左边后接 $\tau R$，给它 $R$ 双模结构。

## 1　定理

$\omega$ 在两侧有限生成，且
\[
 \boxed{\quad
  \operatorname{id}_R\omega=\operatorname{id}_{R^{\rm op}}\omega=1,\quad
  R\xrightarrow{\sim}\operatorname{End}_{\mathrm{right}\ R}\omega,\quad
  R^{\rm op}\xrightarrow{\sim}\operatorname{End}_{\mathrm{left}\ R}\omega .
 \quad}                                                             \tag{1}
\]
它同自身两侧全部正次 Ext 均零。特别若 $\operatorname{add}\tau G=\operatorname{add}G$ 于 $\mathcal P$，则 $R$ 是双边自内射维数一的 Iwanaga–Gorenstein 环。

这和只知 $R$ 是一维完备代数有区别。一般一维整代数的正则模未必具有有限内射维数。本证明不要求已选出中心参数。

## 2　完美配对给出内射维数

有限生成性由缺额稿 §3 的角论证。从 $G\oplus \tau G$ 的端环左右 Noether 可知 $\omega$ 对 $\operatorname{End}G$ 及 $\operatorname{End}(\tau G)$ 各自有限生成。端环断言用缺额稿 (1) 对 $X=Y=\tau G$，因 $C_G(G,\tau G)=0$。另一侧用相反范畴，将 $\omega$ 用 $\tau^{-1}$ 写为 $B(\tau^{-1}G,G)$。

先证右模内射维数。能取一支实际箭 $f:G\to G'$，纤维在 $\mathcal W$，满足 $M_{G'}\simeq M_G$ 且在这个识别下 $u=M_f$ 属于 $R$ 的根基。事实上限制箭的逐点商拓扑下根基开，用[完备稿 §6](StAR-tame-W-completion-2026-12-28.md)。取使在其上为零就落入根基的有限批 $\mathcal W$ 测试。由[核平方稿 §4](StAR-tame-invisible-factor-2026-12-28.md)，作两支到相同目标的箭，其中一支为评价，另一支一般可逆且在这批测试上为零。剥去后一支的 $\mathcal U$ 纤维，留下 $f$，用评价和剥去步骤的限制同构作识别。于是 $u$ 的逐点值在该批为零。$u$ 的左右乘均单且余维有限。

对缺额稿 (3) 取 $Y=G$，用其在 $Y$ 上对所有 $B$ 箭的换位。得到右 $R$ 模的短正合列
\[
       0\longrightarrow\omega\xrightarrow{\,u\cdot\,}\omega
             \longrightarrow D_k(R/Ru)\longrightarrow0 .            \tag{2}
\]
确实 $Q^+_f(G)=R/Ru$ 为左模，$Q^-_{\tau f}(G)=\omega/u\omega$ 为右模。左乘 $u$ 在 $\omega$ 上单由纤维箭的后接单性。$R/Ru$ 的左投射维数至多一，由 $R$ 上右乘 $u$ 单。因此其 $k$ 对偶的右内射维数至多一。

对一个有限生成右模 $T$，由 (2)，$u$ 在 $\operatorname{Ext}^j_R(T,\omega)$ 上左乘满，$j\ge2$。此左模有限生成，用 $T$ 的逐项有限自由分解及 $\omega$ 的左有限生成性。由 $u\in\operatorname{rad}R$ 和 Nakayama 引理，各次均零。取 $T$ 为任意右理想的余商，维数移转和 Baer 判据给 $\operatorname{id}\omega\le1$。对左模取对偶方向同理。这里相反范畴的限制识别通过逐点对偶及 Serre 移位，平移变为 $\tau^{-1}$，用上一段的 $\tau^{-1}$ 识别即可。

若 $\omega$ 是右内射，则 (2) 首箭裂单，左逆由 (1) 的端环计算给出，迫使根基元 $u$ 有左逆，矛盾。左侧同理。这证明 (1)。

## 3　可用的对偶与投射判断

$L_X$ 能嵌入有限生成投射右模，见缺额稿 §3。故 $\operatorname{Ext}^{>0}_R(L_X,\omega)=0$，包括 $X=\tau G$。左模同理。由缺额稿 §4 及其相反形式，有
\[
 \operatorname{Hom}_{\mathrm{right}\ R}(L_X,\omega)
                   =B(X,\tau G),\qquad
 \operatorname{Hom}_{\mathrm{left}\ R}(B(X,\tau G),\omega)
                   =L_X .
\]
自然求值正是复合。若 $\operatorname{add}\tau G=\operatorname{add}G$，则 $\omega$ 在两侧都是投射生成元，故 $R$ 在两侧自内射维数均为一。此时所有 $L_X$ 是极大 Cohen–Macaulay 模，意指 $\operatorname{Ext}^{>0}_R(L_X,R)=0$。缺额稿 (2) 中出现的稳定 Hom 正是这一 Frobenius 范畴内的稳定 Hom。

**对未覆盖项的约束。** 在上述平移封闭情形，若 $M_X$ 有一个不属于 $\operatorname{add}M_G$ 的不可分解项，则 $L_X$ 必有非投射的极大 Cohen–Macaulay 项。更具体地，任意有限批 $X_j$ 的和为 $X$ 时，
\[
 \#\{P\mid M_X:P\notin\operatorname{add}M_G\}
 \ \le\ \dim C_G(X,X)\ \le\ \dim\underline{\operatorname{End}}_R L_X .
\]
第一项只数不同同构类。因为过 $\operatorname{add}G$ 的理想在未覆盖的不可分解项间属于根基，故其恒等类保留。第二项由缺额稿 (2)。这里尚未把不同的限制项判为给出不同的 $R$ 模，不能用有限 Cohen–Macaulay 型直接代替左端的有限性。
