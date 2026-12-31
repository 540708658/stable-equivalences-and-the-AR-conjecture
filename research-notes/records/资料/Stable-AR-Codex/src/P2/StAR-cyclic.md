# 满根基迹下单顶像的识别

2026 年 12 月 20 日，拟遗传组。第 2、3、5 节的检验与取角不要求四次根基为零。第 4 节使用这个假设。底的重数不受限制。

## 1　结论

设 $B$ 为代数闭域 $k$ 上基本有限维自入射代数，无半单直因子。记 $J=\operatorname{rad}B$，$P_x=Be_x$，$T_x=\operatorname{top}P_x$，$\operatorname{soc}P_x=T_{\pi x}$。记 $\nu$ 为 Nakayama 函子，在顶点上按 $\pi^{-1}$ 作用。$\mathrm H$ 指稳定同态，$\mathcal P$ 指经投射分解的同态。

**定理。** 设 $J^4=0$。有限族无投射项模 $(X_i)$ 满足下列条件。

1. 各 $X_i$ 的顶都是一个单模，$\mathrm H(X_i,X_j)=k\delta_{ij}$，$\nu$ 保持整族。
2. 对每个非投射模 $V$，存在 $i$ 使 $\mathrm H(X_i,V)\ne0$。
3. $X=\bigoplus_i X_i$ 在正则模中的迹 $\operatorname{tr}_X B=J$。

则在重排后
\[
                       \{X_i\}_i=\{P_x/\operatorname{soc}P_x\}_x
                       \quad\text{各一次}.                          \tag{1}
\]
因此在两端基本自入射代数去半单块后的**加性稳定等价**下，若目标 $J^4=0$ 且正向单模像顶均单、迹为根基，就有 $n(A)=n(B)$。这是对单模像的识别，未假定普通顶标号不同，也不要求逆向输入满足类似限制。

确实，稳定正交及检测由逆等价给出，非投射模去掉投射项后的逆像有单子模，这样的单子模包含稳定非零。$\nu$ 保持整族见本组 work/additive-intervals 第 1 节及 StAR-orbitcount 第 1 节。也可先删去孤立稳定对象所在的根基平方零块，在其余部分用极小右弱核恢复 $\Omega$ 的对象，几乎消失箭恢复 $\Omega\nu$。孤立块的对象本来就是单模全族。实际 Morita 型下也可直接用三角等价。以下不要求取角后还有给定的稳定等价。

## 2　按顶收集全部到正则模的箭

写 $X_i=P_{x_i}/N_i$，其中 $0\ne N_i\subseteq Je_{x_i}$。取右理想
\[
 U_i=\{u\in e_{x_i}B:N_i u=0\}=\operatorname{Hom}_B(X_i,B)
                       \subseteq e_{x_i}J .
\]
等号指在指定生成元上取值。像落入根基，因为满到不可分解投射的箭必分裂。在同一坐标上有
\[
 \mathcal P(X_i,V)=U_i V,\qquad
 \mathrm H(X_i,V)=\{z\in e_{x_i}V:N_i z=0\}/U_i V .                 \tag{2}
\]
迹为根基恰好给出
\[
                        \sum_{i:x_i=x} U_i=e_x J .                 \tag{3}
\]
事实上所有 $B U_i$ 之和为 $J$。模 $J^2$ 后左端点为 $x$ 的项只用 $x_i=x$，再对右模用 Nakayama 引理。无半单块，故每个顶都有标号。若一个顶恰有一个标号，则 (3) 使 $N_iJ=0$，从而 $N_i=\operatorname{soc}P_x$。反过来只要有一个 $X_i=P_x/\operatorname{soc}P_x$，其余同顶项都会是它的商，商映射在顶非零，违背稳定正交。

还用到
\[
 p_{ij}:=\dim\mathcal P(X_i,X_j)=\dim\mathcal P(X_j,\nu X_i).
                                                                    \tag{4}
\]
这是投射 Nakayama 对偶。取覆盖接内射包 $f_i:P_{x_i}\to I_i$，$\mathcal P(X_i,X_j)$ 的维数是 $\operatorname{Hom}(I_i,X_j)\to\operatorname{Hom}(P_{x_i},X_j)$ 的秩。对偶后是 $\operatorname{Hom}(X_j,\nu P_{x_i})\to\operatorname{Hom}(X_j,\nu I_i)$ 的秩，即右端。

## 3　两个生成性检验

**两层检验。** 如果所有 $U_i$ 都不包含于 $J^2$，就有一个 $N_b\subseteq J^2$，或已有 $X_b=P_{x_b}/\operatorname{soc}P_{x_b}$。

若某 $J^2e_x=0$，则 $Je_x=\operatorname{soc}P_x$，顶在该点的标号已满足 (1)。以下可设每个 $J^2 e_x\ne0$。假设每个 $N_i$ 在 $J/J^2$ 也有非零像。构造 $J^2 V=0$ 的表示，逐顶点取上、下各一维，根基按各箭空间上的线性泛函把上层送入下层。可同时要求在各 $N_i$ 的像上至少有一个非零值，各 $U_i$ 的像上至少有一个非零值。这里逐角取值，坏条件为有限多个真线性子空间。由 (2)，每个标号只能映入所在顶点的下层，这一维又全经投射分解，故全部稳定同态为零。$V$ 非投射，因为每顶都有上层，任何不可分解投射都不被 $J^2$ 杀掉。这与检测性矛盾。

**逐角饱和。** 若 $N_i\supseteq J^2e_x$，$x=x_i$，则 $N_i/J^2e_x$ 在每个顶点都是 $Je_x/J^2e_x$ 的零空间或整个分量。若
$J^3e_x\subseteq N_i\subseteq J^2e_x$，则 $N_i/J^3e_x$ 在 $J^2e_x/J^3e_x$ 中也有这个性质。

统一取 $d=1,2$，在 $J^d e_x/J^{d+1}e_x$ 各顶点按给定维数改变 $N_i$，记新核为 $N$，新商为 $V$。任意这样的分次子空间都给出子模。因为 $N$ 同维非零，$V$ 为非投射的单顶模。在 $V=X_i$ 处，对所有 $j$ 有
\[
               \operatorname{Hom}_B(X_j,JV)=\mathcal P(X_j,V).
\]
左边视为到 $V$ 的箭。投射因子化都进根基，异标号用稳定正交，同标号则除去标量恒等后的箭才可能进根基。左边维数上半连续，右边由 (2) 的矩阵秩下半连续，故在一个非空开集上仍同时相等。这里可在 Grassmann 簇的仿射图内选商基和根基基。

检测性迫使有一支在顶非零的 $X_j\to V$，必有 $x_j=x$，且 $N_j c\subseteq N$，其中 $c$ 是 $e_x B e_x$ 的单位。故 $N_j\subseteq J^d e_x$，又 $N_j(c-c_0e_x)\subseteq J^{d+1}e_x$，$c_0$ 为非零的顶标量。因此条件恰为 $N_j\subseteq N$，它是闭条件。在原点 $j\ne i$ 均不满足，可从开集再去掉这些闭子集。于是只能 $N_i\subseteq N$，同维给 $N_i=N$。一族 Grassmann 簇的乘积不可约，若有一个分量可非平凡变化就不可能在一个非空开集上恒定。这证明逐角饱和。

## 4　根基四次为零时必出现一个去底投射

现在 $J^4=0$，故 $J^3\subseteq\operatorname{soc}B$，所有无投射项的模都被 $J^3$ 杀掉。记 $s_i(y)=[\operatorname{soc}X_i:T_y]$。可排除已出现去底投射的情形。所有 $X_i$ 都非单，因为若有单模，同顶的其余项到它的满射稳定非零，故该顶只有一个标号，用 (3) 即得去底投射。

**排除 $U_i\subseteq J^2$。** 设存在这样的 $i$，写 $x=x_i$。将 $X_i$ 嵌入 $B$ 的有限直和，生成元的每个分量都在 $J^2$，所以 $J^2X_i=0$。对任意 $j$，(2) 给出 $U_iX_j\subseteq\operatorname{soc}X_j$。反过来，从顶到底的每支箭都经投射分解。同标号时用此箭幂零，异标号时用稳定正交。又因 $\nu X_i$ 的根基半单，所有到它的投射因子化都进底。由 (4)
\[
                         s_j(x)=p_{ij}=s_i(\pi x_j).              \tag{5}
\]
若 $e_y J e_x/e_y J^2 e_x\ne0$，由 (3) 存在顶为 $y$ 的标号 $k$ 使 $U_k e_x$ 非零于这个箭空间。这要求 $s_k(\pi x)>0$。否则到 $P_x$ 的箭沿 $X_k\hookrightarrow I_k$ 延拓后，$I_k$ 没有 $P_x$ 直和项，延拓的像落入 $JP_x$。因 $X_k\subseteq J I_k$，原像只能在 $J^2P_x$ 中。取 $X_j=\nu X_k$ 代入 (5) 得 $s_i(y)>0$。

对这个长二层的 $X_i$，根基就是底。由第 3 节第一种饱和，每个有发箭的分量都被完整保留。因此 $N_i=J^2 e_x$。以下也适用于它。

**处理 $N_b\subseteq J^2$。** 上一段若出现 $U_i\subseteq J^2$，就取 $b=i$，否则用两层检验。写 $x=x_b$。因 $J^3 e_x\subseteq N_b$，第 3 节第二种饱和可用。又 $N_b$ 杀掉每个 $JX_j$，所以
\[
                        U_b X_j=e_x J X_j\quad\text{对所有 }j.       \tag{6}
\]
这是因为任取 $e_xJX_j$ 中的向量都给出 $X_b\to JX_j$，这类箭都经投射分解。

要证 $e_x J e_y\subseteq U_b$，逐个固定 $y$。对 $a\in e_xJ e_y$，乘积 $N_b a$ 只能在 $J^3e_y\subseteq T_{\pi y}$，故只需看 $e_{\pi y}N_b$。若此分量在模 $J^3$ 后为零，就已得到结论。否则逐角饱和给
\[
                          e_{\pi y}N_b=e_{\pi y}J^2e_x .
\]
从而 $J^2 U_b e_y=0$。对于顶为 $y$ 的所有 $X_j$，$U_b e_y$ 将生成元送入底，因为 $JU_b e_y\subseteq\operatorname{soc} B$。$U_b$ 作用在 $JX_j$ 上也只进底。结合 (6) 有 $e_x J X_j\subseteq\operatorname{soc} X_j$。于是 $JaX_j=0$。对顶不为 $y$ 的标号，$e_y X_j\subseteq J X_j$，仍有 $JaX_j=0$。

对所有标号结论合在一起给 $JaJ=0$，因为迹为 $J$。于是 $J^2a=0$，确实 $Ja$ 在右底中，自入射代数的左右底一致。故 $N_b a=0$。这证明了每个角上的所需包含。

由此 $U_b=e_xJ$，得 $N_b=\operatorname{soc}P_x$。这一步具体使用了所有 $X_j$ 的乘法并同时使用迹条件。

## 5　删去已识别的顶

回到任意 Loewy 长度。令 $P$ 为已经满足 (1) 的顶点集，即恰好有一个标号的顶点集。它在 $\pi$ 下封闭。令 $e$ 为余下顶点的幂等元之和，若 $e=0$ 已完成。记 $R=eBe$。它是基本自入射代数，顶到底置换为 $\pi$ 的限制，$J_R=eJe$。可取限制到 $R$ 的 Frobenius 型，因 $e$ 受 Nakayama 自同构保持，配对仍非退化。每个剩余的 $P_x$ 的底保留在 $eP_x$ 的根基中，所以 $R$ 没有半单块。

对所有剩余标号，$N_i=\Omega_B X_i$ 的顶、底都只在剩余点上。底是 $T_{\pi x_i}$。对 $x\in P$，有
\[
 \operatorname{Hom}_B(N_i,T_{\pi x})
 =\mathrm H(N_i,T_{\pi x})\simeq
               \mathrm H(X_i,P_x/\operatorname{soc}P_x)=0 ,
\]
这里到单模的箭没有非零的投射因子化。故 $N_i$ 的顶也满足要求。$eX_i$ 是 $R$ 上顶仍为 $x_i$ 的非投射模，$\Omega_R(eX_i)=eN_i$，因为投射覆盖取角后仍极小且核含保留的单底。

给出所用的取角论证。对 $R$ 模 $V$ 取
\[
 cV=\operatorname{im}\big(Be\otimes_R V\to\operatorname{Hom}_R(eB,V)\big),
 \qquad be\otimes v\longmapsto [u\mapsto ube\,v].
\]
它的顶底都在 $e$ 上，取角给回 $V$。反过来，顶底均在 $e$ 上的 $M$ 同构于 $c(eM)$，因为诱导的求值满、到余诱导的箭单。取角在这类模间全忠实，任何 $R$ 箭施 $c$ 就给出提升，唯一性由源端受 $e$ 生成。取角还给出
\[
                  \mathrm H_B(cV,cW)\simeq \mathrm H_R(V,W).        \tag{7}
\]
事实上过投射到 $cW$ 的箭都可经它的投射覆盖分解，覆盖只用 $Be$ 的直和项。反向用 $c(Re_x)=Be_x$。特别地，非投射 $V$ 给出非投射 $cV$。

由 (7) 及 $\Omega$ 的稳定自等价，$eX_i$ 两两稳定正交，稳定端环仍为 $k$。验证检测性时先用整族 $\Omega_B X_i$ 检测 $cV$。被删的标号移位后是 $T_{\pi x}$，它们到 $cV$ 没有普通非零箭，因为 $cV$ 的底只在 $e$ 上。所以 $eN_i$ 检测全部非投射 $R$ 模，再同时移回就得到 $eX_i$ 的检测性。Nakayama 封闭性由取角与扭转相容。最后在剩余的顶 $x$ 上，全部 $U_i e$ 都给 $eX_i$ 到 $R$ 的箭。由 (3) 其和为 $e_x J e$，故迹仍是整个根基。

现在若 $J^4=0$，则 $J_R^4=0$。若还有顶点未删，第 4 节会在 $R$ 上再找出一个去底投射，故这个顶点在剩余族中只有一个标号。取角没有改变顶或合并标号，它在原族中也只有一个，已属于 $P$，矛盾。这就证明了 (1)。

**适用边界。** 结论比单顶单底的满迹判据少一个单底假设。未证明每个输入能同时满足单顶、满迹、$J^4=0$。更长的情形里 $U_i\subseteq J^2$ 不再保证 $J^2X_i=0$，$N_b\subseteq J^2$ 也未必杀 $JX_j$。
