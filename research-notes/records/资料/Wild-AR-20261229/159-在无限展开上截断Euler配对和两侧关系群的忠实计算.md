# 在无限展开上截断 Euler 配对和两侧关系群的忠实计算

2026 年 12 月 30 日。沿用 153–158。取 \(\mathcal H=\operatorname{coh}\mathbb X,\ \mathcal D=D^b(\mathcal H)\)，\(K=K_0(\mathcal H)\)，\(\chi\) 为层的 Euler 配对。由 154 的典范倾斜组，\(K\) 自由秩为 \(r=b+2\)，\(\chi\) 整可逆。写 \(\mathscr R_\infty,\mathscr L_\infty\) 为 155 的 \(q\) 下 \(\mathscr R,\mathscr L\) 的满原像，均闭于扩张和直和项。这里不用给整个心或标号另取分次提升。

## 1. 展开上的两组基

分别按 158 §2 对这两类作三角关系群。对每个选中项的每个提升 \(H=F[j]\) 取两个差
\[
  u_H=[r]-[a],\qquad v_H=[l]-[d],
  \qquad
  a\to r\xrightarrow f H\to a[1],\quad H\xrightarrow g l\to d\to H[1].
                                                                    \tag{1}
\]
这里 \(r\in\mathscr R_\infty,\ l\in\mathscr L_\infty\) 不可分解且 \(f,g\ne0\)。存在性由 135 §3 与 155 的覆盖式得到，压下后由 136 §1 有 \(a\in\mathscr R_\infty,\ d\in\mathscr L_\infty\)。第 158 篇 §2 的并列箭证明说明两个差各自与选择无关，因两箭压下后并列仍非零。对每个不可分解 \(r\) 选某个非零出箭到一份选中项的提升，取纤维后其压下的实现长度严格下降，故 \(u_H\) 生成。右侧亦然。

在两个群上取
\[
         B(r,l)=\sum_{n\ge0}(-1)^n\dim_k\mathcal D(r,l[n]).           \tag{2}
\]
和有限，且 \(\mathcal D(r,l[-1])=0\) 由 135 (1) 得。因而沿任一侧的三角，长正合列恰可从零次开始，(2) 在两边都可加。对 \(r=E[i],\ l=G[j]\) 有
\[
         B(r,l)=
         \begin{cases}
          (-1)^{i-j}\chi(E,G), &j\le i+1,\\
          0, &j>i+1 .
         \end{cases}                                                \tag{3}
\]
在 \(j=i+1\) 用到了 \(\operatorname{Hom}(E,G)=0\)。还要用 \(j=i+2\) 时的
\(\operatorname{Ext}^1(E,G)=0\)，这也由负一次消失得出。

## 2. 截断矩阵的公式

若 \(H=F[i],\ H'=G[j]\) 取遍所有选中项的提升，则
\[
 \boxed{\quad B(u_H,v_{H'})=
   \begin{cases}
     (-1)^{i-j}\chi(F,G),&j<i,\\
     [H\simeq H']-\dim_k\operatorname{Ext}^1(F,G),& j=i,\\
     0,&j>i .
   \end{cases}\quad}                                                \tag{4}
\]

为证此式，在 (1) 左侧，若 \(r=E[i]\) 则记 \(I=\operatorname{im}(E\to F)\)，若 \(r=E[i-1]\) 则记 \(I=0\)。置 \(C=F/I\)。以 \(K\) 中的类记录 (1) 两层的差，第 \(i\) 层为 \([I]\)，第 \(i-1\) 层为 \(-[C]\)。这直接由纤维的上同调得到，包含 \(r=E[i-1]\) 时纤维为 \(F\) 被放入 \(E\) 上方的扩张，即有 \(0\to F\to A\to E\to0\) 且 \(a=A[i-1]\)。注意此时 \(C[i-1]\) 未必本身在 \(\mathscr R_\infty\)，但其类为同层两项之差。

在 (1) 右侧对 \(H'\)，若 \(l=Z[j]\) 则记 \(J=\operatorname{im}(G\to Z)\)，若 \(l=Z[j+1]\) 则记 \(J=0\)，写 \(N=\ker(G\to J)\)。两层分别给 \([J]\) 及 \(-[N]\)，同样 \([N]\) 在第 \(j+1\) 层可能只由差给出。用 (3) 后，\(j<i\) 时四项全参与，正好给出 (4) 第一行。\(j>i+1\) 时四项均零。

### 2.1. 相邻两层

若 \(j=i+1\)，只有 \(-\chi(I,J)\) 可能出现。非零时必用同层的两个普通箭 \(E\to F,\ G\to Z\)。由 \(\operatorname{Hom}(E,Z)=0\) 得 \(\operatorname{Hom}(I,J)=0\)。又有
\[
     \operatorname{Ext}^1(F,G)\twoheadrightarrow
     \operatorname{Ext}^1(I,J)\lhook\joinrel\longrightarrow
     \operatorname{Ext}^1(E,Z).
\]
首箭满由遗传性。说明第二箭单。写 \(E'=\ker(E\to I)\)，\(Z'=\operatorname{coker}(J\to Z)\)。则 \(E'[i]\) 是 \(a\) 的项，\(Z'[j]\) 是 \(d\) 的项，故
\(\operatorname{Hom}(E',J)=0\)，因为到 \(Z\) 的 Hom 为零，且 \(\operatorname{Hom}(E,Z')=0\)。两条短列的长正合列给单性。复合为零，因为 \(qH,qH'\) 是不同选中项，136 (4) 消去经过它们的箭，压下对当前分量忠实。故 \(\chi(I,J)=0\)。

### 2.2. 同一层

取 \(j=i\)。除去层差二的一项，(3) 给
\[
                     B(u_H,v_{H'})=\chi(F,G)-\chi(C,N).              \tag{5}
\]
需特别验证 \(\operatorname{Ext}^1(C,N)=0\)，因为有时 \(C,N\) 只在群中以差出现。若 \(I\ne0\)，则 \(C[i-1]\) 是 \(a\) 的项；若 \(I=0\)，则 \(C=F\) 是 \(a\) 所在层的层对象 \(A\) 的子对象。类似地 \(N\) 或在第 \(i+1\) 层由 \(d\) 的项给出，或为该层对应层对象的商。故在两种情况下，均可把 \(\operatorname{Ext}^1(C,N)\) 表为相距两层的实际 \(\mathscr R_\infty,\mathscr L_\infty\) 项的一次 Ext 的商，遗传性及 §1 给零。

若 \(H\ne H'\)，由 136 (4) 一切 \(F\to G\) 都消去 \(I\) 且像落在 \(N\)，故 \(\operatorname{Hom}(C,N)\) 给出全部 Hom。若 \(H=H'\)，则
\[
             \dim\operatorname{Hom}(F,F)-\dim\operatorname{Hom}(C,N)=1 .
\]
给出不必另引刚性层端环定理的理由。对任一 \(\alpha:H\to H\)，压下后的 \(\alpha f\) 可由 \(R\to X\) 提升，在与 \(f\) 对应的满射的核上为零，因核仍在 \(\mathcal R\) 且到 \(X\) 的零次比较单。因此 \(\alpha f\) 是 \(f\) 的标量倍。对偶 \(g\alpha\) 是 \(g\) 的标量倍。由 \(gf\ne0\)，两个标量相同。减掉这一标量后，层上的箭经 \(C\) 到 \(N\) 分解。而恒等不可能如此分解，因为 \(I,J\) 至少一个非零。否则 \(f,g\) 都是一次箭，复合由遗传性为零。代入 (5) 即得 (4)。

## 3. 忠实性与秩

按层号递增排列两组基，(4) 给下三角分块矩阵，每个同层块是单位阵减去一次扩张矩阵。第 156 篇 §1 说明一次矩阵可排为严格上三角，故每个有限连续层段的主子矩阵行列式均为一。这证明 (1) 的两组生成元确为自由基，且 (2) 两侧均无根。这里用的是有限支撑的关系。

对每层 \(j\)，记
\[
        V_j=\operatorname{span}_{\mathbb Q}
                \{[E]:E[j]\in\mathscr R_\infty\},\quad
        W_j=\operatorname{span}_{\mathbb Q}
                \{[G]:G[j]\in\mathscr L_\infty\}
                  \subseteq K_{\mathbb Q}.
\]
由 (3) 和两侧无根，单层对象在关系群内的像的有理维数恰为 \(\dim V_j,\dim W_j\)。确实同一层的线性组合在 \(K_{\mathbb Q}\) 中为零就与对侧全体配对为零，反向取普通导出 Grothendieck 类即可。对任一有限区间 \(a\le i\le d\)，若 \(p_i=|H_i|\) 取 156 的记号，则
\[
       \sum_{i=a}^d p_i \ \le\
         \min\left(\sum_{i=a-1}^d\dim V_i,\
                    \sum_{i=a}^{d+1}\dim W_i\right).                 \tag{6}
\]
实际上 (1) 各只占这两层。取任意多个整周并除以周数，得到
\[
              \ell(\mathcal P)\le
           \min\left(\sum_{j=0}^6\dim V_j,\sum_{j=0}^6\dim W_j\right)
                   \le 7(b+2).
\]
只取秩时扭 \(\tau\) 不影响维数。要把此界推进到目标 \(3(b+2)\)，还要利用相邻层之间的关系。下一步可直接在 (3) 中分析前缀和的核，无须先分类全体向量丛。
