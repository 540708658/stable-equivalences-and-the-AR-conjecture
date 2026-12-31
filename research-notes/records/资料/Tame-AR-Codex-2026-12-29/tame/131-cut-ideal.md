# 根基切分给出的平方零理想和整 Euler 型

2026 年 12 月 28 日。继续任意箭图、混合 Nakayama 轨道的计数。先保留两端都是普通顶、根基的扩张像。以下不把任一抽象标号系统当成普通代数。使用右模，删去半单块，$J=\operatorname{rad}A$，$S=\bigoplus S_i$，$\mathcal T=\underline{\operatorname{mod}}A$，$\mathbb S=\Omega\nu$，$h=\dim\mathcal T$。前两节除清单有限性及其后的矩阵大小外不需 tame。

## 1　一个平方零理想

置 $W=\Omega S$，$R_M=MJ$，记
\[
 \mathcal I(U,V)=
 \sum_{W'\in\operatorname{add} W}
 \mathcal T(R_V,V)\big|_{\rm incl}\ \mathcal T(W',R_V)\,\mathcal T(U,W'),
 \qquad i(U,V)=\dim_k\mathcal I(U,V).
\]
式中的第一项只指固定包含。等价地，取经 $W'$ 的复合，要求其后一支 $W'\to V$ 与所有 $V\to S$ 复合为零。这与稳定代表无关，因为到单模的过投射箭在约化源上全为零，稳定范畴中也可直接用 $R_V\to V\to\operatorname{top} V$ 的正合性。下文先取约化代表，再对投射直和项按零延拓。

这是双边理想。前复合任意，后复合仍被到单模的全部箭杀死。它满足
\[
                          \mathcal I^2=0 .                            \tag{1}
\]
事实上相邻两因子的中间一段 $W'\to V\to W''$ 仍被从 $W''$ 到所有单模的箭杀死。但 $\operatorname{add} W$ 是一族正交砖的加性闭包，每个不可分解项都有非零稳定单商，所以这一段为零。此论证包含 $V$ 本身有 $W$ 直和项的情形。

由 Serre 完美配对，$\mathcal I(U,V)$ 与 $\mathcal I(V,\mathbb S U)$ 正交。于是有整数不等式
\[
           r(U,V):=h(U,V)-i(U,V)-i(V,\mathbb S U)\ \ge 0.             \tag{2}
\]
等号的精确条件是前一空间等于后一空间的正交补。后一空间的正交补由下述条件刻画
\[
     f:U\to V,\qquad
     a f \text{ 对每支 }a:V\to W
                  \text{ 都经 }\operatorname{add}(\Sigma S)
                      \text{ 分解}.                                 \tag{3}
\]
的确，任取 $b:W\to R_{\mathbb S U}$，测试 $\operatorname{tr}_U(\operatorname{incl}\,b a f)$ 全为零，由 Serre 自然性及对 $b$ 的非退化性恰等价于
$\mathbb S(a f)\operatorname{incl}=0$。故 $\mathbb S(a f)$ 经 $\operatorname{top}\mathbb S U$ 分解。反过来一切到单模的箭都杀根基，而 $\mathbb S^{-1}\operatorname{add} S=\operatorname{add}\Sigma S$。得证。

## 2　一个整的双线性公式

记
\[
 e(M,N)=\dim\operatorname{im}
 [\operatorname{Ext}^1_A(\operatorname{top} M,R_N)
                   \longrightarrow\operatorname{Ext}^1_A(M,N)] .
\]
则 $e(M,N)=i(\Omega M,N)$，因为 $M\to\operatorname{top}M$ 是到普通单模加性闭包的左逼近，施加 $\Omega$ 得到到 $\operatorname{add} W$ 的左逼近。这也证明 $e$ 对投射项为零。写 $P_M\to M$ 为投射盖，$W_M=P_MJ$，$f_M:W_M\to R_M$ 为其限制。则 $e(M,N)$ 等于下列线性映射的余核维数
\[
 \operatorname{Hom}(P_M,P_N)\oplus\operatorname{Hom}(R_M,R_N)
   \longrightarrow\operatorname{Hom}(W_M,R_N),\qquad
                    (a,b)\mapsto b f_M-f_N(a|_{W_M}).               \tag{4}
\]
一支 $g:W_M\to R_N$ 的扩张像由限制到 $\Omega M$ 后接入 $N$ 给出。若该像为零，则此复合延拓到 $P_M$，再提升到 $P_N$。扣除所得项，余箭杀掉 $\Omega M$，于是经 $f_M$ 分解。反向显然。(4) 的核映到 $\operatorname{Hom}(M,N)$ 为满，因为普通箭可提升到投射盖，根基上的箭由之决定。该满射的核为 $\operatorname{Hom}(P_M,\Omega N)$。

现在允许 $M,N$ 带投射项。取全部 $\mathcal D=\operatorname{ind}\operatorname{Fac}J$，记
$x_M=(t_M,u_M)=(\,[\operatorname{top}M],\langle R_M\rangle_\oplus\,)$。
由 (4) 得
\[
 \boxed{\quad \dim\operatorname{Hom}_A(M,N)-e(M,N)=B(x_M,x_N)
    :=t_M^t d_A(N)+\dim\operatorname{Hom}_A(R_M,R_N)
                                  -\dim\operatorname{Hom}_A(W_M,R_N).\quad} \tag{5}
\]
这里 $d_A(N)=t_N+d_A(R_N)$。所以 $B$ 直接定义在整格上。tame 时按[第 28 稿 §3](28-trace-bijection.md)其矩阵为分块上三角，对角块分别是单位阵与幺模的普通 Hom 矩阵 $H_{\mathcal D}$，故本身幺模。没有将稳定 Hom 表误作该矩阵。对任一标号 $M$，$e(M,M)=0$，由[第 126 稿 §2](126-uniform-convexity.md)的开轨道满秩即得。

## 3　对系统的限制

若 $X_i$ 同属一套系统，则 $N=(e(X_i,X_j))_{ij}$ 可同时置换为严格三角阵。对两端非普通单模者，取每项的切分 $R_{X_i}\subset X_i$。给它的高度为使 $L\to R_{X_i}\to X_i$ 稳定非零的最小相对长度 $\ell(L)$。若从 $i$ 到 $j$ 的扩张像非零，沿达到最小值的箭 $L\to X_i$ 抽去一个相对顶，得稳定三角 $K\to L\to X_i\to\Sigma K$，$\ell(K)=\ell(L)-1$。映到切分三角 $\Omega\operatorname{top} X_i\to R_{X_i}\to X_i\to\operatorname{top} X_i$。由三角公理有 $K\to\Omega\operatorname{top} X_i$，与 $\Omega X_i\to K$ 的复合即为取顶箭的合痕，允许共同符号。非零扩张像故经 $K\to R_{X_j}\to X_j$ 检出，目标高度严格下降。此即项目 2 高度稿 §3 的稳定版本。普通单模作目标时 $e$ 全零，把这些源排在最前即可。

置 $g_M=x_M+x_{\Omega M}-x_{P_M}$，直接由 (5) 和投射盖列得
\[
\begin{aligned}
 B(x_Y,g_M)&=h(Y,M)-e(Y,M)-e(Y,\Omega M),\\
 B(g_M,x_Y)&=h(\Omega M,Y)-e(M,Y)-e(\Omega M,Y).
\end{aligned}
\]
由于 $\mathcal I^2=0$，该理想在正交砖族及其共同移位间全零，特别 $e(X_i,\Omega X_j)=0$。因此
\[
                (B(x_{X_i},g_{X_j}))_{ij}=I-N .                      \tag{6}
\]
这给两个格的整分裂，且与 $\nu$ 置换相容。$g_M$ 落在 $d_A$ 的核中，该核秩为 $|\mathcal D|$，所以 (6) 单独只重得清单界。也不能把严格三角阵从非对称配对中删掉再取惯性指数。

