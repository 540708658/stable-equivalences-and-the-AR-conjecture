# 取角的首个 Hochschild 核及对不可分解类的限制

2026-12-16。研究稿。接[单模和角间模的首次自扩张](LOCAL-d720f5486a.md) §§1–2。先不要求交换局部角，也不要求特征零。

设 $B$ 为代数闭域上的有限维基本对称代数，$f$ 为无环箭的一个本原点，$e=1-f$，$E=eBe$，$S$ 为 $f$ 处的右单模，$X=fBe$ 为右 $E$-模。假设 $X$ 为稳定砖，令
\[
        m=\min\{j>0:\operatorname{Ext}_E^j(X,X)\ne0\},\quad
        d=m+2,\qquad h=\dim\operatorname{Ext}^m_E(X,X).
\]
本篇讨论 $m<\infty$。若 $m=\infty$，前文的单射结论已覆盖全部正次数。

**定理。** 取角 $r_j:HH^j(B)\to HH^j(E)$ 在 $1\le j\le m$ 是单射，且有正合列
\[
  0\to HH^m(B)\xrightarrow{r_m} HH^m(E)\longrightarrow
        \operatorname{Ext}^m_E(X,X)\longrightarrow HH^{m+1}(B)
                               \xrightarrow{r_{m+1}}HH^{m+1}(E).       \tag{1}
\]
在此只需向量空间正合性。若 $B$ 和 $E$ 还有实际 Morita 型稳定等价，则 $r_j$ 在 $1\le j\le m$ 都是同构，而
\[
               \dim\ker r_{m+1}=\dim\operatorname{coker}r_{m+1}=h .    \tag{2}
\]
特别，在满足 (2) 时，取角并不在全部次数保持 Hochschild 上同调同构，尽管给定的等价在所有正次数给出同构。

## 1. 唯一须算的边缘映射

记 $R=B/BeB\cong D_k S\otimes_k S$，$p:B\to R$ 为商映射。用同调次数写复形，$[j]$ 表示把零次移到第 $j$ 次。取乘法的锥
\[
             Be\otimes_E^{\mathbf L}eB\longrightarrow B
                              \longrightarrow \Gamma\longrightarrow .
\]
在前文 §§1–2 已由 $X$ 的稳定砖性证明
\[
 \begin{gathered}
 H_0\Gamma=R,\quad H_i\Gamma=0\quad (1\le i\le m),\qquad
              H_{d-1}\Gamma=V\otimes_k R,\quad
                   V=D_k\operatorname{Ext}^m_E(X,X),\\
 \operatorname{Ext}^j_B(S,S)=0\quad (1\le j<d),\qquad
                        \dim\operatorname{Ext}^d_B(S,S)=h .
 \end{gathered}
\]
因 $e$ 作用后乘法是拟同构，正次同调的双侧作用均经 $R$。将 $\Gamma$ 截到 $[0,d-1]$ 记为 $C$，有三角
\[
      V\otimes R[d-1]\longrightarrow C\longrightarrow R
                    \xrightarrow{\ \gamma\ } V\otimes R[d].
\]
$B\to\Gamma\to C\to R$ 等于 $p$，故 $\gamma p=0$。由于更高同调无贡献，
$\operatorname{Hom}_{D(B^e)}(\Gamma,B[d-1])=
  \operatorname{Hom}_{D(B^e)}(C,B[d-1])$，这里等号通过自然同构理解。对称性给出 $\operatorname{Ext}^j_{B^e}(R,B)\cong\operatorname{Ext}^j_B(S,S)$，见下节的链计算。于是所求的 Hom 为下列映射的核，
\[
 \operatorname{Hom}_{B^e}(V\otimes R,B)
       \longrightarrow \operatorname{Ext}^{d}_{B^e}(R,B),
              \qquad u\longmapsto u[d]\gamma.                         \tag{3}
\]
源为 $V^*$，选取对称化迹 $\lambda$，用 $\lambda(\sigma)=1$ 的 $f$ 处单底生成元定义 $i:R\to B$，$1\mapsto\sigma$。要证 (3) 为零，只须对每个 $\alpha\in\operatorname{Ext}^d_{B^e}(R,R)$ 证明
\[
                 \alpha p=0\quad\Longrightarrow\quad i[d]\alpha=0 .   \tag{4}
\]
分别将 $\gamma$ 与 $V$ 的坐标复合即可。

## 2. 两个方向的 bar 计算

写 $F$ 为幂等元张成的半单子代数，$J=\operatorname{rad}B$。本节省略的张量下标均为 $F$，特别 $J^{\otimes0}=F$。用约化的相对 bar 分辨率
\[
    Q_a=B\otimes J^{\otimes a}\otimes D_k S,\qquad
    P_b=S\otimes J^{\otimes b}\otimes B
\]
分别解左、右单模。微分按相邻两项相乘，最左端为正号，向右交替。$Q\otimes_k P$ 解双模 $R$。令
\[
                T_j=S\otimes J^{\otimes j}\otimes D_k S
\]
带内部微分，其同调是 $\operatorname{Tor}^B_j(S,D_k S)$。

由域上的 Künneth 公式和首次非零次数 $d$，$\alpha$ 可以用两只 $T_d\to k$ 的上圈 $a,b$ 表示，一只在 $(d,0)$，另一只在 $(0,d)$。具体地把以 $f$ 为起点和终点的根基串送到标量乘 $1\in R$，外侧 $B$ 系数按 $p$ 作用。下述计算不对一般有混合次数的类作同一结论。

预复合 $p$ 时，从 $B$ 的双模 bar 分辨率到 $Q\otimes_k P$ 取切分映射。在一串 $[x_1|\cdots|x_j]$ 的所有缝处，左边接 $D_k S$，右边接 $S$，只保留切点为 $f$ 的项。两边外侧系数照搬。各切分都取正号，因为在相邻切点处多出的边界项符号相反，而 $J$ 在两端单模上作用为零。也可先取双模 bar 对角再把中间 $B$ 映到 $R$。由此 $\alpha p$ 在 $\operatorname{Hom}_{B^e}(\mathrm{Bar}(B),R)=D_k T$ 上由 $a+b$ 表示。

后复合 $i$ 时，利用
\[
 \operatorname{Hom}_{B^e}(Q\otimes_k P,B)\cong D_k(P\otimes_B Q).
\]
把 $u$ 配到 $p_b\otimes q_a\mapsto(-1)^{ab}\lambda(u(q_a\otimes p_b))$。这里用对称性循环换位，并用 Koszul 符号交换两个复形。在 $(d,0),(0,d)$ 两处该符号同为正。可由对偶复形的常用约定统一加一个仅依赖总次的符号，这不改变零性。用下列 $T\to P\otimes_B Q$ 的拟同构计算所得上圈。在根基串上求和
\[
   [x_1|\cdots|x_j]\longmapsto
     \sum_{b=0}^j
         [x_1|\cdots|x_b]\otimes 1_B\otimes[x_{b+1}|\cdots|x_j],
\]
左边的外端为 $S$，右边为 $D_k S$，此处允许所有切点。中间的 $1_B$ 表示对应顶点幂等元。微分中 $x_b$ 右乘到中间的系数为 $(-1)^b$，相邻切分中同一项的系数为 $(-1)^{b-1}$，两者抵消。其余项给出内部微分。与任一侧的增广复合都是恒等，增广本身为拟同构，故此映射为拟同构。这也验证了上一节所用的 Ext 比较。现在两端切分给出 $a,b$，因 $\lambda(\sigma)=1$，所得正是 $a+b$。故 (4) 成立。这个比较没有把左右两个扩张类未经计算直接相等。

由此 (3) 为零。对 $\Gamma$ 的定义三角向 $B$ 取 Hom，利用导出取角伴随及前文的低次消失，便得到 (1)。再用实际 Morita 型稳定等价给出的正次维数相等，即得 (2)。

## 3. 从源的核回到交换局部端

继续假定 $B,E$ 有实际 Morita 型稳定等价，$E$ 交换局部且不是半单，$B$ 连通。记 $n=m+1$，$J_E=\operatorname{rad}E$。在 $HH^n(E)$ 中定义
\[
  K_n=\{\eta:J_E\eta=0,\ [\eta,a]=0\ \text{对所有 }a\in E\},
\]
并记 $P_n$ 为下列两类元素的线性张成，
\[
 \begin{array}{ll}
      \xi\smile\zeta, & |\xi|+|\zeta|=n,\\
      [\xi,\zeta], & |\xi|+|\zeta|=n+1,
 \end{array}\qquad 1\le|\xi|,|\zeta|<n .
\]
括号是 Gerstenhaber 括号。那么
\[
          h\le\dim\big(K_n/(K_n\cap P_n)\big).                       \tag{5}
\]
也可把 $P_n$ 扩为其 $E$-线性张成，只要 $Z(B)\to E$ 满。后一个条件在第 50 项的等长本原角中成立。

证明如下。由 (3) 及三角，$\ker r_n$ 由一个被 $\operatorname{rad}Z(B)$ 消去的空间给出。具体地，(3) 的源中所有双模映射都取值在 $k\sigma$ 中，整个比较对中心乘法相容。对于 $\eta\in\ker r_n$，$z\in Z(B)$，有 $r_{n-1}[\eta,z]=0$，从而 $[\eta,z]=0$，因为 $n-1=m$。这里取角保持杯积和括号，可在相对于 $F$ 的规范 Hochschild 上链上逐项检验。把输入限制到 $eBe$ 时输出也属于 $eBe$，因首末的幂等元均在 $e$ 上。零次上链插入的中心元只保留 $eze$ 分量，其他分量因相对张量而消失。若插入到零个参数的上链则相应和为空。该上链模型用半单可分子代数的相对 bar 分辨率，规范化后以根基为输入，内部插入在需要时取到根基的投影。

另一方面，等价给出非负次 Tate–Hochschild 上同调的 Gerstenhaber 代数同构。引用 [Z. Wang, *Invariance of the Gerstenhaber algebra structure on Tate-Hochschild cohomology*, Theorem 1.1 与 Theorem 6.2](https://arxiv.org/pdf/1601.01641)。这里代数及包络代数都有限维，给定等价的 level 为零。对称代数在正次为通常 Hochschild 上同调，零次为稳定中心。普通中心到稳定中心满，且其核在中心根基中，因为代数连通且非半单，正则双模不为投射。故上述核的像落在 $K_n$ 中，这不需要把取角映射当作该同构本身。

以同样的乘积、括号在 $B$ 上定义 $P_n(B)$。低次 $r_j$ 全满，因而 $r_n(P_n(B))=P_n$。而两者维数相同，由等价给出的 Gerstenhaber 同构即知。故 $\ker r_n\cap P_n(B)=0$。将这个交零结论用同一个 Gerstenhaber 同构送到 $E$，得到 (5)。若中心满，加入零次系数的证明相同。

**可检验的后果。** 若 $m=2$，在 $E$ 上至少要出现 $h$ 个被根基乘法和函数括号消去、模去 $HH^1\smile HH^2$ 及 $[HH^2,HH^2]$ 后仍独立的三次类。若这些空间的计算排除了 (5)，则 $m$ 不能等于二。对任何指定的有限 $m$ 同理。对于 $m=\infty$，这里不作排除。

**防止错误迭代。** 在[任意项数的刚性系统](LOCAL-e60c06c1a0.md)中，每一次新增角间模都是原 $X$ 在实际等价下的像，故首次次数 $m$ 及维数 $h$ 不变。各步取角在该高一次上分别损失 $h$ 维。复合的秩亏未必是各步之和，必须另证下一步的核在此前复合的像中有非零交。不能仅由允许任意多点即宣布矛盾。

## 4. 取稳定像后还能限制模的直和项

在第 50 项的情形，$Z(B)\to E$ 满。把一个由等价给出的 Gerstenhaber 同构同取角复合，在正次得到分次线性自映射 $T$。在正次数的 $HH^*(E)$ 上，零次系数经稳定中心作用，$T$ 相对于 $E/\operatorname{soc}E$ 的一个代数自同构半线性。事实上，特征零时可逆 Cartan 矩阵使两边的投射中心恰为各自的双侧单底之和，取角将它们对应到单底并诱导稳定中心满射，维数相同故为同构。

取 $n=m+1$，令 $N=\ker T^a$，$R'=\operatorname{im}T^a$，其中 $a$ 足够大使次数 $n$ 的核和像均稳定。则
\[
 HH^n(E)=N\oplus R'\quad\text{作为 }E\text{-模},\qquad
      \dim(\operatorname{soc} N)\ge h,\qquad [N,E]=0,\qquad N\cap E P_n=0 .       \tag{6}
\]
因为 $\ker T$ 是 $h$ 维且被根基消去，得到底的维数下界。分解本身为线性算子的 Fitting 分解，半线性保证两项都是子模。$T$ 在低次和稳定中心上均可逆，故 $E P_n$ 落入 $R'$。对 $\eta\in N$ 用 $T^a$ 检验 $[\eta,z]$，由低次单射得其为零。零次代表差单底时，此括号在正次同样为零，由 Tate 括号的相容性可知。

因此还须有一个被函数括号消去且与低次乘积、括号的 $E$-线性张成无交的非零**模直和项**。特别，在
\[
 \{\eta\in HH^n(E):[\eta,E]=0\}
                   \subseteq J_E HH^n(E)+ E P_n
\]
时可排除这个 $m$。将包含关系投到 $N$ 得 $N=J_EN$，与 (6) 矛盾。这里使用核的稳定化，没有假设核维数逐次严格增加。
