# 检测表的相对平移，有限可表理想是一个可表双函子

2026 年 12 月 28 日。使用[第 270 稿](270-uniform-realization.md)的完备逼近及[第 299 稿](299-detecting-table.md)的检测表。本稿可独立用于任何正交分量之和 $\mathcal W_0$，只要求有一张有限的非可表项表 $\mathcal F$ 满足以下三条。

* $\mathcal F$ 对 $\Sigma,\tau$ 封闭，$\Phi(\mathcal F,\mathcal F)=0$。
* $\mathcal F$ 覆盖这里的每个完备点。
* 若 $R\in\mathcal W_0$ 且对所有 $F\in\mathcal F$ 有 $F(R)=0$，则 $R=0$。

在该部分支撑的限制范畴内置
\[
 \mathcal Z=\{X:\Phi(\mathcal F,X)=0=\Phi(X,\mathcal F)\},
 \qquad \mathcal C=\mathcal Z/[\mathcal F],\qquad
 \mathcal B=\left.B\right|_{\mathcal Z}/[\mathcal F].
\]
$[\mathcal F]$ 各在相应范畴内指经表内有限直和分解的理想。$\mathcal Z$ 没有非零有限可表项。$\mathcal C$ 的箭有限维，因在 $B$ 内逐点分式化后经 $\mathcal F$ 已含全矩阵，箭格有限余维，另有有限维的 $\Phi$。$\Phi$ 在 $\mathcal Z$ 上是 $\mathcal C$ 双函子，但**未必作为子空间嵌进 $\mathcal C$**。

**定理。** 存在与 $\Sigma,\tau$ 交换到自然同构的自等价 $T$ 以及自然同构
\[
       \boxed{\quad \mathcal C(TX,Y)\ \simeq\ \Phi(X,Y)\
                      \simeq\ \mathcal C(X,T^{-1}Y).\quad}           \tag{1}
\]
$\mathcal C$ 还有一个自然变换 $1\to T$，其与 (1) 的合成给出 $\Phi\to\mathcal C$，余核为 $\mathcal B$。特别 $\mathbb S T^{-2}$ 为 $\mathcal C$ 的 Serre 自等价。这里 $T$ 和早期稿中的口评价不是同一个符号含义。

## 1　抽象满分式秩箭的纤维

对任意非可表对象 $C,X$ 及箭 $q:C\to X$，若在各点分式满，存在逐点正合列
\[
          \cdots\to\Omega C\to\Omega X\xrightarrow\eta K
                         \xrightarrow i C\xrightarrow q X
                          \to\Sigma K\to\cdots                     \tag{2}
\]
及分式短正合列 $0\to K_{\rm frac}\to C_{\rm frac}\to X_{\rm frac}\to0$。$K$ 暂允许可表项。下面给出对非方阵的实现细节，避免误用实际对象在同一方向各支同秩的条件。

取实际可见 $Y$ 使 $M_Y=X\oplus X'$，再取实际可见 $Z$ 使 $M_Z=C\oplus X'\oplus C'$。在全体分量内操作，设
\[
                 q_0=q\oplus1_{X'}\oplus0_{C'}: M_Z\to M_Y .
\]
各支分式满。第 270 稿第 2 节的论证对右乘也有效。确实放入 $M_Z\oplus M_Y$ 的表，取中心参数幂 $c$ 根基且杀掉 $\Phi$，像 $w$。固定一个分式右逆，乘充分高的 $w^D$ 后属于箭格，任意提升为 $b$，则 $q_0 b-c^D$ 在 $\Phi$ 内，故 $q_0bc=c^{D+1}$。于是 $q_0$ 加上任意 $c^{D+1}$ 倍误差后都只是右乘一单位。利用实际箭经口评价识别的稠密性及 $\Phi$ 可在零步实现，取到实际 $Z\to T_{\rm ev}^mY$ 的限制为 $q_0$ 到源同构。此处所有端环、参数均在同一张有限表中。

取实际纤维并限制，先删 $1_{X'}$ 的平凡段。到 $C'$ 的投影逐点满，由逐点对偶内射性有截面。可同时把截面选成映入 $C\oplus C'$ 时恰为原包含，直接在原像子函子上分裂到 $C'$ 的满射，再取截面。具体地取纤维限制到 $C\oplus C'$ 映射下 $0\oplus C'$ 的逆像，其满射到 $C'$ 的逐点对偶以 $(C')^*$ 为源，故裂。删去这段即得 (2)。分式短正合性可直接在实际端验证。由第 246 稿，实际箭在一般方向的秩即各支秩，故在一般方向满，纤维的余下秩与从纤维出来的箭秩由一般像的长正合列给出，消去补项后即得。故 $\eta\in\Phi$。若另有正交分量，(2) 在那些分量上三项 $C,X$ 都为零，故 $K$ 亦为零。对偶地分式单箭可作余纤维，用左乘版本和内射性即可。

## 2　取逼近

对 $X\in\mathcal Z$ 取极小右 $\operatorname{add}\mathcal F$ 逼近 $q:C\to X$。存在性来自 $B(F,X)$ 是表上有限模，$\Phi(F,X)=0$，再用半局部完备环的投射盖。逐支分式满，因为分式化后 $\mathcal F$ 命中每支。用 (2) 得 $K$。施加 $\operatorname{Nat}(F,-)$，由逐点对偶的内射性仍为长正合列。每个移位后的 $q$ 仍为右逼近，故
\[
       0\to\mathcal A^+(F,K)\to B(F,C)\to B(F,X)\to0 .
\]
这迫使 $\Phi(F,K)=0$，由对偶及表的移位封闭，$K\in\mathcal Z$。$i$ 同时是左逼近，因 $\Phi(\Omega X,F)=0$，施加 $\operatorname{Nat}(-,F)$ 后即见。$K$ 不会含有 $\mathcal F$ 直和项，否则其投影沿 $i$ 延拓给出 $q$ 消去的一块，违反极小性。若 $X$ 不含 $\mathcal F$ 项，$i$ 也左极小，否则在 $C$ 上取被 $i$ 消去的非零裂满，其经 $q$ 分解，迫使 $X$ 含表内项。

对任意 $L\in\mathcal Z$，由 (2) 及内射性得自然同构
\[
      \mathcal C(K,L)=\Phi(\Omega X,L),\qquad
      \mathcal C(L,X)=\Phi(L,\Sigma K) .                            \tag{3}
\]
第一式因前接 $\eta$ 所得的像正好是整个 $\Phi(\Omega X,L)$，此后接到 $\Omega C$ 时该理想为零，核是所有经 $i$ 分解的箭，由左逼近正是 $[\mathcal F]$。第二式反向。在 $L\in\mathcal Z$ 上两向自然变换均降到 $\mathcal C$。$K$ 因而由 $X$ 在商中唯一确定，无须给每个逼近方块选择相容的锥。

## 3　可表性给出自等价

对 $\Sigma X$ 而非 $X$ 使用第 2 节，取第一式中的代表记为 $TX$，即 $\mathcal C(TX,L)=\Phi(X,L)$。Yoneda 给函子性。第二式给反向表示函子 $T'$，对任意 $Y$ 可先作左逼近从而有 $\mathcal C(L,T'Y)=\Phi(L,Y)$。两式在同一段 (2) 上同时成立，故 $T'T$ 与 $TT'$ 在对象上都保持同构类。更精确地，$\eta:X\to TX$ 既给出从 $\mathcal C(TX,-)$ 到 $\Phi(X,-)$ 的同构，又给出从 $\mathcal C(-,X)$ 到 $\Phi(-,TX)$ 的同构。后一断言在 (3) 的第二式上整体施加 $\Omega$ 得到。因此伴随的单位是同构，满性由左逼近给出。得到 (1) 及其与自等价 $\Sigma,\tau$ 的相容性，后者直接由双函子的相容性和表示唯一性得出。

$\eta_X$ 的类是自然变换 $1\to T$，前后复合满到 $\Phi$ 在 $\mathcal C$ 中的像。再用第 276 稿有限可表配对
\[
 \mathcal C(X,Y)^*=\Phi(T^{-1}X,Y)^*=\Phi(Y,\mathbb S T^{-1}X)
                       =\mathcal C(Y,\mathbb S T^{-2}X)
\]
即得最后断言。全篇只用加性商及双函子，未声称 $\mathcal C$ 带三角结构。
