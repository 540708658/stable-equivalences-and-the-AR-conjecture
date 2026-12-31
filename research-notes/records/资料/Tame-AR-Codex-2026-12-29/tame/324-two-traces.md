# 同时杀两侧迹得到遗传商及两向投影

2026 年 12 月 29 日。取代数闭域上的实际自入射端，一批悬移封闭相容管 $\mathcal U$ 和非零正交部分 $\mathcal W$。使用第 276 稿的两理想结构。以下不需要正增长率，也不要求所有标号周期。$e$ 为可见单模顶点和，$u,w$ 分别是选管、正交部分普通单模顶点和。右模。

## 1　一个有限维遗传代数

取 $\mathcal U,\mathcal W$ 中每件模的无投射项代表。令
\[
 \Gamma=\Lambda/
  (\Lambda(u+w)\Lambda+\operatorname{tr}_{\mathcal U}\Lambda+
                            \operatorname{tr}_{\mathcal W}\Lambda).
\]
两迹都在普通根基内，故单模恰是全部可见普通单模。写 $H$ 为稳定 Hom，$D$ 为一般像，$I$ 为其核，$J=\ker M$ 在无选管项上理解，$M=H(-,-)|_{\mathcal W}$。

**命题。** $\Gamma$ 遗传，且在 $\Gamma$ 模上有
\[
 \operatorname{Hom}_\Gamma(X,Y)=H(X,Y)=D(X,Y),\qquad
 \operatorname{Ext}^1_\Gamma(X,Y)=J(X,\Sigma Y)=D(Y,\tau X)^* .
                                                              \tag{1}
\]
所有非零 $\Gamma$ 模都是可见。每个短正合列在 $M$ 下给分裂短正合列，特别
\[
          M_X\simeq\bigoplus_{j\in e} M_{S_j}^{[X:S_j]} .          \tag{2}
\]
第 320 稿的 $C$ 只杀一侧迹，可以有额外的 $\Phi$ 扩张。这里的 $\Gamma$ 另一侧也杀，(1) 计的仅是一般对偶扩张。

证明。对 $U\in\mathcal U$ 或 $\mathcal W$，设 $P_U$ 是普通投射盖。一个支撑在 $e$ 的模 $X$ 在 $\Gamma$ 中当且仅当 $\operatorname{Hom}(U,X)\to\operatorname{Hom}(P_U,X)$ 对这两类 $U$ 全满。因为 $\Omega$ 置换各类，到正则模的箭从盖核延拓，故这恰是两侧迹的消失。此时从 $U$ 到 $X$ 的过投射箭也为零。对这样的 $X$，$H(U,X)$ 由普通盖计算，在 $\Gamma$ 短列上正合。所有可见顶点都在某个选管对象的顶出现，因此 $\Gamma$ 模之间一般为零的箭在普通意义已经为零。详细地先逐组成因子在选管口与整层上相加，口值整和无缺额排除选管项，一般秩为零则全部组成数为零，故无投射或正交项。可见间的 $I$ 是选管全部测试的核，所以 $I=0$ 于此，普通过投射箭亦零。

两端为 $\Gamma$ 模的普通扩张在 $\Gamma$ 内，当且仅当受两侧全部对象测试时到商的箭满。用上述盖公式及普通 Hom 的长正合列比较维数即可。与稳定测试的满性等价，因为向商的过投射箭任意可提。故为 $I(X,\Sigma Y)\cap\ker M=J(X,\Sigma Y)$。这也给 (2)，因为在 $\mathcal W$ 上连接箭和所有移位取零，而且 $M_Y$ 内射，见第 276、282 稿的限制函子输入。对 $\Gamma$ 满射 $Y\to Y'$，$D(Y',\tau X)\to D(Y,\tau X)$ 单，只要在一般选管上测试即可。于是 $\operatorname{Ext}^1_\Gamma(X,-)$ 保满，证明遗传性。

由 (1)，$\epsilon$ 在这个普通心上就是遗传 Euler 形式，故其对称化非负时每个连通分量至多仿射型。全周期极大选管时由第 280 稿即为非负，不排除仿射。相对普通模范畴而言，这个商只保留可见单模，不能把两端的 $\Gamma$ 直接认同。

## 2　投向普通模的两个伴随式

令 $\bar H=H/J$，在两端无选管项时是 $M$ 上的实际箭像。对不含选管项的 $Y$，存在 $\Gamma$ 模 $pY,iY$ 使
\[
       \bar H(Y,V)=\operatorname{Hom}_\Gamma(pY,V),\qquad
       \bar H(V,Y)=\operatorname{Hom}_\Gamma(V,iY)
                                  \quad(V\in\operatorname{mod}\Gamma).
                                                                  \tag{3}
\]
这两式均有函子性。若 $\Phi(M_Y,M_V)=0$，第一式左边即 $D(Y,V)$。反向对第二式同理。

核对左正合性。取 $0\to A\to B\to C\to0$ 在 $\Gamma$ 中。对第一式的变量，$M_A\to M_B$ 单保证 $\bar H(Y,A)\to\bar H(Y,B)$ 单。若 $Y\to B$ 合成到 $C$ 在 $J$，则 $J(Y,B)\to J(Y,C)$ 满，因为对偶箭 $D(C,\mathbb S Y)\to D(B,\mathbb S Y)$ 单。改去这一项后，稳定箭可经 $A$ 提升。另一方向用 $J(B,Y)\to J(A,Y)$ 满，因 $D(Y,\mathbb S A)\to D(Y,\mathbb S B)$ 单。有限维代数上，有限维取值的加性反变左正合函子由它在正则模上的值表示，用一阶投射表示即可。协变版本取对偶。故 (3) 成立。

取恒等的像并提升，得 $Y\to pY$ 与 $iY\to Y$。对约化 $Y$，第一支普通满，第二支普通单。确实 $pY$ 的任何非零单顶投影复合后在 $\bar H$ 里非零，故像不落在任何极大子模里。对偶同理。更一般地，$pY$ 在最大 $\Gamma$ 商 $Y\otimes_\Lambda\Gamma$ 中为直和项。经两类箭之合成
\[
 \operatorname{Hom}_\Gamma(Y\otimes_\Lambda\Gamma,-)
            \twoheadrightarrow\bar H(Y,-)
            \simeq\operatorname{Hom}_\Gamma(pY,-)
\]
在 $pY$ 处取恒等原像给左逆。同理 $iY$ 是最大 $\Gamma$ 子模中的直和项。普通顶底的剩余部分可以来自 $J$，未断言 $pY,iY$ 等于整个普通商或子模。

## 3　用于计数的正合式

任一 $\Gamma$ 短列对上述 $\bar H$ 以及 $J(-,\Sigma-)$ 有六项正合式
\[
 0\to\bar H(Y,A)\to\bar H(Y,B)\to\bar H(Y,C)
 \to J(Y,\Sigma A)\to J(Y,\Sigma B)\to J(Y,\Sigma C)\to0.         \tag{4}
\]
中间边界由后合给出，因连接箭在 $J$，且 $J^2=0$ 使之降到商。其余用稳定长正合列、左正合性及上节的满性。反向同样成立。于是
\[
                  \epsilon'(Y,V)=\epsilon(Y,V)+\phi(M_Y,M_V)
\]
在 $\Gamma$ 的任一变量可加。$\phi$ 自身由 (2) 可加。此处没有对所有稳定三角假设可加。还必须控制两层 $\Gamma,\Sigma\Gamma$ 以外的贡献，才能读取总数。

