# 一般自入射端的相对正性

2026 年 12 月 27 日。把[第 21 稿](21-relative-positivity.md)的极值论证推广到非对称端。关键是区分投射的顶坐标和内射的底坐标。本文不要求 Nakayama 函子在对象上有限阶，只要求指定的有限族由它置换。

## 1. 结论

$A$ 是基本有限维 tame 自入射代数，底域代数闭，使用右模，已删半单块。设 $X_1,\dots,X_m$ 是一族约化模，满足以下条件。

* 稳定 Hom 维数 $h(X_i,X_j)=\delta_{ij}$。
* 每一非零稳定对象 $Z$ 都可经有限次三角 $X_i\to Z\to Z'\to\Sigma X_i$ 到达零，每一步首箭非零。
* $\nu X_i\simeq X_{\pi i}$，$\pi$ 为一个置换。

取普通单模及 $X$ 上的 Nakayama 置换矩阵分别为 $P_A,P$，记 $\Pi=\operatorname{diag}(P_A,P)$。矩阵 $C_A$ 用投射组成列，$D=(d_A X_i)_i$。令 $Z_*=(P_a,X_i)$ 为按此顺序拼接的族。用 $p_A$ 数经投射分解的箭，定义
\[
  M=(p_A((Z_*)_a,(Z_*)_b))_{a,b}
    =\begin{pmatrix}C_A&D\\D^{\mathsf T}P_A^{-1}&U\end{pmatrix},
 \quad U_{ij}=p_A(X_i,X_j),\qquad
 \Phi(Z)=(p_A((Z_*)_a,Z))_a .
\]
则 $M$ 幺模。定义 $-C^{\mathsf T}$ 为 $M^{-1}$ 的右下块，则
\[
         C^{\mathsf T}=CP=PC,\qquad
         w^{\mathsf T}Cw\ge0\quad(Pw=w,\ w\in\mathbb R^m).
                                                               \tag{1}
\]
还得到 $C$ 非负，$Ce_i=e_i+d_X(\Omega X_i)$，其中 $d_X$ 计数上述抽层中的各标号。普通单模族满足全部条件，此时 $C=C_A$。只要有第 21 稿 §§4–5 使用的模同构类参数维数线性界就足够，整个证明不需要 $X$ 族的另一端实现。

## 2. 核公式和置换

由[投射秩对偶](18-signature.md)有 $p_A(Y,Z)=p_A(Z,\nu Y)$，所以 $M^{\mathsf T}=M\Pi=\Pi M$。投射 $P_a$ 的底标号为 $\pi^{-1}a$，给出左下块的置换方向。$M$ 幺模由[第 21 稿 §2](21-relative-positivity.md)的列生成证明得到。简言之，抽层首箭对全部 $X_j$ 的稳定 Hom 核为零，故每个 $\Phi(Z)$ 都在列格中。再用普通单模和 $0\to X_i\to I(X_i)\to\Sigma X_i\to0$ 给出前后标准列。逆矩阵转置等于 $\Pi^{-1}M^{-1}$，给出 (1) 中第一式。

令 $d(Z)$ 是 $M^{-1}\Phi(Z)$ 的后 $m$ 项，$\ell(Z)=\sum_i d_i(Z)$，并令
\[
 \begin{split}
 p(Y,Z)&=p_A(Y,Z)-\Phi(Y)^{\mathsf T}\Pi^{-1}M^{-1}\Phi(Z),\\
 t_i(Z)&=h(Z,X_i),\qquad s_i(Z)=h(X_i,Z).
 \end{split}
\]
确有 $\Phi(\nu Z)=\Pi\Phi(Z)$。因此 $p(Y,Z)=p(Z,\nu Y)$，任一项是投射或 $X_i$ 时为零。相对三角的核计算如下。设
\[
   \Omega N\xrightarrow{\alpha}L\xrightarrow f M_0\to N
                    \xrightarrow{\delta}\Sigma L,\qquad
   k_i=\dim\ker\mathcal T(X_i,f),\quad k_Y=\dim\ker\mathcal T(Y,f).
\]
这里 $\mathcal T$ 为稳定范畴。把三角由短列 $0\to L\to M_0\oplus Q\to N\to0$ 实现。则 $\Phi(L)+\Phi(N)-\Phi(M_0)=\Phi(Q)-(0,k)^{\mathsf T}$，末项表示拼接列。因 $\Pi^{-1}M^{-1}=M^{-\mathsf T}$，得到
\[
 \begin{aligned}
 d(L)+d(N)-d(M_0)&=C^{\mathsf T} k,\\
 p(Y,L)+p(Y,N)-p(Y,M_0)&=d(Y)^{\mathsf T}k-k_Y,\\
 t(M_0)+P k&=t(L)+t(N)-(\operatorname{rk}\mathcal T(\alpha,X_i))_i,\\
 s(M_0)+k&=s(L)+s(N)-(\operatorname{rk}\mathcal T(X_i,\delta))_i.      \tag{2}
 \end{aligned}
\]
第三式的置换来自 $\operatorname{rk}\mathcal T(\delta,X_i)=k_{\pi^{-1} i}$，用稳定 Serre 函子 $\Omega\nu$ 对偶 $\mathcal T(X_{\pi^{-1}i},\alpha)$ 并移位即可。

如前，$k=0$ 等价于第一箭为相对单射，也等价于第二箭为相对满射。抽层时 $d$ 逐项相加，故是非负的标号重数，$p$ 沿抽层按第二式非负。特别地有
\[
 \begin{array}{ll}
 d(\Sigma Z)=C^{\mathsf T}s(Z)-d(Z),&
 p(Y,\Sigma Z)=d(Y)^{\mathsf T}s(Z)-p(Y,Z)-h(Y,Z),\\
 d(\Omega Z)=Ct(Z)-d(Z),&
 p(Y,\Omega Z)=d(Y)^{\mathsf T}P^{-1}t(Z)-p(Y,Z)-h(Z,\nu Y).
 \end{array}                                                         \tag{3}
\]
因为 $s(\Omega Z)=P^{-1}t(Z)$。这也给出 $C$ 的逐列描述和非负性。由 (2)，$d$ 在一般三角上次可加。两种检测、相对像和有界分层证明因而全部成立。具体地，$t$、$s$ 的任一总和都控制普通长度，普通长度和 $\ell$ 互相线性控制。在全部 $\mathcal T(-,X_i)$ 上为零的箭构成的理想由普通根基列和各 $S_a$ 的抽层列得到统一幂零指数。用 $Z\to X^{t(Z)}$ 逐层取相对核即得有界分层。任一箭若不相对单就先除去其杀死的一个相对单底，有限步分成相对满接相对单。

## 3. 极值步骤的逐项核对

令 $u,v$ 为非负、支撑不交的 **$P$ 固定**整数列，取 $t(Z)\le au,\ s(Z)\le av$ 的约化模。先令 $\ell(Z)/a$ 趋于上确界，再使 $\dim\operatorname{End}_A Z/a^2$ 趋于近极值中的下确界，$a\to\infty$。采用[第 21 稿 §§4–6](21-relative-positivity.md)的同一序列定义。置
\[
 K=\Omega Z,\quad L=\Sigma Z,\quad u'=au-t(Z),\quad v'=av-s(Z).
\]
有
\[
 \begin{gathered}
 h(\Omega Z,Z)=o(a^2),\qquad p(K,L)=o(a^2),\\
 {u'}^{\mathsf T}d(L),\quad {v'}^{\mathsf T}d(K),\quad
                {u'}^{\mathsf T}C^{\mathsf T}v'=o(a^2)
                \quad\text{（三项各自成立）}.                       \tag{4}
 \end{gathered}
\]
以下列出所有用到对称性的改动。极值对象 $Z$ 和未用尽坐标 $u',v'$ **无须**被 $P$ 或 $\nu$ 固定。

1. 凡 (2) 给出 $t(M_0)+Pk\le bu,\ s(M_0)+k\le bv$，则 $k=0$，因为 $P^{-1}u=u$ 且支撑不交。普通自扩张的约化中项满足它，取 $b=2a$。相对长度恰翻倍。第 21 稿 §4 的参数估计
\[
 h(\Omega Z,Z)\le 2\dim Z+4\dim\operatorname{End}_A Z-
           \min_{0\to Z\to E\to Z\to0}\dim\operatorname{End}_A E
\]
不含对称性，故第一项成立。

2. 若 $p(K,L)$ 有二次规模，有界分层和 (2) 在某层给出二次规模的稳定核。按第 21 稿 §5 对经小维数模分解的箭计参数，提取相对满射 $\alpha:K\to W$、相对单射 $\beta:W\to L$，$\ell(W)\ge c a$ 且 $\beta\alpha=0$。先取 $Z\to F\to W\xrightarrow{\beta}\Sigma Z$。因 $\mathcal T(\beta,X_i)=0$，它是相对正合的，且 $s(F)=s(Z)$。提升 $\alpha$ 为 $\gamma:K\to F$。由 $\operatorname{rk}\mathcal T(\gamma,X_i)\ge t_i(W)$，三角 $K\to F\to M_0\to Z$ 满足第一步的两条界，故 $k=0$，长度增加到 $2\ell(Z)+\ell(W)$，与上确界矛盾。

3. 若 $u'_i,d_i(L)$ 同时有线性规模，最短相对子对象抽取和八面体合并给出相对单入 $L$ 的 $W$，长度至少 $l$，$t(W)\le le_i$，其中 $l$ 可取线性规模且 $l\le u'_i$。在 $Z\to F\to W\to L$ 中用 (2) 得 $t(F)+Pk\le au,\ s(F)+k\le av$，增加长度，矛盾。取 $K$ 的相对商对偶处理 $v'_j,d_j(K)$。

4. 若 $(C^{\mathsf T})_{ij}>0$ 且 $u'_i,v'_j$ 同时有线性规模，则 $i\ne\pi j$，因 $u,v$ 的支撑不交且 $P$ 固定。此时 $s(\Omega X_{\pi j})=e_j$，$d_i(\Omega X_{\pi j})=(C^{\mathsf T})_{ij}>0$。取其中最短的第 $i$ 重数为正的相对子对象，顶为 $e_i$、底为 $e_j$。直和添加线性多份，再次矛盾。

## 4. 顶与底分别补足

对形式投射 $P_X(w)$，按顶编号，约定
\[
 \begin{aligned}
 p(P_X(w),N)&=w^{\mathsf T}d(N),&
 p(N,P_X(w))&=d(N)^{\mathsf T}P^{-1}w,\\
 p(P_X(w),P_X(z))&=w^{\mathsf T}Cz.
 \end{aligned}
\]
形式内射 $I_X(v)=P_X(Pv)$ 按底编号。设 $K'=K\oplus P_X(u')$，$L'=L\oplus I_X(v')$。由 (4)，$p(K',L')=o(a^2)$。记 $d_Z=d(Z)$。先在不加补项时由 (3) 逐次算得
\[
 \begin{aligned}
 p(K,K)&=t^{\mathsf T}Ct-d_Z^{\mathsf T}(I+P^{-1})t+p(Z,Z),\\
 p(L,L)&=s^{\mathsf T}Cs-d_Z^{\mathsf T}(I+P)s+p(Z,Z),\\
 p(K,L)&=t^{\mathsf T}C^{\mathsf T}s-d_Z^{\mathsf T}s-d_Z^{\mathsf T}t
                         +p(Z,Z)+h(Z,Z)-h(K,Z).
 \end{aligned}                                                        \tag{5}
\]
其中 $t=t(Z),s=s(Z)$。为核对消去，$p(K,Z)=p(Z,\Omega\nu Z)=d_Z^{\mathsf T}t-p(Z,Z)-h(Z,Z)$，$h(Z,\nu K)=h(Z,Z)$。另一边 $p(L,Z)=p(Z,\Sigma\nu Z)=d_Z^{\mathsf T}Ps-p(Z,Z)-h(Z,\nu Z)$，$h(L,Z)=h(Z,\nu Z)$。因此两个自配对的稳定项都确实消去。

补足后 (5) 的 $t,s$ 分别替换为 $au,av$，此点用 $C^{\mathsf T}=CP$ 直接展开。现在 $u,v$ 固定，得
\[
 a^2(u-v)^{\mathsf T}C(u-v)
   =p(K',K')+p(L',L')-2p(K',L')+2h(Z,Z)-2h(K,Z).
\]
负项均为 $o(a^2)$，其余项非负。除以 $a^2$ 即得 (1)，因为固定的整数向量可拆成上述正负部分，固定有理向量在固定实空间稠密。

这里没有用 $\nu^r Z=Z$，也没有将一个极值对象与其各个 Nakayama 平移相加。混合轨长只作用在标号预算上。
