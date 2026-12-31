# 单位秩对象投向遗传商，非投射投影必为砖

2026 年 12 月 29 日。使用[第 324 稿](324-two-traces.md)。下文不要求普通单模的秩是一或二，不要求增长率严格正。所称单位指实际可见对象 $Y$ 的一般秩在某个方向是一，其余方向全为零。可见对象若为单位，必不可分解。

## 1　投影的两种情况

设
\[
       \Phi(M_Y,M_{S_*})=0,\qquad \Phi(M_{S_*},M_{\tau Y})=0
                                                                  \tag{1}
\]
在可见普通单模和 $S_*$ 上成立。等价地第二式可用 $\Phi(M_{\Omega Y},M_{S_*})=0$。记
\[
                 P=pY,\qquad N=i(\tau Y).
\]
由第 324 稿 (2)(3)，对全部 $\Gamma$ 模 $V$ 有
\[
     D(Y,V)=\operatorname{Hom}_\Gamma(P,V),\qquad
     D(V,\tau Y)=\operatorname{Hom}_\Gamma(V,N).
\]
**命题。** 若 $P\ne0$，则
\[
           D(V,\tau Y)\xrightarrow[\tau a]{\ \sim\ }D(V,\tau P),
           \qquad
           \epsilon(Y,V)=\langle P,V\rangle_\Gamma ,               \tag{2}
\]
其中 $a:Y\to P$ 为代表恒等的普通满射。特别 $N=\tau_\Gamma P$，约定投射部分平移为零。若 $P=0$，则 $N$ 为内射且 $\epsilon(Y,V)=-\dim\operatorname{Hom}_\Gamma(V,N)$。

证明。由于 $Y$ 是单位，$a$ 在唯一的一般一维空间单。任一一般非零的 $V\to\tau Y$ 后合 $\tau a$ 仍一般非零。这给 (2) 的单性。对偶箭
\[
 J(P,\Sigma V)\longrightarrow J(Y,\Sigma V)
\]
也单。事实上取 $\Gamma$ 模短列 $0\to V\to E\to P\to0$ 的连接箭 $\eta$，若 $\eta a=0$ 则 $a$ 在稳定范畴经 $E$ 提升。取 $\bar H=H/J$ 的像，按 $P$ 的表示性得到 $P\to E$ 的普通截面，因 $\bar H$ 在 $\Gamma$ 模间就是普通 Hom。故 $\eta=0$。于是第一箭也满，且同构自然。由遗传性，普通 AR 对偶到 $\tau_\Gamma P$ 的商没有经内射的额外项，也可直接取长度一投射分解并对偶表示 $\operatorname{Ext}^1_\Gamma(P,-)$。这给出 $N$。若 $P=0$，第 324 稿 (4) 使 $J(Y,\Sigma-)$ 正合，故 $N$ 内射。

## 2　两边都不为零时的限制

若 $P,N\ne0$，则 $P,N$ 都是砖。$P$ 的每个真子模投射，$N$ 的每个真商内射。

证明。对任意非零 $c:P\to V$，$ca$ 在一般方向非零。故
\[
        D(Z,\tau P)\xrightarrow{\tau c}D(Z,\tau V)
\]
对每个 $\Gamma$ 模 $Z$ 单，先由 (2) 退到 $\tau Y$ 即可。若 $V=P$，这说明任何非零自箭在一个固定的非零有限维空间上单，取 $Z=N$。其全部幂均不为零。故 $\operatorname{End}P$ 无非零幂零元，且不可能有非平凡幂等元，因为它们在同一个非零空间上须同时单。由代数闭性 $\operatorname{End}P=k$。取 $c$ 为到 $P/L$ 的非零商映射，则 $\operatorname{Ext}^1_\Gamma(P/L,Z)\to\operatorname{Ext}^1_\Gamma(P,Z)$ 满，由遗传性得 $\operatorname{Ext}^1_\Gamma(L,Z)=0$ 对所有 $Z$ 成立。$N$ 的断言用相反方向和 $N\to\tau Y$ 作同一证明。也可用对偶表示 $P=\tau_\Gamma^{-1}N$，证明方式为将第 1 节中 $a$ 换为 $N\to\tau Y$，并将源靶互换。

## 3　一整行的零判据

假定 $\Phi$ 的两次消失对全部普通单模成立，包括正交部分。允许选管内有单模时先不使用下面最后一条等价。第 1 节和遗传 Euler 阵可逆给出
\[
      \epsilon(Y,S_*)=0\text{ 逐列}\quad\Longleftrightarrow\quad
                             P=N=0 .                                \tag{3}
\]
若普通单模均不在 $\mathcal U$ 中，则在 (1) 的全单模版本下，还有
\[
           \boxed{\quad P=N=0
                     \quad\Longleftrightarrow\quad
                    \Omega Y\text{ 为普通单模}.\quad}              \tag{4}
\]
确实 $pY=0$ 时 $H(Y,S)$ 只余 $J$ 项，普通顶非零给某件可见单模 $S$ 和一般非零的 $S\to\mathbb S Y=\nu\Omega Y$。$i(\tau Y)=0$ 时 $H(\Omega Y,S')$ 只余 $D$ 项，得一般非零的 $\nu\Omega Y\to\nu S'$。合成一般非零，故 $\nu\Omega Y$ 有普通单模直和项，到同构就是该单模。反之若 $\Omega Y$ 为单模，则 $D(Y,S)=D(S,\tau Y)=0$，由把单模间的恒等或零取 Serre 对偶及第 276 稿的两层消失。这里 $S_*$ 在 (3) 仍只取可见的列，不将正交单模的零行当成额外约束。

(2) 还给一条无需选择度原点的判别。在 $\Gamma$ 全部普通内射 $I_j$ 上的 $\epsilon(Y,I_j)$ 若有正值，则必等于 $[P:S_j]$ 逐项成立，且 $P\ne0$。若没有任何正值，则 $P=0$。对偶版用普通投射。此结果替代第 315 稿中依赖所有单模低秩的一部分，但未证明每个标号都能由单位对象覆盖。

