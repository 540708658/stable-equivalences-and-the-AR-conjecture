# 周期测试已足够排除全局单函子　不假定可见限制的平移轨有限

2026 年 12 月 28 日。用第 262 稿符号，$D=\tau^{-1}$，$\mathbb S=\Sigma\tau$。以下给出第 241、243 稿的加强。特别，当可见对象非周期时，无须第 182 稿对逐对象平移关系的证明。

## 1　使用的条件

$\mathcal U$ 是非空、补全、移位封闭、内部余项为零的选管，$\mathcal W\ne0$。另要求

1. $\mathcal W$ 内各对象均各自平移周期。
2. 对任一管 $C\subset\mathcal W$，若 $b_C$ 在 $C,\Sigma C$ 的口上全为零，则存在 $Z_0\in\mathcal W$，无 $C,\Sigma C$ 项且 $b_C(Z_0)>0$。

第 255 稿取所有 (B) 管时满足两条。第二条因为不在 (B) 内的管有周期见证，选管与它正交。第 256 稿在全周期端取极大选管时也满足，见该稿 §2。

**定理。** 上述条件下，第 253 稿的障碍必在某张有限表出现。

反设全部有限表无障碍，则第 262 稿给每件不可分解限制项 $P$ 的全局单函子实现。取 $S$ 为普通可见单模各一份之和。它命中全部方向，因为每个 $b_i$ 非零且对组成列次可加，在 $\mathcal U,\mathcal W$ 皆取零。由第 232 稿，$M_S\ne0$。此外
\[
                     F(M_S,M_S)=0,\qquad \nu M_S\simeq M_S.        \tag{1}
\]
第一式因有限可表分解来自经 $\mathcal W$ 分解的实际箭，$S$ 各项稳定正交且恒等不经 $\mathcal W$ 分解。取 $P\mid M_S$ 不可分解。$\nu$ 轨有限，$\tau$ 轨此时未知。

## 2　实现三角与点值的两个误差

记实现为
\[
      \Omega Y\longrightarrow R\xrightarrow a X
              \xrightarrow g Y\longrightarrow\Sigma R .
\]
在 $\mathcal A$ 中作直和识别，得
\[
            M_g=1_{D_0}\oplus u:
         D_0\oplus P\longrightarrow D_0\oplus DP .                  \tag{2}
\]
模去 $F$ 后由第 262 稿得到这两个端点。单位块提升再次消元即得自然变换的形式。对于任意限制项 $L$，第 240 稿 (2)(5) 给
\[
\begin{split}
 \dim L(R)=m_P(L)&+
    \dim\operatorname{coker}\{F(DP,L)\to F(P,L)\}\\
    &+\dim\ker\{F(\Omega DP,L)\to F(\Omega P,L)\},\\
 F(K,L)^*&\simeq F(L,\mathbb S K).                                 \tag{3}
\end{split}
\]
前两行是限制长正合列施 $\operatorname{Nat}(-,L)$ 后，分别在前接 $g,\Omega g$ 处算余核和核，前接在 $B$ 单。末行对任意直和项成立。确实有限可表分解 $K\to P_T\to L$ 的两箭分别由 $K(\mathbb S^{-1}T)^*$ 和 $L(T)$ 表示。与 $L\to\mathbb S K$ 的配对只用该箭在 $T$ 的取值。因此实际 Serre 配对在任意自然变换下可换位，切出幂等角仍完美。

在 $L=P$ 时 $F(P,P)=0$，且 $F(\Omega DP,P)^*\simeq F(P,P)$。故 $P(R)$ 恰一维。$M_a$ 仅落在 (2) 的 $P$ 块且非零。因而 $R$ 不可分解。否则 $a$ 只能支撑某一项，其余项的悬移会裂入可见 $Y$。此处不需要先知道 $R$ 在管口。

同一实现可以从任意给定的可见 $V$ 及所指定的 $P\mid M_V$ 重做。取 (2) 的核 $N\subset P$，它是有限可表 $P_R$ 的像。移入指定直和项，用 $P_R\to M_V$ 及 Yoneda 取实际箭，取锥并投掉靶的 $\mathcal W$ 项。新三角仍给同一个全局单函子 $B(N,-)$，第 233 稿的延拓证明逐件适用。模 $F$ 时指定补项的投影消灭 $N$，能经新箭分解，因此可仅在新靶选取相应补项分解。提升后若有偏差在 $F$ 内，减去其实际经 $\mathcal W$ 分解的提升。新箭在 $\mathcal U$ 及全部移位上仍为同构，所以纤维仍在 $\mathcal W$。这样能连续指定同一移动块而保持其余块不变。

## 3　有限可表误差不可能在整轨及其合痕上消失

先证明存在 $j\in\mathbb Z$ 满足
\[
                  F(P,D^jP)\ne0\quad\text{或}\quad
                            F(P,\Omega D^jP)\ne0.                   \tag{4}
\]
若不然，对 $P_i=D^iP$ 的任意两次实现 $R_i,R_j$，(3) 在 $P_j,DP_j,\Omega P_j,\Omega DP_j$ 的点值只有首项。对后两件的最后一个核，用 $F(\Omega DP_i,\Omega P_j)=F(DP_i,P_j)=0$。所以
\[
 \dim P_j(R_i)=[P_i=P_j],\qquad
 h(R_i,R_j)=[P_i=P_j]+[P_i=\mathbb S^{-1}P_j].                      \tag{5}
\]
后一式用第二个实现的限制长正合列在 $R_i$ 求值，剩余两支根基箭在单函子上作用为零。若 $P_i=P_j$，则 $R_i\simeq R_j$。取 $P_j(R_i)$ 的一个非零值，补零为到第二次实现源的箭，它被该实现的 $g$ 杀掉，故提升为 $R_i\to R_j$，在该一维点值非零。反向同理，复合非幂零，故在不可分解端环中可逆。反过来用第一式。若 $P_i=\mathbb S^{-1}P_j$，对第二个三角施 $\mathbb S^{-1}$ 也给同样判定。反向用 $\mathbb S^{-1}P_j=\Omega DP_j$ 的点值。故 (5) 两项分别精确为同构和几乎消失两项。

特别 $R$ 的平移周期迫使 $P$ 的平移周期有限，二者相同。写 $C$ 为 $R$ 所在管，将 (5) 对 $R_i$ 的整轨求和。若 $R$ 准长为 $a$，第 165 稿 (2) 给
\[
      a\,b_C(R)+a(1+[\Sigma C=C])=1+[\Sigma C=C].
\]
故 $a=1$，且 $b_C$ 在 $C$ 的口上为零。由 Serre 对偶同样在 $\Sigma C$ 的口上为零。由条件 2 得到 $Z_0$。

为清楚起见，重述第 241 稿 §§3–4 的矛盾。对没有 $C,\Sigma C$ 项的对象，用 $\chi_C$ 的共同零核取商得 $d_C$，记 $\epsilon_C(L,Z)=d_C(L,Z)-d_C(Z,\tau L)$。仅在此一管的所有口同时全基评价，(5) 使口位置沿平移转动，无新 $C,\Sigma C$ 项。连续 $n$ 步消灭从前 $n$ 层来的一切箭，因此足够多步后可同时指定从固定源到评价后靶的各口矩阵。具体为第 206 稿 (3)–(5)，只需 (5) 和对偶给出的 $C,\Sigma C$ 口式。对反向范畴用管 $\Sigma C$，箭秩相同，因为 $\Sigma N_a(C)=\mathbb S N_a(C)$。用 $Z_0$ 平移整轨的充分多份作靶，在反向范畴插值，得到实际 $P'\to X$，$P'\in\mathcal W$，在 $\chi_C$ 上满。

现在从 $V_0=X$ 起连续重做 (2)。$M_{V_n}=D_0\oplus D^nP$，由 (5) 纤维为 $D^nR$。前接和后接余维相加得
\[
       \epsilon_C(V_n,X)-\epsilon_C(V_{n+1},X)=h(D^nR,X).
\]
右边每隔一个周期为正，左边求和使 $\epsilon_C(V_n,X)$ 趋向负无穷。然而
\[
       d_C(X,\tau V_n)\le h(P',\tau V_n)
             =\dim M_{V_n}(\tau^{-1}P')
\]
有界，因为 $P'$ 平移周期。矛盾，证得 (4)。这里反设 (4) 失败后才从 (5) 推出有限轨，未将有限轨用于一般对象。

## 4　把任意非零位移换成严格正位移

令 $\mathcal L_0$ 为 $P$ 的有限 $\nu$ 轨。由 (3)(4) 得某个整数 $m$ 及 $U,V\in\mathcal L_0$ 使
\[
                              F(U,D^m V)\ne0 .
\]
确实第二种情形的对偶为 $F(\Omega D^jP,\mathbb S P)\simeq F(P,\nu D^{-j}P)$。下证可以取 $m>0$，不要求 $U,V$ 有平移周期。

取非零分解 $U\xrightarrow v P_T\xrightarrow w D^m V$，再取 $b:P_R\to U$ 使 $wvb\ne0$。这里 $R,T\in\mathcal W$，$P_R,P_T$ 是可表。选 $d>0$ 使 $D^d R\simeq R,D^d T\simeq T$，固定同构。令 $\theta$ 为逆向 $D^{-d}$ 在有限维 $H(R,T)$ 上按这些同构识别后的可逆线性作用。则
\[
                     w\theta^a(vb)\ne0
                            \quad\text{对任意大的某些 }a\ge0 .
\]
因为任意尾段 $\{\theta^a(vb):a\ge a_0\}$ 的张成已包含 $vb$。将这一非零复合施加 $D^{ad}$，按迭代同构识别，得 $U\xrightarrow v P_T\to D^{m+ad}V$ 的非零复合。故正位移确实存在。只有实际的 $D=\tau^{-1}$ 在一端内部使用了 $k$ 线性。

## 5　最短位移与参数分离

取所有正位移中最小 $l$，由 (1) 位移零也消失。选实现这一位移的一对和 $\pi=\nu^a$ 使其为 $U,\pi U$，以 $\mathcal L$ 表示 $U$ 的 $\pi$ 轨。取 $L=\bigoplus_{p\in\mathcal L}p$，有
\[
   0\ne f_p\in F(p,D^l\pi p),\qquad
   F(L,D^j L)=0\ (0\le j<l),\qquad F(D^l L,D^l L)=0.                \tag{6}
\]
若 $D^j p=q\in\mathcal L$，$1\le j\le l$，则 $f_p$ 的靶为 $D^{l-j}\pi q$，矛盾。故从各 $p$ 出发到 $D^{l-1}p$ 的位置全不重复，$D^l p$ 也不是起点。第 262 稿保证各步在任一包含所需项的有限表中均相邻。

按 §2 把各件起点移动 $l$ 步，取直和，实际箭的限制为 $1_{D_0'}\oplus u$，其中 $u=\operatorname{diag}(u_p):L\to D^l L$，各 $u_p$ 模 $F$ 为相邻 $l$ 步复合。对每个 $f_p$ 取实际经 $\mathcal W$ 分解的提升，加上参数 $\lambda_p\in k^\times$ 后得实际箭 $g_\lambda:X'\to Y'$，限制为
\[
                 1_{D_0'}\oplus(u+\sum_p\lambda_p f_p).
\]
纤维 $R_\lambda$ 在 $\mathcal W$ 中，因 $H(\mathcal U,-)$ 不变。设纤维箭限制在 $p$ 的分量为 $a_p$。由 (3) 对整支箭的版本有
\[
                 \dim p(R_\lambda)=1,\qquad f_p a_p\ne0.           \tag{7}
\]
第一式中 $F$ 余核由 $F(L,L)=0$ 消去，右侧核由 $F(\Omega D^l L,p)^*=F(p,D^{l-1}L)=0$ 消去。$B$ 余核数所有路径上被经过的 $p$，只出现起点一次。第二式若失败，$f_p$ 补零后消灭纤维箭，因靶为内射函子可经 $M_{g_\lambda}$ 分解。该后因子在 $B$ 中为零，由前接单性。故在 $D^lL$ 上为零，由 (6)，矛盾。

又有
\[
                 u_{\pi p}a_{\pi p}=-\lambda_p f_p a_p\ne0 .
\]
按 (7)，每个 $a_p$ 支撑一件不可分解直和项，上式使全部支撑同一件。多余项的悬移会裂入 $Y'$，故 $R_\lambda$ 不可分解。同构时在每个一维点值上只差标量，沿 $\pi$ 圈相乘得 $\prod_p\lambda_p$ 必相同。因此只变动其中一个参数可得无穷多个不同构对象。实际源和靶固定，约化普通维数有统一上界。

## 6　即使限制项轨道无限，也没有一件纤维平移固定

这是与第 243 稿 §4 的第二个区别。若 $D R_\lambda\simeq R_\lambda$，则 (7) 强制
\[
          D^{jl}f_{\pi^j p}:
                 D^{jl}\pi^j p\longrightarrow D^{(j+1)l}\pi^{j+1}p
                          \qquad(j\ge0)
\]
在 $R_\lambda$ 处全部为一维空间之间的同构。因此任意长的连续复合均非零。

可是每件 $f_p$ 都经一件有限可表 $P_{T_p}$ 分解。所有 $D^{jl}T_p$ 的同构类合起来有限，因为 $T_p\in\mathcal W$ 且 $\mathcal L$ 有限。连续两次分解中间的箭
\[
         P_{D^{jl}T_{\pi^j p}}\longrightarrow
                      D^{(j+1)l}\pi^{j+1}p
                  \longrightarrow P_{D^{(j+1)l}T_{\pi^{j+1}p}}
\]
属于有限可表之间的范畴根基。否则在不可分解可表分量之间出现可逆块，迫使中间的限制项含非零可表直和项。这与其经有限可表分解理想幂零矛盾。所用全部可表的不可分解项只有有限种，端环有限维，故上述中间箭的充分长复合必为零。矛盾。

于是同一普通维数界内出现无穷多非平移固定的不可分解模，违反 tame 逐维齐次性。证明完毕。以有限可表为中间对象是必要的改动。单凭限制项处处不可分解，不能对无限多不同端环中的根基箭统一使用幂零性。

**结论。** 此证明不依赖非周期标号的有号增长率、限制项的统一或逐件平移周期、整条平移轨被同一有限表容纳、平移在完备中心上的作用。下一步把指数转移也限于一张未必平移封闭的表。
