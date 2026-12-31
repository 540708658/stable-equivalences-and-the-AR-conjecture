# 不要求另一端代数实现的相对 Cartan 半正定性

2026 年 12 月 27 日。本文给出一个独立的极值论证。用途是把[第 20 稿](20-heisenberg.md)的签名证明用于有限覆盖。即使底层给定实际稳定等价，在覆盖上也只有一族稳定对象。这里不假设该族是某个新代数的单模像。

## 1. 定理与假设

设 $A$ 是代数闭域 $k$ 上的有限维基本 tame **对称**代数，无半单直因子。下文只用在普通代数上 tame 的一参数定义。取有限维右模。记 $\mathcal T=\underline{\operatorname{mod}}\,A$，$h(M,N)=\dim_k\mathcal T(M,N)$，$p_A(M,N)$ 为普通 Hom 中经投射分解的子空间维数。$A$ 对称，故
\[
           p_A(M,N)=p_A(N,M),\qquad D_k\mathcal T(M,N)\cong\mathcal T(N,\Omega M).
\]
前式由[第 18 稿 (3)](18-signature.md)的投射盖对偶，后式为稳定 Serre 对偶。$\Sigma=\Omega^{-1}$。除非另说，稳定对象用无投射项代表。

给定一族 $X_1,\ldots,X_m$，要求

* $h(X_i,X_j)=\delta_{ij}$。
* 每个非零稳定对象 $Z$ 都能经过有限列三角 $X_i\to Z\to Z'\to\Sigma X_i$ 到达零，每一步第一箭非零。标号可变。

记 $d_A$ 为普通组成列，$P_a$ 为不可分解投射，$C_A$ 的列为 $d_A P_a$。设
\[
 D=(d_A X_i)_i,\qquad U=(p_A(X_i,X_j))_{ij},\qquad
 \mathcal B=\begin{pmatrix}C_A&D\\D^{\mathsf T}&U\end{pmatrix}.
\]
**定理。** $\mathcal B$ 为对称幺模整矩阵，其逆的右下角是一个半负定矩阵 $-C_X$。该 $C_X$ 的第 $i$ 列为 $e_i+d_X(\Omega X_i)$，其中 $d_X$ 统计第二条中各标号的次数。这些次数与所选列无关。特别当 $X$ 是实际加性稳定等价的单模原像时，$C_X$ 就是对端 Cartan 矩阵。

最后一句可按[第 18 稿 (4)](18-signature.md)或逐步用普通单底商验证。定理的证明不使用该实现。

## 2. 相对长度、投射分解秩和两端检测

设 $\Phi(M)=\binom{d_A M}{(p_A(X_i,M))_i}$，可取任意普通模 $M$。$\mathcal B$ 的列正是 $\Phi(P_a),\Phi(X_i)$。对任一短列 $0\to L\xrightarrow f M\to N\to0$ 有
\[
 p_A(Y,M)-p_A(Y,L)-p_A(Y,N)=\dim\ker\mathcal T(Y,f).
\]
这是经投射分解箭沿满射提升的核公式。将假设第二条中各三角由普通短列实现，首箭的稳定 Hom 核在每个 $X_j$ 上为零，故 $\Phi(Z)$ 为 $\Phi(X_i),\Phi(P_a)$ 的整组合。取普通单模，得到前一组标准列。对 $0\to X_i\to I(X_i)\to\Sigma X_i\to0$，中项减两端的 $\Phi$ 为后一组的第 $i$ 个标准列。故 $\mathcal B$ 幺模。

定义 $d(M)=d_X(M)$ 为 $\mathcal B^{-1}\Phi(M)$ 的后 $m$ 项。它在投射上为零，在 $X_i$ 上为 $e_i$。按上述抽层计算，它确为任一指定列的标号重数，特别是非负的，$d(M)=0$ 当且仅当 $M$ 稳定为零。记 $\ell(M)=\sum_i d_i(M)$。定义
\[
 p(M,N)=p_A(M,N)-\Phi(M)^{\mathsf T}\mathcal B^{-1}\Phi(N),\qquad
 t_i(M)=h(M,X_i),\quad s_i(M)=h(X_i,M).
\]
$p$ 对称，若有一项是投射或 $X_i$ 则为零。此处 $p$ 只是由整数值定义的双可加函数，不假设已经有某个普通 Hom 空间实现它。

对三角 $\Omega N\xrightarrow{\alpha}L\xrightarrow f M\to N\xrightarrow{\delta}\Sigma L$，置
\[
 k_i=\dim\ker\mathcal T(X_i,f),\qquad k_Y=\dim\ker\mathcal T(Y,f).
\]
有
\[
 \begin{aligned}
 d(L)+d(N)-d(M)&=C_X k,\\
 p(Y,L)+p(Y,N)-p(Y,M)&=d(Y)^{\mathsf T}k-k_Y,\\
 t(M)+k&=t(L)+t(N)-(\operatorname{rk}\mathcal T(\alpha,X_i))_i,\\
 s(M)+k&=s(L)+s(N)-(\operatorname{rk}\mathcal T(X_i,\delta))_i .      \tag{1}
 \end{aligned}
\]
前两式把三角写成普通短列 $0\to L\to M\oplus P(q)\to N\to0$，代入
$\Phi(L)+\Phi(N)-\Phi(M)=\mathcal B(q,0)^{\mathsf T}-(0,k)^{\mathsf T}$，其中 $(q,0)^{\mathsf T}$ 记为拼接列。后两式来自两侧稳定 Hom 长正合列，顶式用 Serre 对偶辨认 $\operatorname{rk}\mathcal T(\delta,X_i)=k_i$。

称 $f$ 为相对单射，若每一 $\mathcal T(X_i,f)$ 单。称 $g$ 为相对满射，若每一 $\mathcal T(g,X_i)$ 单。由 (1) 的核计算，一条三角中前箭相对单当且仅当后箭相对满，统称这条三角相对正合。相对单射和相对满射各自对复合封闭。相对正合时 $d$ 可加而 $p(Y,M)=p(Y,L)+p(Y,N)+k_Y$。沿第二条假设的列归纳便得
\[
                             p(Y,M)\ge0 .
\]
对 $M=0,L=Z,N=\Sigma Z$ 和其移位用 (1) 得
\[
 \begin{array}{ll}
 d(\Sigma Z)=C_Xs(Z)-d(Z),&
 p(Y,\Sigma Z)=d(Y)^{\mathsf T}s(Z)-p(Y,Z)-h(Y,Z),\\
 d(\Omega Z)=C_Xt(Z)-d(Z),&
 p(Y,\Omega Z)=d(Y)^{\mathsf T}t(Z)-p(Y,Z)-h(Z,Y).
 \end{array}                                                         \tag{2}
\]
特别 $C_X$ 是非负矩阵。由此对所有稳定箭的锥，(1) 的第一式也给逐项次可加性。

两种检测均成立。若 $h(M,X_i)=0$ 对全部 $i$ 成立，由第二条假设和长正合列，$h(M,Z)=0$ 对全部 $Z$ 成立，故 $M=0$。另一向同理。每支稳定非零箭 $X_i\to M$ 都相对单，每支 $M\to X_i$ 都相对满。反复取锥也就可以任意指定一端的非零单箭。

## 3. 三个有限性事实

**线性长度界。** 存在常数 $c$，使任一约化模 $M$ 满足
\[
      \dim_k M\le c\,\ell(M),\qquad
      \ell(M)\le c\dim_k M,\qquad
      \dim_k M\le c\sum_i t_i(M).
\]
第一式由相对抽层时中项可多出投射项。第二式由普通组成列及 (1) 的逐项次可加性。最后一式把各普通单模 $S_a$ 沿 $X$ 抽层，得 $h(M,S_a)\le\sum_i d_i(S_a)t_i(M)$，普通顶在约化模上由 $h(M,S_a)$ 给出，再用投射盖。对底同理。

**相对分层数的一致上界。** 对 $M$ 取由各 $\mathcal T(M,X_i)$ 的基给出的 $M\to X^{t(M)}$，这里 $X^v=\bigoplus_i X_i^{v_i}$。这是相对满射，补成 $M'\to M\to X^{t(M)}$。首箭在所有 $\mathcal T(-,X_i)$ 上的作用都为零。如此反复，得到以半单 $X$ 族为每层商的相对正合列，层数有与 $M$ 无关的常数界。

证明这一致性。设 $\mathcal I$ 是在全部 $\mathcal T(-,X_i)$ 上作用为零的理想。若 $\mathcal I^a$ 的一切箭接到 $L$ 后为零、$\mathcal I^b$ 的一切箭接到 $N$ 后为零，则对任一三角 $L\to M\to N\to$，$\mathcal I^{a+b}$ 的箭接到 $M$ 后为零。具体地，给定到 $M$ 的箭，先前接 $b$ 支理想箭便经 $L$ 分解，再前接 $a$ 支即为零。故对普通单模可取 $\max_a\ell(S_a)$，再用普通根基列可取统一幂次 $l_0=\operatorname{LL}(A)\max_a\ell(S_a)$。以恒等为末箭得到 $\mathcal I^{l_0}=0$。连续 $l_0$ 支 $M'\to M$ 的复合既相对单又为零，故源必为零。

**相对像。** 任一稳定箭 $a:K\to U$ 可写成相对满射 $K\to W$ 接相对单射 $W\to U$。若 $a$ 不是相对单射，挑一个被它杀掉的非零 $X_i\to K$，用相对正合三角将 $a$ 沿 $K\to K'$ 分解。$\ell(K')=\ell(K)-1$，于是递推终止。不要求像对象唯一。

## 4. 固定顶底预算，取两个连续极值

取支撑不交的非负整数列 $u,v$。考虑所有正整数 $a$ 和所有满足
\[
                 t(Z)\le a u,\qquad s(Z)\le a v                    \tag{3}
\]
的约化模 $Z$。称之为可行。由 §3，$\dim Z,\ell(Z)$ 均为 $O(a)$。设
\[
 r=\sup\ell(Z)/a,\qquad
 b=\lim_{\epsilon\downarrow0}\inf\left\{
 \frac{\dim\operatorname{End}_A Z}{a^2}:\ Z\text{ 可行},\
                              \ell(Z)/a> r-\epsilon\right\}.
\]
非空性及界保证极值定义良好。取可行序列，使 $a\to\infty$，长度比趋于 $r$，普通端环维数比趋于 $b$。把任一项重复直和并同比放大 $a$ 不改变两比，故总能使 $a\to\infty$。以下 $o$ 记号只沿这条序列。

**稳定误差。** 有
\[
                          h(\Omega Z,Z)=o(a^2).                      \tag{4}
\]
任一普通自扩张 $0\to Z\to E\to Z\to0$ 的约化中项 $E_0$ 对 $2a$ 可行。由 (1) 有 $t(E_0)+k\le 2au$ 和 $s(E_0)+k\le2av$。支撑不交迫使 $k=0$，所以 $\ell(E_0)=2\ell(Z)$。由 $b$ 的定义，一致地
\[
                  \dim\operatorname{End}_A E\ge(4b-o(1))a^2.
\]
这里只用了 $\operatorname{End}_A E_0$ 是端环中的一个角。无需规定普通投射项是否出现。

现给出所用的普通参数维数估计。写 $D_0=\dim_k Z,e=\dim\operatorname{End}_A Z$。在固定两份 $Z$ 上，所有具有给定对角的上三角模结构组成线性余循环空间，维数为
\[
            \dim\operatorname{Ext}^1_A(Z,Z)+D_0^2-e .
\]
这来自改变向量空间截面的 $D_0^2$ 个参数，其核为普通端环。$2D_0$ 维中项同构类可由有限个维数至多 $2D_0$ 的代数族覆盖，因 tame 定义给每个不可分解项至多一个参数，再取有限多种直和。对固定中项 $E$，把一份 $Z$ 嵌入 $E$ 的选择维数至多 $\dim\operatorname{Hom}_A(Z,E)\le 2e$。将商与第二份 $Z$ 标定需 $e$ 维，提升一个线性截面需 $D_0^2$ 维。这些选择给到上述余循环空间，非空纤维含 $\operatorname{Aut}_A E$ 的自由轨道。所有条件可写为矩阵相等及满秩条件，按族和端环维数分层用纤维维数定理即得
\[
  \dim\operatorname{Ext}^1_A(Z,Z)
        \le 2D_0+4e-\min_E\dim\operatorname{End}_A E .
\]
代入两个极值即得 (4)。这一估计保留了普通参数空间的全部边界项，不需要假定一般点光滑。

## 5. 经投射分解的主误差

置 $K=\Omega Z,L=\Sigma Z$。证明
\[
                                  p(K,L)=o(a^2).                     \tag{5}
\]
按 §3 给 $L$ 取不超过 $l_0$ 层的相对列。每层是相对正合三角 $U\to U'\to X^w\to$，各 $U,U'$ 相对单入 $L$。由 (1) 得
\[
 p(K,L)=\sum_{\rm 层}
         \dim\ker\big(\mathcal T(K,U)\to\mathcal T(K,U')\big).         \tag{6}
\]
若 (5) 不成立，可取子列使一层的核维数至少 $\epsilon a^2$，$\epsilon>0$ 固定。

**提取长像。** 这个核中有一支箭，其每种相对像 $W$ 都满足 $\ell(W)\ge c_0 a$，$c_0>0$ 与 $a$ 无关。事实上 $\dim K,\dim U=O(a)$，由投射盖长度界和 §3 得到。若某箭经 $\ell(W)<c_0a$ 的模分解，则 $W$ 可取普通维数至多 $c c_0 a$ 的约化代表。对每个维数，tame 给出有限多族，每族参数维数至多该维数。两支普通模箭的总选择维数至多 $(\dim K+\dim U)\dim W$。复合再投至稳定商所得的可构造集，维数至多 $C c_0 a^2$，其中常数与 $a$ 无关。取 $c_0$ 足够小，这些有限个像不能覆盖上述核。

因此有相对满射 $\alpha:K\to W$、相对单射 $\beta:W\to L$，$\ell(W)\ge c_0 a$ 且 $\beta\alpha=0$。这里 $\beta$ 是相对像到 $U$ 的箭接入 $L$，复合为零因为核中的箭接到 $U'$ 就为零。

**将长像放在两份 $Z$ 之间。** 用 $\beta$ 补成三角
\[
                      Z\longrightarrow F\stackrel{q}{\longrightarrow}
                       W\xrightarrow{\beta}\Sigma Z .
\]
由 $\alpha$ 相对满且 $\beta\alpha=0$ 有 $\mathcal T(\beta,X_i)=0$，故该三角相对正合。由 $\beta$ 相对单和 (1)，
\[
       d(F)=d(Z)+d(W),\quad s(F)=s(Z),\quad t(F)\le t(Z)+t(W).
\]
将 $\alpha$ 提升为 $\gamma:\Omega Z\to F$，满足 $q\gamma=\alpha$。再取三角 $\Omega Z\xrightarrow{\gamma}F\to M\to Z$。由于 $\operatorname{rk}\mathcal T(\gamma,X_i)\ge t_i(W)$，(1) 给出
\[
               t(M)+k\le2t(Z),\qquad s(M)+k\le2s(Z).
\]
再次用支撑不交得 $k=0$。现 $M$ 对 $2a$ 可行且 $\ell(M)=2\ell(Z)+\ell(W)$，与 $r$ 为上确界矛盾。故 (5) 成立。

## 6. 未用尽的顶底坐标

令 $u'=au-t(Z),v'=av-s(Z)$。还需
\[
                 {u'}^{\mathsf T}d(L)=o(a^2),\quad
                 {v'}^{\mathsf T}d(K)=o(a^2),\quad
                 {u'}^{\mathsf T}C_Xv'=o(a^2).                       \tag{7}
\]
以下说明所有三项，不能因顶底预算未用尽就直接删去它们。

若 $d_i(L)>0$，在所有相对单入 $L$ 且第 $i$ 个重数为正的对象中取长度最小的 $W$。取任一非零 $W\to X_j$。其相对核是相对单入 $W$ 的三角前项，少一个 $e_j$。由最小性知 $j=i$ 且 $d_i(W)=1$。再由 $W\to X^{t(W)}$ 的相对满性得 $t(W)=e_i$。对 $L/W$ 反复此过程，符号 $L/W$ 只表示所选三角的第三项。由八面体公理取回连续相对商的核，得到对任意 $l\le d_i(L)$，有 $W_l$ 相对单入 $L$，其 $\ell(W_l)\ge l$ 且 $t(W_l)\le l e_i$。具体地，两个连续相对满射复合仍为相对满射，它们的三角核形成以原两核为两端的三角。三核的 $d$ 由相减可见相加，长度可加，顶重数由 (1) 次可加。

若 $u_i'$ 和 $d_i(L)$ 在子列上都至少为 $\epsilon a$，取 $l=\lfloor\epsilon a\rfloor$，用 $W_l\to L=\Sigma Z$ 补成 §5 中第一条三角。由 (1) 直接得 $t(F)+k\le t(Z)+l e_i\le au$，$s(F)+k\le s(Z)\le av$，故 $k=0$。这在原预算下增加至少 $l$ 的长度，矛盾。各坐标均为 $O(a)$，故第一式成立。

对偶地，若 $v_i'$ 和 $d_i(K)$ 都至少为 $\epsilon a$，在 $K$ 的相对商中对偶抽取一个长度至少 $l$、底至多 $l e_i$ 的 $W_l$。以相对满射 $\Omega Z\to W_l$ 补三角，得 $t(F)+k\le t(Z)$ 和 $s(F)+k\le s(Z)+l e_i$，同样矛盾。对偶抽取可在相反三角范畴作上述归纳，或先取含 $i$ 的最短相对商，再对相对核递推。故第二式成立。

最后若 $(C_X)_{ij}>0$ 且 $u'_i,v'_j$ 均至少为 $\epsilon a$，则 $i\ne j$。由 (2)，$d_i(\Omega X_j)>0$，且 $s(\Omega X_j)=e_j$。取上述最短相对子对象便有一个顶为 $e_i$、底为 $e_j$ 的非零对象。给 $Z$ 直和添上 $l$ 份，又得矛盾。这说明第三式成立。

## 7. 结算

仅为简写，引入形式符号 $P_X(w)$，约定
\[
 p(P_X(w),M)=p(M,P_X(w))=w^{\mathsf T}d(M),\qquad
 p(P_X(w),P_X(z))=w^{\mathsf T}C_X z .
\]
没有主张 $P_X(w)$ 是实际模。置 $K'=K\oplus P_X(u'),L'=L\oplus P_X(v')$。由 (2) 逐次展开，
\[
 \begin{aligned}
 p(K',K')&=a^2u^{\mathsf T}C_Xu-2a u^{\mathsf T}d(Z)+p(Z,Z),\\
 p(L',L')&=a^2v^{\mathsf T}C_Xv-2a v^{\mathsf T}d(Z)+p(Z,Z),\\
 p(K',L')&=a^2u^{\mathsf T}C_Xv-a(u+v)^{\mathsf T}d(Z)
                    +p(Z,Z)+h(Z,Z)-h(\Omega Z,Z).
 \end{aligned}
\]
第三式的稳定误差来自 $p(\Omega Z,\Sigma Z)$。前两式中 $h(\Omega Z,\Omega Z)=h(Z,\Omega Z)=h(Z,Z)$ 等式使误差抵消。故
\[
 a^2(u-v)^{\mathsf T}C_X(u-v)
 =p(K',K')+p(L',L')-2p(K',L')+2h(Z,Z)-2h(\Omega Z,Z).
\]
前两项及 $h(Z,Z)$ 非负。负项由 (4)、(5)、(7) 为 $o(a^2)$。除以 $a^2$ 得 $(u-v)^{\mathsf T}C_X(u-v)\ge0$。任意整数向量都能拆成支撑不交的正负部分，按有理稠密性即得半正定。

**范围。** 本文用的是对称端上稳定对象族的抽层条件。没有把相对投射符号实现为真实代数的投射，也没有从半正定性单独推断 $m=n$。关键增益在于可把该正性应用于新覆盖上的提升族。
