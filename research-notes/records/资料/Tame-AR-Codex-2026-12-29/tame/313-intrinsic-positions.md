# 极大全移位检测表的配对位置给出同一带号置换格

2026 年 12 月 29 日。用[第 311 稿](311-change-of-table.md)。在同一批 $\mathcal W$ 分量上取任意有限的、对 $\Sigma,\tau$ 封闭并且内部 $\Phi$ 为零的非可表检测表 $\mathcal F$，要求它在这种表中按包含关系极大。这里“极大”专指检测表，之前选管系的极大性是另一项前提。实际起始表可由第 299 与 306 稿取得，按第 302 与 307 稿，其 $\mathcal Z$ 有限，故可扩充到极大。增加项保持检测，且正交范畴只会缩小。以下的两张表无需互相正交。

## 1　任一完整正交全轨投到极大表中

令 $\mathcal D$ 为另一张有限、移位平移封闭、内部双向 $\Phi$ 零的非可表表。它不必检测。将各 $L\in\mathcal D$ 对 $\mathcal F$ 做第 311 稿 (1)。则
\[
                           X_L\in\operatorname{add}\mathcal F.       \tag{1}
\]
确实 $X_L\in\mathcal Z$。按第 311 稿末节，所有 $X_L$ 之间双向 $\Phi$ 零。取极小逼近，则移动只置换这些同构类。故所有新项可一并加入原表，由极大性得 (1)。同时 $e_{\mathcal F}(L,N)\le\phi(L,\Sigma N)=0$。从第 311 稿 (3) 有
\[
             (v(L),v(N))=(\lambda(L),\lambda(N))
                              \quad(L,N\in\mathcal D).
\]
因此每个配对位置给一个带号单位向量，两件搭档给相反的向量，两个不同位置正交。单位向量全部支撑在 $\mathcal F$ 中的配对位置上。

取 $\mathcal D$ 也为极大检测表，反向作同一证明。两个有限秩自由格相互整等距嵌入，各嵌入都是满的带号置换。更准确地，归一化
\[
                     u_{\mathcal F}(L)=-\Sigma^{-1}v(L)
\]
使 $\mathcal F$ 内的项满足 $u_{\mathcal F}(L)=\lambda(L)$。得到
\[
  \boxed{\quad
    \text{任意两张极大检测表的有向秩一项之间存在与 }
           \Sigma,\tau,\nu\text{ 交换的双射。}\quad}                \tag{2}
\]
它不承诺逐支不动。证明只用不同表各自的全移位正交性。若起始两表并不互相正交，不能把两表合并应用第 294 稿。

## 2　具体的坐标公式

对任意 $L$，包括可表项，及 $\mathcal F$ 内的有向秩一项 $P$，有
\[
 \boxed{\quad
       (u_{\mathcal F}(L),\lambda(P))=
       (\lambda(L),\lambda(P))+\phi(P,L)-\phi(P,\tau L).
       \quad}                                                       \tag{3}
\]
右边第二个 $\phi$ 也等于 $\phi(\tau P,L)$。这里用 $\tau^2P=P$。证明为对 $M\in\mathcal F$，第 311 稿 (4) 给 $\delta(X_L,M)-\delta(C_L,M)-\delta(\Sigma L,M)=\phi(L,M)$。反向指标是 $-\phi(M,\Sigma L)$，由该稿 (5) 中 $s=r=0$。相加得
\[
   (v(L)+\lambda(\Sigma L),\lambda(M))
                         =\phi(L,M)-\phi(M,\Sigma L).
\]
代 $M=\Sigma P$ 得 (3)。故可以直接用经有限可表理想的两向作用计算单位向量，毋须把逼近选择本身从一端搬到另一端。

## 3　表外位置在极大表之间不混入表内坐标

设 $Y$ 在 $\mathcal Z_{\mathcal F}$ 是表外已配对秩一项。任取另一张极大表 $\mathcal D$ 内的有向秩一项 $P$。由 (1) 有 $C_P,X_P\in\operatorname{add}\mathcal F$。则
\[
              \phi(Y,\Sigma P)=\phi(\tau Y,\Sigma P).              \tag{4}
\]
对 (1) 的长列从 $Y$ 测试，得
\[
      0\to B(Y,C_P)\to B(Y,X_P)\to\mathcal A^+(Y,\Sigma P)\to0.
\]
左右的单性和满性分别来自分式单性和 $\Phi(Y,\Sigma C_P)=0$。将 $Y$ 换成 $\tau Y$，前两项和箭不变到同构。事实上 $Y,\tau Y$ 同属表外同一点的相邻位置，到所有表内项的分式矩阵格完全相同，标量识别同时尊重后合。末项的有限可表理想是商空间中到分式空间的核。在两套相同的格图中，这个核就是前一个格的分式张成与第二格的交模前格的像，故维数相等。此步没有假设两个不同的表外项在 $\mathcal A^+$ 中同构。

$Y$ 不在 $\mathcal D$，否则由 (1) 对 $Y$ 的零逼近有 $\Sigma Y\in\mathcal F$，矛盾。Serre 对偶把 (4) 化为 $\phi(P,Y)=\phi(P,\tau Y)$。代入 (3) 得
\[
           \boxed{\quad u_{\mathcal D}(Y)
                \text{ 在 }\mathcal D\text{ 的全部配对位置上为零。}\quad} \tag{5}
\]
因而若 $Y$ 另有一条有限 $\nu$ 轨，其内部双向 $\Phi$ 零，则其在两张极大表的相对范畴中只能投到表外位置或变为零。后者需再用第 312 稿的无圈性或其他条件排除，不能只用 (2)。
