# 补入的投射内射模与相对滤过的全部重数

项目 2 · 2026 年 12 月 27 日。接[相对缺额稿](StAR-relative-defect-2026-12-27.md)，记号与假设相同。只用该稿的条件 1、2。$q=n-r$，$s=m-q$，$T,R$ 分别是投射内射的顶与底的标号，$E,F$ 是 $X$ 族有投射内射包络及覆盖的标号，$\pi:T\to R$，$\rho:E\to F$ 是已证的双射。所有向量为列，以 $v\in T$ 标记 $P_v$ 在 $\mathcal P$ 的重数坐标。

## 1　最短滤过所需的补项唯一

对约化模 $M$，若 $M\oplus Q$ 有重数为 $d(M)$ 的普通 $X$ 滤过，则 $Q$ 的同构类由 $M$ 唯一决定。记其投射内射直和项重数为 $\beta(M)$。对一般模用
\[
 \beta(M)=\beta(M^{\rm red})-[M^{\mathcal P}]_\oplus,\qquad
        M=M^{\rm red}\oplus M^{\mathcal P}.
\]
特别 $\beta(P_v)=-\mathbf e_v$。这个符号使 $\beta$ 在直和上可加。

证明。对最短长度归纳。给非零 $\underline f:X_i\to M$，在任意最短滤过用抽层引理得 $g:X_i\hookrightarrow M\oplus Q$。$N=\operatorname{coker}g$ 的约化部分固定，且所得普通滤过已是对这个约化部分的最短滤过。故由归纳，连 $N$ 的投射内射直和项也固定了。给第二种选择 $g':X_i\to M\oplus Q'$，将 $g$ 的目标加上 $Q'$，$g'$ 的目标加上 $Q$。相对缺额稿 §3 的剪切只在两边再同时加同一个投射内射模。因此在普通分裂群中
\[
           [\operatorname{coker}g]_\oplus+[Q']_\oplus
                   =[\operatorname{coker}g']_\oplus+[Q]_\oplus.
\]
故 $Q\simeq Q'$。零模情形直接成立，可加性由直和滤过和 $d$ 可加性得到。证毕。

## 2　第二条缺额公式

设 $C=C^+$，列指标 $i\in E$。设 $B$ 为 $r\times s$ 非负整矩阵，第 $i$ 列是
\[
                     B_i=[I(X_i)]_\oplus+\beta(D_i),
      \qquad D_i=I(X_i)/X_i .
\]
$D_i$ 无投射内射直和项。若有，沿商映射分裂，违背包络的本质性。用 $P(b)=\bigoplus_{v\in T}P_v^{b_v}$。由定义，$P(B_i)$ 有一条重数为 $C_i$ 的普通滤过，从第一层 $X_i\to I(X_i)$ 开始，后面取 $D_i$ 补项后的最短滤过。

对任意普通短列 $\delta:0\to U\to V\to W\to0$，
\[
                   \beta(U)+\beta(W)-\beta(V)=B k(\delta).           \tag{1}
\]
若 $k=0$，两端各补 $\beta(U^{\rm red}),\beta(W^{\rm red})$ 实现最短滤过之前，先将两端已有投射内射直和项从整个列分裂去掉。这样拼起来的中项滤过按重数缺额公式也是最短的，由唯一性得到 (1)。一般情形照相对缺额稿 §4 的上下行取商。上行 $k=0$，下行或者 $k=0$，或者是 $\epsilon_i$ 加分裂列，而 $\epsilon_i$ 的 $\beta$ 缺额就是 $B_i$。按 $\ell(U)$ 归纳即得。

记 $R_*$ 的第 $v$ 列为 $\beta(S_v)$。由 (1) 和 $p^+$ 的超可加缺额得
\[
 \begin{pmatrix}d(M)\\ \beta(M)\end{pmatrix}
   =\begin{pmatrix}K&-C\\R_*&-B\end{pmatrix}
     \begin{pmatrix}[M]\\p^+(M)\end{pmatrix}.                        \tag{2}
\]
当 $M$ 约化，右边上下两个向量都逐项非负。若 $M\oplus P(b)$ 具有重数 $a$ 的普通 $X$ 滤过，沿各层把 $k$ 累加为 $u\in\mathbb N^s$。则
\[
                 a=d(M)+Cu,\qquad b=\beta(M)+Bu .                   \tag{3}
\]
若 $M$ 约化，反向每个 $u\ge0$ 都能实现，只需把最短滤过和各 $P(B_i)$ 的上述滤过取直和。即便 $u$ 不唯一，所有可行的两组重数 $(a,b)$ 已由 (3) 同时给出。

## 3　两个矩阵的逆与转置

令 $L$ 以 $[X_i]$ 作列，$P$ 以 $[P_v]$，$v\in T$，作列。定义 $Q_{ij}=p(X_i,X_j)$，行取 $i\in E$，列取全部 $j$。$W_{iv}=[X_i:S_{\pi v}]$，行取 $i\in E$，列取 $v\in T$。则
\[
 \begin{pmatrix}[M]\\p^+(M)\end{pmatrix}
        =\begin{pmatrix}L&-P\\Q&-W\end{pmatrix}
          \begin{pmatrix}d(M)\\\beta(M)\end{pmatrix}.                \tag{4}
\]
第一行来自最短滤过的普通组成。第二行因为最短滤过的每段缺额均为零，且 $p(X_i,P_v)=[X_i:S_{\pi v}]$。对于含投射内射项的模按直和延拓。将 $M=X_i,P_v$ 代入，$(d,\beta)$ 中恰给出带符号的全部标准基。故 (2)(4) 两个矩阵在整环上互逆，阶为 $n+s=m+r$。

**转置关系。** 对 $v\in T$、$i\in E$、任意普通顶点 $w$，有
\[
 \begin{split}
 B_{vi}&=K_{i,\pi v},\\
 (R_*)_{vw}&=
 \begin{cases}(R_*)_{w,\pi v}& w\in T,\\0&w\notin T.\end{cases}       \tag{5}
 \end{split}
\]
若 $i,j\in E$，还有 $C_{ij}=C_{\rho j,i}$。这些等式不要求选择第二个代数。

证明。给约化 $M$ 置 $Y=M\oplus P(\beta(M))$。沿它的最短滤过，$p(X_j,Y)$ 和 $p(Y,X_j)$ 都分层可加，理由是两向缺额同时为零。另一方面，$P(B_i)$ 上述滤过的缺额之和恰为 $\mathbf e_i$，于是
\[
            p(X_j,P(B_i))-\sum_l C_{li}p(X_j,X_l)=\delta_{ij}
\]
对所有 $j$ 成立，包括 $j\notin E$。把第一变量沿 $Y$ 的滤过求和，得到
\[
            d_i(M)=p(M,P(B_i))-\sum_l C_{li}p(M,X_l),               \tag{6}
\]
因为 $P(B_i)$ 内射，且对第一变量的投射内射直和项，右边两项由普通正合性相消。取 $M=S_{\pi v}$ 得第一式。对 (6) 计算普通短列缺额并用双向配对，再对 $k(\epsilon_j)=\mathbf e_j$ 取值，得 $C_{ij}=C_{\rho j,i}$。

对第二式令 $Y_a=S_a\oplus Q_a$ 为最短补项。计算
\[
        p(Y_a,Y_b)-\sum_{i,j}K_{ia}p(X_i,X_j)K_{jb}.
\]
先分第一变量，$p(Q_a,Y_b)=\sum_j p(Q_a,X_j)K_{jb}$，又 $p(Q_a,X_j)=p(Y_a,X_j)=\sum_i K_{ia}p(X_i,X_j)$。所以所求差等于 $p(S_a,Q_b)$。先分第二变量同理得 $p(Q_a,S_b)$。取 $a=\pi v,b=w$ 即得 (5)。证毕。

矩阵等式只用作约束。即使 (2)(4) 是整群同构，也不能由此分开比较 $m,n$，因为两组总行数相同是 $s=m-q,\ r=n-q$ 的直接结果。

