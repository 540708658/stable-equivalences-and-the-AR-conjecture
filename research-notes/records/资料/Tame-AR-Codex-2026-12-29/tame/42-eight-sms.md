# 八个面轨道的任意稳定单模型系统

2026 年 12 月 28 日。将[交叉复核的八面族](40-cross-review.md)从普通加性稳定等价推广到已知端内部任意单模型系统。关键补充是[第 41 稿](41-relative-three-layers.md)允许在没有实际对端时使用三层上界。

## 1. 结论

设 $\Lambda$ 为连通的无底变形加权三角剖分代数，用 [Erdmann–Skowroński 的初版 Definition 5.1](https://arxiv.org/pdf/1703.02346#page=21)，各 $g$ 轨道 $O$ 满足 $m_O|O|\ge3$。设 $f$ 恰有八个轨道，计入固定环。$g$ 的轨道数 $p$ 偶，各权 $m_O$ 为正奇数，各参数非零。

设底图有 $a$ 个箭图顶点。取 $A=\Lambda$，或对满足下式的任意 $\mathbb Z/q$ 箭度取逐层循环覆盖 $A$，
\[
 z_\alpha+z_{f\alpha}+z_{f^2\alpha}=1,\qquad
 m_O\sum_{\alpha\in O}z_\alpha=1 .
\]
原代数算作 $q=1$。

**定理。** $\underline{\operatorname{mod}}A$ 中每个稳定单模型系统恰有 $qa$ 项，Nakayama 轨长全为 $q$。特别地，八面体球面取任意正奇权时，底端系统有十二项，二重覆盖有二十四项。此处不要求该族由稳定等价产生。

按[第 26 稿](26-open-labels.md)的约定，稳定单模型系统是有限稳定正交族，扩张生成整个稳定范畴。其抽层与 Nakayama 稳定性可用 [Chen–Xing–Zhang，Lemmas 2.4–2.5](https://arxiv.org/pdf/2612.34085#page=4)。下文记系统为 $X$，$A$ 的普通单模族为 $S$。

## 2. 相对群与轨长

用[第 24 稿](24-nakayama-positivity.md)的相对向量 $d_X$、相对 Cartan 矩阵 $C_X$ 和置换 $P_X$。三角 $L\to M\to N\to$ 满足
\[
 d_X(L)+d_X(N)-d_X(M)=C_X^t k,\qquad
 C_X e_i=e_i+d_X(\Omega X_i),\qquad C_X^t=C_XP_X.
\]
因此有等变同构
\[
 K_0(\underline{\operatorname{mod}}A)
            \simeq\operatorname{coker}C_X,\qquad [Z]\mapsto d_X(Z).
\]
逆映射把标准列送到 $[X_i]$，抽层保证它们生成，$\Omega X_i$ 的类为 $-[X_i]$ 保证关系成立。即使没有真实对端也可据此计算余不变群。

由覆盖的 Frobenius 泛函，$\nu_A$ 在对象上为负一层平移，$\nu_A^q$ 恒等。每个 $X_i$ 的轨长为 $q$。若 $X_i$ 是普通单模则显然。否则用[第 38 稿 §2](38-finite-group-lifting.md)的相对真切分，
\[
             d_X(\operatorname{rad}X_i)-d_X(\Omega\operatorname{top}X_i)=e_i .
\]
左边两模的每个普通不可分解坐标均在 $\operatorname{Fac}J_A$，每个都在层平移下有完整轨长，见[第 40 稿 §2](40-cross-review.md)的心模传播。若有素阶子群固定 $i$，其在两模直和项上的各轨道和给出的第 $i$ 坐标都被该素数整除，矛盾。记 $|X|=qb$。

折叠后矩阵 $\bar C_X$ 的列为固定一列代表并对各行轨求和。因轨长一致，这也等于在轨道和基上限制。稳定群的 $\nu$ 余不变商为 $\operatorname{coker}\bar C_X$。在普通单模族 $S$ 上同算，折叠 Cartan 等于 $\Lambda$ 的 Cartan。由[第 40 稿 §4](40-cross-review.md)得
\[
                    b\ge a-p+2\ge8 .                                \tag{1}
\]

## 3. 箭图和三层

在两族上计算同一个形式
\[
 \chi(Y,Z)=\sum_{j=0}^3(-1)^j
                \sum_{l=0}^{q-1}h_A(Y,\Sigma^j\nu^lZ).
\]
忘次后等于底端的四周期 Euler 形，故在稳定群的余不变商上双可加。记 $Q$ 为 $X$ 的一次扩张按轨道折叠的矩阵。稳定正交性给零次矩阵为 $I$，Serre 对偶及折叠四周期给三次、二次矩阵分别为 $I,Q^t$。故 $\chi$ 在 $X$ 上为 $Q^t-Q$，其模二秩六，有理秩至多十。因为两套生成元均整生成同一群，秩等于在 $S$ 上算得的秩。又 $(Q-Q^t)\bar C_X=0$，$\bar C_X\mathbf1$ 严格正。

$Q$ 的图连通。否则按图的不同块将 $X$ 分开，块间稳定 Hom 和一次扩张都双向为零。用长正合列，对扩张次数归纳可知两个扩张闭包之间的这两种空间仍为零。任一扩张因此可分块，直和项也按块分开。由生成性稳定加性范畴会分解。这里普通箭图连通，所有不可分解投射长大于二，普通单模沿箭可由非投射长二中项连起，任一约化不可分解模到普通单顶商有非零稳定箭，矛盾。

在[第 41 稿 (2)](41-relative-three-layers.md)对 $X$ 逐轨取常值，用合并乘积秩至多二次扩张维数，得到
\[
     x^t Qy+y^t Qz\le\|x\|^2+\|y\|^2+\|z\|^2+z^t Qx\quad(x,y,z\ge0).
\]
故[第 40 稿 §3 的秩六有限检验](40-cross-review.md)的全部假设成立，给出
\[
                                b\le15 .                             \tag{2}
\]
这一步没有把 $X$ 认作某个代数的单模，也不需将稳定自等价提升到模簇。

## 4. 奇偶和惯性

取[第 24 稿](24-nakayama-positivity.md)中由 $(P_a,X_i)$ 的经投射分解箭维数形成的整矩阵 $M$。它可逆且逆整，折叠后为对称幺模整数矩阵，左上块 $\bar C_A$ 半正定，逆的右下块 $-\bar C_X$ 半负定。对称可逆型的非负子空间维数至多为正惯性指数，逆型同理，故正负惯性指数分别为 $a,b$。

该折叠型为偶。$q$ 偶时，$p_A(Y,\nu^rY)=p_A(Y,\nu^{1-r}Y)$ 无不动点地配对。一般 $q$ 可在底图上沿 $f,g$ 二部图的生成树解出另一个二重箭度，每个顶点的边值之和为一，因为 $8+p$ 偶。拉回到覆盖。每个 $\operatorname{Fac}J_A$ 的普通不可分解项对这二重分次可分次化，理由是串逐位置赋度，心模生成的带字沿两条齐次关系总度为零。详见[第 39 稿 §2](39-branched-spheres.md)相同的有序乘积证明，只需关系齐次。由[第 38 稿](38-finite-group-lifting.md)或该稿 §2 的开轨道及变号扭转，特征非二时全部 $X_i$ 可取二重分次。忘掉原 $q$ 分次后仍有此二重分次。底上的对称迹集中于奇次，[第 18 稿 §4](18-signature.md)的迹算子给出
\[
       \sum_{r=0}^{q-1}p_A(Y,\nu^rY)=p_\Lambda(p_*Y,p_*Y)\in2\mathbb Z
                              \qquad(Y=P_v,X_i).
\]
特征二时对偶基直接给出交替型，无须分次化标号。

由[偶幺模整数型的签名定理](https://web.ma.utexas.edu/users/perutz/GaugeTheory/L3.pdf#page=5)，$a-b\equiv0\bmod8$。而 $8\le a\le12$，(1)–(2) 给 $8\le b\le15$，于是 $b=a$。证毕。

本结果只需枚举稿中的数值上界和支撑它的三层条件，不依赖低度变异稿中的局部分析。这里没有证明任意相对系统都能由稳定等价实现。
