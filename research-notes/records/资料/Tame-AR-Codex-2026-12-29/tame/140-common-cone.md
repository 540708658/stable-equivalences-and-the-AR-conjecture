# 平方根误差，以及所有子列和两个方向共用的线性分段

2026 年 12 月 28 日。加强[第 138](138-all-ranks.md)、[139](139-finite-rank.md)稿。这里的代价改进允许把平移距离与模长度同阶的几个对象直接相加，仍然有消失的归一化误差。

## 1　固定模板的余维至少按秩损失的平方增长

沿用[第 126 稿 §3](126-uniform-convexity.md)的矩阵模板
\[
 G:\bigoplus_i B_i^{a_i}\longrightarrow\bigoplus_j C_j^{b_j},
     \qquad G_{ji}\text{ 的各个位置独立取自 } L_{ji}\subseteq
                                               \operatorname{Hom}_k(B_i,C_j).
\]
矩阵空间记作 $\mathscr L$，$d=\min_G\dim\ker G$，常数 $c=\max(1,\sum_i(\dim B_i)^2)$ 不依赖重数。若一个可构造集 $Z\subset\mathscr L$ 上均有 $\dim\ker G\ge d+s$，则对每个正整数 $r$ 有
\[
       \boxed{\qquad \operatorname{codim}Z\ \ge\ rs-cr^2,\qquad
                    s\le 2\sqrt{c\,\operatorname{codim} Z}+2c .\qquad}  \tag{1}
\]
在带冗余坐标的表示箭空间上，若逐个位置线性满到 $L_{ji}$，同样成立，因为线性满射下对秩条件取逆像保持余维。

证明。考虑 $r$ 列同时落在核中的关联集。把每个位置上的 $r$ 个向量合并为 $B_i\otimes k^r$ 的一个向量。其在第 $i$ 组全部位置上张成 $V_i\subseteq B_i\otimes k^r$，置 $U_j=\sum_i(L_{ji}\otimes I_r)V_i$，这里是对所有允许的单块求像之和。按 $\dim V_i,\dim U_j$ 分有限层。选 $V_i$ 的代价至多 $cr^2$，接着选 $r$ 列的代价至多 $\sum_i a_i\dim V_i$，要求这批列落在核中给出恰好 $\sum_j b_j\dim U_j$ 个独立方程。最后一点来自每个位置独立且各输出行互不干涉。

任取核维数最小的 $G_0$，将 $G_0\otimes I_r$ 限制在 $\bigoplus_i V_i^{a_i}$ 上，像包含于 $\bigoplus_j U_j^{b_j}$，核维数至多 $rd$。于是两项代价之差至多 $rd$。整个关联集维数至多 $\dim\mathscr L+cr^2+rd$，而在 $Z$ 上每个纤维至少 $r(d+s)$ 维。相减得首式。取最接近 $s/(2c)$ 的非负整数，允许 $r=0$ 使用平凡界，得第二式。

## 2　任意模沿任意相对距离的直和

套用第 138 稿 §1 的表示箭空间及普通 Hom 模板，余维是 $e(M,M)$。故对每个固定稳定箭 $f$ 有常数 $b_f$，任意约化模均满足
\[
          |r_f(M)-R_f(x_M)|\le b_f(1+\sqrt{h(\Omega M,M)}).           \tag{2}
\]
普通 Hom 的一般值公式也有同样的误差界。

取有限多个固定模 $X_i$，令 $M_N=\bigoplus_i\tau^{n_i(N)}X_i$，允许正负两方向、不同速度，只要求 $|n_i(N)|=O(N)$。由第 34 稿逐步平移差界，
\[
 h(\Omega M_N,M_N)=
           \sum_{i,j}h(\Omega X_i,\tau^{n_j(N)-n_i(N)} X_j)=O(N).
\]
因而 (2) 除以 $N$ 后仍趋零。特别全体子列方向可以合在一起。确实若要取若干独立子列 $\tau^{n_{i,a}} X_i$ 的归一化极限，分母 $|n_{i,a}|$ 彼此未必同阶，下一节说明如何处理这一点。

## 3　不同分母和同一个凸锥

令 $\mathscr V$ 为所有对象、两种符号、每一条子列所给 $x_{\tau^n X}/|n|$ 的全部聚点。则每个固定的 $R_f$ 在 $\operatorname{cone}\mathscr V$ 上由**同一个**整线性型给出。对普通 Hom 的一般值也成立。

取任意有限个候选聚点 $v_i$，沿各自的子列 $n_{i,a}$ 取到它们，记 $q_{i,a}=|n_{i,a}|\to\infty$。给定非负有理权 $\lambda_i$，取共同大分母 $N_a$，使 $b_{i,a}=\lambda_i N_a/q_{i,a}$ 为整数。应用 (2) 到
\[
           M_a=\bigoplus_i (\tau^{n_{i,a}}X_i)^{b_{i,a}} .
\]
实际状态和实际箭秩除以 $N_a$ 各自趋于所求的加权和。交叉项按第 34 稿有
\[
 \frac{h(\Omega M_a,M_a)}{N_a^2}
        \le \sum_{i,j} c_{ij}\lambda_i\lambda_j
                    \frac{1+q_{i,a}+q_{j,a}}{q_{i,a}q_{j,a}}
                          \longrightarrow 0 .
\]
这里 $c_{ij}$ 只依赖固定对象。由 (2)，
$R_f(\sum_i\lambda_i v_i)=\sum_i\lambda_i R_f(v_i)$。连续性及第 139 稿 §1 给出断言。

## 4　后果

第 139 稿式 (3) 中可同时取 $a_+(F)=a_-(F)=a(F)$，而且在每个共同子列上用同一列。故两个方向及全部子列的配对都形如
\[
                    A^+([F],[F'])=a(F)^t D\,a(F').
\]
此时只要虚差表 $D$ 本身各项独立于子列，就能推出全体平均值的通常极限，不必再额外检验实际对象表。这里改进了第 139 稿 §3 的充分条件。没有从线性分段共同直接推出 $D$ 唯一。

若只比较标号，不取任何子列，所有整列 $v_X^\pm$（按每 $l$ 步归一）及其任意非负组合使用同一线性公式。由第 137 稿可把每个方向实现为一般的齐次族。共同锥上的加法并不自动给不同参数族在同一参数处的正交。

