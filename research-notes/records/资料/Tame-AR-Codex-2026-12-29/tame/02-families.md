# 参数族审计与整系数 Euler 配对的计数界限

本文使用代数闭域 $k$、有限维右模与从左至右的路径乘法。$\mathcal T_\Lambda=\underline{\mathrm{mod}}\,\Lambda$ 是自入射代数 $\Lambda$ 的稳定模范畴，$\Sigma=\Omega^{-1}$。$K_0(\mathcal T_\Lambda)$ 取三角关系。箭图和群之间不附加对象标记。

**结论。** 交接稿的 $18,24$ 及完整参数族通过复核。这里再给出两个独立结论。

1. 对任意连通的 $2$-正则三角剖分箭图，即便有 $f$ 固定环，整数斜矩阵 $Q-Q^{\mathsf T}$ 的非零 Smith 因子只可能是 $1,2$。两个重数可由 $n+b$ 与 $n-d$ 精确计算，$n$ 是顶点数，$b$ 是 $f$ 固定环数，$d$ 是 $g$ 轨道数。
2. 存在单模数为 $12,10$ 的一对非多项式增长 tame 对称四周期代数。其稳定 AR 平移箭图同构，且带完整整数 Euler 配对的稳定 Grothendieck 群等距同构。两者双模稳定中心不同。这个例子排除了只靠平移箭图及无对象标记的 $(K_0,\chi)$ 求单模数的路线，没有给出两稳定范畴之间的加性等价。

## 一　整数斜矩阵的 Smith 形

令 $V$ 为顶点集，$E$ 为箭集，$s,t:E\to V$ 分别取源和靶。每点有两支出箭、两支入箭，重箭按位置区分。置换 $f:E\to E$ 满足 $f^3=1$、$s(f\alpha)=t(\alpha)$。$\bar\alpha$ 为与 $\alpha$ 同源的另一箭，$g\alpha=\overline{f\alpha}$。$Q_{uv}$ 为从 $u$ 到 $v$ 的箭数，$L=Q-Q^{\mathsf T}$。删除任意自环或若干整对反向箭不改变 $L$。$d$ 和 $b$ 均指删除前的数据。按右模约定，交接稿中的 Euler 矩阵是 $-L$。

**命题。** 若 $n=|V|$、$d=|E/\langle g\rangle|$、$b=|\{\alpha:f\alpha=\alpha\}|$，则
\[
 \mathrm{SNF}(L)=\operatorname{diag}(1^\rho,2^{n-d-\rho},0^d),
 \qquad \rho=2(n+b)/3-2 .
\]
指数表示重复次数。

**证明，第一步。** 对 $g$ 轨道 $O$ 和顶点 $v$，令 $N_{Ov}=|\{\alpha\in O:s\alpha=v\}|$。记 $[\alpha]$ 为 $\alpha$ 的 $g$ 轨道。定义
\[
 H:\mathbb Z^V\longrightarrow\mathbb Z^E,\qquad
 (Hx)_\alpha=x_{s\alpha}+x_{s(f\alpha)}-x_{s(f^2\alpha)} .
\]
任意 $r\in\mathbb Z^d$ 满足 $(N^{\mathsf T}r)_{s\alpha}=r_{[\alpha]}+r_{[\bar\alpha]}$。在 $s\alpha,s(f\alpha),s(f^2\alpha)$ 上，三组轨道依次为
$([\alpha],[f^2\alpha]),([f\alpha],[\alpha]),([f^2\alpha],[f\alpha])$，允许重复。因此
\[
 (HN^{\mathsf T}r)_\alpha=2r_{[\alpha]}.
\]
这说明 $N$ 在 $\mathbb Q$ 上行满秩，固定环处也成立。

**第二步。** 因 $g^{-1}\alpha=f^2\bar\alpha$，两支入箭为 $f^2\alpha,f^2\bar\alpha$，故
\[
 (Hx)_\alpha-(Hx)_{g^{-1}\alpha}
 =x_{s(f\alpha)}+x_{s(f\bar\alpha)}
 -x_{s(f^2\alpha)}-x_{s(f^2\bar\alpha)}=(Lx)_{s\alpha}.
\]
沿每条 $g$ 圈求和，得到 $NL=0$。反过来，给定 $y\in\ker_{\mathbb Z}N$，每个 $g$ 轨道上 $\sum_{\alpha\in O} y_{s\alpha}=0$，所以逐圈选取整数 $h_\alpha$ 满足
\[
 h_\alpha-h_{g^{-1}\alpha}=y_{s\alpha}.
\]
在 $\alpha,\bar\alpha$ 处相减可见 $h_\alpha+h_{f^2\alpha}=h_{\bar\alpha}+h_{f^2\bar\alpha}$。故可无歧义地令 $x_{s\alpha}=h_\alpha+h_{f^2\alpha}$。直接代入得
\[
 (Hx)_\alpha=(h_\alpha+h_{f^2\alpha})+
 (h_{f\alpha}+h_\alpha)-(h_{f^2\alpha}+h_{f\alpha})=2h_\alpha.
\]
因而 $Lx=2y$。于是
\[
 2\ker_{\mathbb Z}N\ \subseteq\ L\mathbb Z^V\
 \subseteq\ \ker_{\mathbb Z}N .
\]
商群 $\mathbb Z^V/\ker N\simeq\operatorname{im}N$ 无扭，故 $L$ 秩为 $n-d$，余核扭部被 $2$ 消去。

**第三步。** 设有 $a$ 个 $f$ 轨道，$3(a-b)+b=2n$，故 $a=2(n+b)/3$ 为偶数。令 $M$ 为以 $f$ 轨道取代 $g$ 轨道后按 $N$ 的规则得到的模 $2$ 矩阵。一个三元组中两个不同顶点之间的箭数等于两者出现次数的乘积，固定环不贡献非对角元。每列总出现次数为 $2$，所以 $M^{\mathsf T}M=L\bmod 2$。把每个 $f$ 轨道当作点，每个 $v$ 的两次出现相连，得到连通无向多重图，允许环。沿路径加列得到所有 $e_i+e_j$，于是
\[
 \operatorname{im}M=\mathbf 1^\perp,\qquad
 \ker M^{\mathsf T}=\langle\mathbf 1\rangle\subseteq\operatorname{im}M .
\]
最后一个包含使用 $a$ 为偶数。因此 $\operatorname{rank}_{\mathbb F_2} L=a-2=\rho$，恰为非零 Smith 因子中 $1$ 的重数。命题得证。

## 二　原族与带固定环的新族

记一个三元组 $p q z$ 为 $p\to q\to z\to p$ 及三箭上的循环 $f$，一元组 $(a)$ 为 $a$ 上的 $f$ 固定环。初始面为
\[
 xyz,\quad xyw,\quad pqw,\quad pqz.
\]
两个 $g$ 轨道的源序列是 $xywpqw$ 和 $yzpqzx$。每次把最后一个三元组的三个字母依出现次序局部改称 $p,q,z$。其余新字母与全部旧字母不同，并在本次替换中彼此不同。下表每条通路从原入口到原出口列出顶点，包含终点。

| 操作 | 替换后的面，依次列出 | 从 $p,q,z$ 出发的三段通路 | 新的内部 $g$ 圈 |
|---|---|---|---|
| $H$ | $pqu,uzv,va\ell,\ell bt,tab$ | $pq,\ quz,\ zvabt a\ell bt\ell vup$ | 无 |
| $A$ | $pab,qca,zbc$ | $paq,\ qcz,\ zbp$ | $abca$ |
| $B$ | $(a),pab,qzb$ | $paabq,\ qz,\ zbp$ | 无 |

逐个入口检查，在每个中间顶点转到该点的另一支箭，即得到表中通路。$H,A,B$ 的通路连同内部圈分别使用 $15,9,7$ 支箭，恰耗尽替换区。特别地 $B$ 中从 $p$ 到达 $a$，先走固定环，再由 $a$ 到 $b$，接着沿 $qzb$ 的最后一箭到 $q$。$qzb$ 仍是三个互异字母组成的最后一面，可继续替换。三段外接通路均保持原出口且不缩短，所以旧圈不分裂也不合并。每个新字母均出现两次，连通性不变。所有非固定三角的三个字母互异，所有 $g$ 圈长度至少为 $3$。

设非空替换字 $W$ 中 $H,A,B$ 的次数分别为 $h,a_0,b$。于是
\[
 n=6+6h+3a_0+2b,\qquad d=2+a_0,\qquad n-d=4+6h+2(a_0+b).
\]
令 $\Lambda_W$ 为权和参数全为 $1$ 的加权曲面代数。若 $\alpha$ 所在 $g$ 圈长为 $l_\alpha$，记 $A_\alpha,B_\alpha$ 为从 $\alpha$ 出发依 $g$ 顺序的长度 $l_\alpha-1,l_\alpha$ 路径。关系是
\[
 \alpha f\alpha=A_{\bar\alpha},\qquad
 \alpha(f\alpha)g(f\alpha)=0.
\]
这里 $\alpha f\alpha$ 表示 $\alpha$ 后接 $f(\alpha)$。按 [Erdmann–Skowroński 的 Theorem 4.11 及 Definition 5.1](https://arxiv.org/pdf/1703.02346#page=21)，三角剖分箭图的实现与此定义适用。由于所有加权圈长至少为 $3$，没有虚箭，关系理想可容许。非空替换给 $n\ge8$，排除六点四面体。由 [同文 Theorems 1.1–1.2](https://arxiv.org/pdf/1703.02346#page=4)，每个 $\Lambda_W$ 是连通、基本、非多项式增长 tame 对称四周期代数。各点至少有一支出箭，因此各单模均非投射，$s(\Lambda_W)=n$。这些文献输入只用无虚箭的版本。

## 三　稳定 AR 平移箭图及管间态射

各 $\Lambda_W$ 的 $\tau\simeq\Omega^2$，且 $\Omega^4\simeq1$。由 [Erdmann–Skowroński, Proposition 2.3](https://arxiv.org/pdf/1703.02346#page=7)，稳定分支全为稳定管，秩只能取 $1,2$。下述计数独立于 $W$。

支撑在 $x,y$ 的商保留两支 $x\to y$，没有关系，故是 Kronecker 代数 $K$。把 $K$ 模视为 $\Lambda_W$ 模不改变 Hom。扩张的中项在其余顶点的分量为零，所以 $\operatorname{Ext}^1$ 也不变。令 $R=k[u,v]$，$R_i$ 为 $i$ 次齐次式空间。取
\[
 P_c=(R_{c-1}\ \substack{\xrightarrow{\ u\ }\\[-2pt]\xrightarrow{\ v\ }}\ R_c)
 \quad(c\ge1),\qquad
 T_\lambda=(k\ \substack{\xrightarrow{\ 1\ }\\[-2pt]\xrightarrow{\ \lambda\ }}\ k)
 \quad(\lambda\in k).
\]
这两类表示均由 $x$ 分量生成，根基仅支撑在 $y$。对 $P_c\to P_e$，设 $u^{c-1-i}v^i$ 在 $x$ 分量的像为 $h_i$，则 $v h_i=u h_{i+1}$，$0\le i<c-1$。因 $u,v$ 互素，$h_i=u^{c-1-i}v^i h$，其中 $h\in R_{e-c}$，负次数空间为零。$y$ 分量由两支箭的像确定。因此 $\dim\operatorname{Hom}(P_c,P_e)=\max(e-c+1,0)$，各 $P_c$ 是砖。$T_\lambda$ 也是砖，互异参数间的 Hom 均为零。这些砖都非投射，因为它们的顶均为 $S_x$ 的非零直和，而唯一以 $S_x$ 为顶的不可分解投射模 $e_x\Lambda_W$ 还支撑在其余点上。

Kronecker Euler 形在 $(c,c+1)$ 的值是 $c^2+(c+1)^2-2c(c+1)=1$，故 $\operatorname{Ext}^1(P_c,P_c)=0$。若 $\tau P_c\simeq P_c$，AR 对偶使稳定恒等给出非零自扩张，矛盾。因此所有 $P_c$ 落在秩 $2$ 管中。[Chan–Liu–Zhang, Lemma 3.1 及 Remark 3.2](https://arxiv.org/pdf/1909.04440#page=7) 保证同管同射线上准长相差偶数的不同对象有双向非零稳定 Hom，分别由上行及下行截面路给出。每个秩 $2$ 管只有两条从管口出发的射线，按射线及准长奇偶分四组。每组最多含一个 $P_c$，故秩 $2$ 管无穷多。由 [Crawley–Boevey 的 Theorem D，见 Chen 等的引述](https://arxiv.org/pdf/2611.41684#page=3)，每个维数中仅有限多个非齐次不可分解模，故秩 $2$ 管恰有 $\aleph_0$ 个。

同一齐次性定理说明除有限个 $T_\lambda$ 外均落在秩 $1$ 管。秩 $1$ 管中任意两不同点间存在非零截面路复合，故互异的 $T_\lambda$ 不落入同一管。基域无限，所有有限维模同构类的基数至多为 $|k|$。因此秩 $1$ 管恰有 $|k|$ 个，包含 $k$ 可数的情形。

此外，上述砖之间经投射分解的映射为零。因为源无投射项，映到任一不可分解投射的像均在根基内，否则满射分裂。经投射的复合落在靶的根基，源由 $x$ 生成而靶的根基在 $x$ 分量为零，故复合为零。若 $T_\lambda$ 齐次，$\underline{\operatorname{Hom}}(P_c,T_\lambda)$ 是由 $(1,\lambda)$ 处求值张成的一维空间。任给 $m\ge1$，可取递增下标 $c=c_0<\dots<c_m$，对应 $P_{c_i}$ 分属不同的管。每步乘 $u^{c_{i+1}-c_i}$，再在 $(1,\lambda)$ 处求值，所得复合仍为原求值映射。跨管映射全属稳定范畴的无限根基 $I=\bigcap_{j\ge1}\operatorname{rad}^j$，因为相邻根基层之商由不可约态射路径张成。因此 $\bigcap_{m\ge1}I^m(P_c,T_\lambda)=\underline{\operatorname{Hom}}(P_c,T_\lambda)$，交接稿的该项结论通过。

## 四　稳定 Grothendieck 群及其整数配对

由 [Erdmann–Skowroński, Lemma 5.5 与 Corollary 5.6 的证明](https://arxiv.org/pdf/1703.02346#page=23)，$e_v\Lambda_W$ 的基由 $e_v$、两支出箭的所有非空真 $g$ 前缀和公共底路径 $\omega_v=B_\alpha=B_{\bar\alpha}$ 组成。把 $e_v,\omega_v$ 分别计成两条完整回路的终点，得到 Cartan 矩阵 $C=N^{\mathsf T}N$。

把 $g$ 轨道视作点、原顶点视作连接其两次出现的边。所得无向图连通，因为每支箭的源和靶均与该箭所在的 $g$ 轨道关联。$w$ 在初始第一圈出现两次，所有替换保持旧圈，故这个图有环边。环边贡献 $2e_i$，沿边 $e_i+e_j$ 求出 $2e_j=2(e_i+e_j)-2e_i$ 及 $e_j-e_i$。因每列坐标和为 $2$，
\[
 N\mathbb Z^n=D_d=\{r\in\mathbb Z^d:\textstyle\sum r_i\in2\mathbb Z\}.
\]
提升 $D_d$ 的一组整数基并添加 $\ker N$ 的基，得 $\mathbb Z^n$ 的整数基。在此基下 $C$ 合同于 $D_d$ 的 Gram 矩阵直和 $n-d$ 阶零块。普通模的 Grothendieck 群由单模自由生成，取稳定三角关系等价于杀去投射类，故
\[
 K_0(\mathcal T_{\Lambda_W})\simeq
 \operatorname{coker}C\simeq
 \mathbb Z^{n-d}\oplus D_d^*/D_d.
\]
用 $2e_i$ 和 $e_i-e_j$ 测试内积得 $D_d^*=\mathbb Z^d+\mathbb Z w_0$，其中 $w_0=(1/2,\dots,1/2)$。群 $D_d^*/D_d$ 的阶为 $4$。若 $d$ 偶，$e_1,w_0$ 分别给出独立的二阶类，若 $d$ 奇，$w_0$ 的类阶为 $4$。因此
\[
 \mathrm{SNF}(C)=
 \begin{cases}
 (1^{d-2},2,2,0^{n-d}) & d\text{ 偶},\\
 (1^{d-1},4,0^{n-d}) & d\text{ 奇}.
 \end{cases}
\]
这个计算还给出 $d$ 偶时判别二次型在三个非零类 $e_1,w_0,w_0-e_1$ 上的范数模 $2\mathbb Z$ 分别为 $1,d/4,d/4$。

在对称四周期情形，$\chi(X,Y)=\sum_{i=0}^3(-1)^i\dim_k\mathcal T_{\Lambda_W}(X,\Sigma^iY)$ 在单模基上的矩阵为 $-L$。因 $NL=0$ 以及 $L^{\mathsf T}=-L$，$LC=CL=0$。$\chi$ 在 $K_0$ 的扭部上为零，自由商秩等于 $L$ 的有理秩 $n-d$。自然满射 $\mathbb Z^n\to K_0/\mathrm{tors}$ 的核是 $\ker_{\mathbb Z}L$，因为两者在 $\mathbb Q$ 上维数相同且均为饱和子格。故自由商上非退化交替型的 Smith 因子恰为 $L$ 的全部非零因子。

为说明从 Smith 形到交替型等距没有遗漏，取整数自由格 $F$ 上非零交替型 $\psi$，选择 $u,v\in F$ 使正值 $c=\psi(u,v)$ 最小。对任意 $z\in F$，$\psi(u,z),\psi(v,z)$ 都被 $c$ 整除，否则整除取余得到更小正值。因此
\[
 z'=z-\frac{\psi(z,v)}c u-\frac{\psi(u,z)}c v
\]
与 $u,v$ 都正交。这样分出一个交替块 $\left(\begin{smallmatrix}0&c\\-c&0\end{smallmatrix}\right)$。若正交补中有 $z,w$ 使 $\psi(z,w)$ 不被 $c$ 整除，考虑 $\psi(u+z,w+tv)=\psi(z,w)+tc$ 同样矛盾。对正交补迭代即得各块系数依次整除，每个系数恰出现于 Smith 形两次。最后，有限生成阿贝尔群到其自由商的满射可分裂。自由商等距同构配上任意扭部同构，给出带 $\chi$ 的整个群的等距同构。

## 五　普通中心和双模稳定中心

写 $\Lambda=\Lambda_W$，$\mathcal B$ 为固定环的集合，$|\mathcal B|=b$。本节只对前述两族的权和参数全为 $1$、无非固定自环、全部圈长至少为 $3$ 的情形断言
\[
 Z(\Lambda)=k1\oplus\bigoplus_{v\in V}k\omega_v
             \oplus\bigoplus_{\delta\in\mathcal B}k\delta^2,
 \qquad (\operatorname{rad} Z(\Lambda))^2=0 .
\]

**证明。** 中心元 $z$ 与所有 $e_v$ 交换，只含返回基路径。除 $e_v,\omega_v$ 外，返回基路径 $U$ 必为某一圈在顶点 $v$ 两次出现之间的非空真段。若 $U$ 的互补段长度为 $1$，互补段是固定环 $\delta$，这时 $U=A_{\bar\delta}=\delta^2$。该元与 $\delta$ 交换，乘另一出箭 $g\delta=\bar\delta$ 为零。若 $\gamma$ 是另一入箭，则 $g\gamma=\delta$，故 $\gamma\delta^2=\gamma(g\gamma)f(g\gamma)=0$，用上文 Lemma 5.5。于是 $\delta^2$ 确为中心元。

若互补段长度至少为 $2$，记它的首箭为 $\beta$，则 $\beta$ 不是自环。否则 $\beta$ 是 $v$ 上固定环，沿 $g$ 走一步已再次到 $v$，与互补段长度矛盾。$U\beta$ 是非零真前缀，首箭不是 $\beta$。在等式
\[
 (e_vze_v)\beta=\beta(e_{t(\beta)}ze_{t(\beta)})
\]
中，左边 $U\beta$ 的系数恰为 $U$ 的系数。因为另一真返回段长度至少为 $2$，接 $\beta$ 时在末尾转向 $f$，由 $\gamma(g\gamma)f(g\gamma)=0$ 消失。右边以 $\beta$ 开始乘真返回段，若接 $g$ 则仍以 $\beta$ 为首箭或到达底路径。若接 $f$，且该段长度至少为 $2$，则由 $\beta(f\beta)g(f\beta)=0$ 消失。长度 $1$ 的返回段只能是固定环，不可能等于非自环 $\beta$ 的 $f$ 后继。故右边无 $U\beta$ 项，$U$ 的系数为零。比较各箭的系数，连通性迫使 $e_v$ 的系数都相等。各 $\omega_v$ 被根基左右消去，$\delta^3=\omega_{s\delta}$，不同固定环位于不同顶点。因此中心根基平方为零。

再独立验证投射中心公式。取对称迹 $\varphi:\Lambda\to k$ 和对偶基 $u_i,u_i^*$，满足 $\varphi(u_i^*u_j)=\delta_{ij}$。投射双模均为若干 $\Lambda\otimes_k\Lambda$ 的直和项，外侧为双模作用。识别
\[
 \Lambda\otimes_k\Lambda\longrightarrow\operatorname{End}_k(\Lambda),
 \qquad x\otimes y\longmapsto [t\mapsto x\varphi(yt)].
\]
双模映射 $\Lambda\to\Lambda\otimes_k\Lambda$ 在 $1$ 的像须对应与所有左乘交换的算子，恰是右乘某个 $c\in\Lambda$，其张量为 $\sum_i u_i c\otimes u_i^*$。反向双模映射形如 $x\otimes y\mapsto xby$。所以全部经投射双模分解的中心元恰为
\[
 \operatorname{im} H_\varphi,\qquad H_\varphi:\Lambda\to Z(\Lambda),\quad a\mapsto\sum_i u_i a u_i^*.
\]
迹恒等式 $\varphi(H_\varphi(a)b)=\operatorname{Tr}_k(x\mapsto bxa)$ 来自逐个对偶基求矩阵对角和。$a$ 或 $b$ 属根基时算子幂零，故 $H_\varphi$ 杀去根基且像落在双侧底。取 $a=e_v,b=e_w$，得到 $\dim e_w\Lambda e_v$ 在 $k$ 中的值。由迹非退化，映射的秩等于 $\operatorname{rank}_k C$。故
\[
 Z^{\mathrm{st}}(\Lambda)=\underline{\operatorname{End}}_{\Lambda^e}(\Lambda)
 \simeq k\oplus V_0,\qquad
 V_0^2=0,\qquad \dim V_0=n+b-\operatorname{rank}_k C .
\]
此处只比较双模不变量，不假设普通加性稳定等价保持该代数。

## 六　两组具体结论和数值交叉检查

**原族。** 取 $W=H^{2(r-j)}A^{6j}$，$r\ge1,\ 0\le j\le r$。则
\[
 n=6+12r+6j,\quad d=2+6j,\quad b=0,\quad \rho=2+8r+4j.
\]
各组 $K_0$ 均为 $\mathbb Z^{4+12r}\oplus(\mathbb Z/2)^2$。双模稳定中心根基维数在特征非 $2$ 时为 $4+12r$，特征 $2$ 时为 $6+12r$。下表列出 $r=1$ 的完整结果。

| $W$ | $n$ | 圈长 | $\mathrm{SNF}(C)$ | $\mathrm{SNF}(L)$ | $\dim Z$ |
|---|---:|---|---|---|---:|
| $HH$ | 18 | $6,30$ | $2,2,0^{16}$ | $1^{10},2^6,0^2$ | 19 |
| $A^6$ | 24 | $7,11,6,6,6,5,4,3$ | $1^6,2,2,0^{16}$ | $1^{14},2^2,0^8$ | 25 |

原族固定 $r$ 时，$j$ 不同则 $\rho$ 不同。因此在可从加性范畴恢复 $\chi$ 的四周期条件下，不存在不同 $j$ 之间的加性稳定等价。若要求保留判别二次型，$j$ 在同一个模 $4$ 的剩余类时 $d$ 模 $8$ 一致，故二次型也一致。

**新族。** 取任意长度 $m\ge1$ 的 $A,B$ 替换字，$b$ 是 $B$ 次数。则
\[
 n=6+3m-b,\qquad d=2+m-b,\qquad n-d=4+2m,\qquad
 \rho=2+2m.
\]
固定 $m$ 及 $b$ 的奇偶性，稳定平移箭图和带 $\chi$ 的稳定 $K_0$ 均相同。配对的非零 Smith 因子为 $1^{2+2m},2^2$。单模数随 $b$ 改变。

| $W$ | $n$ | $b$ | 圈长 | $\mathrm{SNF}(C)$ | $\mathrm{SNF}(L)$ |
|---|---:|---:|---|---|---|
| $AA$ | 12 | 0 | $7,10,4,3$ | $1^2,2,2,0^8$ | $1^6,2^2,0^4$ |
| $BB$ | 10 | 2 | $10,10$ | $2,2,0^8$ | $1^6,2^2,0^2$ |

$AA,BB$ 的双模稳定中心根基维数在特征非 $2$ 时分别为 $8,10$，在特征 $2$ 时分别为 $10,12$。$A^8,B^8$ 则分别给出 $n=30,22$ 及 $d=10,2$，连 $D_d$ 判别二次型也相同。所有这些比较都没有构造稳定等价。结论只排除了由上述无对象标记的不变量直接计数，仍可研究各个对象的实际 $K_0$ 类及 Hom 复合。

**程序。** 原脚本按原样执行，全部 $20$ 个参数通过。独立程序 [independent.py](../checks/outputs/independent.py) 不调用原脚本，直接用进入路径替换旧 $g$ 圈的箭位置，再逐箭验证新后继满足同源另一箭条件。程序对 Cartan 矩阵和整数斜矩阵使用稀疏整数消元，选取绝对值等于当前子矩阵元素最大公因数的主元，否则先做 Bézout 变换。原族 $1\le r\le5$ 的 $20$ 例逐项比较了有序圈长、顶点数、Cartan Smith 重数和 $\rho$，全部一致。另穷举所有长度从 $1$ 到 $8$ 的 $510$ 个 $A,B$ 替换字，均通过检查。程序只检验组合数据及整数矩阵，不代替周期、中心与管的证明。

## 七　一个不能降到稳定群的二次函数

记 $h(U,V)=\dim_k\mathcal T_\Lambda(U,V)$。在四周期对称情形，
\[
 q(U)=h(U,U)+h(U,\Sigma U)\pmod2
\]
满足 $q(U\oplus V)=q(U)+q(V)+\chi(U,V)\pmod2$，因为两项交叉 Hom 与两项交叉一次扩张正好由 Serre 对偶配成 $\chi$ 的四项。这个直和公式不足以让 $q$ 成为 $K_0$ 上的二次函数。

取循环三元组 $xxy,yzz$，其中 $x,z$ 上的自环分别记为 $\alpha,\gamma$。两者均被 $g$ 固定，另有一条长四的 $g$ 圈。给两个单点轨道重数 $4$，长四轨道重数 $1$，参数均为 $1$。各加权长度均为 $4$，三个顶点，没有虚箭或 $f$ 固定环。由上引无虚箭版本的周期定理，所得 $\Lambda$ 对称四周期。令 $S$ 为 $x$ 处单模。杀掉 $y,z$ 后，经过 $y$ 的长二路径等于 $\alpha^3$ 的关系只留下 $\alpha^3=0$，商为 $R=k[\alpha]/(\alpha^3)$。

取 $M=R/(\alpha^2)$。支撑商保持 Hom 与一次扩张。由 $0\to(\alpha^2)\to R\to M\to0$，$\operatorname{Hom}_R(R,M)$ 限制到 $(\alpha^2)$ 为零，故 $\dim\operatorname{Ext}^1_\Lambda(M,M)=\dim\operatorname{Hom}_R((\alpha^2),M)=1$。普通端环维数为 $2$。经投射分解时，只有 $P_x=e_x\Lambda$ 可非零地映到 $M$。按前缀基，$e_x\Lambda e_x$ 的基为 $e_x,\alpha,\alpha^2,\alpha^3,\alpha^4$。$M\to P_x$ 把生成元送到被右乘 $\alpha^2$ 消去的线性组合，只可能落在 $\langle\alpha^3,\alpha^4\rangle$，随后映到 $M$ 为零。因此 $q(M)=2+1=1\bmod2$，而 $q(S\oplus S)=0$。短正合列 $0\to S\to M\to S\to0$ 给出 $[M]=[S\oplus S]$。该反例排除了直接用上述奇偶公式细化稳定 $K_0$ 的做法。

