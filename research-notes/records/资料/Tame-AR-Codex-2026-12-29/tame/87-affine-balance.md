# 分离图达到二时的齐次对象与逐层缺额

2026 年 12 月 28 日。本稿处理一般 tame 自入射情形。只用已知端的齐次性和普通稳定范畴。第一层、底层可以出现同一个标号。先证明任意正交族的增长平衡，再对单模型系统给出全深度约束。

## 1. 定理

在代数闭域上有限维 tame 自入射代数的稳定范畴 $\mathcal T$ 中取有限族 $X_i$，满足 $h(X_i,X_j)=\delta_{ij}$，其中 $h$ 是稳定 Hom 维数。记 $\Sigma=\Omega^{-1},\ \tau=\Omega^2\nu$。把 $\operatorname{add} X$ 视为半单范畴。令
\[
       Q_{ij}=h(\Omega X_i,X_j),\qquad X^x=\bigoplus_i X_i^{x_i}.
\]
在 $Q$ 的二部分离图上，每支箭从源副本指向靶副本。由[第 41 稿](41-relative-three-layers.md)有 $\|Q\|_2\le2$。取任一谱半径为二的连通分量，它有共同本原的正整重数 $x,y$，补零至全部源点和靶点，满足
\[
                         Qy=2x,\qquad Q^t x=2y .                     \tag{1}
\]
确实取邻接阵特征值二的非负特征向量，连通性使其严格正且唯一到倍数。方程为整系数，可取本原整解。两边未必各自本原。

**齐次中项。** 存在无穷多个两两不同构的不可分解稳定对象 $M$，有
\[
 \Omega X^x\xrightarrow{\alpha}X^y\longrightarrow M
       \xrightarrow p X^x,\qquad
 \tau M\simeq M,\quad
 h(M,X_i)=x_i,\quad h(X_i,M)=y_i.                                   \tag{2}
\]
实际是在整个箭空间的一般点上成立。因而对任何直和可加、满足三角不等式、在 $\tau$ 齐次不可分解对象上为零的非负量 $a$，写 $v_i=a(X_i)$，有
\[
                             \boxed{\ v^t x=v^t y.\ }               \tag{3}
\]
特别可用[第 81 稿](81-positive-growth.md)的每一个测试单独计算。这里并没有将 $a$ 假设为 $K_0$ 上的函数。

**各层缺额。** 用[第 45 稿](45-all-layers.md)的 $R_l$，$R_1=Q$。对任意上述正交族，逐项有
\[
                \boxed{\quad D_l= R_l^t y-R_{l+1}^t x\ge0
                                    \quad(l\ge1).\quad}              \tag{4}
\]
若进一步为稳定单模型系统，用 $P$ 表示 $\nu$ 在标号上的置换矩阵，$C$ 为相对 Cartan 阵，则
\[
 \boxed{\quad C(x-y)=(I-P^{-1})(x+y),\qquad
               \sum_{l\ge1}D_l=P^{-1}(x+y).\quad}                   \tag{5}
\]
所以每个深度上的非零缺额只能在指定的扭转支撑内。相反范畴中用反向一次图重做亦可。没有假设相对层数来自一个实际代数。

## 2. 不需要分类表的参数证明

写 $T=X^x,\ U=X^y$。作基选择后，$\alpha$ 正是这张二部图的表示，箭空间维数为 $x^tQy$，换基群 $G$ 的维数为 $\|x\|^2+\|y\|^2$，二者相等。记
\[
            q(a,b)=\|a\|^2+\|b\|^2-a^tQb .
\]
由范数界，$q$ 半正定，在所取分量上的核是一条直线。若将 $(x,y)$ 拆为两个非零非负整列 $u,w$ 的和，本原性给 $q(u),q(w)\ge1$。有这一分拆的直和在表示空间中的维数至多
\[
                        \dim G-q(u)-q(w).
\]
这是因为选择两组有序互补子空间要用 $\dim G-\dim G_u-\dim G_w$ 个参数，再各自加表示空间的维数。因此去掉有限多个真闭子集后，表示不可分解。每个轨道因有公共标量稳定子，维数严格小于 $\dim G$，故一般的不可分解表示有无穷多个同构类。

这些不可分解表示没有单点直和项。因此箭系数矩阵的共同核在每一源点上为零，像在每一靶点上张满。等价地
\[
 H(U,X_i)\longrightarrow H(\Omega T,X_i),\qquad
 H(X_i,T)\longrightarrow H(X_i,\Sigma U)
\]
均单，分别由 $\alpha$ 和 $\Sigma\alpha$ 给出。$H$ 表示稳定 Hom 空间。故三角的长正合列给 $H(T,X_i)\to H(M,X_i)$ 和 $H(X_i,U)\to H(X_i,M)$ 均满。

第一组满射若有核，经过 $T$ 的换基，$p$ 有一个零坐标。分裂出从 $M$ 到这个 $X_i$ 的零分量，补三角知 $\alpha$ 有一个直和块 $\Omega X_i\xrightarrow{1}\Omega X_i$，其靶是 $U$ 的直和项。由于 $\operatorname{add} X$ 半单，这也是二部图表示的直和块。不可分解性迫使它是全表示。此时 $\Omega X_i\simeq X_j$ 使 $Q$ 的第 $i$ 行和第 $j$ 列都仅有交点上的一，违背 (1)。对第二组满射作对偶，得两组皆同构。因此 $M\ne0$，顶底重数如 (2)。

若 $M$ 分解，按各直和项的 $H(-,X_i)$ 选择基，把 $p$ 分解成到各自极小左 $\operatorname{add}X$ 逼近的直和。补三角后 $U$ 亦随之分解，$\alpha$ 分块。一个非零稳定直和项不可能同时对应零的两个端点。这与表示不可分解矛盾。给定 $M$ 后，极小左逼近唯一到换基，恢复 $\alpha$ 到 $G$ 轨道。

固定 $x,y$ 的全部三角可由固定端点的普通扩张实现，故约化中项普通维数有统一上界。由 tame 的逐维非齐次有限性，见[第 4 稿](04-literature.md)，只有有限多个不可分解 $M$ 不受 $\tau$ 固定。去掉相应有限个轨道闭包，便得 (2)。在 $X^y\to M\to X^x$ 上用三角不等式得 (3)。这一证明也说明为什么不能只照搬顶底支撑不交时的稳定子估计。重合时存在从顶经底回到中项的额外箭。

## 3. 一次取合痕后的根基

取 (2) 的一个中项，写 $K=\Omega M$。由 Serre 对偶
\[
             h(K,X_i)=h(X_i,\tau M)=y_i .                          \tag{6}
\]
用 (1)，把 $\alpha$ 的各坐标补成基，得极小左逼近
\[
               (\alpha,\beta):\Omega T\longrightarrow U\oplus U .
\]
在三角 $K\to\Omega T\xrightarrow{\alpha}U\to M$ 上，$\beta$ 限制到 $K$ 后诱导 $H(U,X_i)\to H(K,X_i)$ 的单射，因为限制核恰由 $\alpha$ 各坐标张成。由 (6) 它是同构。对上式和到第一项的投影用八面体公理，得
\[
         \Omega U\xrightarrow f \operatorname{rad}_X(\Omega T)
               \longrightarrow K\longrightarrow U .
\]
最后一箭即刚得的极小左逼近，故 $\operatorname{rad}_X K\simeq\operatorname{rad}_X(\Omega T)$，且 $f$ 预合成在全部 $H(-,X_i)$ 上单。

回顾 $Z\to U(Z)$ 为按这些空间选基的左逼近，$\operatorname{rad}_X Z$ 为它的移位锥。若 $f:V\to W$ 在这些顶的对偶空间上单，则可补为逼近三角的态射，$U(V)\to U(W)$ 是分裂满射。由[第 45 稿式 (1)](45-all-layers.md)的自然嵌入
\[
      H(\operatorname{rad}_X Z,X_i)\ \lhook\joinrel\longrightarrow\
                                                H(\Omega U(Z),X_i)
\]
可见取一次根基后仍在这些空间上单。迭代给
\[
        h(\operatorname{rad}_X^{l-1}(\Omega U),X_i)
           \ \ge\ h(\operatorname{rad}_X^l(\Omega T),X_i)
                             \quad (l\ge1),
\]
即 (4)。无需作出对所有态射同时函子性的根基选择。

## 4. 缺额之和

对稳定单模型系统用[第 24 稿式 (2)–(3)](24-nakayama-positivity.md)。$M\to T$ 是相对满射，故 $d(M)=x+y$。由 $\Omega^2 M=\nu^{-1} M$ 及 (6)，
\[
                 P^{-1}(x+y)=Cy-Cx+x+y .
\]
这给 (5) 第一式。各次极小左逼近都是相对满射，相对长度严格下降直到零，故 $C=I+\sum_{l\ge1}R_l^t$。相加有
\[
 \sum_{l\ge1}D_l=(C-I)y-(C-I-Q^t)x=P^{-1}(x+y).
\]
这里从第一层开始。若多算第零层，会引入错误的 $-y$。

在实际模范畴中，这一计算说的是 $\Omega M$ 虽处在 $\operatorname{rad}P(T)$ 中，它的根基已经等于 $\operatorname{rad}^2P(T)$。其投射盖核为 $\nu^{-1}M$，在各层上留下的缺额由这个核的组成因子完全支付。不能预设核集中在最后两层。

## 5. 直接数值限制

把谱半径二的各连通分量的列 $x-y$ 排成矩阵 $B$，取 $\nu$ 有限置换在标号实空间上的平均投影 $\Pi$。有
\[
        C\Pi B=0,\qquad B^t v=0,\qquad
               \operatorname{rk}(\Pi B)\le\dim\ker(C|_{\operatorname{im}\Pi}).
\]
最后一项等于稳定 $K_0$ 的有理 $\nu$ 固定秩，因 $C$ 与 $P$ 交换，且相对 Cartan 也给稳定群的呈示。增长量逐个测试都满足中式。

若每个点二入二出，所有分量都是偶圈，含一对平行边的情形。每个分量上 $x,y$ 的非零系数都是一。收每个分量为一个顶点，每个标号作从其靶副本所在顶点到源副本所在顶点的一条边，就得到一张有向图。$B$ 是它的边点关联矩阵，$v$ 是非负环流。原一次图连通时这张图连通。取 $\nu$ 轨道后，若分量轨道数为 $t$，则
\[
                     t\le1+\operatorname{rk} K_0(\mathcal T)_\nu .
\]
理由是关联映射的核恰为常数，在固定子空间上仍如此。例如每点沿同一圈有两支平行箭，且 $\nu$ 在标号上平凡，则 $t$ 就是全部标号数，各测试值逐点相等。一般圈可较长，$t$ 会小于标号轨道数。此处没有把这个上界当作实际单模总数上界。

