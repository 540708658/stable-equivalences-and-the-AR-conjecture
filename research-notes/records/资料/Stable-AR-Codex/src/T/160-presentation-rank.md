# 迹理想中的投射表示余维与合痕反号方向

2026 年 12 月 28 日。在第 158 稿的实际代数情形，把四倍不等式的差逐个方向配对。取等时能证实第 159 稿 (4) 中潜在漏掉的反号方向也由对象值张成。下文仅在使用一般对象、极小投射表示时需要实际普通代数。

## 1　每对方向的非负整数差

记 $Y_y=G_y e$，$\Lambda=eAe$，$H=\Lambda/R$，$K=C_H$。第 153、158 稿给出各一般对象的顶 $T_y$ 和底 $S_y=T_{\sigma y}$。在角上仍是这些顶、底，并且 $\tau_\Lambda Y_y=Y_y$。理由是合痕与逆合痕在所需的有限次一般位置上限制，$\nu$ 亦与限制交换。任意两份独立一般对象的角内普通及稳定 Hom 同时等于角外原值，因为取中间延拓保持这两类 Hom，第 86 稿 (3)。同样适用于同一对象的端环。

写 $P(t)$ 为 $\Lambda$ 投射和。取极小投射表示
\[
     u_y:P(S_y)\longrightarrow P(T_y),\qquad \operatorname{coker}u_y=Y_y.
\]
确实第一合痕的顶即 $T_{\sigma y}$。由第 158 稿，$u_y$ 的矩阵元在 $R$。对每个有序对定义
\[
          a_{zy}=\dim\operatorname{Hom}_\Lambda(Y_z,Y_y)-S_y^t K T_z
                      \qquad\text{独立一般地取两份参数}.              \tag{1}
\]
即使 $y=z$，也先取互相独立的参数。则
\[
            a_{zy}\ge0,\qquad
           \sum_{z,y}\theta_z\theta_y a_{zy}
                     =\tfrac14 v^t C_{EE}v-v^t K v .                \tag{2}
\]
第一式直接从满到 $Y_z/Y_z R=\bar P(T_z)$ 及子模 $\operatorname{ann}_{Y_y}R=\bar I(S_y)$ 得出，这些普通箭的空间维数为 $S_y^t K T_z$。第二式中独立一般稳定 Hom 为零，故普通 Hom 维数等于过投射秩。将
\[
  p_\Lambda(Y_z,Y_y)+p_\Lambda(\Omega Y_z,Y_y)=T_z^t d_\Lambda(Y_y)
\]
按权求和，用 $\sigma$ 置换一般族和第 153 稿 (2) 即得。

## 2　这是实际矩阵空间中的轨道余维

令 $c=(c_y)$ 是非负整数列，取每个方向 $c_y$ 个独立一般模作直和 $Y(c)$。记
\[
 S(c)=\sum c_y S_y,\qquad T(c)=\sum c_y T_y,\qquad
 \mathcal V(c)=\operatorname{Hom}_\Lambda(P(S(c)),P(T(c))R).
\]
取极小表示的直和 $u(c)$。相应两个投射的可逆换基群作用于 $\mathcal V(c)$。有
\[
 \boxed{\quad
 \operatorname{codim}_{\mathcal V(c)}\operatorname{Orb}u(c)
                           =\sum_y c_y+\sum_{z,y} c_z c_y a_{zy}.
                         \quad}                                     \tag{3}
\]
而让独立参数及换基一同变化后，所得可构造族的余维恰为第二项。

证明。对任意极小投射表示 $u:P_1\to P_0,\ v:Q_1\to Q_0$，余核分别为 $U,V$，考虑
\[
 \operatorname{Hom}(P_0,Q_0)\oplus\operatorname{Hom}(P_1,Q_1)
       \longrightarrow\operatorname{Hom}(P_1,Q_0),
          \qquad (a,b)\longmapsto a u-v b .
\]
由投射上的 Nakayama 对偶，余核的对偶是所有 $w:Q_0\to\nu P_1$ 满足 $w v=0,\ (\nu u)w=0$ 的空间，正是 $\operatorname{Hom}(V,\tau U)$。这里 $\ker(\nu u)=\tau U$ 使用自入射及极小性。取 $u=v=u(c)$，该映射的秩等于轨道维数，因为稳定子为所示线性核中的可逆开集，含恒等元。这不依赖零特征的轨道可分性。像全在 $\mathcal V(c)$，由满矩阵空间转入它时，余核维数减去 $S(c)^t K T(c)$。

独立一般对之间已由 (1) 计入。每一份实际对象对自身的普通端环维数比独立一般对大一，见第 142 稿 §2 的第一个等式，也可由第 131 稿 (5) 在相同状态上比较切分扩张像得到。角内同样成立。故恰多出 $\sum c_y$，证明 (3)。

为核对参数个数，可从原表示箭空间 $\prod_y F_y^{c_y}$ 的一般开集出发。各因子轨道余维一。取极小投射表示可在有限个满秩子式片上正则进行，或把选基与极小盖同构一同写成可构造条件。把原参数元组与目标矩阵按“目标矩阵与该元组给出的直和表示等价”作关联。对每个一般元组，纤维就是 (3) 中的轨道。对给定目标矩阵，一般元组的纤维是有限个逐因子换基轨道与所取开集的交，因为余核唯一分解，中间延拓反射同构，不同 $y$ 由状态区别，极小表示唯一到换基。因此由纤维维数公式，投影像在轨道维数上恰增加 $\sum c_y$。这证明所说的余维公式。

## 3　取等时的独立性和计数

对同时满足 $a_{zy}=0$ 的任意子集 $D'$，有
\[
              \boxed{\quad (T_y,S_y)_{y\in D'}\
                         \text{在 }\mathbb Q^{2|E|}\text{ 中线性独立}.\quad}  \tag{4}
\]
若不然，将整关系分成两侧，得到 $c\ne c'$，而 $T(c)=T(c'),\ S(c)=S(c')$。由 §2，两批可构造族在同一矩阵向量空间中稠密，必相交。对相交矩阵取余核，唯一分解迫使 $c=c'$，矛盾。

设 $D$ 在合痕下封闭且四倍界取等。此时由 (2) 全部 $a_{zy}$ 为零。令 $P$ 为方向上的合痕置换，$B=(T_y^t)_{y\in D}$。若 $\alpha\in\ker(1+P)$，则
\[
            \sum_y\alpha_y S_y=-\sum_y\alpha_y T_y .
\]
从 (4) 得出 $B^t$ 在反号子空间上为单射。另有 $C_{*,E} B^t\alpha=0$，用第 153 稿 (1) 原端全行恒等式。又 $\alpha$ 为 $P^2$ 固定，所得列在标号上为 $\nu$ 固定。所以
\[
 \boxed{\quad |D|\le2|E|,\qquad
    \#\{\sigma\text{ 的偶长轨道于 }D\}
                 \le \dim_{\mathbb Q}(\ker C\cap\operatorname{Fix}\nu).\quad}   \tag{5}
\]
更精确地，把每个方向列换成 $(T_y,S_y)$ 是 $\nu$ 等变的单射，可按各圆分成分分别给下界。这里为有理单射，未声称是整分裂。

因为 $b_D(\beta r)=(1+P)\chi_D(r)$，所取方向上的全部实际 $b_D(X)$ 的有理张成含 $\operatorname{im}(1+P)$。其正交补在反号空间中，又与 $B$ 的每列正交，故由上段必为零。特别 $D=\mathscr H$ 时
\[
                     \operatorname{span}_{\mathbb Q} b(X)=\mathbb Q^{\mathscr H}.
\]
由第 157 稿的 Serre 双向等式，$m^\epsilon(X)$ 这时**完全由 $b(X)$ 作有理线性代入给出**。确实凡 $b$ 为零的虚差作首变量时，$T_\epsilon$ 全零，故 $m^\epsilon$ 与全部 $b(Y)$ 正交。这也消去了第 159 稿 (4) 不能直接相除的反号障碍。

## 4　不取等也有定量损失

任给 $D$，以所有满足 $a_{zy}>0$ 的有序对各删去一个端点，包括自对。余集满足 (4)，所以
\[
       |D|-\operatorname{rk}_{\mathbb Q} \big((T_y,S_y)_y\big)
          \le \#\{(z,y):a_{zy}>0\}
          \le \tfrac14 v_0^t C_{EE}v_0-v_0^t K v_0 ,
            \qquad v_0=\sum_{y\in D}T_y .                            \tag{6}
\]
第一项亦可用覆盖这些有序对所需的最少顶点数作上界。特别反号空间中被 $B^t$ 消去的维数受同一损失控制。这里右侧用到了当前这套系统的普通结构，没有证明它在任意另一套标号系统上同时取零。
