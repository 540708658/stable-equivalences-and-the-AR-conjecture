# 去底根基仅单侧可分时的相邻缺陷与一次扩张

2026-12-16。接 [去底根基双边可分的情形](LOCAL-448f78d644.md)。本篇保留若干等式，并明确单侧分解额外允许的情形。没有得到单侧可分时的一般计数。

设 $A$ 是代数闭域上有限维基本局部非半单 Frobenius 代数，$J,I,S,\mathcal T$ 同前篇，采用左模。令
\[
 J=L+M,\quad L\cap M=I,\qquad U=\{a:La=0\},\quad V=\{a:Ma=0\}.
\]
这里只要求 $L,M$ 为左理想，$L/I,M/I$ 均非零。Frobenius 对偶给出
\[
       J=U+V,\quad U\cap V=I,\qquad
       \{a:aU=0\}=L,\quad \{a:aV=0\}=M .                             \tag{1}
\]
确实 $U,V$ 是右理想，它们是 $L,M$ 在完美配对中的右正交补。若 $\lambda(La)=0$，由 $AL=L$ 推出 $La=0$。反向同理。

## 1. 精确等式

固定非单不可分解无投射项模 $X$，投射盖 $p:P\to X$ 的核 $K=\Omega X$ 也取非单。定义
\[
 a_L(X)=\dim\operatorname{im}((0:_X L)\to\operatorname{top}X),\qquad
 b_U(X)=\dim\operatorname{soc}X/(\operatorname{soc}X\cap UX),
\]
并类似定义 $a_M,b_V$。此处 $UX,VX$ 只须看成向量空间。记 $t_X,s_X$ 为顶底维数。则
\[
 \begin{aligned}
     \dim\mathcal T(A/L,X)&=a_L(X)+b_U(X),\\
     t_K-s_X &=a_L(K)+a_M(K)-b_U(X)-b_V(X).                           \tag{2}
 \end{aligned}
\]
第一式用 $\mathcal T(A/L,X)=(0:_X L)/UX$。在 $JX=UX+VX$ 内，被 $L$ 消去的向量恰为 $UX+\operatorname{soc}X$，因为 $LUX=MVX=0$。同理，$UX\cap VX$ 在底中，底是其与两侧交空间的和。$UP,VP$ 由于 $U,V$ 是右理想而恰为 $P$ 每一坐标分别落入 $U,V$ 的向量空间，两者交为 $IP\subseteq JK$。由
\[
              JK=UK+VK,\qquad UK\subseteq UP,\quad VK\subseteq VP
\]
得到 $K\cap UP,K\cap VP$ 在 $K/JK$ 中的像为直和，维数分别为 $a_L(K),a_M(K)$。商空间同构于 $UX\cap VX$，同前篇 §5。故有第二式。

对一个不含普通单模的有限 weak SMS，固定 $L,U$，在某成员的 $a_L$ 为正与某成员的 $b_U$ 为正两者中，恰有一条成立。至少有一个由 $A/L$ 检测得到。不能同时发生是因为从一个成员的顶到底的任意映射（靶可为另一成员）均经投射分解。被 $L$ 消去的顶向量提升在自由模中的像各坐标均在 $U$ 中，故任意靶的底都在 $U$ 的像中。$M,V$ 也有同样结论。

## 2. 单侧分解中可能阻碍改变投射盖的项

假设 $X$ 具有前篇 §1 的开轨道性质，例如是有限 weak SMS 中的一项。取
\[
             E=\operatorname{im}(K\cap UP\to K/JK),\qquad
             W\subseteq\operatorname{soc}X\cap VX
\]
使 $W$ 在底中补足 $\operatorname{soc}X\cap UX$，于是 $\dim E=a_L(K)$，$\dim W=b_U(X)$。对 $E^*$ 选取至 $(K/JK)^*$ 的线性延拓，要求延拓后的泛函消去 $K\cap VP$ 的像。这由上述直和可以做到。对 $W$ 线性选取 $VP$ 中的提升。若 $s\in W$ 提升为 $y$，$f\in E^*$ 也表示其延拓，则
\[
           \gamma(f,s)(z)= f(zy),\quad z\in J                        \tag{3}
\]
给出双线性映射
\[
            E^*\times W\longrightarrow (J/(J^2+M+V))^*
\]
且两个输入非零时输出必非零。它在 $J^2$ 上为零，因为 $Jy\subset K$。在 $M$ 上为零因为 $MV=0$。在 $V$ 上为零，因为 $V$ 是右理想而 $f$ 消去 $K\cap VP$。

若某对非零输入使 $\gamma(f,s)=0$，则 $f(Jy)=0$。于是
\[
                        K_c=\{u+c f(u)y:u\in K\}
\]
仍为子模。由于 $s\notin UX$，有 $y\notin K+UP$。而 $f$ 在 $K\cap UP$ 上非零，故 $c\ne0$ 时 $\dim(K_c\cap UP)$ 恰少一，$\dim U(P/K_c)$ 恰多一。其余验证同前篇 §4，违反开轨道。由 (3)，若 $a_L(K), b_U(X)$ 同时为正，就必有
\[
               \max(a_L(K),b_U(X))\le \dim J/(J^2+M+V).             \tag{4}
\]
当两数均大于一时，两边不能取等。否则让维数较小的输入变化，另一输入给出方阵，得到至少二维的方阵空间且每个非零矩阵都可逆，违反代数闭性。

## 3. 相邻缺陷还迫使一次自扩张非零

设 (3) 中 $f,s$ 均非零。把 $s$ 写为 $u:S\to X$，$f:K\to S$ 写为 $v:X\to\Sigma S$，其中 $\Sigma=\Omega^{-1}$。则
\[
                       \eta=v u\in\operatorname{Ext}^1_A(S,S)
\]
在 $\operatorname{Hom}_k(J/J^2,k)$ 中就是 $\gamma(f,s)$。因为 $\Omega u:J\to K$ 可取 $z\mapsto zy$。而且
\[
                     \eta^2\ne0,\qquad (\Sigma u)v\ne0.               \tag{5}
\]
事实上 $\eta$ 消去 $M,V$，由 (1) 可分别取 $l\in L$ 及 $w\in U$ 使 $\eta(l)\eta(w)\ne0$。恰有 $lw=0$。在增广代数的正规化 bar 复形中，$l\otimes w$ 为二次圈，$\eta^2$ 在其上取值为 $\eta(l)\eta(w)$，故不是余边界。也可以直接将 $J\otimes J\to k$ 的余边界写成经乘法 $J\otimes J\to J$ 分解的映射。再用 $\eta^2=(\Sigma v)(\Sigma u)v u$ 得第二式。未要求把 $l,w$ 选成同一元素。

因此若 $X$ 刚性，或者所涉的这些一次自扩张在 $X$ 上全为零，就有 $a_L(K)b_U(X)=0$。若 $X$ 经三角稳定等价对应普通单模，出现这对相邻缺陷时，该单模的顶点必有环箭。采用另一个方向的约定时，交换 $L,M$ 和 $U,V$ 即得相应公式。

## 4. 继续推进所需的条件

当 $J/I$ 仅单侧分解时，有两处不能照搬前篇。首先 $UX,VX$ 一般不是子模，不能直接在其上使用前篇 §2 的两个自同构及其底特征值。其次 $Jy$ 未必落在 $VP$ 中，因而 (3) 可能非零。即使设各成员都刚性，排除了第二处，也仍要处理第一处。上述公式没有把单侧情形当成已解决的计数结论。
