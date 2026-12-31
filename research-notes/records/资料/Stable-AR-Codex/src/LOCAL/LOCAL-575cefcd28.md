# 用单点导出商的 Hochschild 同调比较分次 Cartan 主子式

2026-12-17。研究稿。这里不要求代数自入射，也不要求所选点无环箭。采用同调次数，微分降一次。另有内部整数次数，微分保持它，所有 Koszul 符号只由同调次数给出。

## 1. 主子式

设 $R$ 为域 $k$ 上分裂基本有限维代数，有整数分次，完备本原幂等元在零次，根基齐次。取本原幂等元 $f$，置 $e=1-f$，$E=eRe$。对 $T=R,E$ 记
\[
     C_T(z)_{ij}=\operatorname{Hilb}(e_iTe_j),\qquad
     \widetilde{HH}_p(T)=
       \begin{cases}HH_p(T)&p>0,\\
         J_T/[T,T]&p=0.
       \end{cases}
\]
用右单模 $S_i$，顶在零次，$D_k$ 表示 $k$-对偶。假设
\[
       \min\deg\operatorname{Tor}_m^R(S_i,D_k S_j)
                           \longrightarrow+\infty\quad(\forall i,j),   \tag{1}
\]
零空间最低次数视为 $+\infty$。

**命题。** 若 $\widetilde{HH}_p(R),\widetilde{HH}_p(E)$ 对所有 $p\ge0$ 只在严格正内部次数非零，则
\[
 \begin{aligned}
    \operatorname{Tor}_m^R(S_f,D_kS_f)_w&=0\quad(m>0,\ w\le0),\\
    \frac{\det C_E(z)}{\det C_R(z)}
            &=(C_R(z)^{-1})_{ff}\in 1+z\mathbb Z[[z]].              \tag{2}
 \end{aligned}
\]
特别地两行列式最低次数相同，最低项系数也相同。若两组约化同调仅在非负次，结论中的 $w\le0$ 改为 $w<0$，行列式比属于 $\mathbb Z[[z]]$。此时若 $\det C_E\ne0$，则 $\operatorname{ord}_0\det C_R\le\operatorname{ord}_0\det C_E$。空角行列式取一。对 Tor 消失的断言无需 (1)。

## 2. 导出商的计算

取增广到第 $f$ 点剩余域的微分分次代数
\[
             G=R\langle h\rangle/(eh=h=he),\qquad
             |h|=1,\quad\deg h=0,\quad d h=e .
\]
该模型见 [Braun–Chuang–Lazarev, Derived localisation of algebras and modules, Proposition 9.6](https://arxiv.org/pdf/1505.01146)。其中左适当性的假设在域上成立。Hochschild 局部化的一般形式可参见 [On the Hochschild homology of singularity categories, Theorem 1](https://numdam.org/item/10.5802/crmath.318.pdf#page=3)。为固定内部次数，下文直接给出计算，不用一般局部化定理。

作为 $R$-双模复形，次数零是 $R$，第 $m\ge1$ 项为 $Re\otimes_k E^{\otimes_k(m-1)}\otimes_k eR$，微分是交替乘相邻项，第一项到零项为乘法。由两侧 bar 分辨率有三角
\[
             Re\otimes_E^{\mathbf L}eR\longrightarrow R
                      \longrightarrow G\longrightarrow .            \tag{3}
\]
故 $H_0(G)=R/ReR$ 是分裂局部代数，各 $H_m(G)$ 有限维。$Ge$ 可缩，在齐次元 $u\in Ge$ 上取 $u\mapsto(-1)^{|u|}u h$，同样 $eG$ 可缩。从 (3) 得乘法 $G\otimes_R^{\mathbf L}G\to G$ 为拟同构。具体地，张量 (3) 后第一项消失，余下的单位映射是乘法的截面。

对 (3) 作 $R\otimes_{R^e}^{\mathbf L}(-)$，得保内部次数的三角
\[
                          HH(E)\to HH(R)\to HH(G)\to .              \tag{4}
\]
这里 $HH$ 表示链复形。第一项可将上面 bar 分辨率逐项作循环商，得到 $E$ 的 Hochschild 链，映到 $HH_0(R)$ 时顶点类送到同一顶点类。第三项用双侧标量扩张，
\[
 G^e\otimes_{R^e}^{\mathbf L}R\simeq G\otimes_R^{\mathbf L}G\simeq G,
 \qquad
 G\otimes_{R^e}^{\mathbf L}R\simeq G\otimes_{G^e}^{\mathbf L}G .
\]
前式例如将 $R$ 的双模 bar 分辨率两侧换为 $G$ 即得。这里均按通常的左右双模约定作循环换序。因投射分辨率与 $G$ 都在非负同调次数，每个总次数只涉及有限多个位置。由 (4) 知在命题的严格情形，$HH(G)$ 的内部非正部分只有同调零次的一个单位类。特别是 $HH_0(E)\to HH_0(R)$ 在内部零次单射。非严格情形的 $HH(G)$ 没有负内部次数。

## 3. 对局部增广的关键观察

设 $G$ 如上，记 $\bar G$ 为增广理想。严格情形下断言
\[
                          H_*(\bar G)_{\le0}=0.                     \tag{5}
\]
先看 $H_0(G)$。它是分裂局部代数，根基模根基平方由其根基交换子商满射得到，而 $HH_0(G)=H_0(G)/[H_0(G),H_0(G)]$。故其根基的一次生成元全是严格正次，整个根基亦然。

若 (5) 失败，取最小同调次数 $m>0$ 使 $H_m(G)$ 有非正内部次数，取其中最小的内部次数 $w$。对归一化 Hochschild 链按 bar 长度 $p$ 过滤，第一页为
\[
      E^1_{p,q}=\left(H_*(G)\otimes H_*(\bar G)^{\otimes p}\right)_q ,
\]
下标 $q$ 是各因子同调次数之和。总次数为 $p+q$，微分 $d_r$ 的双次数为 $(-r,r-1)$。考察 $(0,m)$ 的内部次数 $w$。没有出微分。可能的 $d_1$ 来自 $(1,m)$，若两因子的同调次数均小于 $m$，则总内部次数严格为正。若一因子在 $m$ 次，另一因子在零次，则 $w$ 的最小性使零次因子只能为单位的倍数，而与单位的交换子为零。对 $r\ge2$，入微分来自 $(r,m-r+1)$，所有同调次数均小于 $m$，且至少一个因子在增广理想中，内部次数严格为正。故该非零类存活，与 (4) 矛盾。第一象限过滤在每个总次数有限。

非严格情形取首次负内部次数，同样先知 $H_0(G)$ 非负。此时 $d_1$ 还可能有内部零次根基参与。令 $L=H_0(G)_0$，$M=H_m(G)_w$。在 $(0,m)$ 的该次数，边界至多为 $J_L M+M J_L$。其商非零，因为 $J_L$ 幂零，两侧乘法交换。更高入微分仍没有负次来源。这就证明非严格的对应断言。

## 4. Tor 及行列式

在 $G$ 的增广模 $k$ 上，$e$ 作用为零。由 (3) 有 $k\otimes_R^{\mathbf L}G\simeq k$，故
\[
                    k\otimes_R^{\mathbf L} k
                             \simeq k\otimes_G^{\mathbf L} k.
\]
用 $G$ 的约化 bar 构造计算右边，长度 $p$ 的第一页面为 $H_*(\bar G)^{\otimes p}$，总次数另加 $p$。正总次数必须 $p\ge1$，由 (5) 得 (2) 的第一行，非严格情形同理。

最后，假设 (1) 使极小分辨率的 Euler 和逐内部次数有限，从而 $C_R$ 在 $\mathbb Z((z))$ 上可逆，逆矩阵的 $(i,j)$ 项为相应 Tor 的 Hilbert 多项式交错和。取 $(f,f)$ 项并用余子式公式即得 (2)。没有使用 $E$ 的 Tor 漂移条件，也未要求 $R/ReR$ 半单。
