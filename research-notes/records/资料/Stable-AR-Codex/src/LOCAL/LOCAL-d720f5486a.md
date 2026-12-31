# 第二点单模和角间模的首次自扩张，及角上的 Hochschild 限制

2026-12-16。研究稿。先写出可以不使用中心提升的形式。设 $k$ 为代数闭域，$B$ 为基本连通两点对称代数，$e,f$ 为两个本原幂等元，两点均无环箭。令 $E=eBe,\ F=fBf,\ X=fBe,\ Y=eBf$，取右模。假定 $X$ 在 $E$ 上是稳定砖。写 $S=fB/f\operatorname{rad}B$。本篇 §§1–2 中 $E$ 不一定交换。

## 1. 首次自扩张恰好相差两次

令
\[
              m=\inf\{n>0:\operatorname{Ext}^n_E(X,X)\ne0\},
              \qquad \inf\varnothing=\infty .
\]
则
\[
 \begin{aligned}
    &\operatorname{Ext}^n_B(S,S)=0\quad(1\le n<m+2),\\
    &\operatorname{Ext}^{m+2}_B(S,S)\cong\operatorname{Ext}^{m}_E(X,X)
                                                  \quad(m<\infty).    \tag{1}
 \end{aligned}
\]
同构只断言为向量空间同构。

事实上 $Y\cong D_k X\cong\operatorname{Hom}_E(X,E)$，且 $XY=\operatorname{rad}F$，第二角在 $X$ 上作用的核为 $\operatorname{soc}F$。最后一点也可直接看出，若 $cX=0$，则 $c\operatorname{rad}F=0$。反向由 $B$ 的单底消去非对角块。因而
\[
   \dim\operatorname{End}_E X=1+\dim\mathcal P_E(X,X)
                            =1+\dim F-2=\dim\operatorname{rad}F .
\]
乘法 $X\otimes_E Y\to\operatorname{rad}F$ 满，取对偶后左边的维数就是普通端环维数，故这是同构。等价地，
\[
                 Be\otimes_E eB\longrightarrow BeB                  \tag{2}
\]
为同构，其余三个块直接成立。这里可对照 [Cibils 等，Definition 2.6](https://repositorio.usp.br/directbitstream/a29150fc-6e20-4f72-8ade-950f68e567b2/3175143%20-%20Strongly%20stratifying%20ideals%2C%20Morita%20contexts%20and%20Hochschild%20homology.pdf) 的 stratifying ideal 条件。仅有 (2) 还缺高阶 Tor 消失。

取 $X$ 的极小 $E$-投射分辨率 $P_\bullet$。在 $B$ 上考虑
\[
      \cdots\longrightarrow P_1\otimes_E eB\longrightarrow
                  P_0\otimes_E eB\longrightarrow fB\longrightarrow S .
\]
各项投射，微分均极小。第零项为 $fB$，第一项起为 $P_{n-1}\otimes_E eB$。第一项处正合由 $X\otimes_E eB\cong f\operatorname{rad}B$，即 (2) 的第二行。第 $n\ge2$ 项处的同调只支撑在 $f$，其向量空间为
\[
           \operatorname{Tor}^E_{n-1}(X,Y)
                      \cong D_k\operatorname{Ext}^{n-1}_E(X,X).
\]
它作为右 $B$-模是 $S$ 的直和，因为 $B/BeB=k$。

若 $m=\infty$，已经得到分辨率。否则第一次非零同调在第 $m+1$ 项。该项的核模掉下一项的像恰为 $S^{\dim\operatorname{Ext}^m_E(X,X)}$。下一项由 $eB$ 生成，不存在到 $S$ 的非零映射。所以这个核的顶里 $S$ 的重数就是上述维数。前面到第 $m+1$ 项都是极小分辨率的项，因为直到第 $m$ 项处正合，且第 $m+1$ 项到核的满射是极小盖。最后这一点也可另查，取 $e$ 分量正是 $E$ 上的极小盖，第 $m+1$ 项没有 $fB$ 直和项，故它的核包含在根基内。由此得 (1)。

## 2. 角限制在首次非零次数仍然单射

记 $B^e=B\otimes_k B^{\mathrm{op}}$。有自然单射
\[
                    HH^n(B)\longrightarrow HH^n(E)
                       \qquad (1\le n\le m),                          \tag{3}
\]
其中 $m=\infty$ 时指全部有限正次数。取上同调记号，令 $\Gamma$ 为下列乘法的锥，
\[
         Be\otimes_E^{\mathbf L} eB\longrightarrow B
                   \longrightarrow\Gamma\longrightarrow .
\]
由 (2)，$H^0\Gamma=B/BeB=:\bar B$，$H^{-i}\Gamma=0$ 对 $1\le i\le m$ 成立。因为 $H^{-1}$ 为 (2) 的核，其余为上述 Tor 群。由截断三角，
\[
    \operatorname{Hom}_{D(B^e)}(\Gamma,B[n])
                  \cong\operatorname{Ext}_{B^e}^n(\bar B,B)
                         \quad(1\le n\le m).
\]
$\bar B\cong D_k S\otimes_k S$ 为外积双模，且 $B$ 对称。用两个普通投射分辨率作外积再与 $B$ 张量，取对偶即得
\[
       \operatorname{Ext}_{B^e}^n(\bar B,B)
           \cong D_k\operatorname{Tor}^B_n(S,D_k S)
           \cong\operatorname{Ext}^n_B(S,S)=0
\]
于此范围。另一方面取 $E$ 的双模投射分辨率，左张量 $Be$ 再右张量 $eB$，所得是第一个对象的 $B^e$-投射模型。由伴随，向 $B[n]$ 取 Hom 得 $HH^n(E)$。三角的正合列即给出 (3)，该映射在导出范畴上由取 $e(-)e$ 诱导。

而且 (3) 的像在 $X$ 上作用为零。这里作用是与右模作导出张量，得到 $\operatorname{Ext}^n_E(X,X)$ 中的类。给定 $\eta:B\to B[n]$，先与右投射模 $fB$ 张量，所得态射为零。与 $X\otimes_E^{\mathbf L}eB\to fB$ 的乘法映射作自然性比较，再取右侧 $e$ 分量。这个乘法映射取 $e$ 后即为 $X\otimes_E^{\mathbf L}E\to X$ 的同构，而源一侧的作用正是 $X$ 与 $e\eta e$ 的导出张量。故它也为零。此处不要求 $eB$ 左 $E$-投射。

## 3. 对实际等价的后果

现在专门设 $k$ 特征零，$A$ 为交换局部非半单有限维自入射代数，$L=\dim A$，$B$ 与 $A$ 有实际 Morita 型稳定等价，且
\[
            C_B=\begin{pmatrix}L&Lq\\Lq&Lq^2+1\end{pmatrix},\qquad q\ge1 .
\]
由 [等长角识别](LOCAL-b6dbf20980.md) 和 [导子检测](LOCAL-c8047ed3ab.md)，$E\cong A$ 并满足 §§1–2 的假设。由 [角间模刚性](LOCAL-46eea95730.md)，$m\ge2$。记 $U_f=S\otimes_B N$，其中 $N$ 是没有投射双模直和项的等价双模。则
\[
                     \operatorname{Ext}_A^i(U_f,U_f)=0
                               \qquad(1\le i\le3).                   \tag{4}
\]
若 $m$ 有限，则第 $m+2$ 次首次非零，并与 (1) 维数相同。这里用张量等价诱导的稳定范畴等价与合痕相容。

按两侧分别投射的双模间的稳定 Hom 比较，$HH^n(B)\cong HH^n(A)$ 对全部 $n>0$ 成立，证明与导子检测 (4) 相同，把一次合痕换成 $n$ 次。因此 (3) 实际是同构。特别
\[
             HH^n(E)\longrightarrow\operatorname{Ext}^n_E(X,X)
                      \quad\text{为零}\qquad(1\le n\le m).           \tag{5}
\]
当 $m$ 有限时，这是对首次非零自扩张群的限制。不能由此把它本身判为零。

**一阶代数变形的推论。** 对任意 $R=k[\epsilon]/(\epsilon^2)$ 上的有限自由代数 $\mathcal E$，给定 $\mathcal E/\epsilon\mathcal E=E$，模 $X$ 总能提升为 $R$-自由的右 $\mathcal E$-模，且在固定约化下提升唯一到同构。此处不要求 $\mathcal E$ 交换。事实上，代数乘法的一次项给出 $HH^2(E)$ 的类，按 (3) 的满性，可由 $B$ 上的类限制得到。把 $B$ 上的类取成相对于分裂半单子代数 $ke\oplus kf$ 的规范化二次圈。可用相对 bar 分辨率，因为它在两端诱导的各项是 $B$-双模投射模，按单位插入的缩并仍给出正合性。于是该圈给出保持两个幂等元的 $R$-自由代数 $\mathcal B$。角 $e\mathcal B e$ 的一次类恰为所给的类，故经恒等模 $\epsilon$ 的线性换基即为 $\mathcal E$。取 $f\mathcal B e$ 即得提升。两次提升的差是普通一次自扩张，由刚性得唯一性。

**可复用的部分。** 在 §§1–2 中可把 $e$ 换成多个点的和，仅要求剩余点 $f$ 无环箭，$B$ 基本、对称，且 $fBe$ 作为右 $eBe$-模为稳定砖。$F$ 的作用核和 (2) 的证明不变。若 $X$ 仅非投射，$\dim_k\underline{\operatorname{End}}_E X=h$，相同的第一步给出
\[
                      \dim_k\operatorname{Ext}_B^2(S,S)=h-1 .
\]
因为乘法 $X\otimes_E Y\to\operatorname{rad}F$ 的核维数恰为 $h-1$，第一项处的同调只在 $f$ 处，同上看核的顶即可。
