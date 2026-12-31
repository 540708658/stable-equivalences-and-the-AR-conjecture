# 任意角上的投射分解秩损失与跨端切分公式

项目 2，2026 年 12 月 28 日。右模，基本有限维自入射代数 $A$，代数闭域。写 $\operatorname{soc}P_i=S_{\pi i}$，$\nu S_i=S_{\pi^{-1}i}$。$\mathcal P_A(X,Y)$ 是经投射分解的箭所成的空间，$p_A$ 为其维数。以下为研究证明，待独立审读。第 1 节不需要 tame、周期、整套标号或等价。

## 1　双向损失及重叠

取任意 $\pi$ 稳定点集 $e$，置 $D=eAe,\ H=A/AeA$。对任意 $X,Y$ 定义
\[
 k_e(X,Y)=\dim\{b\in\mathcal P_A(X,Y)\mid be=0\}.
\]
这里 $be$ 是把模箭限制到角上。设 $\zeta_e(X,Y)$ 为 $k_e(X,Y)$ 所数空间模去其中经 $\operatorname{add}eA$ 分解部分的维数。则
\[
 \boxed{\quad p_A(X,Y)=p_D(Xe,Ye)+ k_e(X,Y)+k_e(Y,\nu X)-\zeta_e(X,Y).\quad}       \tag{1}
\]
令 $X_H=X/XeA,\ Y^H=\{y\in Y:yAe=0\}$。如果 $X,Y$ 取自投射与稳定正交砖族 $X_i$ 的合并清单，则
\[
         k_e(X,Y)=\dim\operatorname{Hom}_H(X_H,Y^H)
                        -[X=Y=X_i\text{ 且 }X_i e=0].               \tag{2}
\]
清单中的砖都取无投射项代表，指标按同构类各一次。即使删点商有内箭，两个 $k$ 项仍可用商上的普通 Hom 计算。重叠项不能直接略去。

**证明。** 写 $[\operatorname{add}eA](X,Y)=L$。经 $eA$ 分解的箭在 $D$ 上正好给全部 $\mathcal P_D(Xe,Ye)$。从 $eA$ 出发的普通箭由限制确定且任意角上箭都能提升。到 $eA$ 的普通箭也如此，由 Nakayama 对偶及 $\nu(\operatorname{add}eA)=\operatorname{add}eA$，或用 $eA$ 内射及其单底支撑在 $e$ 上。于是
\[
             \dim\operatorname{im}(L\to\operatorname{Hom}_D)
                                =p_D(Xe,Ye).
\]
不能把 $L$ 本身的维数写成这个数。

投射分解空间 $\mathcal P_A(X,Y)$ 与 $\mathcal P_A(Y,\nu X)$ 有完美配对。取 $X$ 的投射盖 $P\to X$ 与内射包 $X\to I$。把 $\operatorname{Hom}(I,Y)\to\operatorname{Hom}(P,Y)$ 的像同其对偶像配对，按投射 Nakayama 对偶即得。若第一箭写成 $X\xrightarrow{a}Q\xrightarrow{b}Y$，$Q$ 投射，与 $c:Y\to\nu X$ 的配对等于 $b$ 和 $(\nu a)c$ 在 $Q$ 处的 Nakayama 配对。确实延拓 $a$ 至 $I$ 再用自然性即可。故 $L$ 的正交补正是所有 $ce=0$ 的投射分解箭。一个方向用到 $\nu Q$ 的底在 $e$ 上，另一个方向用从 $\nu X$ 到 $\operatorname{add}eA$ 的全部箭在 $e$ 上分离点。

所以 $\dim L=p_A(X,Y)-k_e(Y,\nu X)$。又 $\dim L=p_D(Xe,Ye)+k_e(X,Y)-\zeta_e(X,Y)$，即得 (1)。由 (1) 或配对两侧限制到所数核空间，
\[
    \zeta_e(X,Y)=\zeta_e(Y,\nu X),\qquad
    0\le\zeta_e(X,Y)\le\min(k_e(X,Y),k_e(Y,\nu X)).                 \tag{3}
\]
这里 $p_D$ 的对偶换位使用 $(\nu X)e\simeq\nu_D(Xe)$。所有杀掉 $e$ 的普通箭恰为 $\operatorname{Hom}_H(X_H,Y^H)$，在正交清单上除限制为零的恒等坐标外全都经投射分解。于是有 (2)。

## 2　用普通切分计算重叠

下文对上述清单中的 $X,Y$ 使用，并要求清单在 $\nu$ 下封闭。记
\[
 L_X=XeA,\quad b_X:X\twoheadrightarrow X_H,\qquad
 r_e(Y,\nu X)=\dim\operatorname{im}\{\ker(\mathcal P_A(Y,\nu X)
             \to\operatorname{Hom}_D(Ye,(\nu X)e))
                 \to\operatorname{Hom}_H(Y_H,(\nu X)_H)\}.
\]
最后一箭是向商投影。记 $\mathcal T=\underline{\operatorname{mod}}A$，$\Sigma=\Omega^{-1}$。有精确式
\[
 \boxed{\qquad \zeta_e(X,Y)= r_e(Y,\nu X)
             +\operatorname{rk}\mathcal T(\Sigma L_X,b_Y).\qquad}          \tag{4}
\]
确实，在 $k_e(Y,\nu X)$ 所数的箭中，进一步落在 $\nu L_X$ 中的就是从 $Y_H$ 到 $\nu L_X$ 的全部普通箭。这里 $L_{\nu X}=\nu L_X$，且这些箭必经投射分解到 $\nu X$，因为 (2) 的例外处 $L_X=0$。它们在原目标中经 $\operatorname{add}eA$ 分解，当且仅当视为到 $\nu L_X$ 的箭经投射分解。正向因从 $eA$ 出发的箭的像在 $\nu L_X$ 中，反向因 $\nu L_X$ 由 $e$ 生成，其投射盖在 $\operatorname{add}eA$。模去这些箭留下 $\operatorname{im}\mathcal T(b_Y,\nu L_X)$。用稳定 Serre 对偶，$\mathbb S\Sigma L_X=\nu L_X$，即得 (4)。

另一种计算是把所有 $X\to P_i\to Y$ 限制到 $D$ 上再模掉角上投射分解的箭。所得像维数为
\[
                           k_e(Y,\nu X)-\zeta_e(X,Y).                      \tag{5}
\]
由 (1) 减去 $k_e(X,Y)$ 和 $p_D$ 即得。这里的像是实际复合的像，不能以张量积的维数代替。

## 3　没有内箭时的跨端公式

设删去的点集 $O$ 满足 $\operatorname{Ext}^1_A(S_a,S_b)=0$ 对所有 $a,b\in O$ 成立，故 $H=k^O$。清单中的约化标号 $X_i$ 均不为被删单模。若有匹配，可先用[匹配稿 §5](StAR-tame-moving-matches-2026-12-28.md)同时删掉匹配轨道。记
\[
 C_{ai}=h(X_i,S_a),\quad B_{ai}=h(S_a,X_i),\quad
 Z_i=\Sigma L_{X_i},\qquad U_{ij}=p_A(X_i,X_j).
\]
这些 $C,B$ 正是被删点处的普通顶、底重数。因没有被删单模直和项，任何清单对象的外点底都落在 $e$ 生成部分，故 (4) 的 $r_e$ 全零。若至少一项为投射，则 $\zeta=0$，由 (3) 换到第二项为投射再用 (4)。写 $\Pi_X e_i=e_j$ 当 $\nu X_i=X_j$。于是
\[
 \begin{split}
 U_{ij} &=p_D(X_ie,X_je)+(C^t B)_{ij}+(C^t B\Pi_X)_{ji}-Z_{ij}^*,\\
 Z_{ij}^*&=\operatorname{rk}\mathcal T(Z_i,b_{X_j}),\qquad
       b_{X_j}:X_j\twoheadrightarrow\bigoplus_{a\in O} S_a^{C_{aj}} .
 \end{split}                                                            \tag{6}
\]
这里第二项转置坐标的写法是 $k_e(X_j,\nu X_i)=\sum_a C_{aj}B_{a,\nu i}$。星号只标记一张整数矩阵。

若 $X_i$ 正是普通加性稳定等价 $F:\mathcal T\to\mathcal T'$ 下另一端单模 $T_i$ 的原像，写 $Y_a=F S_a$。假设已去稳定孤立部分。$F b_{X_i}$ 是极小左 $\operatorname{add}(Y_a:a\in O)$ 逼近。它可在另一端直接取为
\[
 a_i:T_i\to U_i'=\bigoplus_{a\in O}Y_a^{C_{ai}},
\]
用 $T_i$ 到各 $Y_a$ 的全部普通单底箭基。等价不必线性，极小逼近的刻画及局部端环的长度都由加性范畴给出。若 $C_{\bullet i}\ne0$，$a_i$ 是单射。则
\[
             Z_{ij}^*=\operatorname{rk}\mathcal T'(U_i'/T_i,a_j).         \tag{7}
\]
若 $C_{\bullet i}=0$，该行由 (3) 全零，不需要把零箭的余核当作锥。

下面直接说明 (7) 中所需的锥对象恢复，尤其要注意右端可能有投射补项。对任意稳定箭 $b:X\to U$，三角的第二箭为弱余核。若 $b$ 右极小，第二箭也左极小，因为其靶中未被击中的直和项将分裂出 $X$ 的零箭直和项。具体地若 $U\to Z'\oplus Z''$ 在 $Z''$ 坐标为零，三角末箭在 $Z''$ 上分裂单，由对 $Z''$ 使用 Hom 正合性即得，于是 $b$ 在相应非零源直和项上为零。Krull–Schmidt 性保证这也排除一切非极小情形。故第二箭是极小弱余核，由加性范畴唯一确定。当 $C_{\bullet i}\ne0$，两端第一箭均从不可分解对象出发且非零，于是右极小。原端锥为 $\Sigma L_{X_i}$，另一端锥为普通余核 $U_i'/T_i$ 的稳定代表，删去投射项不改 (7) 的秩。稳定 Hom 的子像对源的端环封闭，在每个不可分解源上按长度计维数即得跨端秩相同。无需将三角函子结构加到 $F$ 上。

因此 **(6) 中的重复量全部是加性可读的**。没有用 $\operatorname{Ext}^2$ 消失，没有要求 $F$ 保持指定的连接箭。


## 4　不能直接相加的实物例子

取右模 $A=kC_2/J^5$，两点 $a,b$，$O=\{b\}$。令 $X$ 为长三、顶 $S_b$ 的单列模，$e=e_a$。$X$ 的普通端环由恒等和顶到底张成。后一箭经长五投射分解，前者不行，故 $X$ 是稳定砖。还可和 $S_a$ 同时取用，两者双向稳定正交。

这里 $C=B=(1)$（只看 $X$），$D=k[t]/(t^3)$，$Xe$ 是单模。于是
\[
             p_A(X,X)=1,\qquad p_D(Xe,Xe)=0,\qquad Z^*_{XX}=1 .
\]
直接看 (6)，$L_X=\operatorname{rad}X$ 长二、顶 $S_a$，其余合痕正是 $X$，因而沿 $X\to S_b$ 的稳定秩为一。删点处既无环也没有其他被删点，却会把同一维度扣两次。此例只用稳定正交，足以否定以此为据的无重叠断言。它不反驳计数。

## 5　计数型的互补公式

现在另用 tame [第 18 稿 §§1–2](../../tame/18-signature.md)、[第 24 稿 §§1–2](../../tame/24-nakayama-positivity.md)的秩变换、折叠正性，取实际加性等价两端，保留 §3 的无内箭和无匹配假设。凡矩阵均沿 $\nu$ 的轨道和取**正交归一化**限制，以下省去帽号。$n,m,r$ 分别是 $A,B,O$ 的轨道数。二次型 $p$ 也按此读取，故在所用实空间上对称。不同轨长时不能把下式的轨道数直接换为普通点数。

写 $M$ 为 $p_A$ 在 $(P_a,X_i)$ 上的矩阵，$N$ 为 $p_D$ 在 $(P_a e,X_ie)$ 上的矩阵。用 $R$ 把删点坐标嵌入 $A$ 端，记
\[
                 v=\binom{R}{C^t},\quad w=\binom{R}{B^t},
        \qquad Z=\begin{pmatrix}0&0\\0&Z^*\end{pmatrix}.
\]
投射在 $O$ 处的顶底矩阵折叠后均给 $R^t$。由 (1)–(6) 得
\[
                         N-Z=M-vw^t-wv^t .                               \tag{8}
\]
令 $V$ 是 $p_B$ 在全部 $Y_a=FS_a$ 上的矩阵，$E$ 为这些模的普通组成列。定义 $G$ 为 $p_B$ 在有序族
\[
                        ((\Sigma Y_a)_{a\in O},(\Omega Y_a)_{a\in O})
\]
上的矩阵，均取无投射项代表。写 $\operatorname{in}$ 为正、负、零惯性指数依次排列的三元组。则
\[
 \boxed{\quad \operatorname{in}(N-Z)
                     =(n-r,m-r,0)+\operatorname{in}G.\quad}              \tag{9}
\]
说明。$M^{-1}$ 的左上、右上、右下块依次为 $-V,E^t,-C_B$，这里 $C_B$ 为对端 Cartan。该公式由第 18 稿式 (2) 限制到归一化的轨道和得出，同轨长在实数域的这一步不需要。$C^t,B^t$ 分别为对端 $Y_a$ 的底列和顶列。令 $J_0=\left(\begin{smallmatrix}0&I_r\\I_r&0\end{smallmatrix}\right)$。用投射盖和内射包短列计算
\[
                      J_0-(v,w)^t M^{-1}(v,w)=G .                         \tag{10}
\]
例如省去选列 $R$，写 $s,t$ 为上述底列、顶列。余合痕块为 $V-E^ts-s^tE+s^t C_Bs$，合痕块把 $s$ 换成 $t$。交块为
\[
                 I+V-E^tt-s^tE+s^t C_B t.
\]
确实 $p_B(\Sigma Y_a,\Omega Y_b)$ 先用内射包展开，再用 $Y_b$ 的投射盖，恒等项来自 $h(Y_b,Y_a)$，还应扣掉 $h(\Omega Y_b,Y_a)$，它按删点处一次消失为零。这一步只用对端稳定对象的合痕及跨端一次维数。对
$\left(\begin{smallmatrix}M&(v,w)\\(v,w)^t&J_0\end{smallmatrix}\right)$
分别消两个主块，$\operatorname{in}M=(n,m,0)$，即得 (9)。

特别若 $D$ 表示有限，取 $b_D$ 为所有不可分解 $D$ 模清单上的折叠投射分解型的负惯性指数，再令 $u$ 为 $X$ 轨道中同时在 $O$ 有顶、底的轨道数，则
\[
                 m\le r+b_D+u-i_-(G).                                  \tag{11}
\]
因为 $N$ 是上述全清单型的拉回，而 (3) 使 $Z$ 只在所数 $u$ 行列内支撑。$D$ 表示无限时可换用全部限制不可分解项闭于 $\nu$ 后的有限清单，须另估其负惯性指数，不能把全空间的负惯性直接设成 $n-r$。若有单模匹配，先相应扣除两端的点。该式明确了什么时候真能省下一个方向，但还没有一般上界 $b_D+u-i_-(G)\le n-r$。

